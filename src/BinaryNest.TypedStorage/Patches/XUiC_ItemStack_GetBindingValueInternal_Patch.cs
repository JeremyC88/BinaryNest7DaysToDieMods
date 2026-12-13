using HarmonyLib;

namespace BinaryNest.TypedStorage.Patches
{
    // Patch: XUiC_ItemStack.GetBindingValueInternal, adding a bn_mismatch binding.
    //
    // Why: the slot template (item_stack in Config/XUi_InGame/templates.xml) shows an amber outline
    // and a warning icon when bn_mismatch is true: the slot is in the container window, the box has a
    // type, and the item belongs to a different type.
    //
    // Every slot in the game uses this template, so anything that isn't a container slot returns false
    // straight away. Bindings are read when a slot refreshes, not every frame.
    [HarmonyPatch(typeof(XUiC_ItemStack), nameof(XUiC_ItemStack.GetBindingValueInternal))]
    public static class XUiC_ItemStack_GetBindingValueInternal_Patch
    {
        private const string BindingName = "bn_mismatch";

        public static void Postfix(XUiC_ItemStack __instance, ref string _value, string _bindingName, ref bool __result)
        {
            if (__result || _bindingName != BindingName)
            {
                return;
            }
            __result = true;
            _value = IsMismatch(__instance) ? "true" : "false";
        }

        private static bool IsMismatch(XUiC_ItemStack _slot)
        {
            if (_slot.StackLocation != XUiC_ItemStack.StackLocationTypes.LootContainer)
            {
                return false;
            }
            ItemStack stack = _slot.ItemStack;
            if (stack == null || stack.IsEmpty())
            {
                return false;
            }
            TEFeatureStorage storage = _slot.xui?.LootContainer;
            StorageType type = storage?.Parent?.GetFeature<TEFeatureBNStorageType>()?.ActiveType;
            return StorageTypes.IsMismatch(type, stack.itemValue);
        }
    }
}
