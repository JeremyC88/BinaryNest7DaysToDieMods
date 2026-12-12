using HarmonyLib;

namespace BinaryNest.ThrowingSpears.Patches
{
    // Patch: ItemActionThrownWeapon.CancelAction
    //
    // Why: this sets m_bCanceled even when no throw was being charged, and while it's set, the next
    // power attack does nothing: no wind-up, no power bar, no throw. The game cancels the action every
    // time the spear leaves the hand, including after a throw. A spear picked back up into the same
    // slot keeps the old action data (the game ignores durability when it compares items), so the
    // first throw after a pickup was always lost. Switching weapons and pressing reload did it too.
    //
    // Fix: clear the flag. It's only meant to stop a cancelled throw from charging again while the
    // button is still held, and ItemClass.ExecuteAction already does that with HasExecuted.
    //
    // Runs when the spear is put away or a throw is cancelled, so it isn't a hot path.
    [HarmonyPatch(typeof(ItemActionThrownWeapon), nameof(ItemActionThrownWeapon.CancelAction))]
    public static class ItemActionThrownWeapon_CancelAction_Patch
    {
        public static void Postfix(ItemActionData _actionData)
        {
            if (_actionData is ItemActionThrowAway.MyInventoryData data)
            {
                data.m_bCanceled = false;
            }
        }
    }
}
