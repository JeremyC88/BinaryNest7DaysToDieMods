using AssetManagement;
using HarmonyLib;
using UnityEngine;

namespace BinaryNest.Weapons.Patches
{
    // Patch: ItemInventoryData.BuildModel
    //
    // Why: this makes the model for the item in someone's hand, but skips everything that's placed as a block. A held
    // mine, vanilla or ours, is an empty fist.
    //
    // Fix: when the game made no model, make one for blocks that ask for it in XML (see HeldBlock). The game then puts
    // it in the hand, hides it and destroys it like any other held item.
    //
    // Runs when someone switches to an item, not every frame.
    [HarmonyPatch(typeof(ItemInventoryData), nameof(ItemInventoryData.BuildModel))]
    public static class ItemInventoryData_BuildModel_Patch
    {
        public static void Postfix(ItemInventoryData __instance)
        {
            if (GameManager.IsDedicatedServer || __instance.heldModel.Instance != null ||
                !(__instance.item is ItemClassBlock item))
            {
                return;
            }

            var model = HeldBlock.Create(item, __instance.itemValue, __instance.holdingEntity);
            if (model != null)
            {
                model.SetActive(false);
                __instance.heldModel = new InstanceHandle<GameObject>(model);
            }
        }
    }
}
