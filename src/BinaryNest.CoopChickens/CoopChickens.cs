using System.Collections.Generic;
using UnityEngine;

namespace BinaryNest.CoopChickens
{
    /// <summary>What a chicken at a spot does.</summary>
    public enum CoopPose
    {
        /// <summary>Stands and pecks at the ground now and then.</summary>
        Peck,
        /// <summary>Just stands.</summary>
        Stand,
        /// <summary>Sits, with its legs tucked in.</summary>
        Sit,
    }

    /// <summary>Where a chicken goes, in the coop prefab's space (see the v0.1 spec's spots table).</summary>
    public struct CoopSpot
    {
        public Vector3 Position;
        public float Yaw;
        public CoopPose Pose;
        public CoopSpot(float x, float y, float z, float yaw, CoopPose pose)
        {
            Position = new Vector3(x, y, z);
            Yaw = yaw;
            Pose = pose;
        }
    }

    /// <summary>
    /// One per chicken coop model. Twice a second it reads the coop's slots and keeps its chickens,
    /// the wide run and the feed pile up to date, and plays squawks when the coop is out of feed.
    /// Everything here is visual and local to this player.
    /// </summary>
    public class CoopChickens : MonoBehaviour
    {
        static readonly CoopSpot[] Spots =
        {
            new CoopSpot(0.19f, -0.411f, 0.92f, -10f, CoopPose.Stand), // 1: on the ramp
            new CoopSpot(-0.52f, -0.5f, 1.24f, 132f, CoopPose.Peck),  // 2: at the feed pile
            new CoopSpot(-1.12f, -0.5f, 0.92f, 95f, CoopPose.Peck),   // 3: front right
            new CoopSpot(-0.30f, 0.961f, -0.05f, -90f, CoopPose.Sit), // 4: playhouse roof ridge
            new CoopSpot(1.04f, -0.5f, 0.95f, 70f, CoopPose.Peck),    // 5: front left
            new CoopSpot(-1.02f, 0.473f, 0.06f, -20f, CoopPose.Sit),  // 6: Nesting Box roof
        };

        const string ChickenPrefab = "@:Entities/Animals/Bird/animalBirdChickenPrefab.prefab";
        const string SquawkSound = "bnCoopChickenSquawk";
        // The vanilla prefab scales the chicken up by 1.4; the coop's chickens are the model's own size.
        const float ChickenScale = 1f / 1.4f;
        const float CheckEvery = 0.5f;
        const float ShowDistance = 60f;
        const float SquawkDistance = 16f;
        const int FullPileFeed = 20;

        static GameObject template;
        static bool templateFailed;
        static bool warnedMaterials;

        public Vector3i BlockPos;

        Transform root;
        GameObject run, vanillaRun, pile;
        readonly List<CoopChicken> chickens = new List<CoopChicken>();
        float nextCheck;
        float nextSquawk;
        bool wasStressed;
        int pileLevel = -1;

        void Start()
        {
            root = FindRoot(transform);
            vanillaRun = FindDeep(root, "3")?.gameObject;

            Material wire = MaterialOf(root, "ChickenCoopFence");
            Material mods = MaterialOf(root, "FrontMod_LOD0") ?? MaterialOf(root, "StorageMod_LOD0");
            Material coop = MaterialOf(FindDeep(root, "Base"), "LOD0");

            if (wire && mods)
            {
                run = RunBuilder.BuildRun(root, wire, mods);
                run.SetActive(false);
            }
            if (coop)
            {
                pile = RunBuilder.BuildPile(root, coop);
                pile.SetActive(false);
            }
            if ((!wire || !mods || !coop) && !warnedMaterials)
            {
                warnedMaterials = true;
                Log.Warning("[BinaryNest.CoopChickens] Couldn't find the chicken coop's materials, so the wide run or feed pile is missing. The vanilla run is used instead.");
            }
            AddToLods(run, pile);
            nextCheck = Time.time + Rand.Range(0f, CheckEvery);
        }

        void Update()
        {
            if (Time.time < nextCheck)
                return;
            nextCheck = Time.time + CheckEvery;
            Check();
        }

        void OnDestroy()
        {
            // The meshes were made for this coop only.
            if (run) Destroy(run.GetComponent<MeshFilter>().sharedMesh);
            if (pile) Destroy(pile.GetComponent<MeshFilter>().sharedMesh);
        }

        void Check()
        {
            var world = GameManager.Instance ? GameManager.Instance.World : null;
            if (world == null || !(world.GetTileEntity(BlockPos) is TileEntityCollector te))
                return;

            // The run: ours if it was built, otherwise vanilla's (its own switch is cleared in blocks.xml).
            bool hasRun = te.HasModCost;
            if (run) run.SetActive(hasRun);
            else if (vanillaRun) vanillaRun.SetActive(hasRun);

            int feed = 0;
            var fuel = te.FuelSlots;
            for (int i = 0; i < fuel.Length; i++)
                if (!fuel[i].IsEmpty())
                    feed += fuel[i].count;
            SetPile(feed >= FullPileFeed ? 2 : feed > 0 ? 1 : 0);

            var player = world.GetPrimaryPlayer();
            // Entity positions are in game space; Unity transforms are shifted by Origin.position.
            float distSq = player ? (player.position - (root.position + Origin.position)).sqrMagnitude : float.MaxValue;
            bool near = distSq < ShowDistance * ShowDistance;

            int wanted = near ? Mathf.Min(te.getCatalystCount(), Spots.Length) : 0;
            while (chickens.Count > wanted)
            {
                var last = chickens[chickens.Count - 1];
                chickens.RemoveAt(chickens.Count - 1);
                if (last) Destroy(last.gameObject);
            }
            while (chickens.Count < wanted)
            {
                var chicken = Spawn(Spots[chickens.Count]);
                if (!chicken) break;
                chickens.Add(chicken);
            }

            bool stressed = chickens.Count > 0 && feed == 0;
            for (int i = 0; i < chickens.Count; i++)
                chickens[i].Stressed = stressed;

            if (stressed && !wasStressed)
                nextSquawk = Time.time + Rand.Range(5f, 25f);
            wasStressed = stressed;
            if (stressed && Time.time >= nextSquawk && distSq < SquawkDistance * SquawkDistance)
            {
                var from = chickens[Rand.Range(0, chickens.Count)].transform.position + Origin.position;
                Audio.Manager.Play(from, SquawkSound);
                nextSquawk = Time.time + Rand.Range(25f, 60f);
            }
        }

        void SetPile(int level)
        {
            if (!pile || level == pileLevel)
                return;
            pileLevel = level;
            pile.SetActive(level > 0);
            pile.transform.localScale = level == 2 ? Vector3.one : new Vector3(0.6f, 0.4f, 0.6f);
        }

        CoopChicken Spawn(CoopSpot spot)
        {
            var source = Template();
            if (!source)
                return null;
            var go = Instantiate(source, root, false);
            go.name = "BNCoopChicken";
            go.transform.localScale = Vector3.one * ChickenScale;
            go.SetActive(true);
            var chicken = go.AddComponent<CoopChicken>();
            chicken.Init(spot);
            return chicken;
        }

        /// <summary>
        /// The vanilla chicken, loaded once and stripped of its entity scripts and ragdoll physics.
        /// It's kept inactive, so the vanilla scripts never wake up.
        /// </summary>
        static GameObject Template()
        {
            if (template || templateFailed)
                return template;

            var prefab = DataLoader.LoadAsset<GameObject>(ChickenPrefab);
            if (!prefab)
            {
                templateFailed = true;
                Log.Warning($"[BinaryNest.CoopChickens] Couldn't load {ChickenPrefab}, so coops won't show chickens.");
                return null;
            }

            var holder = new GameObject("BNCoopChickenTemplate");
            holder.SetActive(false);
            DontDestroyOnLoad(holder);
            template = Instantiate(prefab, holder.transform, false);
            template.name = "BNCoopChicken";

            // Scripts first, as joints and physics can be required by them; then joints before bodies.
            foreach (var c in template.GetComponentsInChildren<MonoBehaviour>(true)) DestroyImmediate(c);
            foreach (var c in template.GetComponentsInChildren<Joint>(true)) DestroyImmediate(c);
            foreach (var c in template.GetComponentsInChildren<Rigidbody>(true)) DestroyImmediate(c);
            foreach (var c in template.GetComponentsInChildren<Collider>(true)) DestroyImmediate(c);

            foreach (var animator in template.GetComponentsInChildren<Animator>(true))
            {
                animator.fireEvents = false;
                animator.applyRootMotion = false;
                animator.cullingMode = AnimatorCullingMode.CullCompletely;
            }
            Log.Out("[BinaryNest.CoopChickens] Loaded the chicken model");
            // The template sits under an inactive holder, so it can stay active itself and copies wake up when placed.
            template.SetActive(true);
            return template;
        }

        void AddToLods(params GameObject[] parts)
        {
            // Fade our parts out with the coop's own LODs, instead of leaving them floating at a distance.
            var lodGroup = root.GetComponent<LODGroup>();
            if (!lodGroup)
                return;
            var lods = lodGroup.GetLODs();
            for (int i = 0; i < lods.Length; i++)
            {
                var renderers = new List<Renderer>(lods[i].renderers);
                foreach (var part in parts)
                    if (part)
                        renderers.Add(part.GetComponent<Renderer>());
                lods[i].renderers = renderers.ToArray();
            }
            lodGroup.SetLODs(lods);
        }

        static Transform FindRoot(Transform t)
        {
            // The coop prefab's root is the parent of its "Base" part.
            var b = FindDeep(t, "Base");
            return b ? b.parent : t;
        }

        static Material MaterialOf(Transform under, string name)
        {
            var t = under ? FindDeep(under, name) : null;
            var r = t ? t.GetComponent<Renderer>() : null;
            return r ? r.sharedMaterial : null;
        }

        static Transform FindDeep(Transform t, string name)
        {
            if (!t) return null;
            if (t.name == name) return t;
            for (int i = 0; i < t.childCount; i++)
            {
                var found = FindDeep(t.GetChild(i), name);
                if (found) return found;
            }
            return null;
        }
    }
}
