using System.Collections.Generic;
using UnityEngine.Scripting;

namespace BinaryNest.TypedStorage
{
    // The Type picker and Deposit button in the container window header (windowLooting).
    //
    // XML: controller="BinaryNest.TypedStorage.BNStorageTypePicker, BinaryNest.TypedStorage". The game
    // adds the XUiC_ prefix to the class name when it looks the type up.
    //
    // Bindings for the header XML:
    //   bn_typeable         the box can have a type (a player placed it)
    //   bn_typed            the box has a type in the types file
    //   bn_deposit_tooltip  "Deposit Food items"
    //
    // It also counts mismatched items, so it can show the warning message when some are added, and
    // refreshes the slot highlights when the type changes.
    [Preserve]
    public class XUiC_BNStorageTypePicker : XUiController
    {
        private const string NoTypeValue = "";

        private XUiC_LootWindow lootWindow;
        private XUiC_ComboBoxList<string> typeCombo;
        private XUiController depositButton;

        // The type feature of the open box. Null when no box is open, or the box has no type feature.
        private TEFeatureBNStorageType feature;
        private TEFeatureStorage storage;

        // Mismatched item counts by item id, from the last check. Used to spot items being added.
        private Dictionary<int, int> mismatchCounts = new Dictionary<int, int>();
        private Dictionary<int, int> scratchCounts = new Dictionary<int, int>();
        private readonly HashSet<int> newlyMismatched = new HashSet<int>();
        private bool recountPending;

        public override void Init()
        {
            base.Init();
            lootWindow = GetParentByType<XUiC_LootWindow>();

            typeCombo = GetChildById("cbxType") as XUiC_ComboBoxList<string>;
            if (typeCombo != null)
            {
                typeCombo.CustomValueFormatter = FormatType;
                typeCombo.OnValueChanged += TypeCombo_OnValueChanged;
            }
            else
            {
                Log.Warning("[BinaryNest.TypedStorage] The Type picker has no cbxType combobox");
            }

            depositButton = GetChildById("btnBNDeposit");
            if (depositButton != null)
            {
                depositButton.OnPress += DepositButton_OnPress;
            }
        }

        // ---- Opening and closing ---------------------------------------------------------------

        public override void OnOpen()
        {
            storage = lootWindow?.te;
            feature = storage?.Parent?.GetFeature<TEFeatureBNStorageType>();

            FillCombo();
            base.OnOpen();
            ShowCurrentType();

            // Highlights show for items already in the box, but the warning is only for new ones.
            CountMismatches(mismatchCounts);
            newlyMismatched.Clear();
            recountPending = false;
            RefreshAll();
        }

        public override void OnClose()
        {
            base.OnClose();
            feature = null;
            storage = null;
            mismatchCounts.Clear();
            newlyMismatched.Clear();
            recountPending = false;
        }

        public override void Update(float _dt)
        {
            base.Update(_dt);

            // Item changes come in bursts (Move All fires once per slot), so recount once a frame.
            if (recountPending)
            {
                recountPending = false;
                Recount();
            }
        }

        // ---- The combobox ----------------------------------------------------------------------

        private void FillCombo()
        {
            if (typeCombo == null)
            {
                return;
            }
            typeCombo.Elements.Clear();
            typeCombo.Elements.Add(NoTypeValue);
            foreach (StorageType type in StorageTypes.All)
            {
                typeCombo.Elements.Add(type.Id);
            }
        }

        private void ShowCurrentType()
        {
            if (typeCombo == null)
            {
                return;
            }
            // A saved id that's no longer in the types file shows as No type, but stays saved until
            // the player picks something else.
            StorageType active = feature?.ActiveType;
            typeCombo.Value = active != null ? active.Id : NoTypeValue;
        }

        private static string FormatType(string _id)
        {
            if (string.IsNullOrEmpty(_id))
            {
                return Localization.Get("bnTsNoType");
            }
            StorageType type = StorageTypes.GetType(_id);
            return type != null ? type.LocalizedName : _id;
        }

        private void TypeCombo_OnValueChanged(XUiController _sender, string _oldValue, string _newValue)
        {
            if (feature == null || !feature.IsTypeable)
            {
                return;
            }
            feature.SetType(_newValue);

            // A new type isn't "adding" anything, so take a new baseline without a warning.
            CountMismatches(mismatchCounts);
            newlyMismatched.Clear();
            RefreshAll();
        }

        // ---- Deposit ---------------------------------------------------------------------------

        private void DepositButton_OnPress(XUiController _sender, int _mouseButton)
        {
            StorageType type = feature?.ActiveType;
            if (type == null || storage == null)
            {
                return;
            }
            var backpackWindow = xui.GetChildByType<XUiC_BackpackWindow>();
            if (DepositSimilar.Deposit(backpackWindow?.backpackGrid, storage, type))
            {
                Audio.Manager.BroadcastPlayByLocalPlayer(storage.ToWorldPos().ToVector3() + UnityEngine.Vector3.one * 0.5f, "UseActions/takeall1");
            }
        }

        // ---- Mismatch tracking -----------------------------------------------------------------

        // Called by the patches on XUiC_LootContainer whenever the box's items change.
        public void OnBoxItemsChanged()
        {
            if (feature != null)
            {
                recountPending = true;
            }
        }

        private void Recount()
        {
            StorageType type = feature?.ActiveType;
            if (type == null)
            {
                mismatchCounts.Clear();
                return;
            }

            CountMismatches(scratchCounts);
            newlyMismatched.Clear();
            foreach (KeyValuePair<int, int> entry in scratchCounts)
            {
                if (!mismatchCounts.TryGetValue(entry.Key, out int before) || entry.Value > before)
                {
                    newlyMismatched.Add(entry.Key);
                }
            }

            // Swap, so the new counts become the baseline without allocating.
            Dictionary<int, int> old = mismatchCounts;
            mismatchCounts = scratchCounts;
            scratchCounts = old;

            if (newlyMismatched.Count > 0)
            {
                ShowWarning(type);
            }
            RefreshSlots();
        }

        private void CountMismatches(Dictionary<int, int> _counts)
        {
            _counts.Clear();
            StorageType type = feature?.ActiveType;
            if (type == null || storage == null)
            {
                return;
            }
            ItemStackGrid grid = storage.ItemGrid;
            for (int i = 0; i < grid.Length; i++)
            {
                ItemStack stack = grid[i];
                if (stack == null || stack.IsEmpty() || !StorageTypes.IsMismatch(type, stack.itemValue))
                {
                    continue;
                }
                _counts.TryGetValue(stack.itemValue.type, out int count);
                _counts[stack.itemValue.type] = count + stack.count;
            }
        }

        private void ShowWarning(StorageType _type)
        {
            EntityPlayerLocal player = xui.playerUI.entityPlayer;
            if (player == null)
            {
                return;
            }
            string text;
            if (newlyMismatched.Count == 1)
            {
                int itemType = 0;
                foreach (int id in newlyMismatched)
                {
                    itemType = id;
                }
                ItemClass itemClass = ItemClass.GetForId(itemType);
                string itemName = itemClass != null ? itemClass.GetLocalizedItemName() : "?";
                text = string.Format(Localization.Get("bnTsWarnOne"), itemName, _type.LocalizedName);
            }
            else
            {
                text = string.Format(Localization.Get("bnTsWarnMany"), newlyMismatched.Count, _type.LocalizedName);
            }
            GameManager.ShowTooltip(player, text);
        }

        // ---- Refreshing ------------------------------------------------------------------------

        private void RefreshAll()
        {
            RefreshBindings();
            if (lootWindow != null)
            {
                // The title binding lives on the loot window.
                lootWindow.IsDirty = true;
            }
            RefreshSlots();
        }

        private void RefreshSlots()
        {
            XUiC_LootContainer grid = lootWindow?.lootContainer;
            if (grid == null)
            {
                return;
            }
            XUiC_ItemStack[] slots = grid.GetItemStackControllers();
            for (int i = 0; i < slots.Length; i++)
            {
                slots[i].IsDirty = true;
            }
        }

        public override bool GetBindingValueInternal(ref string _value, string _bindingName)
        {
            switch (_bindingName)
            {
                case "bn_typeable":
                    _value = (feature != null && feature.IsTypeable).ToString();
                    return true;
                case "bn_typed":
                    _value = (feature?.ActiveType != null).ToString();
                    return true;
                case "bn_deposit_tooltip":
                    StorageType type = feature?.ActiveType;
                    _value = type != null ? string.Format(Localization.Get("bnTsDepositTooltip"), type.LocalizedName) : string.Empty;
                    return true;
                default:
                    return base.GetBindingValueInternal(ref _value, _bindingName);
            }
        }

        // ---- For the patches -------------------------------------------------------------------

        // The picker in the same window as a loot container grid, if there is one.
        public static XUiC_BNStorageTypePicker FindFor(XUiController _controller)
        {
            return _controller?.WindowGroup?.Controller?.GetChildByType<XUiC_BNStorageTypePicker>();
        }
    }
}
