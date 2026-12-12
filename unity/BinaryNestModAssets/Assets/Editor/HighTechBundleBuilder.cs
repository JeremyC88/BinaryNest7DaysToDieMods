using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Text.RegularExpressions;
using UnityEditor;
using UnityEngine;
using Object = UnityEngine.Object;

namespace BinaryNest.Editor
{
    /// <summary>
    /// Builds the High Tech Weapons prefabs from art/drafts/high-tech-models/export_high_tech_assets.py's output
    /// into Mods/BinaryNest_Weapons/Resources/binarynesthightech.unity3d.
    ///
    /// Each prefab copies the layout of the vanilla prefab its item extends (checked with VanillaPrefabInspector):
    /// guns point along +Z with the grip at the origin and a Handle holding Muzzle and Attachments; melee
    /// weapons point along +Y with the striking side facing +Z; blocks have their floor at y -0.5.
    /// </summary>
    public static class HighTechBundleBuilder
    {
        const string Root = "Assets/HighTech";
        const string BundleName = "binarynesthightech.unity3d";
        const string BuildFolder = "AssetBundles/HighTech";
        const string ShaderName = "BinaryNest/HighTechProp";
        const string LensShaderName = "BinaryNest/OpticGlass";
        const string LensName = "Lens";
        const string LensPath = Root + "/Materials/OpticLens";
        const string BubbleShaderName = "BinaryNest/Bubble";
        const string GasShaderName = "BinaryNest/GasCloud";
        const string ParticleShaderName = "BinaryNest/SoftParticle";
        const string BlockTag = "T_Block";
        const string ThrownTag = "GameTag0";
        const int BlockLayer = 16;
        // The game's emission is much brighter than Blender's previews, so cap the glow.
        const float MaxGlow = 3f;

        enum Kind { Gun, Bow, Melee, Sledge, Knuckles, Pole, Grenade, Charge, Item, Shell, Mine, Boulder, Bench }

        static readonly (string id, Kind kind)[] Assets =
        {
            ("gunBowT4TorsionBow", Kind.Bow), ("gunBowT4VolleyCrossbow", Kind.Bow),
            ("gunHandgunT4CoilPistol", Kind.Gun), ("gunHandgunT4FlechetteSMG", Kind.Gun),
            ("gunMGT4SpoolGun", Kind.Gun), ("gunMGT4BurstCarbine", Kind.Gun),
            ("gunRifleT4Judgement", Kind.Gun), ("gunRifleT4Farsight", Kind.Gun),
            ("gunShotgunT4Scorcher", Kind.Gun), ("gunShotgunT4FBITacticalShotgun", Kind.Gun),
            ("gunExplosivesT4Hailstorm", Kind.Gun), ("gunExplosivesT4Tankbuster", Kind.Gun),
            ("meleeWpnClubT4Skullbreaker", Kind.Melee), ("meleeWpnClubT4GyroBat", Kind.Melee),
            ("meleeWpnSledgeT4SeismicHammer", Kind.Sledge), ("meleeWpnSledgeT4RocketHammer", Kind.Sledge),
            ("meleeWpnSpearT4RailLance", Kind.Melee), ("meleeWpnSpearT4StasisPike", Kind.Melee),
            ("meleeWpnKnucklesT4HydraulicGauntlets", Kind.Knuckles), ("meleeWpnKnucklesT4ReactiveGauntlets", Kind.Knuckles),
            ("meleeWpnBatonT4ArcBaton", Kind.Melee), ("meleeWpnBatonT4OverloadRod", Kind.Melee),
            ("meleeWpnBladeT4PowerScythe", Kind.Pole), ("meleeWpnBladeT4LaserSword", Kind.Melee),
            ("thrownGrenadeT4Siren", Kind.Grenade), ("thrownGrenadeT4Stasis", Kind.Grenade), ("thrownGrenadeT4Nova", Kind.Grenade),
            ("thrownChargeT4Caustic", Kind.Grenade), ("thrownChargeT4Breaching", Kind.Charge),
            ("ammoTrinititeSlug", Kind.Item), ("ammoTrinititeGrenadeShell", Kind.Shell), ("ammoRocketT4Hailstorm", Kind.Item), ("ammoRocketT4Tankbuster", Kind.Item),
            ("resourceTrinitite", Kind.Item), ("resourcePrototypeComponents", Kind.Item),
            ("resourceTrinititeAlloy", Kind.Item), ("resourcePowerCore", Kind.Item),
            ("toolInductionCoil", Kind.Item), ("toolPrecisionLathe", Kind.Item), ("toolCoreCalibrator", Kind.Item),
            ("mineT4Arc", Kind.Mine), ("mineT4Punch", Kind.Mine),
            ("oreTrinititeBoulder", Kind.Boulder),
            ("prototypeBench", Kind.Bench),
        };

        // How far to move a gun (up, forward) so its grip meets the right hand. Each gun uses the pose of the vanilla
        // gun it extends, and each pose holds the grip in a different place, read from the first-person animations.
        static readonly Dictionary<string, (float up, float forward)> GripShifts = new Dictionary<string, (float up, float forward)>
        {
            ["gunHandgunT4FlechetteSMG"] = (0f, -0.16f), ["gunMGT4SpoolGun"] = (0f, -0.02f),
            ["gunMGT4BurstCarbine"] = (0f, -0.085f), ["gunRifleT4Judgement"] = (0f, 0.065f),
            ["gunRifleT4Farsight"] = (0f, 0.055f), ["gunShotgunT4Scorcher"] = (0.02f, 0.145f),
            ["gunBowT4VolleyCrossbow"] = (0f, 0.11f), ["gunExplosivesT4Hailstorm"] = (-0.1f, 0f),
            ["gunExplosivesT4Tankbuster"] = (-0.09f, 0f),
        };

        // Sights you look through, with the inside radius of the tube. The model marks the spot with a Lens anchor.
        static readonly Dictionary<string, float> Lenses = new Dictionary<string, float>
        {
            ["gunHandgunT4FlechetteSMG"] = 0.017f, ["gunMGT4BurstCarbine"] = 0.018f,
            ["gunRifleT4Farsight"] = 0.0385f, ["gunExplosivesT4Tankbuster"] = 0.022f,
        };

        // Bench slots, in the order of the block's ToolNames and the tool window's required_tools.
        static readonly (string anchor, string item)[] BenchTools =
        {
            ("Tool_InductionCoil", "toolInductionCoil"),
            ("Tool_PrecisionLathe", "toolPrecisionLathe"),
            ("Tool_CoreCalibrator", "toolCoreCalibrator"),
        };

        // The vanilla steel sledgehammer is held mid-shaft, with the top of its head 0.46 m above the hand.
        const float SledgeHeadTop = 0.5f;
        // Where the player's hand bones sit in the space of the weapon bones, read from the game's knuckle poses
        // (the same in first and third person): the middle of the knuckles, the punch direction from the wrist, and
        // the direction from the little finger to the index finger.
        static readonly (Vector3 knuckles, Vector3 punch, Vector3 index) RightFist =
            (new Vector3(0.033f, -0.014f, 0.02f), new Vector3(-0.075f, 0.053f, -0.006f), new Vector3(0.031f, 0.052f, -0.017f));
        static readonly (Vector3 knuckles, Vector3 punch, Vector3 index) LeftFist =
            (new Vector3(-0.036f, -0.026f, 0.009f), new Vector3(0.067f, 0.064f, 0f), new Vector3(-0.033f, 0.046f, -0.028f));
        // Vanilla ore boulders are about 1.1 m across, so one block's worth of rock doesn't swallow its neighbours.
        const float BoulderWidth = 1.1f;

        class Info
        {
            public float Glow;
            public Vector3 Min, Max; // Blender coordinates
            public Dictionary<string, Vector3> Anchors = new Dictionary<string, Vector3>(); // Blender coordinates
        }

        [MenuItem("BinaryNest/Build High Tech Bundle")]
        public static void Build()
        {
            var tags = new SerializedObject(AssetDatabase.LoadAllAssetsAtPath("ProjectSettings/TagManager.asset")[0]).FindProperty("tags");
            if (tags.arraySize <= 4 || tags.GetArrayElementAtIndex(4).stringValue != BlockTag || tags.GetArrayElementAtIndex(0).stringValue != ThrownTag)
                throw new InvalidOperationException("High Tech blocks need T_Block in the game's tag slot 4, and thrown items GameTag0 in slot 0.");
            var shader = Shader.Find(ShaderName);
            if (!shader)
                throw new InvalidOperationException("Missing the High Tech prop shader.");

            Directory.CreateDirectory($"{Root}/Materials");
            Directory.CreateDirectory($"{Root}/Prefabs");
            AssetDatabase.Refresh();

            var infos = new Dictionary<string, Info>();
            foreach (var (id, _) in Assets)
                infos[id] = ImportModel(id, shader);

            var paths = new List<string>();
            var names = new List<string>();
            foreach (var (id, kind) in Assets)
            {
                names.Add(id);
                paths.Add(BuildPrefab(id, kind, infos));
                if (kind == Kind.Knuckles)
                {
                    names.Add(id + "Left");
                    paths.Add(BuildLeftGauntlet(id));
                }
            }
            foreach (var bubble in Bubbles)
            {
                names.Add(bubble.Name);
                paths.Add(BuildBubble(bubble));
            }
            AssetDatabase.SaveAssets();

            Directory.CreateDirectory(BuildFolder);
            var request = new AssetBundleBuild { assetBundleName = BundleName, assetNames = paths.ToArray(), addressableNames = names.ToArray() };
            var manifest = BuildPipeline.BuildAssetBundles(BuildFolder, new[] { request },
                BuildAssetBundleOptions.ChunkBasedCompression | BuildAssetBundleOptions.StrictMode, BuildTarget.StandaloneWindows64);
            if (!manifest)
                throw new InvalidOperationException("High Tech asset bundle build failed.");

            var bundlePath = Path.Combine(BuildFolder, BundleName);
            VerifyBundle(bundlePath);
            var mod = Path.GetFullPath(Path.Combine(Application.dataPath, "..", "..", "..", "Mods", "BinaryNest_Weapons", "Resources"));
            Directory.CreateDirectory(mod);
            File.Copy(bundlePath, Path.Combine(mod, BundleName), true);
            Debug.Log($"[BinaryNest] Built {names.Count} High Tech prefabs into {mod} ({new FileInfo(bundlePath).Length / 1048576f:0.0} MB).");
        }

        // ------------------------------------------------------------------ import

        static Info ImportModel(string id, Shader shader)
        {
            var info = ReadInfo(id);
            var material = AssetDatabase.LoadAssetAtPath<Material>($"{Root}/Materials/{id}.mat");
            if (!material)
            {
                material = new Material(shader);
                AssetDatabase.CreateAsset(material, $"{Root}/Materials/{id}.mat");
            }
            material.shader = shader;
            material.SetTexture("_MainTex", ImportTexture(id, "BaseColor", TextureImporterType.Default, true));
            material.SetTexture("_MetallicGlossMap", ImportTexture(id, "Metallic", TextureImporterType.Default, false));
            material.SetTexture("_BumpMap", ImportTexture(id, "Normal", TextureImporterType.NormalMap, false));
            material.SetTexture("_EmissionMap", ImportTexture(id, "Emission", TextureImporterType.Default, true));
            material.SetFloat("_EmissionStrength", Mathf.Min(info.Glow, MaxGlow));
            material.enableInstancing = true;
            EditorUtility.SetDirty(material);

            var modelPath = $"{Root}/Source/{id}.fbx";
            if (!(AssetImporter.GetAtPath(modelPath) is ModelImporter importer))
                throw new FileNotFoundException("Run export_high_tech_assets.py first.", modelPath);
            importer.globalScale = 1f;
            importer.useFileScale = true;
            importer.importAnimation = false;
            importer.importCameras = false;
            importer.importLights = false;
            importer.importNormals = ModelImporterNormals.Import;
            importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            importer.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), id + "_Baked"), material);
            importer.SaveAndReimport();
            return info;
        }

        static Texture2D ImportTexture(string id, string kind, TextureImporterType type, bool srgb)
        {
            var path = $"{Root}/Source/{id}_{kind}.png";
            if (!(AssetImporter.GetAtPath(path) is TextureImporter importer))
                throw new FileNotFoundException("Missing baked High Tech texture.", path);
            importer.textureType = type;
            importer.sRGBTexture = srgb;
            importer.alphaSource = kind == "Metallic" ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
            importer.wrapMode = TextureWrapMode.Clamp;
            importer.mipmapEnabled = true;
            // Keep the bundle small: the glow map is mostly black and the metallic map is mostly flat, so
            // they're smaller than the colour and normal maps. Colour and glow use DXT1, which has no alpha.
            var source = TextureSize(path);
            importer.maxTextureSize = kind == "Emission" ? 256 : kind == "Metallic" ? Mathf.Max(256, source / 2) : source;
            importer.textureCompression = kind == "Normal" || kind == "Metallic"
                ? TextureImporterCompression.CompressedHQ
                : TextureImporterCompression.Compressed;
            importer.SaveAndReimport();
            return AssetDatabase.LoadAssetAtPath<Texture2D>(path);
        }

        static int TextureSize(string path)
        {
            // A PNG's width is a big-endian int at byte 16.
            using (var file = File.OpenRead(path))
            {
                var header = new byte[24];
                file.Read(header, 0, header.Length);
                return header[16] << 24 | header[17] << 16 | header[18] << 8 | header[19];
            }
        }

        static Info ReadInfo(string id)
        {
            var path = $"{Root}/Source/{id}.json";
            if (!File.Exists(path))
                throw new FileNotFoundException("Run export_high_tech_assets.py first.", path);
            var json = File.ReadAllText(path);
            const string number = @"\s*(-?[\d.]+(?:[eE][-+]?\d+)?)\s*";
            var vector = new Regex("\"(\\w+)\":\\s*\\[" + number + "," + number + "," + number + "\\]");
            var info = new Info { Glow = float.Parse(Regex.Match(json, "\"glow\":" + number).Groups[1].Value, CultureInfo.InvariantCulture) };
            var anchorsStart = json.IndexOf("\"anchors\"", StringComparison.Ordinal);
            foreach (Match match in vector.Matches(json))
            {
                var v = new Vector3(Parse(match.Groups[2]), Parse(match.Groups[3]), Parse(match.Groups[4]));
                var key = match.Groups[1].Value;
                if (match.Index > anchorsStart) info.Anchors[key] = v;
                else if (key == "min") info.Min = v;
                else if (key == "max") info.Max = v;
            }
            return info;
        }

        static float Parse(Group group) => float.Parse(group.Value, CultureInfo.InvariantCulture);

        // Blender's FBX export lands Blender (x, y, z) at Unity (-x, z, -y).
        static Vector3 FromBlender(Vector3 b) => new Vector3(-b.x, b.z, -b.y);

        // ------------------------------------------------------------------ prefabs

        static Quaternion Orientation(Kind kind)
        {
            switch (kind)
            {
                // Blender +X (muzzle, fist or blade) to +Z, Blender up to +Y.
                case Kind.Gun:
                case Kind.Bow:
                case Kind.Pole:
                case Kind.Shell:
                    return Quaternion.Euler(0f, 90f, 0f);
                // Blender +X (tip) to +Y, and Blender -Z (striking face) to +Z, like the vanilla clubs and sledgehammer.
                case Kind.Melee:
                case Kind.Sledge:
                    return Quaternion.LookRotation(Vector3.right, Vector3.back);
                default:
                    return Quaternion.identity;
            }
        }

        static string BuildPrefab(string id, Kind kind, Dictionary<string, Info> infos)
        {
            var info = infos[id];
            var root = new GameObject(id);
            try
            {
                var model = AddModel(id, root.transform);
                var rotation = Orientation(kind);
                model.transform.localRotation = rotation;
                Vector3 Place(Vector3 blender) => rotation * FromBlender(blender) + model.transform.localPosition;

                if (GripShifts.TryGetValue(id, out var shift))
                    model.transform.localPosition = new Vector3(0f, shift.up, shift.forward);
                var bounds = GetBounds(model);
                switch (kind)
                {
                    case Kind.Knuckles:
                        PlaceOnFist(model.transform, RightFist, false);
                        break;
                    case Kind.Sledge:
                        model.transform.localPosition = Vector3.up * (SledgeHeadTop - bounds.max.y);
                        break;
                    case Kind.Grenade:
                    case Kind.Item:
                    case Kind.Shell:
                        model.transform.localPosition = -bounds.center;
                        break;
                    case Kind.Mine:
                    case Kind.Bench:
                        model.transform.localPosition = new Vector3(-bounds.center.x, -0.5f - bounds.min.y, -bounds.center.z);
                        break;
                    case Kind.Boulder:
                        var scale = Mathf.Min(1f, BoulderWidth / Mathf.Max(bounds.size.x, bounds.size.z));
                        model.transform.localScale = Vector3.one * scale;
                        bounds = GetBounds(model);
                        // Sink it a little, like the vanilla boulders, so it sits in uneven ground.
                        model.transform.localPosition = new Vector3(-bounds.center.x, -0.55f - bounds.min.y, -bounds.center.z);
                        break;
                }
                bounds = GetBounds(model);

                switch (kind)
                {
                    case Kind.Gun:
                    case Kind.Bow:
                        var handle = Child(root.transform, "Handle", Vector3.zero);
                        foreach (var name in new[] { "Muzzle", "Muzzle_L", "Muzzle_R" })
                            if (info.Anchors.TryGetValue(name, out var muzzle))
                                Child(name == "Muzzle" ? handle : Child(handle, "Barrel", Vector3.zero, true), name, Place(muzzle));
                        if (kind == Kind.Bow || id.StartsWith("gunExplosives", StringComparison.Ordinal))
                            Child(handle, "ProjectileJoint", Place(info.Anchors["Muzzle"]));
                        var attachments = Child(handle, "Attachments", Vector3.zero);
                        Child(attachments, "Side", Vector3.zero);
                        Child(attachments, "Barrel", Vector3.zero);
                        Child(attachments, "Scope", new Vector3(0f, 0.13f, 0f));
                        AddBox(root, bounds);
                        if (Lenses.TryGetValue(id, out var radius))
                            AddLens(model.transform, Place(info.Anchors["Lens"]), radius);
                        break;
                    case Kind.Melee:
                    case Kind.Sledge:
                    case Kind.Knuckles:
                    case Kind.Pole:
                        Child(root.transform, "Handle", Vector3.zero);
                        AddBox(root, bounds);
                        break;
                    case Kind.Grenade:
                        root.tag = ThrownTag;
                        var grenadeHandle = Child(root.transform, "Handle", Vector3.zero);
                        Child(Child(grenadeHandle, "Pin", new Vector3(0.012f, bounds.max.y - 0.01f, 0.02f)), "PinHold", new Vector3(0.015f, bounds.max.y - 0.01f, 0.02f));
                        Child(grenadeHandle, "Release", new Vector3(0f, bounds.max.y, -0.016f));
                        var capsule = root.AddComponent<CapsuleCollider>();
                        capsule.center = bounds.center;
                        capsule.height = bounds.size.y;
                        capsule.radius = Mathf.Max(bounds.size.x, bounds.size.z) / 2f;
                        break;
                    case Kind.Charge:
                        root.tag = ThrownTag;
                        var chargeHandle = Child(root.transform, "Handle", Vector3.zero);
                        // Vanilla's timed charge lights an "Armed" lamp once it's thrown.
                        var armed = Child(chargeHandle, "Armed", new Vector3(0f, bounds.max.y + 0.01f, 0f));
                        var lamp = armed.gameObject.AddComponent<Light>();
                        lamp.type = LightType.Point;
                        lamp.color = new Color(1f, 0.25f, 0.15f);
                        lamp.range = 0.6f;
                        lamp.intensity = 1.5f;
                        armed.gameObject.SetActive(false);
                        AddBox(root, bounds);
                        break;
                    case Kind.Shell:
                        // Only ever seen in flight, so it has a glowing trail and no collider.
                        AddTrail(root.transform, bounds.min.z);
                        break;
                    case Kind.Item:
                        AddBox(root, bounds);
                        break;
                    case Kind.Mine:
                    case Kind.Boulder:
                        root.tag = BlockTag;
                        AddBox(root, bounds);
                        SetLayer(root, BlockLayer);
                        break;
                    case Kind.Bench:
                        root.tag = BlockTag;
                        if (bounds.size.x > 2.08f || bounds.size.z > 1.03f || Mathf.Abs(bounds.min.y + 0.5f) > 0.02f)
                            throw new InvalidOperationException($"The Prototype Bench doesn't fit its 2 by 1 footprint: {bounds}.");
                        AddBox(root, bounds);
                        for (var i = 0; i < BenchTools.Length; i++)
                        {
                            var (anchor, item) = BenchTools[i];
                            if (!info.Anchors.TryGetValue(anchor, out var position))
                                throw new InvalidOperationException($"The Prototype Bench is missing its {anchor} anchor.");
                            // BlockWorkstation looks up each ToolNames entry at the prefab root, and shows it when the tool is in its slot.
                            var slot = Child(root.transform, (i + 1).ToString(), Place(position));
                            var tool = AddModel(item, slot);
                            tool.name = item;
                            slot.gameObject.SetActive(false);
                        }
                        SetLayer(root, BlockLayer);
                        break;
                }
                return SavePrefab(root, id);
            }
            finally { Object.DestroyImmediate(root); }
        }

        // A disc of see-through glass facing the shooter.
        static void AddLens(Transform model, Vector3 rootPosition, float radius)
        {
            var mesh = AssetDatabase.LoadAssetAtPath<Mesh>(LensPath + ".asset");
            if (!mesh)
            {
                const int sides = 48;
                var vertices = new Vector3[sides + 1];
                var normals = new Vector3[sides + 1];
                var triangles = new int[sides * 3];
                for (var i = 0; i <= sides; i++)
                    normals[i] = Vector3.back;
                for (var i = 0; i < sides; i++)
                {
                    var angle = Mathf.PI * 2f * i / sides;
                    vertices[i + 1] = new Vector3(Mathf.Sin(angle), Mathf.Cos(angle), 0f);
                    triangles[i * 3 + 1] = i + 1;
                    triangles[i * 3 + 2] = (i + 1) % sides + 1;
                }
                mesh = new Mesh { name = "OpticLens", vertices = vertices, normals = normals, triangles = triangles };
                AssetDatabase.CreateAsset(mesh, LensPath + ".asset");
            }
            var material = AssetDatabase.LoadAssetAtPath<Material>(LensPath + ".mat");
            if (!material)
            {
                material = new Material(Shader.Find(LensShaderName));
                AssetDatabase.CreateAsset(material, LensPath + ".mat");
            }
            var lens = Child(model, LensName, rootPosition);
            lens.rotation = Quaternion.identity;
            lens.localScale = Vector3.one * radius;
            lens.gameObject.AddComponent<MeshFilter>().sharedMesh = mesh;
            var renderer = lens.gameObject.AddComponent<MeshRenderer>();
            renderer.sharedMaterial = material;
            renderer.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
        }

        // Gauntlets are modelled punching along Blender +X, with the back of the hand at +Z, the index finger at +Y
        // and the middle of the knuckles at the origin.
        static void PlaceOnFist(Transform model, (Vector3 knuckles, Vector3 punch, Vector3 index) fist, bool left)
        {
            var back = left ? Vector3.Cross(fist.punch, fist.index) : Vector3.Cross(fist.index, fist.punch);
            var side = Vector3.Cross(-fist.punch, back);
            model.localRotation = Quaternion.LookRotation(side, back);
            // The left hand is a mirror image, so its thumb side stays on the thumb side.
            model.localScale = new Vector3(1f, 1f, left ? -1f : 1f);
            model.localPosition = fist.knuckles;
        }

        // The game adds this to the LeftWeapon bone with AddPart, as it does for the vanilla knuckles. It's only for
        // looks, so it has no collider.
        static string BuildLeftGauntlet(string id)
        {
            var root = new GameObject(id + "Left");
            try
            {
                PlaceOnFist(AddModel(id, root.transform).transform, LeftFist, true);
                return SavePrefab(root, id + "Left");
            }
            finally { Object.DestroyImmediate(root); }
        }

        // ------------------------------------------------------------------ bubbles and trails

        class BubbleLook
        {
            public string Name;
            public float Duration; // the same as in src/BinaryNest.Weapons/Bubble.cs
            public bool Gas; // a ragged cloud, instead of a dome with sparks and lightning
            public Color Glow;
            public float GlowIntensity;
            public Color Fill, Rim, Particles; // the rest are for the dome only
            public float FillAlpha, RimAlpha, RimPower, BandAlpha, BandScale, BandSpeed;
        }

        static readonly BubbleLook[] Bubbles =
        {
            new BubbleLook
            {
                Name = "bubbleStasis", Duration = 6f, Fill = new Color(0.36f, 0.2f, 0.85f), Rim = new Color(0.75f, 0.6f, 1f),
                Glow = new Color(0.6f, 0.4f, 1f), GlowIntensity = 1.6f, Particles = new Color(0.8f, 0.7f, 1f, 0.8f),
                FillAlpha = 0.07f, RimAlpha = 0.5f, RimPower = 3f, BandAlpha = 0.14f, BandScale = 6f, BandSpeed = 0.8f,
            },
            new BubbleLook
            {
                Name = "bubbleCaustic", Duration = 10f, Gas = true, Glow = new Color(0.6f, 0.85f, 0.2f), GlowIntensity = 0.35f,
            },
        };

        // The area left by a Stasis Grenade or Caustic Charge. It's 1 m in radius here. The mod's C# scales it to the
        // explosion's radius, grows and fades the dome, moves the lightning, and removes it.
        static string BuildBubble(BubbleLook look)
        {
            var root = new GameObject(look.Name);
            try
            {
                var glow = Child(root.transform, "Glow", Vector3.up * 0.45f).gameObject.AddComponent<Light>();
                glow.type = LightType.Point;
                glow.color = look.Glow;
                glow.intensity = look.GlowIntensity;
                if (look.Gas)
                {
                    AddGas(root.transform, look);
                    return SavePrefab(root, look.Name);
                }

                var dome = Child(root.transform, "Dome", Vector3.zero);
                dome.gameObject.AddComponent<MeshFilter>().sharedMesh = SphereMesh();
                var material = NewMaterial(look.Name, BubbleShaderName);
                material.SetColor("_Color", look.Fill);
                material.SetColor("_RimColor", look.Rim);
                material.SetFloat("_FillAlpha", look.FillAlpha);
                material.SetFloat("_RimAlpha", look.RimAlpha);
                material.SetFloat("_RimPower", look.RimPower);
                material.SetFloat("_BandAlpha", look.BandAlpha);
                material.SetFloat("_BandScale", look.BandScale);
                material.SetFloat("_BandSpeed", look.BandSpeed);
                AddRenderer(dome.gameObject, material);

                AddSparks(root.transform, look);
                AddLightning(root.transform);
                return SavePrefab(root, look.Name);
            }
            finally { Object.DestroyImmediate(root); }
        }

        static void AddSparks(Transform root, BubbleLook look)
        {
            const float life = 1.6f;
            var particles = AddParticles(root, "Particles", look.Duration, life);
            var main = particles.main;
            main.startSpeed = 0.02f;
            main.startSize = new ParticleSystem.MinMaxCurve(0.012f, 0.03f);
            main.startColor = look.Particles;
            main.maxParticles = 160;
            var emission = particles.emission;
            emission.rateOverTime = 45f;
            emission.SetBursts(new[] { new ParticleSystem.Burst(0f, 50) });
            var shape = particles.shape;
            shape.radius = 0.9f;
            var rise = particles.velocityOverLifetime;
            rise.enabled = true;
            rise.x = rise.z = new ParticleSystem.MinMaxCurve(0f);
            rise.y = new ParticleSystem.MinMaxCurve(0.06f);
            var material = NewMaterial(look.Name + "Particles", ParticleShaderName);
            material.SetFloat("_Softness", 2f);
            material.SetFloat("_DstBlend", (float)UnityEngine.Rendering.BlendMode.One);
            particles.GetComponent<ParticleSystemRenderer>().sharedMaterial = material;
        }

        // Bolts for the mod's C# (Lightning.cs) to shape. Each one is a main bolt with a thinner branch.
        static void AddLightning(Transform root)
        {
            const int bolts = 6;
            var parent = Child(root, "Lightning", Vector3.zero);
            var material = NewMaterial("lightning", ParticleShaderName);
            material.SetFloat("_Softness", 1.6f);
            material.SetFloat("_Trail", 1f);
            material.SetFloat("_Core", 1f);
            for (var i = 0; i < bolts * 2; i++)
            {
                var branch = i % 2 == 1;
                var line = Child(parent, (branch ? "Branch" : "Bolt") + i / 2, Vector3.zero).gameObject.AddComponent<LineRenderer>();
                line.sharedMaterial = material;
                line.useWorldSpace = false;
                line.positionCount = 0;
                line.widthCurve = branch
                    ? AnimationCurve.Linear(0f, 1f, 1f, 0.2f)
                    : new AnimationCurve(new Keyframe(0f, 0.5f), new Keyframe(0.5f, 1f), new Keyframe(1f, 0.4f));
                line.widthMultiplier = branch ? 0.11f : 0.22f;
                line.startColor = line.endColor = new Color(0.5f, 0.28f, 1f, 1f);
                line.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
                line.receiveShadows = false;
                line.enabled = false;
            }
        }

        static void AddGas(Transform root, BubbleLook look)
        {
            var material = NewMaterial(look.Name + "Gas", GasShaderName);
            material.SetTexture("_Noise", NoiseTexture());

            // The body of the cloud: big puffs that swell out from the charge, then slowly roll.
            var cloud = AddParticles(root, "Particles", look.Duration, 3f);
            var main = cloud.main;
            main.startSize = new ParticleSystem.MinMaxCurve(0.65f, 1.05f);
            main.startColor = new ParticleSystem.MinMaxGradient(new Color(0.85f, 1f, 0.75f, 0.34f), new Color(1f, 0.92f, 0.75f, 0.5f));
            main.maxParticles = 150;
            var emission = cloud.emission;
            emission.rateOverTime = 21f;
            emission.SetBursts(new[] { new ParticleSystem.Burst(0f, 46), new ParticleSystem.Burst(look.Duration - 3.05f, 20) });
            var shape = cloud.shape;
            shape.radius = 0.68f;
            shape.scale = new Vector3(1f, 0.75f, 1f);
            Churn(cloud, 0.1f);
            SetGasMaterial(cloud, material);

            // Thin fog that creeps along the ground to the edge of the poisoned area.
            var fog = AddParticles(root, "GroundFog", look.Duration, 3.2f);
            main = fog.main;
            main.startSize = new ParticleSystem.MinMaxCurve(0.4f, 0.65f);
            main.startColor = new Color(1f, 1f, 0.85f, 0.4f);
            main.maxParticles = 150;
            emission = fog.emission;
            emission.rateOverTime = 16f;
            emission.SetBursts(new[] { new ParticleSystem.Burst(0f, 30), new ParticleSystem.Burst(look.Duration - 3.25f, 14) });
            shape = fog.shape;
            shape.position = Vector3.up * 0.06f;
            shape.radius = 0.85f;
            shape.scale = new Vector3(1f, 0.12f, 1f);
            Churn(fog, 0.07f);
            SetGasMaterial(fog, material);
        }

        static void Churn(ParticleSystem particles, float strength)
        {
            var spin = particles.rotationOverLifetime;
            spin.enabled = true;
            spin.z = new ParticleSystem.MinMaxCurve(-0.35f, 0.35f);
            var noise = particles.noise;
            noise.enabled = true;
            noise.strength = strength;
            noise.frequency = 0.8f;
            noise.scrollSpeed = 0.25f;
            noise.quality = ParticleSystemNoiseQuality.Medium;
            var size = particles.sizeOverLifetime;
            size.enabled = true;
            size.size = new ParticleSystem.MinMaxCurve(1f, new AnimationCurve(new Keyframe(0f, 0.35f, 0f, 3f), new Keyframe(0.3f, 0.85f), new Keyframe(1f, 1.1f)));
        }

        static void SetGasMaterial(ParticleSystem particles, Material material)
        {
            var renderer = particles.GetComponent<ParticleSystemRenderer>();
            renderer.sharedMaterial = material;
            renderer.sortMode = ParticleSystemSortMode.Distance;
            renderer.SetActiveVertexStreams(new List<ParticleSystemVertexStream>
            {
                ParticleSystemVertexStream.Position, ParticleSystemVertexStream.Color, ParticleSystemVertexStream.UV, ParticleSystemVertexStream.StableRandomXY,
            });
        }

        // Particles that start anywhere in a sphere, fade in and out, and are all gone by the end.
        static ParticleSystem AddParticles(Transform root, string name, float duration, float life)
        {
            var particles = Child(root, name, Vector3.zero).gameObject.AddComponent<ParticleSystem>();
            particles.Stop(true, ParticleSystemStopBehavior.StopEmittingAndClear);
            var main = particles.main;
            main.loop = false;
            main.duration = duration - life;
            main.startLifetime = new ParticleSystem.MinMaxCurve(life * 0.6f, life);
            main.startSpeed = 0f;
            main.startRotation = new ParticleSystem.MinMaxCurve(0f, Mathf.PI * 2f);
            main.simulationSpace = ParticleSystemSimulationSpace.Local;
            main.scalingMode = ParticleSystemScalingMode.Hierarchy; // grows with the bubble
            var shape = particles.shape;
            shape.shapeType = ParticleSystemShapeType.Sphere;
            var fade = particles.colorOverLifetime;
            fade.enabled = true;
            fade.color = new ParticleSystem.MinMaxGradient(Fade(0f, 1f, 1f, 0f));
            var renderer = particles.GetComponent<ParticleSystemRenderer>();
            renderer.maxParticleSize = 4f;
            renderer.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
            return particles;
        }

        // Cloudy noise that repeats without a seam. Red and green are two different patterns.
        static Texture2D NoiseTexture()
        {
            const string path = Root + "/Materials/gasNoise.asset";
            var texture = AssetDatabase.LoadAssetAtPath<Texture2D>(path);
            if (texture)
                return texture;
            const int size = 256;
            var pixels = new Color[size * size];
            for (var i = 0; i < pixels.Length; i++)
            {
                float x = i % size / (float)size, y = i / size / (float)size;
                pixels[i] = new Color(CloudNoise(x, y, 1), CloudNoise(x, y, 2), 0f, 1f);
            }
            texture = new Texture2D(size, size, TextureFormat.RGBA32, true, true) { name = "gasNoise", wrapMode = TextureWrapMode.Repeat };
            texture.SetPixels(pixels);
            texture.Apply(true);
            AssetDatabase.CreateAsset(texture, path);
            return texture;
        }

        static float CloudNoise(float x, float y, int seed)
        {
            float total = 0f, weight = 0.5f;
            for (var cells = 4; cells <= 64; cells *= 2, weight *= 0.55f)
            {
                var count = cells;
                int x0 = (int)(x * count), y0 = (int)(y * count);
                float fx = Mathf.SmoothStep(0f, 1f, x * count - x0), fy = Mathf.SmoothStep(0f, 1f, y * count - y0);
                float Corner(int cx, int cy)
                {
                    unchecked
                    {
                        var hash = (uint)(cx % count * 374761393 + cy % count * 668265263 + count * 1274126177 + seed * 69069);
                        hash = (hash ^ (hash >> 13)) * 1274126177u;
                        return ((hash ^ (hash >> 16)) & 0xFFFF) / 65535f;
                    }
                }
                var bottom = Mathf.Lerp(Corner(x0, y0), Corner(x0 + 1, y0), fx);
                var top = Mathf.Lerp(Corner(x0, y0 + 1), Corner(x0 + 1, y0 + 1), fx);
                total += weight * (Mathf.Lerp(bottom, top, fy) - 0.5f);
            }
            return Mathf.Clamp01(0.5f + total * 1.15f);
        }

        static void AddTrail(Transform root, float back)
        {
            var trail = Child(root, "Trail", new Vector3(0f, 0f, back)).gameObject.AddComponent<TrailRenderer>();
            var material = NewMaterial("shellTrail", ParticleShaderName);
            material.SetFloat("_Softness", 1.2f);
            material.SetFloat("_Trail", 1f);
            trail.sharedMaterial = material;
            trail.time = 0.35f;
            trail.minVertexDistance = 0.15f;
            trail.widthMultiplier = 0.07f;
            trail.widthCurve = AnimationCurve.Linear(0f, 1f, 1f, 0.3f);
            var fade = Fade(0.8f, 0.5f, 0.2f, 0f);
            fade.colorKeys = new[] { new GradientColorKey(new Color(0.6f, 1f, 0.6f), 0f), new GradientColorKey(new Color(0.75f, 0.78f, 0.75f), 0.3f) };
            trail.colorGradient = fade;
            trail.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
        }

        static Gradient Fade(float start, float early, float late, float end)
        {
            return new Gradient
            {
                colorKeys = new[] { new GradientColorKey(Color.white, 0f) },
                alphaKeys = new[] { new GradientAlphaKey(start, 0f), new GradientAlphaKey(early, 0.25f), new GradientAlphaKey(late, 0.6f), new GradientAlphaKey(end, 1f) },
            };
        }

        static Material NewMaterial(string name, string shaderName)
        {
            var shader = Shader.Find(shaderName);
            if (!shader)
                throw new InvalidOperationException($"Missing the {shaderName} shader.");
            var path = $"{Root}/Materials/{name}.mat";
            var material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (!material)
            {
                material = new Material(shader);
                AssetDatabase.CreateAsset(material, path);
            }
            material.shader = shader;
            EditorUtility.SetDirty(material);
            return material;
        }

        static void AddRenderer(GameObject target, Material material)
        {
            var renderer = target.AddComponent<MeshRenderer>();
            renderer.sharedMaterial = material;
            renderer.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
            renderer.receiveShadows = false;
        }

        // A sphere with a radius of 1, smoother than Unity's own.
        static Mesh SphereMesh()
        {
            const string path = Root + "/Materials/Bubble.asset";
            var mesh = AssetDatabase.LoadAssetAtPath<Mesh>(path);
            if (mesh)
                return mesh;
            const int around = 64, rows = 32;
            var vertices = new List<Vector3>();
            var triangles = new List<int>();
            for (var row = 0; row <= rows; row++)
            for (var i = 0; i <= around; i++)
            {
                var down = Mathf.PI * row / rows;
                var turn = Mathf.PI * 2f * i / around;
                vertices.Add(new Vector3(Mathf.Sin(down) * Mathf.Cos(turn), Mathf.Cos(down), Mathf.Sin(down) * Mathf.Sin(turn)));
                if (row == rows || i == around)
                    continue;
                var a = row * (around + 1) + i;
                var b = a + around + 1;
                triangles.AddRange(new[] { a, a + 1, b, a + 1, b + 1, b });
            }
            mesh = new Mesh { name = "Bubble", vertices = vertices.ToArray(), normals = vertices.ToArray(), triangles = triangles.ToArray() };
            AssetDatabase.CreateAsset(mesh, path);
            return mesh;
        }

        static Transform Child(Transform parent, string name, Vector3 rootPosition, bool reuse = false)
        {
            if (reuse && parent.Find(name) is Transform existing)
                return existing;
            var child = new GameObject(name).transform;
            child.SetParent(parent, false);
            child.position = rootPosition; // prefab roots sit at the world origin while building
            return child;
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

        static void AddBox(GameObject root, Bounds bounds)
        {
            var box = root.AddComponent<BoxCollider>();
            box.center = bounds.center;
            box.size = bounds.size;
        }

        static void SetLayer(GameObject root, int layer)
        {
            foreach (var child in root.GetComponentsInChildren<Transform>(true))
                child.gameObject.layer = layer;
        }

        static string SavePrefab(GameObject root, string id)
        {
            var path = $"{Root}/Prefabs/{id}.prefab";
            if (!PrefabUtility.SaveAsPrefabAsset(root, path))
                throw new InvalidOperationException($"Could not save {path}.");
            return path;
        }

        // ------------------------------------------------------------------ checks

        static void VerifyBundle(string path)
        {
            var bundle = AssetBundle.LoadFromFile(path);
            if (!bundle)
                throw new InvalidOperationException("Could not reopen the High Tech bundle.");
            try
            {
                foreach (var (id, kind) in Assets)
                {
                    var prefab = bundle.LoadAsset<GameObject>(id);
                    if (!prefab || (kind != Kind.Shell && !prefab.GetComponent<Collider>()))
                        throw new InvalidOperationException($"The High Tech bundle has no prefab and collider for {id}.");
                    var renderers = prefab.GetComponentsInChildren<Renderer>(true);
                    if (renderers.Length == 0)
                        throw new InvalidOperationException($"Missing bundled mesh for {id}.");
                    if (Lenses.ContainsKey(id) != Array.Exists(renderers, r => r.name == LensName))
                        throw new InvalidOperationException($"{id} is missing its sight glass.");
                    foreach (var renderer in renderers)
                    {
                        if (renderer is TrailRenderer)
                        {
                            CheckShader(renderer, ParticleShaderName, id);
                            continue;
                        }
                        if (renderer.name == LensName)
                        {
                            if (!renderer.sharedMaterial || renderer.sharedMaterial.shader.name != LensShaderName || !renderer.GetComponent<MeshFilter>().sharedMesh)
                                throw new InvalidOperationException($"Missing bundled sight glass for {id}.");
                            continue;
                        }
                        var material = renderer.sharedMaterial;
                        if (!material || !material.shader || material.shader.name != ShaderName || !material.mainTexture ||
                            !material.GetTexture("_MetallicGlossMap") || !material.GetTexture("_BumpMap") || !material.GetTexture("_EmissionMap"))
                            throw new InvalidOperationException($"Missing bundled High Tech material or maps for {id}.");
                    }

                    if (kind == Kind.Knuckles)
                    {
                        var left = bundle.LoadAsset<GameObject>(id + "Left");
                        if (!left || !left.GetComponentInChildren<MeshRenderer>() || left.GetComponentInChildren<Collider>())
                            throw new InvalidOperationException($"{id} needs a left-hand prefab with a mesh and no collider.");
                    }

                    if (kind == Kind.Shell)
                        continue;
                    var size = prefab.GetComponent<Collider>().bounds.size;
                    switch (kind)
                    {
                        case Kind.Gun:
                            var muzzle = prefab.transform.Find("Handle/Muzzle");
                            if (!muzzle || muzzle.localPosition.z < 0.15f || size.z < size.x || size.z < size.y)
                                throw new InvalidOperationException($"{id} doesn't point along +Z with its muzzle in front.");
                            break;
                        case Kind.Melee:
                        case Kind.Sledge:
                            if (size.y < size.x || size.y < size.z)
                                throw new InvalidOperationException($"{id} doesn't stand along +Y like vanilla melee weapons.");
                            break;
                        case Kind.Mine:
                        case Kind.Boulder:
                        case Kind.Bench:
                            if (!prefab.CompareTag(BlockTag) || prefab.layer != BlockLayer)
                                throw new InvalidOperationException($"{id} has the wrong block tag or layer.");
                            break;
                    }
                }
                foreach (var bubble in Bubbles)
                {
                    var prefab = bundle.LoadAsset<GameObject>(bubble.Name);
                    if (!prefab || !prefab.GetComponentInChildren<Light>())
                        throw new InvalidOperationException($"The High Tech bundle has no complete {bubble.Name}.");
                    if (bubble.Gas)
                    {
                        CheckShader(prefab.transform.Find("Particles").GetComponent<Renderer>(), GasShaderName, bubble.Name);
                        CheckShader(prefab.transform.Find("GroundFog").GetComponent<Renderer>(), GasShaderName, bubble.Name);
                        continue;
                    }
                    if (!prefab.transform.Find("Dome").GetComponent<MeshFilter>().sharedMesh || prefab.transform.Find("Lightning").childCount == 0)
                        throw new InvalidOperationException($"The High Tech bundle has no complete {bubble.Name}.");
                    CheckShader(prefab.transform.Find("Dome").GetComponent<Renderer>(), BubbleShaderName, bubble.Name);
                    CheckShader(prefab.transform.Find("Particles").GetComponent<Renderer>(), ParticleShaderName, bubble.Name);
                }
                var bench = bundle.LoadAsset<GameObject>("prototypeBench");
                for (var i = 0; i < BenchTools.Length; i++)
                {
                    var slot = bench.transform.Find((i + 1).ToString());
                    if (!slot || slot.gameObject.activeSelf || !slot.Find(BenchTools[i].item))
                        throw new InvalidOperationException($"Bench slot {i + 1} doesn't hold the hidden {BenchTools[i].item}.");
                }
            }
            finally { bundle.Unload(true); }
        }

        static void CheckShader(Renderer renderer, string shaderName, string id)
        {
            if (!renderer.sharedMaterial || renderer.sharedMaterial.shader.name != shaderName)
                throw new InvalidOperationException($"{id} is missing its {shaderName} material.");
        }
    }
}
