using HarmonyLib;
using UnityEngine;

namespace BinaryNest.Weapons.Patches
{
    // Patch: GameManager.ExplosionClient
    //
    // Why: this shows every explosion, on the server and on each client, by creating the prefab with that
    // number from WorldStaticData.prefabExplosions. XML can only pick from the game's own prefabs.
    //
    // Fix: before it runs, put our prefab in the empty slot. Afterwards, start the bubble.
    //
    // Runs once per explosion. For the game's own explosions it's one failed dictionary lookup each time.
    [HarmonyPatch(typeof(GameManager), nameof(GameManager.ExplosionClient))]
    public static class GameManager_ExplosionClient_Patch
    {
        public static void Prefix(int _index)
        {
            var prefabs = WorldStaticData.prefabExplosions;
            if (Bubble.TryGetKind(_index, out var kind) && prefabs != null && prefabs[_index] == null)
            {
                var prefab = Bubble.GetPrefab(kind);
                if (prefab != null)
                {
                    prefabs[_index] = prefab.transform;
                }
            }
        }

        public static void Postfix(GameObject __result, Vector3 _center, int _index, float _blastRadius, int _entityId)
        {
            if (__result != null && Bubble.TryGetKind(_index, out var kind))
            {
                __result.AddComponent<Bubble>().Init(kind, _center, _blastRadius, _entityId);
            }
        }
    }
}
