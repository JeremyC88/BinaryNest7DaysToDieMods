using HarmonyLib;

namespace BinaryNest.TypedStorage.Patches
{
    // Patch: BlockCompositeTileEntity.GetActivationText.
    //
    // Why: looking at a typed box shows its type on a second line under the vanilla prompt, such as
    // "[E] Open Kitchen shelf 2" then "Food". Only the type: mismatched items show once it's opened.
    // The block asks each feature for text and uses the first it gets, and TEFeatureStorage always
    // answers, so the type line has to be added here rather than by the feature.
    //
    // Runs every frame while looking at a storage block. Untyped and POI boxes return straight away,
    // and the last result is reused while the vanilla text and the type stay the same.
    [HarmonyPatch(typeof(BlockCompositeTileEntity), nameof(BlockCompositeTileEntity.GetActivationText))]
    public static class BlockCompositeTileEntity_GetActivationText_Patch
    {
        private static string lastInput;
        private static StorageType lastType;
        private static string lastOutput;

        public static void Postfix(BlockCompositeTileEntity __instance, BlockValue _blockValue, Vector3i _blockPos, ref string __result)
        {
            if (string.IsNullOrEmpty(__result))
            {
                return;
            }
            // Multi-block boxes keep their tile entity on the parent block.
            if (!__instance.TryGetParentBlockAndTileEntity(ref _blockPos, ref _blockValue, out TileEntityComposite te))
            {
                return;
            }
            StorageType type = te?.GetFeature<TEFeatureBNStorageType>()?.ActiveType;
            if (type == null)
            {
                return;
            }

            if (type != lastType || !string.Equals(__result, lastInput))
            {
                lastInput = __result;
                lastType = type;
                // bnTsPromptType wraps the name in an NGUI colour code, such as [F2CC85]Food[-]. The
                // prompt label supports them, and the colour can be changed in Localization.csv.
                lastOutput = __result + "\n" + string.Format(Localization.Get("bnTsPromptType"), type.LocalizedName);
            }
            __result = lastOutput;
        }
    }
}
