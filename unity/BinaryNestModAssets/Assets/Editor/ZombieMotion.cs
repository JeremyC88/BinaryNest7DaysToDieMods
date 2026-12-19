using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.Animations;
using UnityEngine.Playables;

namespace BinaryNest.Editor
{
    // Let Unity's Humanoid solver retarget the original muscle tracks onto
    // the Mechanic. Record local transforms only, with locomotion in place.
    public static class ZombieMotion
    {
        [Serializable] internal class Pose
        {
            public Vector3[] positions;
            public Quaternion[] rotations;
            public Pose(Transform[] bones)
            {
                positions = bones.Select(b => b.localPosition).ToArray();
                rotations = bones.Select(b => b.localRotation).ToArray();
            }
        }

        [Serializable] internal class Take
        {
            public string clip;
            public float duration;
            public string[] bones;
            public int[] parents;
            public Pose rest;
            public Pose[] frames;
        }

        public static void Sample()
        {
            var args = Environment.GetCommandLineArgs();
            string Arg(string key) => args[Array.IndexOf(args, key) + 1];
            string dir = Path.Combine(Arg("-bnGame"), "Data/Addressables/Standalone");
            string output = Arg("-bnOut");
            Directory.CreateDirectory(output);
            var bodies = AssetBundle.LoadFromFile(Path.Combine(dir,"zombies_assets_entities/zombies/mechanic.bundle"));
            var motion = AssetBundle.LoadFromFile(Path.Combine(dir,"animations_assets_animations/zombie.bundle"));
            try
            {
                var prefab = bodies.LoadAsset<GameObject>("Assets/AssetBundles/Zombies/Mechanic/ZMechanic.prefab");
                foreach (string key in new[]{"Combat/walkForwardA","Combat/walkForwardB","Combat/walkForwardC","Relax/walkForward"})
                {
                    var path = "Assets/AssetBundles/Animations/Zombie/Base/" + key + ".fbx";
                    var clip = motion.LoadAssetWithSubAssets<AnimationClip>(path)
                        .First(a => a.name == Path.GetFileName(key));
                    Capture(prefab, clip, output);
                }
            }
            finally
            {
                if (bodies) bodies.Unload(true);
                if (motion) motion.Unload(true);
            }
        }

        static void Capture(GameObject prefab, AnimationClip clip, string output)
        {
            var target = UnityEngine.Object.Instantiate(prefab);
            var graph = PlayableGraph.Create("Glassback");
            try
            {
                var bones = target.transform.Find("Origin").GetComponentsInChildren<Transform>(true);
                var take = new Take {
                    clip = clip.name, duration = clip.length,
                    bones = bones.Select(b => b.name).ToArray(),
                    parents = bones.Select(b => Array.IndexOf(bones,b.parent)).ToArray(),
                    rest = new Pose(bones),
                    frames = new Pose[Mathf.RoundToInt(clip.length * clip.frameRate) + 1]
                };
                var animator = target.GetComponent<Animator>();
                animator.enabled = true;
                animator.cullingMode = AnimatorCullingMode.AlwaysAnimate;
                animator.runtimeAnimatorController = null;
                animator.applyRootMotion = true;
                if (!animator.avatar || !animator.avatar.isHuman || !clip.humanMotion)
                    throw new InvalidDataException("Missing humanoid avatar or motion");
                var player = AnimationClipPlayable.Create(graph, clip);
                player.SetApplyFootIK(true);
                var sink = AnimationPlayableOutput.Create(graph, "Mechanic", animator);
                sink.SetSourcePlayable(player);
                graph.SetTimeUpdateMode(DirectorUpdateMode.Manual);
                graph.Play();
                for (int i = 0; i < take.frames.Length; i++)
                {
                    player.SetTime((double)i * clip.length / (take.frames.Length - 1));
                    graph.Evaluate(0);
                    take.frames[i] = new Pose(bones);
                }
                int leg = Array.IndexOf(take.bones,"LeftUpLeg");
                float swing = take.frames.Max(f => Quaternion.Angle(f.rotations[leg],take.frames[0].rotations[leg]));
                Debug.Log($"[Glassback] {clip.name} has {take.frames.Length} samples, leg range {swing}");
                if (swing < 2) throw new InvalidDataException("No leg movement");
                File.WriteAllText(Path.Combine(output,clip.name+".json"),JsonUtility.ToJson(take));
            }
            finally
            {
                graph.Destroy();
                UnityEngine.Object.DestroyImmediate(target);
            }
        }
    }
}
