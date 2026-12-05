using System;
using System.IO;
using System.Linq;
using System.Text;
using UnityEditor;
using UnityEngine;

namespace BinaryNest.Editor
{
    /// <summary>
    /// Writes the hierarchy of vanilla item prefabs (names, transforms, components, mesh bounds) to a text file,
    /// so custom models can copy their grip, muzzle and attachment layout.
    /// Usage: -executeMethod BinaryNest.Editor.VanillaPrefabInspector.Dump -bnGame "path to 7 Days To Die" -bnOut file.txt -bnFilter name1,name2 [-bnBundle automatic_assets_entities/minerals.bundle]
    /// </summary>
    public static class VanillaPrefabInspector
    {
        public static void Dump()
        {
            var args = Environment.GetCommandLineArgs();
            string Arg(string name, string fallback)
            {
                var i = Array.IndexOf(args, name);
                return i >= 0 && i + 1 < args.Length ? args[i + 1] : fallback;
            }

            var game = Arg("-bnGame", @"C:\Program Files (x86)\Steam\steamapps\common\7 Days To Die");
            var output = Arg("-bnOut", "VanillaPrefabs.txt");
            var filters = Arg("-bnFilter", "").ToLowerInvariant().Split(new[] { ',' }, StringSplitOptions.RemoveEmptyEntries);
            var bundlePath = Path.Combine(game, "Data", "Addressables", "Standalone", Arg("-bnBundle", Path.Combine("automatic_assets_other", "items.bundle")));
            var bundle = AssetBundle.LoadFromFile(bundlePath);
            if (!bundle)
                throw new InvalidOperationException("Could not open " + bundlePath);
            var text = new StringBuilder();
            try
            {
                var names = bundle.GetAllAssetNames();
                foreach (var name in names.Where(n => n.EndsWith(".prefab") && filters.Any(f => Path.GetFileNameWithoutExtension(n).ToLowerInvariant() == f)))
                {
                    var prefab = bundle.LoadAsset<GameObject>(name);
                    text.AppendLine("=== " + name);
                    if (prefab)
                        Write(prefab.transform, 0, text);
                    text.AppendLine();
                }
                if (filters.Length == 0)
                    foreach (var name in names)
                        text.AppendLine(name);
            }
            finally { bundle.Unload(true); }
            File.WriteAllText(output, text.ToString());
            Debug.Log("[BinaryNest] Wrote " + output);
        }

        static void Write(Transform t, int depth, StringBuilder text)
        {
            var p = t.localPosition;
            var r = t.localEulerAngles;
            var s = t.localScale;
            var parts = t.GetComponents<Component>().Where(c => c && !(c is Transform)).Select(Describe);
            text.AppendLine($"{new string(' ', depth * 2)}{t.name}{(t.gameObject.activeSelf ? "" : " (inactive)")} " +
                            $"pos({p.x:0.###},{p.y:0.###},{p.z:0.###}) rot({r.x:0.#},{r.y:0.#},{r.z:0.#}) scale({s.x:0.###},{s.y:0.###},{s.z:0.###}) " +
                            $"layer {t.gameObject.layer} tag {t.tag} [{string.Join("; ", parts)}]");
            foreach (Transform child in t)
                Write(child, depth + 1, text);
        }

        static string Describe(Component c)
        {
            switch (c)
            {
                case MeshFilter f when f.sharedMesh:
                    return $"MeshFilter {f.sharedMesh.name} bounds c{f.sharedMesh.bounds.center:F3} s{f.sharedMesh.bounds.size:F3} tris {(f.sharedMesh.isReadable ? f.sharedMesh.triangles.Length / 3 : -1)}";
                case SkinnedMeshRenderer k:
                    return $"SkinnedMeshRenderer {(k.sharedMesh ? k.sharedMesh.name : "none")} bounds c{k.localBounds.center:F3} s{k.localBounds.size:F3} root {(k.rootBone ? k.rootBone.name : "none")}";
                case Animator a:
                    return $"Animator {(a.runtimeAnimatorController ? a.runtimeAnimatorController.name : "none")} avatar {(a.avatar ? a.avatar.name : "none")}";
                case BoxCollider b:
                    return $"BoxCollider c{b.center:F3} s{b.size:F3}";
                case MonoBehaviour m:
                    return "Script " + (m.GetType().Name);
                default:
                    return c.GetType().Name;
            }
        }
    }
}
