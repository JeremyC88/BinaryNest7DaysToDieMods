using System.Reflection;
using HarmonyLib;

namespace BinaryNest.TypedStorage
{
    public class ModApi : IModApi
    {
        // This mod, so the types file can be found in its folder.
        public static Mod Instance { get; private set; }

        public void InitMod(Mod _modInstance)
        {
            Log.Out("[BinaryNest.TypedStorage] Loading");
            Instance = _modInstance;

            var harmony = new Harmony("com.binarynest.typedstorage");
            harmony.PatchAll(Assembly.GetExecutingAssembly());

            // Work out the items' types again for each game, once every item has loaded.
            ModEvents.GameStartDone.RegisterHandler((ref ModEvents.SGameStartDoneData _data) => StorageTypes.Invalidate());
        }
    }
}
