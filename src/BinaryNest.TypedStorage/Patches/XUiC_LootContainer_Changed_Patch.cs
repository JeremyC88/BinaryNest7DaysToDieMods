using HarmonyLib;

namespace BinaryNest.TypedStorage.Patches
{
    // Patches: XUiC_LootContainer.HandleLootSlotChangedEvent and XUiC_LootContainer.OnTileEntityChanged.
    //
    // Why: the Type picker needs to know when the open box's items change, to recount mismatched items,
    // refresh the highlights and show the warning when some are added. HandleLootSlotChangedEvent runs
    // for changes from the UI (dragging, shift-click). OnTileEntityChanged runs for changes from code
    // (Move All, Deposit, another player's changes arriving).
    //
    // The picker batches these and recounts once a frame, so a burst of changes costs one recount.
    [HarmonyPatch(typeof(XUiC_LootContainer), nameof(XUiC_LootContainer.HandleLootSlotChangedEvent))]
    public static class XUiC_LootContainer_HandleLootSlotChangedEvent_Patch
    {
        public static void Postfix(XUiC_LootContainer __instance)
        {
            XUiC_BNStorageTypePicker.FindFor(__instance)?.OnBoxItemsChanged();
        }
    }

    [HarmonyPatch(typeof(XUiC_LootContainer), nameof(XUiC_LootContainer.OnTileEntityChanged))]
    public static class XUiC_LootContainer_OnTileEntityChanged_Patch
    {
        public static void Postfix(XUiC_LootContainer __instance)
        {
            XUiC_BNStorageTypePicker.FindFor(__instance)?.OnBoxItemsChanged();
        }
    }
}
