using System.Collections.Generic;
using UnityEngine.Scripting;

namespace BinaryNest.TypedStorage
{
    // typedstorage (ts): for testing and tuning the types.
    //
    //   ts dump         every item and block with its types, to typedstorage_items.csv in the save folder
    //   ts info         the type, owner and typeable state of the box you're looking at
    //   ts set <id>     sets the type of the box you're looking at (none for No type)
    //   ts item <name>  the types of one item or block
    //   ts reload       reloads typedstorage.xml
    //
    // Runs on the client, because info and set use what the local player is looking at.
    [Preserve]
    public class ConsoleCmdTypedStorage : ConsoleCmdAbstract
    {
        public override bool IsExecuteOnClient => true;

        private static void Output(string _line) => SingletonMonoBehaviour<SdtdConsole>.Instance.Output(_line);

        public override string[] getCommands() => new[] { "typedstorage", "ts" };

        public override string getDescription() => "Typed Storage Boxes: dump, info, set, item, reload";

        public override string getHelp() =>
            "Usage:\n" +
            "  ts dump         - write every item and block with its types to typedstorage_items.csv in the save folder\n" +
            "  ts info         - show the type of the box you're looking at\n" +
            "  ts set <id>     - set the type of the box you're looking at (none for No type)\n" +
            "  ts item <name>  - show the types of one item or block\n" +
            "  ts reload       - reload typedstorage.xml";

        public override void Execute(List<string> _params, CommandSenderInfo _senderInfo)
        {
            if (_params.Count == 0)
            {
                Output(getHelp());
                return;
            }
            switch (_params[0].ToLowerInvariant())
            {
                case "dump":
                    Dump();
                    break;
                case "info":
                    Info();
                    break;
                case "set":
                    Set(_params.Count > 1 ? _params[1] : null);
                    break;
                case "item":
                    Item(_params.Count > 1 ? _params[1] : null);
                    break;
                case "reload":
                    StorageTypes.Reload();
                    Output("Reloaded: " + StorageTypes.All.Count + " types");
                    break;
                default:
                    Output(getHelp());
                    break;
            }
        }

        private void Dump()
        {
            string path = StorageTypes.WriteDump(GameIO.GetSaveGameDir());
            Output(path != null ? "Wrote " + path : "No items loaded");
        }

        private void Info()
        {
            if (!TryGetLookedAtBox(out TileEntityComposite te, out TEFeatureBNStorageType feature))
            {
                return;
            }
            Output("Block: " + te.blockValue.Block.GetBlockName() + " at " + te.ToWorldPos());
            Output("Player placed: " + te.PlayerPlaced + (te.Owner != null ? " (owner " + te.Owner + ")" : ""));
            Output("Saved type id: " + (string.IsNullOrEmpty(feature.TypeId) ? "(none)" : feature.TypeId));
            StorageType active = feature.ActiveType;
            Output("Active type: " + (active != null ? active.Id + " (" + active.LocalizedName + ")" : "No type"));
        }

        private void Set(string _id)
        {
            if (string.IsNullOrEmpty(_id))
            {
                Output("Usage: ts set <id>. Ids: none, " + string.Join(", ", TypeIds()));
                return;
            }
            if (!TryGetLookedAtBox(out TileEntityComposite te, out TEFeatureBNStorageType feature))
            {
                return;
            }
            if (!feature.IsTypeable)
            {
                Output("This box wasn't placed by a player, so it can't have a type");
                return;
            }
            string id = _id == StorageTypes.NoneId ? string.Empty : _id;
            if (id.Length > 0 && StorageTypes.GetType(id) == null)
            {
                Output("Unknown type '" + _id + "'. Ids: none, " + string.Join(", ", TypeIds()));
                return;
            }
            feature.SetType(id);
            Output("Set the type to " + (id.Length > 0 ? id : "No type"));
        }

        private void Item(string _name)
        {
            if (string.IsNullOrEmpty(_name))
            {
                Output("Usage: ts item <name>");
                return;
            }
            ItemValue itemValue = ItemClass.GetItem(_name, true);
            if (itemValue == null || itemValue.IsEmpty())
            {
                Output("No item or block called " + _name);
                return;
            }
            Output(_name + ": " + StorageTypes.Describe(itemValue));
        }

        private bool TryGetLookedAtBox(out TileEntityComposite _te, out TEFeatureBNStorageType _feature)
        {
            _te = null;
            _feature = null;
            World world = GameManager.Instance.World;
            EntityPlayerLocal player = world?.GetPrimaryPlayer();
            if (player == null || player.HitInfo == null || !player.HitInfo.bHitValid)
            {
                Output("Look at a storage box first");
                return false;
            }
            Vector3i pos = player.HitInfo.hit.blockPos;
            BlockValue blockValue = world.GetBlock(pos);
            if (blockValue.Block is BlockCompositeTileEntity composite)
            {
                composite.TryGetParentBlockAndTileEntity(ref pos, ref blockValue, out _te);
            }
            if (_te == null)
            {
                Output("That isn't a storage box");
                return false;
            }
            _feature = _te.GetFeature<TEFeatureBNStorageType>();
            if (_feature == null)
            {
                Output("That box has no type feature (" + blockValue.Block.GetBlockName() + ")");
                return false;
            }
            return true;
        }

        private static IEnumerable<string> TypeIds()
        {
            foreach (StorageType type in StorageTypes.All)
            {
                yield return type.Id;
            }
        }
    }
}
