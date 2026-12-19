using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;

namespace BinaryNest.Editor
{
    // An editor-only deformation test. No scene, prefab, or game files are modified.
    public static class GlassbackRigCheck
    {
        #pragma warning disable CS0649
        [Serializable] class Skin
        {
            public string[] names;
            public Vector3[] vertices;
            public int[] indices, triangles;
            public float[] weights;
        }
        [Serializable] class Frame { public int frame; public Vector3[] points; }
        [Serializable] class Check { public Frame[] samples; }
        #pragma warning restore CS0649

        // Once per freshly evaluated animation pose. Never accumulate on a static pose.
        static void Hunch(Transform basis, Dictionary<string,Transform> bones)
        {
            Vector3 axis = basis.InverseTransformDirection(bones["Neck"].position - bones["Hips"].position);
            float lean = Mathf.Atan2(axis.z,axis.y)*Mathf.Rad2Deg;
            float correction = Mathf.Clamp(22f - .74f*lean,0f,39f);
            void Bend(string joint,float fraction)
            {
                var t = bones[joint];
                t.rotation = Quaternion.AngleAxis(correction*fraction,basis.right)*t.rotation;
            }
            Bend("Spine",.22f);
            Bend("Spine1",.29f);
            Bend("Spine2",.41f);
            Bend("Spine3",.48f);
            Bend("Neck",-.28f);
            Bend("Head",-.34f);
            Bend("LeftArm",-.88f);
            Bend("RightArm",-.88f);
        }

        static Mesh Bind(Skin skin, Transform[] bones, Transform root)
        {
            var weights = new BoneWeight[skin.vertices.Length];
            for (int i=0; i<weights.Length; ++i)
            {
                var order = Enumerable.Range(4*i,4).OrderByDescending(k=>skin.weights[k]).ToArray();
                var id = skin.indices;
                var w = skin.weights;
                weights[i] = new BoneWeight {
                    boneIndex0=id[order[0]], boneIndex1=id[order[1]], boneIndex2=id[order[2]], boneIndex3=id[order[3]],
                    weight0=w[order[0]], weight1=w[order[1]], weight2=w[order[2]], weight3=w[order[3]]
                };
            }
            var mesh = new Mesh {
                name = "Glassback validation mesh", vertices = skin.vertices, triangles = skin.triangles,
                bindposes = bones.Select(b=>b.worldToLocalMatrix * root.localToWorldMatrix).ToArray(),
                boneWeights = weights
            };
            mesh.RecalculateNormals();
            return mesh;
        }

        public static void Validate()
        {
            var args = Environment.GetCommandLineArgs();
            string Arg(string key) => args[Array.IndexOf(args,key)+1];
            string dir = Arg("-bnOut");
            T Read<T>(string file) => JsonUtility.FromJson<T>(File.ReadAllText(Path.Combine(dir,file+".json")));
            var skin = Read<Skin>("Rig");
            var bundle = AssetBundle.LoadFromFile(Path.Combine(Arg("-bnGame"),
                "Data/Addressables/Standalone/zombies_assets_entities/zombies/mechanic.bundle"));
            var prefab = bundle.LoadAsset<GameObject>("Assets/AssetBundles/Zombies/Mechanic/ZMechanic.prefab");
            var go = UnityEngine.Object.Instantiate(prefab);
            var target = go.transform;
            var map = target.Find("Origin").GetComponentsInChildren<Transform>(true).ToDictionary(b=>b.name);
            var bones = skin.names.Select(n=>map[n]).ToArray();
            var mesh = Bind(skin,bones,target);
            var baked = new Mesh();
            try
            {
                var renderer = go.AddComponent<SkinnedMeshRenderer>();
                renderer.sharedMesh = mesh;
                renderer.bones = bones;
                renderer.rootBone = map["Origin"];
                renderer.quality = SkinQuality.Bone4;
                foreach (string clip in new[]{"walkForward","walkForwardA","walkForwardB","walkForwardC"})
                {
                    var take = Read<ZombieMotion.Take>(clip);
                    if (!skin.names.SequenceEqual(take.bones)) throw new InvalidDataException("Bone order");
                    var check = Read<Check>(clip+"-check");
                    float error = 0;
                    foreach (var sample in check.samples)
                    {
                        var f = take.frames[sample.frame-1];
                        for (int j=0; j<bones.Length; ++j)
                            bones[j].SetLocalPositionAndRotation(f.positions[j],f.rotations[j]);
                        Hunch(target,map);
                        renderer.BakeMesh(baked);
                        var points = baked.vertices;
                        var hip = target.InverseTransformPoint(map["Hips"].position);
                        if (points.Length != sample.points.Length) throw new InvalidDataException("Vertex count");
                        for (int i=0; i<points.Length; ++i)
                            error = Mathf.Max(error,(points[i]-hip-sample.points[i]).magnitude);
                    }
                    Debug.Log($"[Glassback] {clip}, {check.samples.Length} poses, {mesh.vertexCount} vertices, max difference {error*1000} mm");
                    if (!(error<.001f)) throw new InvalidDataException("Skinning mismatch for "+clip);
                }
            }
            finally
            {
                UnityEngine.Object.DestroyImmediate(go);
                UnityEngine.Object.DestroyImmediate(mesh);
                UnityEngine.Object.DestroyImmediate(baked);
                bundle.Unload(true);
            }
        }
    }
}
