using HarmonyLib;
using UnityEngine;

namespace BinaryNest.ThrowingSpears.Patches
{
    // Patch: ItemActionThrownWeapon.ExecuteAction
    //
    // Why: the thrown weapon sets its throw strength from how long the power attack was held:
    // (held time / Max_strain_time) * Throw_strength_max. A quick tap gives almost no strength,
    // so the spear drops at the player's feet. It reads Throw_strength_default but never uses it.
    // (Grenades use it for a short click.)
    //
    // Fix: on release, raise the strength to at least Throw_strength_default, so a tap still
    // throws the spear a short way. Holding longer still throws further, up to the max.
    //
    // Runs while the power attack button is held, but returns early unless a throw was just
    // released this frame, and allocates nothing.
    [HarmonyPatch(typeof(ItemActionThrownWeapon), nameof(ItemActionThrownWeapon.ExecuteAction))]
    public static class ItemActionThrownWeapon_ExecuteAction_Patch
    {
        public static void Postfix(ItemActionThrownWeapon __instance, ItemActionData _actionData, bool _bReleased)
        {
            if (!_bReleased)
            {
                return;
            }

            if (!(_actionData is ItemActionThrowAway.MyInventoryData data))
            {
                return;
            }

            // ExecuteAction sets m_LastThrowTime to Time.time only when it starts a throw.
            if (data.m_LastThrowTime != Time.time)
            {
                return;
            }

            if (data.m_ThrowStrength < __instance.defaultThrowStrength)
            {
                data.m_ThrowStrength = __instance.defaultThrowStrength;
            }
        }
    }
}
