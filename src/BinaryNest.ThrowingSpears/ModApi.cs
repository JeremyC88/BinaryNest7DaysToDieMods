using System.Reflection;
using HarmonyLib;

namespace BinaryNest.ThrowingSpears
{
    public class ModApi : IModApi
    {
        public void InitMod(Mod _modInstance)
        {
            Log.Out("[BinaryNest.ThrowingSpears] Loading");

            var harmony = new Harmony("com.binarynest.throwingspears");
            harmony.PatchAll(Assembly.GetExecutingAssembly());
        }
    }
}
