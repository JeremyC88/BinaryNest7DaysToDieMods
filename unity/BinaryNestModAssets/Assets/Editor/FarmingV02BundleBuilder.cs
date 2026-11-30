using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using Object = UnityEngine.Object;

namespace BinaryNest.Editor
{
    public static class FarmingV02BundleBuilder
    {
        const string Root = "Assets/FarmingV02";
        const string Output = "AssetBundles/FarmingV02";
        const string BundleName = "binarynestfarmingv02.unity3d";
        const string Foliage = "FarmingV02Foliage";
        const string PlantShader = "BinaryNest/CropWind";
        const string BlockTag = "T_Block";
        const int BlockLayer = 16;
        const float Ground = -0.5f;
        static readonly float[] LodTransitions = { 0.30f, 0.12f, 0.03f };
        // Trunk hit areas (radius in metres) for the full-size trees.
        static readonly Dictionary<string, float> TrunkRadius = new Dictionary<string, float>
        {
            { "AppleYoung", 0.17f }, { "AppleFruiting", 0.22f },
            { "CocoaYoung", 0.14f }, { "CocoaFruiting", 0.18f },
            { "CoconutYoung", 0.18f }, { "CoconutFruiting", 0.20f },
        };
        static readonly string[] Stages =
        {
            "TomatoSeedling", "TomatoGrowth", "TomatoHarvest",
            "AppleSapling", "AppleYoung", "AppleFruiting",
            "CoconutSapling", "CoconutYoung", "CoconutFruiting",
            "CocoaSapling", "CocoaYoung", "CocoaFruiting",
            "SunflowerWild", "FlaxWild", "SesameWild",
        };

        [MenuItem("BinaryNest/Build Farming v0.2 Bundle")]
        public static void Build()
        {
            var tags = new SerializedObject(AssetDatabase.LoadAllAssetsAtPath("ProjectSettings/TagManager.asset")[0])
                .FindProperty("tags");
            if (tags.arraySize <= 4 || tags.GetArrayElementAtIndex(4).stringValue != BlockTag)
                throw new InvalidOperationException("Farming prefabs require T_Block in the game's tag slot 4.");
            var shader = Shader.Find(PlantShader);
            if (!shader || ShaderUtil.ShaderHasError(shader))
                throw new InvalidOperationException($"Could not compile {PlantShader}.");

            Directory.CreateDirectory($"{Root}/Materials");
            Directory.CreateDirectory($"{Root}/Prefabs");
            AssetDatabase.Refresh();
            var foliage = ImportTexture(Foliage, true);
            var prefabs = new List<string>();
            foreach (var stage in Stages)
            {
                var model = ImportModel(stage, foliage, shader);
                prefabs.Add(BuildPrefab(stage, model));
            }
            AssetDatabase.SaveAssets();

            Directory.CreateDirectory(Output);
            var request = new AssetBundleBuild
            {
                assetBundleName = BundleName,
                assetNames = prefabs.ToArray(),
                addressableNames = Stages,
            };
            var manifest = BuildPipeline.BuildAssetBundles(Output, new[] { request },
                BuildAssetBundleOptions.ChunkBasedCompression | BuildAssetBundleOptions.StrictMode,
                BuildTarget.StandaloneWindows64);
            if (!manifest)
                throw new InvalidOperationException("Farming v0.2 asset bundle build failed.");

            var bundlePath = Path.Combine(Output, BundleName);
            VerifyBundle(bundlePath);
            var modResources = Path.GetFullPath(Path.Combine(Application.dataPath,
                "../../../Mods/BinaryNest_Farming/Resources"));
            File.Copy(bundlePath, Path.Combine(modResources, BundleName), true);
            Debug.Log($"[BinaryNest] Built and verified {Stages.Length} farming v0.2 prefabs in {modResources}.");
        }

        static Texture2D ImportTexture(string name, bool cutout)
        {
            var path = $"{Root}/Source/{name}.png";
            if (!(AssetImporter.GetAtPath(path) is TextureImporter importer))
                throw new FileNotFoundException("Missing plant albedo.", path);
            importer.sRGBTexture = true;
            importer.mipmapEnabled = true;
            importer.wrapMode = TextureWrapMode.Clamp;
            importer.textureCompression = TextureImporterCompression.CompressedHQ;
            importer.alphaSource = cutout ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
            importer.mipMapsPreserveCoverage = cutout;
            importer.alphaTestReferenceValue = 0.5f;
            // The foliage atlas already paints RGB to the edge of each padded tile.
            importer.alphaIsTransparency = false;
            var settings = importer.GetPlatformTextureSettings("Standalone");
            settings.overridden = true;
            settings.format = cutout ? TextureImporterFormat.DXT5 : TextureImporterFormat.DXT1;
            importer.SetPlatformTextureSettings(settings);
            importer.SaveAndReimport();
            return AssetDatabase.LoadAssetAtPath<Texture2D>(path);
        }

        static GameObject ImportModel(string stage, Texture2D foliage, Shader shader)
        {
            var path = $"{Root}/Source/{stage}.fbx";
            if (!(AssetImporter.GetAtPath(path) is ModelImporter importer))
                throw new FileNotFoundException("Missing plant model.", path);
            importer.importAnimation = false;
            importer.importCameras = false;
            importer.importLights = false;
            importer.importNormals = ModelImporterNormals.Import;
            importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            importer.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), Foliage),
                MakeMaterial(stage, Foliage, foliage, shader, true));
            for (int lod = 0; lod < LodTransitions.Length; lod++)
            {
                var albedo = $"{stage}Albedo{lod}";
                importer.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), albedo),
                    MakeMaterial(stage, albedo, ImportTexture(albedo, false), shader, false));
            }
            importer.SaveAndReimport();
            return AssetDatabase.LoadAssetAtPath<GameObject>(path);
        }

        static bool IsTree(string stage) => stage.EndsWith("Sapling") ||
            stage.EndsWith("Young") || stage.EndsWith("Fruiting");

        static Material MakeMaterial(string stage, string source, Texture2D texture, Shader shader, bool cutout)
        {
            var path = $"{Root}/Materials/{(cutout ? stage + "Leaves" : source)}.mat";
            var material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (!material)
            {
                material = new Material(shader);
                AssetDatabase.CreateAsset(material, path);
            }
            var tree = IsTree(stage);
            var small = stage.EndsWith("Sapling") || stage.EndsWith("Seedling");
            material.shader = shader;
            material.SetTexture("_MainTex", texture);
            material.SetFloat("_Cull", (float)(cutout ? CullMode.Off : CullMode.Back));
            material.SetFloat("_Cutoff", 0.5f);
            material.SetFloat("_Glossiness", cutout ? 0.17f : 0.13f);
            material.SetFloat("_FlipBack", cutout && TrunkRadius.ContainsKey(stage) ? 0f : 1f);
            material.SetFloat("_SwayHeight", small ? (tree ? 1f : 0.35f) : tree ? 4f : 0.65f);
            material.SetFloat("_SwayStrength", small ? 0.015f : 0.028f);
            material.SetFloat("_Flutter", cutout ? 0.0025f : 0f);
            material.renderQueue = (int)(cutout ? RenderQueue.AlphaTest : RenderQueue.Geometry);
            material.enableInstancing = true;
            EditorUtility.SetDirty(material);
            return material;
        }

        static string BuildPrefab(string stage, GameObject modelAsset)
        {
            var root = new GameObject(stage) { layer = BlockLayer, tag = BlockTag };
            try
            {
                var model = (GameObject)PrefabUtility.InstantiatePrefab(modelAsset);
                PrefabUtility.UnpackPrefabInstance(model, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
                model.name = "Model";
                model.transform.SetParent(root.transform, false);
                model.transform.localPosition = Vector3.up * Ground;
                foreach (var group in model.GetComponentsInChildren<LODGroup>(true))
                    Object.DestroyImmediate(group);

                var renderers = model.GetComponentsInChildren<MeshRenderer>(true);
                var lods = new LOD[LodTransitions.Length];
                for (int index = 0; index < lods.Length; index++)
                {
                    var meshes = renderers.Where(r => r.name.EndsWith($"_LOD{index}", StringComparison.Ordinal)).ToArray();
                    if (meshes.Length != 2)
                        throw new InvalidOperationException($"{stage} LOD {index} needs a solid and a foliage mesh.");
                    lods[index] = new LOD(LodTransitions[index], meshes);
                }
                var lodGroup = root.AddComponent<LODGroup>();
                lodGroup.SetLODs(lods);
                lodGroup.RecalculateBounds();

                var bounds = lods[0].renderers[0].bounds;
                bounds.Encapsulate(lods[0].renderers[1].bounds);
                // Tree trunks and roots carry on a little below ground, to cover slopes.
                var buried = IsTree(stage) ? 0.25f : 0.08f;
                var tallest = IsTree(stage) ? 10f : 2.5f;
                if (Mathf.Abs(bounds.min.y - Ground) > buried || bounds.size.y < 0.12f || bounds.size.y > tallest)
                    throw new InvalidOperationException($"{stage} has unexpected bounds: {bounds}.");
                if (IsTree(stage))
                {
                    var trunk = root.AddComponent<CapsuleCollider>();
                    trunk.radius = TrunkRadius.TryGetValue(stage, out var radius) ? radius : 0.13f;
                    // Stop at 2.6 m: above that the palm leans away from its collider.
                    trunk.height = Mathf.Clamp(bounds.size.y * 0.7f, trunk.radius * 2f, 2.6f);
                    trunk.center = Vector3.up * (Ground + trunk.height * 0.5f);
                }
                else
                {
                    var hitTarget = root.AddComponent<SphereCollider>();
                    hitTarget.radius = Mathf.Clamp(bounds.extents.y, 0.15f, 0.4f);
                    hitTarget.center = Vector3.up * (Ground + hitTarget.radius);
                }

                var path = $"{Root}/Prefabs/{stage}.prefab";
                if (!PrefabUtility.SaveAsPrefabAsset(root, path))
                    throw new InvalidOperationException($"Could not save {path}.");
                Debug.Log($"[BinaryNest] {stage}: {bounds.size.y:F2} m tall, three LODs.");
                return path;
            }
            finally
            {
                Object.DestroyImmediate(root);
            }
        }

        static void VerifyBundle(string path)
        {
            var bundle = AssetBundle.LoadFromFile(path);
            if (!bundle)
                throw new InvalidOperationException($"Could not reopen {path}.");
            try
            {
                foreach (var stage in Stages)
                {
                    var plant = bundle.LoadAsset<GameObject>(stage);
                    if (!plant || !plant.CompareTag(BlockTag) || plant.layer != BlockLayer ||
                        !plant.GetComponent<Collider>())
                        throw new InvalidOperationException($"Missing block metadata for {stage}.");
                    var group = plant.GetComponent<LODGroup>();
                    if (!group || group.lodCount != LodTransitions.Length)
                        throw new InvalidOperationException($"Missing LODs for {stage}.");
                    foreach (var lod in group.GetLODs())
                    {
                        foreach (var renderer in lod.renderers)
                        {
                            var material = renderer.sharedMaterial;
                            var cutout = renderer.name.Contains("_Leaves_");
                            if (!material || material.shader.name != PlantShader || !material.mainTexture ||
                                (material.mainTexture.name == Foliage) != cutout)
                                throw new InvalidOperationException($"Missing game material on {renderer.name}.");
                        }
                    }
                }
            }
            finally
            {
                bundle.Unload(true);
            }
        }
    }
}
