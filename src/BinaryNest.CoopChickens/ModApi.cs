using System.Reflection;
using HarmonyLib;

namespace BinaryNest.CoopChickens
{
    public class ModApi : IModApi
    {
        public void InitMod(Mod _modInstance)
        {
            Log.Out("[BinaryNest.CoopChickens] Loading");
            var harmony = new Harmony("com.binarynest.coopchickens");
            harmony.PatchAll(Assembly.GetExecutingAssembly());
        }
    }
}
