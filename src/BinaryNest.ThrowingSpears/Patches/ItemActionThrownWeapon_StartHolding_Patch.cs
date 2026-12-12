using HarmonyLib;

namespace BinaryNest.ThrowingSpears.Patches
{
    // Patch: ItemActionThrownWeapon.StartHolding
    //
    // Why: HasExecuted blocks new presses until the button is let go. If the player switches weapon
    // while charging a throw, the release goes to the other weapon, so the spear's flag stays set and
    // its next power attack does nothing.
    //
    // Fix: clear the flag when the spear is taken out.
    //
    // Runs once each time the spear is taken out.
    [HarmonyPatch(typeof(ItemActionThrownWeapon), nameof(ItemActionThrownWeapon.StartHolding))]
    public static class ItemActionThrownWeapon_StartHolding_Patch
    {
        public static void Postfix(ItemActionData _actionData)
        {
            _actionData.HasExecuted = false;
        }
    }
}
