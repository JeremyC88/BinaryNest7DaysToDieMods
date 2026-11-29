using System;
using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEngine;
using Object = UnityEngine.Object;

namespace BinaryNest.Editor
{
    public static class CookingBundleBuilder
    {
        const string Root = "Assets/Cooking";
        const string BundleName = "binarynestcooking.unity3d";
        const string BuildFolder = "AssetBundles/Cooking";
        const string BlockTag = "T_Block";
        const int BlockLayer = 16;

        static readonly (string anchor, string item, float yaw)[] PrepTools =
        {
            ("Mortar", "toolMortarAndPestle", -12),
            ("PastaMaker", "toolPastaMaker", 0),
            ("FruitPress", "toolFruitPress", -8),
            ("Crock", "toolFermentingCrock", 18),
        };

        static readonly (string anchor, string item, float yaw)[] OvenTools =
        {
            ("BakingTray", "toolBakingTray", 90),
            ("PizzaStone", "toolPizzaStone", 0),
        };

        [MenuItem("BinaryNest/Build Cooking Bundle")]
        public static void Build()
        {
            var tagManager = new SerializedObject(AssetDatabase.LoadAllAssetsAtPath("ProjectSettings/TagManager.asset")[0]);
            var tags = tagManager.FindProperty("tags");
            if (tags.arraySize <= 4 || tags.GetArrayElementAtIndex(4).stringValue != BlockTag)
                throw new InvalidOperationException("Cooking stations require T_Block in the game's tag slot 4.");

            var shader = Shader.Find("BinaryNest/CookingProp");
            if (!shader)
                throw new InvalidOperationException("Missing the cooking prop shader.");

            Directory.CreateDirectory($"{Root}/Materials");
            Directory.CreateDirectory($"{Root}/Prefabs");
            AssetDatabase.Refresh();
            var paths = new List<string>();
            var names = new List<string>();
            var stations = new[] { (id: "foodPrepStation", tools: PrepTools), (id: "cookingOven", tools: OvenTools) };
            foreach (var (id, tools) in stations)
            {
                ImportModel(id, shader);
                foreach (var (_, item, _) in tools)
                {
                    ImportModel(item, shader);
                    names.Add(item);
                    paths.Add(BuildItem(item));
                }
                names.Add(id);
                paths.Add(BuildStation(id, tools));
            }
            AssetDatabase.SaveAssets();

            Directory.CreateDirectory(BuildFolder);
            var request = new AssetBundleBuild
            {
                assetBundleName = BundleName,
                assetNames = paths.ToArray(),
                addressableNames = names.ToArray(),
            };
            var manifest = BuildPipeline.BuildAssetBundles(BuildFolder, new[] { request },
                BuildAssetBundleOptions.ChunkBasedCompression | BuildAssetBundleOptions.StrictMode,
                BuildTarget.StandaloneWindows64);
            if (!manifest)
                throw new InvalidOperationException("Cooking asset bundle build failed.");

            var bundlePath = Path.Combine(BuildFolder, BundleName);
            VerifyBundle(bundlePath, stations);
            var mod = Path.GetFullPath(Path.Combine(Application.dataPath, "..", "..", "..", "Mods", "BinaryNest_Farming_Cooking", "Resources"));
            Directory.CreateDirectory(mod);
            File.Copy(bundlePath, Path.Combine(mod, BundleName), true);
            Debug.Log($"[BinaryNest] Built {names.Count} cooking prefabs into {mod}.");
        }

        static void ImportModel(string id, Shader shader)
        {
            var baseColor = ImportTexture(id, "BaseColor", TextureImporterType.Default, true);
            var metallic = ImportTexture(id, "Metallic", TextureImporterType.Default, false);
            var normal = ImportTexture(id, "Normal", TextureImporterType.NormalMap, false);
            var materialPath = $"{Root}/Materials/{id}.mat";
            var material = AssetDatabase.LoadAssetAtPath<Material>(materialPath);
            if (!material)
            {
                material = new Material(shader);
                AssetDatabase.CreateAsset(material, materialPath);
            }
            material.shader = shader;
            material.SetTexture("_MainTex", baseColor);
            material.SetTexture("_MetallicGlossMap", metallic);
            material.SetTexture("_BumpMap", normal);
            material.enableInstancing = true;
            EditorUtility.SetDirty(material);

            var modelPath = $"{Root}/Source/{id}.fbx";
            if (!(AssetImporter.GetAtPath(modelPath) is ModelImporter importer))
                throw new FileNotFoundException("Run the cooking Blender exporter first.", modelPath);
            importer.globalScale = 1f;
            importer.useFileScale = true;
            importer.importAnimation = false;
            importer.importCameras = false;
            importer.importLights = false;
            importer.importNormals = ModelImporterNormals.Import;
            importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            importer.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), id + "_Baked"), material);
            importer.SaveAndReimport();
        }

        static Texture2D ImportTexture(string id, string kind, TextureImporterType type, bool srgb)
        {
            var path = $"{Root}/Source/{id}_{kind}.png";
            if (!(AssetImporter.GetAtPath(path) is TextureImporter importer))
                throw new FileNotFoundException("Missing baked cooking texture.", path);
            importer.textureType = type;
            importer.sRGBTexture = srgb;
            importer.alphaSource = kind == "Metallic" ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
            importer.wrapMode = TextureWrapMode.Clamp;
            importer.mipmapEnabled = true;
            importer.textureCompression = TextureImporterCompression.CompressedHQ;
            importer.SaveAndReimport();
            return AssetDatabase.LoadAssetAtPath<Texture2D>(path);
        }

        static GameObject AddModel(string id, Transform parent)
        {
            var source = AssetDatabase.LoadAssetAtPath<GameObject>($"{Root}/Source/{id}.fbx");
            var model = (GameObject)PrefabUtility.InstantiatePrefab(source);
            PrefabUtility.UnpackPrefabInstance(model, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
            model.transform.SetParent(parent, false);
            model.name = "Model";
            return model;
        }

        static Bounds GetBounds(GameObject model)
        {
            var renderers = model.GetComponentsInChildren<Renderer>();
            if (renderers.Length == 0)
                throw new InvalidOperationException($"{model.name} has no renderers.");
            var bounds = renderers[0].bounds;
            for (var i = 1; i < renderers.Length; i++)
                bounds.Encapsulate(renderers[i].bounds);
            return bounds;
        }

        static string BuildItem(string id)
        {
            var root = new GameObject(id);
            try
            {
                var model = AddModel(id, root.transform);
                var bounds = GetBounds(model);
                model.transform.localPosition = -bounds.center;
                var collider = root.AddComponent<BoxCollider>();
                collider.size = bounds.size;
                return SavePrefab(root, id);
            }
            finally { Object.DestroyImmediate(root); }
        }

        static string BuildStation(string id, (string anchor, string item, float yaw)[] tools)
        {
            var root = new GameObject(id) { tag = BlockTag, layer = BlockLayer };
            try
            {
                var model = AddModel(id, root.transform);
                model.transform.localPosition = Vector3.down * 0.5f;
                var bounds = GetBounds(model);
                // The prep station extends the workbench, so it is two blocks wide (MultiBlockDim 2,2,1).
                var maxWidth = id == "foodPrepStation" ? 2.001f : 1.001f;
                if (bounds.size.x > maxWidth || bounds.size.z > 1.001f || Mathf.Abs(bounds.min.y + 0.5f) > 0.02f)
                    throw new InvalidOperationException($"Invalid cooking station footprint or floor height for {id}: {bounds}.");
                var collider = root.AddComponent<BoxCollider>();
                collider.center = bounds.center;
                collider.size = bounds.size;

                for (var i = 0; i < tools.Length; i++)
                {
                    var (anchor, item, yaw) = tools[i];
                    Transform marker = null;
                    foreach (var child in model.GetComponentsInChildren<Transform>(true))
                        if (child.name == "ToolAnchor_" + anchor)
                        {
                            marker = child;
                            break;
                        }
                    if (!marker)
                        throw new InvalidOperationException($"{id} is missing ToolAnchor_{anchor}.");

                    // BlockWorkstation looks up each ToolNames entry at the prefab root.
                    var slot = new GameObject((i + 1).ToString());
                    slot.transform.SetParent(root.transform, false);
                    slot.transform.position = marker.position;
                    slot.transform.localRotation = Quaternion.Euler(0f, yaw, 0f);
                    var tool = AddModel(item, slot.transform);
                    tool.name = item;
                    slot.SetActive(false);
                    Object.DestroyImmediate(marker.gameObject);
                }
                foreach (var child in root.GetComponentsInChildren<Transform>(true))
                    child.gameObject.layer = BlockLayer;
                return SavePrefab(root, id);
            }
            finally { Object.DestroyImmediate(root); }
        }

        static string SavePrefab(GameObject root, string id)
        {
            var path = $"{Root}/Prefabs/{id}.prefab";
            if (!PrefabUtility.SaveAsPrefabAsset(root, path))
                throw new InvalidOperationException($"Could not save {path}.");
            return path;
        }

        static void VerifyBundle(string path, (string id, (string anchor, string item, float yaw)[] tools)[] stations)
        {
            var bundle = AssetBundle.LoadFromFile(path);
            if (!bundle)
                throw new InvalidOperationException("Could not reopen the cooking bundle.");
            try
            {
                foreach (var (id, tools) in stations)
                {
                    var prefab = VerifyPrefab(bundle, id);
                    if (!prefab.CompareTag(BlockTag))
                        throw new InvalidOperationException($"{id} has the wrong block tag.");
                    for (var i = 0; i < tools.Length; i++)
                    {
                        var slot = prefab.transform.Find((i + 1).ToString());
                        var item = tools[i].item;
                        if (!slot || slot.gameObject.activeSelf || !slot.Find(item))
                            throw new InvalidOperationException($"{id} slot {i + 1} does not contain the hidden {item} prop.");
                        VerifyPrefab(bundle, item);
                    }
                }
            }
            finally { bundle.Unload(true); }
        }

        static GameObject VerifyPrefab(AssetBundle bundle, string id)
        {
            var prefab = bundle.LoadAsset<GameObject>(id);
            if (!prefab || !prefab.GetComponent<BoxCollider>())
                throw new InvalidOperationException($"The cooking bundle has no prefab and collider for {id}.");
            var renderers = prefab.GetComponentsInChildren<Renderer>(true);
            if (renderers.Length == 0)
                throw new InvalidOperationException($"Missing bundled mesh for {id}.");
            foreach (var renderer in renderers)
            {
                var material = renderer.sharedMaterial;
                if (!material || !material.shader || material.shader.name != "BinaryNest/CookingProp" ||
                    !material.mainTexture || !material.GetTexture("_MetallicGlossMap") || !material.GetTexture("_BumpMap"))
                    throw new InvalidOperationException($"Missing bundled cooking material or maps for {id}.");
            }
            return prefab;
        }
    }
}
