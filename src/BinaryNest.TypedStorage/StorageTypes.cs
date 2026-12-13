using System;
using System.Collections.Generic;
using System.IO;
using System.Xml.Linq;

namespace BinaryNest.TypedStorage
{
    // One storage type from typedstorage.xml.
    public class StorageType
    {
        public readonly string Id;
        public readonly string NameKey;
        public readonly int Index;

        public StorageType(string _id, string _nameKey, int _index)
        {
            Id = _id;
            NameKey = _nameKey;
            Index = _index;
        }

        public ulong Bit => 1UL << Index;

        public string LocalizedName => Localization.Get(NameKey);
    }

    // Where an item's types came from, for `ts dump`.
    public enum TypeSource : byte
    {
        Unsorted,
        Property,
        Rule,
        MarkedNone
    }

    // Loads the types file and works out which types each item belongs to.
    //
    // Each item's types are worked out once, after the game's items have loaded, and kept as a bit mask
    // per item id, so checking a slot is one array lookup. It rebuilds itself if the item list changes
    // (a new game, or a client getting the server's items).
    public static class StorageTypes
    {
        public const string PropertyName = "StorageType";
        public const string NoneId = "none";
        private const string FileName = "typedstorage.xml";
        private const int MaxTypes = 64;

        private static readonly List<StorageType> types = new List<StorageType>();
        private static readonly Dictionary<string, StorageType> typesById = new Dictionary<string, StorageType>(StringComparer.Ordinal);
        private static readonly List<TypeRules> rules = new List<TypeRules>();
        private static bool fileLoaded;

        private static ItemClass[] builtFor;
        private static ulong[] masks = new ulong[0];
        private static TypeSource[] sources = new TypeSource[0];
        private static string[] ruleText = new string[0];
        private static readonly List<string> invalidIds = new List<string>();

        public static IReadOnlyList<StorageType> All
        {
            get
            {
                EnsureFileLoaded();
                return types;
            }
        }

        public static StorageType GetType(string _id)
        {
            EnsureFileLoaded();
            return _id != null && typesById.TryGetValue(_id, out var type) ? type : null;
        }

        // The types an item belongs to, as bits by StorageType.Index. 0 means unsorted.
        public static ulong GetMask(int _itemType)
        {
            EnsureBuilt();
            return (uint)_itemType < (uint)masks.Length ? masks[_itemType] : 0UL;
        }

        // True when the item belongs to at least one type, but not this one.
        public static bool IsMismatch(StorageType _boxType, ItemValue _itemValue)
        {
            if (_boxType == null || _itemValue == null || _itemValue.IsEmpty())
            {
                return false;
            }
            ulong mask = GetMask(_itemValue.type);
            return mask != 0UL && (mask & _boxType.Bit) == 0UL;
        }

        public static bool Belongs(StorageType _boxType, ItemValue _itemValue)
        {
            if (_boxType == null || _itemValue == null || _itemValue.IsEmpty())
            {
                return false;
            }
            return (GetMask(_itemValue.type) & _boxType.Bit) != 0UL;
        }

        // Forget the per-item types, so they're worked out again on next use.
        public static void Invalidate()
        {
            builtFor = null;
        }

        public static void Reload()
        {
            fileLoaded = false;
            builtFor = null;
            EnsureBuilt();
        }

        // ---- Loading the types file ------------------------------------------------------------

        private static void EnsureFileLoaded()
        {
            if (fileLoaded)
            {
                return;
            }
            fileLoaded = true;
            types.Clear();
            typesById.Clear();
            rules.Clear();

            Mod self = ModApi.Instance;
            if (self == null)
            {
                Log.Warning("[BinaryNest.TypedStorage] Mod not initialised, no storage types loaded");
                return;
            }

            XmlFile file;
            try
            {
                file = new XmlFile(Path.Combine(self.Path, "Config"), FileName);
            }
            catch (Exception e)
            {
                Log.Error("[BinaryNest.TypedStorage] Couldn't load " + FileName + ":");
                Log.Exception(e);
                return;
            }

            ApplyOtherModsPatches(file, self);

            XElement root = file.XmlDoc?.Root;
            if (root == null)
            {
                Log.Error("[BinaryNest.TypedStorage] " + FileName + " is empty");
                return;
            }

            foreach (XElement typeElement in root.Elements("type"))
            {
                string id = (string)typeElement.Attribute("id");
                if (string.IsNullOrEmpty(id) || id == NoneId)
                {
                    Log.Warning("[BinaryNest.TypedStorage] Skipping a type with a missing or reserved id");
                    continue;
                }
                if (typesById.ContainsKey(id))
                {
                    Log.Warning("[BinaryNest.TypedStorage] Duplicate type id '" + id + "', skipping it");
                    continue;
                }
                if (types.Count >= MaxTypes)
                {
                    Log.Warning("[BinaryNest.TypedStorage] More than " + MaxTypes + " types, skipping '" + id + "'");
                    continue;
                }
                var type = new StorageType(id, (string)typeElement.Attribute("name_key") ?? id, types.Count);
                types.Add(type);
                typesById[id] = type;
                rules.Add(new TypeRules(type, typeElement));
            }

            // "also" can name a type later in the file, so resolve them once every type is known.
            foreach (TypeRules typeRules in rules)
            {
                typeRules.ResolveAlso();
            }

            Log.Out("[BinaryNest.TypedStorage] Loaded " + types.Count + " storage types");
        }

        // Other mods can patch typedstorage.xml from a Config/typedstorage.xml in their own folder, with
        // the normal XPath commands. Applied in mod load order, like the game's own files.
        private static void ApplyOtherModsPatches(XmlFile _file, Mod _self)
        {
            foreach (Mod mod in ModManager.GetLoadedMods())
            {
                if (mod == _self)
                {
                    continue;
                }
                string path = mod.Path + "/Config/" + FileName;
                if (!File.Exists(path))
                {
                    continue;
                }
                try
                {
                    XmlFile patch = XmlPatcher.ReadPatchXmlWithFixedModFolders(mod, path);
                    if (patch?.XmlDoc?.Root != null)
                    {
                        XmlPatcher.PatchXml(_file, patch.XmlDoc.Root, patch, mod);
                        Log.Out("[BinaryNest.TypedStorage] Applied " + FileName + " patches from " + mod.Name);
                    }
                }
                catch (Exception e)
                {
                    Log.Error("[BinaryNest.TypedStorage] Patching " + FileName + " from " + mod.Name + " failed:");
                    Log.Exception(e);
                }
            }
        }

        // ---- Working out each item's types -----------------------------------------------------

        private static void EnsureBuilt()
        {
            ItemClass[] list = ItemClass.list;
            if (list == null || ReferenceEquals(list, builtFor))
            {
                return;
            }
            EnsureFileLoaded();
            builtFor = list;
            masks = new ulong[list.Length];
            sources = new TypeSource[list.Length];
            ruleText = new string[list.Length];
            invalidIds.Clear();

            int sorted = 0;
            for (int i = 0; i < list.Length; i++)
            {
                ItemClass itemClass = list[i];
                if (itemClass == null)
                {
                    continue;
                }
                Resolve(itemClass, i);
                if (masks[i] != 0UL)
                {
                    sorted++;
                }
            }
            Log.Out("[BinaryNest.TypedStorage] Sorted " + sorted + " items and blocks into storage types");
        }

        private static void Resolve(ItemClass _itemClass, int _index)
        {
            bool isBlock = _itemClass.IsBlock();
            string name = _itemClass.GetItemName();

            // 1. The item's own StorageType property wins.
            DynamicProperties props = isBlock ? _itemClass.GetBlock()?.Properties : _itemClass.Properties;
            if (props != null && props.Contains(PropertyName))
            {
                string value = props.GetString(PropertyName);
                if (!string.IsNullOrWhiteSpace(value))
                {
                    ulong mask = 0UL;
                    bool none = false;
                    foreach (string part in value.Split(','))
                    {
                        string id = part.Trim();
                        if (id.Length == 0)
                        {
                            continue;
                        }
                        if (id == NoneId)
                        {
                            none = true;
                        }
                        else if (typesById.TryGetValue(id, out var type))
                        {
                            mask |= type.Bit;
                        }
                        else
                        {
                            invalidIds.Add(name + ": '" + id + "'");
                            Log.Warning("[BinaryNest.TypedStorage] " + name + " has an unknown " + PropertyName + " '" + id + "', ignoring it");
                        }
                    }
                    if (mask != 0UL)
                    {
                        masks[_index] = mask;
                        sources[_index] = TypeSource.Property;
                        ruleText[_index] = value;
                        return;
                    }
                    if (none)
                    {
                        sources[_index] = TypeSource.MarkedNone;
                        ruleText[_index] = value;
                        return;
                    }
                    // Only invalid ids: fall back to the rules.
                }
            }

            // 2. The rules, in file order. The first match is the main type.
            for (int r = 0; r < rules.Count; r++)
            {
                if (rules[r].TryMatch(_itemClass, name, isBlock, out ulong mask, out string matched))
                {
                    masks[_index] = mask;
                    sources[_index] = TypeSource.Rule;
                    ruleText[_index] = matched;
                    return;
                }
            }

            // 3. Unsorted: never flagged.
            sources[_index] = TypeSource.Unsorted;
        }

        // ---- For the console command -----------------------------------------------------------

        public static string WriteDump(string _directory)
        {
            EnsureBuilt();
            ItemClass[] list = ItemClass.list;
            if (list == null)
            {
                return null;
            }

            Directory.CreateDirectory(_directory);
            string path = Path.Combine(_directory, "typedstorage_items.csv");
            var counts = new int[types.Count];
            int unsorted = 0;

            using (var writer = new StreamWriter(path, false))
            {
                writer.WriteLine("name,block,types,source,rule");
                for (int i = 0; i < list.Length; i++)
                {
                    ItemClass itemClass = list[i];
                    if (itemClass == null)
                    {
                        continue;
                    }
                    ulong mask = masks[i];
                    var ids = new List<string>();
                    for (int t = 0; t < types.Count; t++)
                    {
                        if ((mask & types[t].Bit) != 0UL)
                        {
                            ids.Add(types[t].Id);
                            counts[t]++;
                        }
                    }
                    if (mask == 0UL)
                    {
                        unsorted++;
                    }
                    writer.WriteLine(string.Join(",",
                        Csv(itemClass.GetItemName()),
                        itemClass.IsBlock() ? "yes" : "no",
                        Csv(string.Join(" ", ids)),
                        sources[i].ToString(),
                        Csv(ruleText[i] ?? string.Empty)));
                }

                writer.WriteLine();
                writer.WriteLine("type,count");
                for (int t = 0; t < types.Count; t++)
                {
                    writer.WriteLine(types[t].Id + "," + counts[t]);
                }
                writer.WriteLine("unsorted," + unsorted);

                if (invalidIds.Count > 0)
                {
                    writer.WriteLine();
                    writer.WriteLine("invalid " + PropertyName + " ids");
                    foreach (string invalid in invalidIds)
                    {
                        writer.WriteLine(Csv(invalid));
                    }
                }
            }
            return path;
        }

        public static string Describe(ItemValue _itemValue)
        {
            if (_itemValue == null || _itemValue.IsEmpty())
            {
                return "empty";
            }
            ulong mask = GetMask(_itemValue.type);
            var names = new List<string>();
            foreach (StorageType type in types)
            {
                if ((mask & type.Bit) != 0UL)
                {
                    names.Add(type.Id);
                }
            }
            int i = _itemValue.type;
            string source = (uint)i < (uint)sources.Length ? sources[i].ToString() : "?";
            return (names.Count > 0 ? string.Join(" ", names) : "unsorted") + " (" + source + ")";
        }

        private static string Csv(string _value)
        {
            if (_value.IndexOfAny(new[] { ',', '"', '\n' }) < 0)
            {
                return _value;
            }
            return "\"" + _value.Replace("\"", "\"\"") + "\"";
        }

        // ---- One type's rules ------------------------------------------------------------------

        private class TypeRules
        {
            private readonly StorageType type;
            private readonly List<Rule> matches = new List<Rule>();
            private readonly List<Rule> excludes = new List<Rule>();

            public TypeRules(StorageType _type, XElement _element)
            {
                type = _type;
                foreach (XElement child in _element.Elements())
                {
                    Rule rule = Rule.Parse(child, _type.Id);
                    if (rule == null)
                    {
                        continue;
                    }
                    if (child.Name.LocalName == "match")
                    {
                        matches.Add(rule);
                    }
                    else if (child.Name.LocalName == "exclude")
                    {
                        excludes.Add(rule);
                    }
                }
            }

            public void ResolveAlso()
            {
                foreach (Rule rule in matches)
                {
                    rule.ResolveAlso();
                }
            }

            public bool TryMatch(ItemClass _itemClass, string _name, bool _isBlock, out ulong _mask, out string _matched)
            {
                _mask = 0UL;
                _matched = null;
                for (int e = 0; e < excludes.Count; e++)
                {
                    if (excludes[e].Matches(_itemClass, _name, _isBlock))
                    {
                        return false;
                    }
                }
                for (int m = 0; m < matches.Count; m++)
                {
                    Rule rule = matches[m];
                    if (rule.Matches(_itemClass, _name, _isBlock))
                    {
                        _mask = type.Bit | rule.AlsoMask;
                        _matched = type.Id + ": " + rule.Text;
                        return true;
                    }
                }
                return false;
            }
        }

        // One <match> or <exclude>. Name, prefix, suffix, tag and group apply to items. blocks,
        // block_prefix, block_filter (the creative menu's FilterTags) and powered (needs or makes
        // power) apply to blocks (block items). item and contains apply to both.
        //
        // Every attribute on one rule must hold.
        private class Rule
        {
            private string item;
            private string prefix;
            private string suffix;
            private FastTags<TagGroup.Global> tag;
            private bool hasTag;
            private string group;
            private bool allBlocks;
            private string blockPrefix;
            private string[] blockFilters;
            private bool powered;
            private string contains;
            private string[] alsoIds;

            public string Text { get; private set; }
            public ulong AlsoMask { get; private set; }

            public static Rule Parse(XElement _element, string _typeId)
            {
                var rule = new Rule();
                foreach (XAttribute attribute in _element.Attributes())
                {
                    string value = attribute.Value;
                    switch (attribute.Name.LocalName)
                    {
                        case "item": rule.item = value; break;
                        case "prefix": rule.prefix = value; break;
                        case "suffix": rule.suffix = value; break;
                        case "tag": rule.tag = FastTags<TagGroup.Global>.Parse(value); rule.hasTag = true; break;
                        case "group": rule.group = value; break;
                        case "blocks": rule.allBlocks = StringParsers.ParseBool(value); break;
                        case "block_prefix": rule.blockPrefix = value; break;
                        case "block_filter": rule.blockFilters = SplitList(value); break;
                        case "powered": rule.powered = StringParsers.ParseBool(value); break;
                        case "contains": rule.contains = value; break;
                        case "also": rule.alsoIds = value.Split(','); break;
                        default:
                            Log.Warning("[BinaryNest.TypedStorage] Type '" + _typeId + "': unknown attribute '" + attribute.Name.LocalName + "'");
                            break;
                    }
                }
                if (rule.item == null && rule.prefix == null && rule.suffix == null && !rule.hasTag
                    && rule.group == null && !rule.allBlocks && rule.blockPrefix == null
                    && rule.blockFilters == null && !rule.powered && rule.contains == null)
                {
                    Log.Warning("[BinaryNest.TypedStorage] Type '" + _typeId + "': a rule with nothing to match, skipping it");
                    return null;
                }
                rule.Text = _element.ToString(SaveOptions.DisableFormatting);
                return rule;
            }

            public void ResolveAlso()
            {
                if (alsoIds == null)
                {
                    return;
                }
                ulong mask = 0UL;
                foreach (string raw in alsoIds)
                {
                    string id = raw.Trim();
                    if (typesById.TryGetValue(id, out var type))
                    {
                        mask |= type.Bit;
                    }
                    else if (id.Length > 0)
                    {
                        Log.Warning("[BinaryNest.TypedStorage] Unknown type '" + id + "' in also=\"\"");
                    }
                }
                AlsoMask = mask;
            }

            // Every condition on the rule must hold.
            public bool Matches(ItemClass _itemClass, string _name, bool _isBlock)
            {
                if (item != null && !string.Equals(_name, item, StringComparison.Ordinal))
                {
                    return false;
                }
                if (prefix != null && (_isBlock || !_name.StartsWith(prefix, StringComparison.Ordinal)))
                {
                    return false;
                }
                if (suffix != null && (_isBlock || !_name.EndsWith(suffix, StringComparison.Ordinal)))
                {
                    return false;
                }
                if (hasTag && (_isBlock || !_itemClass.ItemTags.Test_AnySet(tag)))
                {
                    return false;
                }
                if (group != null && (_isBlock || !HasGroup(_itemClass.Groups, group)))
                {
                    return false;
                }
                if (allBlocks && !_isBlock)
                {
                    return false;
                }
                if (blockPrefix != null && (!_isBlock || !_name.StartsWith(blockPrefix, StringComparison.Ordinal)))
                {
                    return false;
                }
                if (contains != null && _name.IndexOf(contains, StringComparison.Ordinal) < 0)
                {
                    return false;
                }
                if (powered && (!_isBlock || !IsPowered(_itemClass.GetBlock())))
                {
                    return false;
                }
                if (blockFilters != null && (!_isBlock || !HasAnyFilterTag(_itemClass.GetBlock(), blockFilters)))
                {
                    return false;
                }
                return true;
            }

            // Needs power or makes it: everything the game wires up, such as generators, switches,
            // sensors, electric traps, turrets, powered lights and powered doors.
            private static bool IsPowered(Block _block)
            {
                return _block is BlockPowered || _block is BlockPowerSource;
            }

            // The creative menu's categories, such as SC_decor. The game parses them into
            // Block.FilterTags after Extends has copied the parent's properties.
            private static bool HasAnyFilterTag(Block _block, string[] _wanted)
            {
                string[] tags = _block?.FilterTags;
                if (tags == null)
                {
                    return false;
                }
                foreach (string raw in tags)
                {
                    string tag = raw.Trim();
                    for (int i = 0; i < _wanted.Length; i++)
                    {
                        if (string.Equals(tag, _wanted[i], StringComparison.OrdinalIgnoreCase))
                        {
                            return true;
                        }
                    }
                }
                return false;
            }

            private static string[] SplitList(string _value)
            {
                var parts = new List<string>();
                foreach (string raw in _value.Split(','))
                {
                    string part = raw.Trim();
                    if (part.Length > 0)
                    {
                        parts.Add(part);
                    }
                }
                return parts.ToArray();
            }

            private static bool HasGroup(string[] _groups, string _group)
            {
                if (_groups == null)
                {
                    return false;
                }
                for (int i = 0; i < _groups.Length; i++)
                {
                    if (_groups[i] != null && _groups[i].EqualsCaseInsensitive(_group))
                    {
                        return true;
                    }
                }
                return false;
            }
        }
    }
}
