using System.Reflection;
using HarmonyLib;

namespace BinaryNest.Weapons
{
    public class ModApi : IModApi
    {
        public void InitMod(Mod _modInstance)
        {
            Log.Out("[BinaryNest.Weapons] Loading");

            var harmony = new Harmony("com.binarynest.weapons");
            harmony.PatchAll(Assembly.GetExecutingAssembly());
        }
    }
}
