using HarmonyLib;

namespace BinaryNest.TypedStorage.Patches
{
    // Patch: XUiC_LootWindow.GetBindingValueInternal, for the lootcontainer_name binding (the title).
    //
    // Why: the title should show the box's type. Vanilla shows the sign text for a writable box with a
    // label, and the block name otherwise.
    //
    //   Writable box with a label      the label, unchanged
    //   Writable box, no label, typed  the type: "Food"
    //   Box that can't be written on   block name · type: "Gun Safe · Weapons"
    //   No type                        vanilla
    //
    // Runs when the window's bindings refresh, not every frame.
    [HarmonyPatch(typeof(XUiC_LootWindow), nameof(XUiC_LootWindow.GetBindingValueInternal))]
    public static class XUiC_LootWindow_GetBindingValueInternal_Patch
    {
        public static void Postfix(XUiC_LootWindow __instance, ref string _value, string _bindingName, bool __result)
        {
            if (!__result || _bindingName != "lootcontainer_name")
            {
                return;
            }
            TEFeatureStorage storage = __instance.te;
            StorageType type = storage?.Parent?.GetFeature<TEFeatureBNStorageType>()?.ActiveType;
            if (type == null)
            {
                return;
            }

            ITileEntitySignable signable = storage.GetSelfOrFeature<ITileEntitySignable>();
            if (signable != null)
            {
                string label = signable.GetAuthoredText()?.Text;
                if (string.IsNullOrEmpty(label))
                {
                    _value = type.LocalizedName;
                }
                return;
            }

            _value = string.Format(Localization.Get("bnTsTitleWithType"), _value, type.LocalizedName);
        }
    }
}
