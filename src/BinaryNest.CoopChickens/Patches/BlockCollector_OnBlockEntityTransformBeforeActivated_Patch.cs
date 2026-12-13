using HarmonyLib;

namespace BinaryNest.CoopChickens.Patches
{
    // When a chicken coop's model is created, add the component that shows its chickens,
    // the wide run and the feed pile. Runs after vanilla, which has already set up the
    // coop's mod parts. Visuals only, so a dedicated server skips it.
    [HarmonyPatch(typeof(BlockCollector), nameof(BlockCollector.OnBlockEntityTransformBeforeActivated))]
    public static class BlockCollector_OnBlockEntityTransformBeforeActivated_Patch
    {
        public static void Postfix(BlockCollector __instance, Vector3i _blockPos, BlockEntityData _ebcd)
        {
            if (GameManager.IsDedicatedServer || __instance.CollectorType != BlockCollector.CollectorTypes.ChickenCoop)
                return;
            if (_ebcd == null || !_ebcd.transform)
                return;

            var coop = _ebcd.transform.GetComponent<CoopChickens>();
            if (!coop)
                coop = _ebcd.transform.gameObject.AddComponent<CoopChickens>();
            coop.BlockPos = _blockPos;
        }
    }
}
