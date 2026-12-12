using System.Collections.Generic;
using Audio;
using UnityEngine;

namespace BinaryNest.Weapons
{
    // An area left by an explosion: the Stasis Grenade's dome and the Caustic Charge's poison cloud.
    //
    // The game already shows explosions on every client by number (ParticleIndex in XML), so the bubbles use two
    // numbers the game leaves empty. GameManager_ExplosionClient_Patch adds this script to them. The size comes from the
    // explosion's RadiusEntities, so the bubble always shows the real area.
    //
    // Every client draws the bubble. Only the server gives out the buff.
    public class Bubble : MonoBehaviour
    {
        public class Kind
        {
            public string Prefab;
            public string Buff;
            public float Duration;
            // True: the buff lasts as long as you're inside. False: each creature gets it once per bubble.
            public bool KeepsAddingBuff;
            public string StartSound;
            public string LoopSound;
            public GameObject LoadedPrefab;
        }

        // Duration has to match the prefab's particles (HighTechBundleBuilder.cs).
        private static readonly Dictionary<int, Kind> Kinds = new Dictionary<int, Kind>
        {
            [90] = new Kind
            {
                Prefab = "bubbleStasis", Buff = "buffBNStasis", Duration = 6f, KeepsAddingBuff = true,
                StartSound = "electric_fence_impact", LoopSound = "stunbaton_charged_lp",
            },
            [91] = new Kind
            {
                Prefab = "bubbleCaustic", Buff = "buffBNCaustic", Duration = 10f, KeepsAddingBuff = false,
                StartSound = "fx_acid", LoopSound = null,
            },
        };

        private const string BundlePath = "#@modfolder(BinaryNest_Weapons):Resources/binarynesthightech.unity3d?";
        private const float GrowTime = 0.25f;
        private const float FadeTime = 0.6f;
        private const float BuffInterval = 0.5f;

        private static readonly int FadeId = Shader.PropertyToID("_Fade");
        private static readonly List<Entity> Nearby = new List<Entity>();

        private Kind kind;
        private Vector3 centre;
        private float radius;
        private int ownerId;
        private float startTime;
        private float nextBuffTime;
        private bool isServer;
        private HashSet<int> alreadyBuffed;
        private Transform dome; // the Stasis Grenade only
        private Lightning lightning; // the Stasis Grenade only
        private MeshRenderer domeRenderer;
        private MaterialPropertyBlock domeProperties;
        private Light glow;
        private float glowIntensity;

        public static bool TryGetKind(int _explosionIndex, out Kind _kind)
        {
            return Kinds.TryGetValue(_explosionIndex, out _kind);
        }

        public static GameObject GetPrefab(Kind _kind)
        {
            if (_kind.LoadedPrefab == null)
            {
                _kind.LoadedPrefab = DataLoader.LoadAsset<GameObject>(BundlePath + _kind.Prefab);
                if (_kind.LoadedPrefab == null)
                {
                    Log.Error($"[BinaryNest.Weapons] Can't load {_kind.Prefab}");
                }
            }

            return _kind.LoadedPrefab;
        }

        public void Init(Kind _kind, Vector3 _centre, float _radius, int _ownerId)
        {
            kind = _kind;
            centre = _centre;
            radius = Mathf.Max(1f, _radius);
            ownerId = _ownerId;
            startTime = Time.time;
            isServer = SingletonMonoBehaviour<ConnectionManager>.Instance.IsServer;
            if (!kind.KeepsAddingBuff)
            {
                alreadyBuffed = new HashSet<int>();
            }

            transform.localScale = Vector3.one * radius;
            transform.rotation = Quaternion.identity;
            dome = transform.Find("Dome");
            if (dome != null)
            {
                domeRenderer = dome.GetComponent<MeshRenderer>();
                domeProperties = new MaterialPropertyBlock();
            }

            var bolts = transform.Find("Lightning");
            if (bolts != null && !GameManager.IsDedicatedServer)
            {
                lightning = new Lightning(bolts);
            }

            glow = GetComponentInChildren<Light>();
            glowIntensity = glow.intensity;
            glow.range = radius * 1.8f;

            Manager.Play(centre, kind.StartSound);
            if (kind.LoopSound != null)
            {
                Manager.Play(centre, kind.LoopSound);
            }

            if (isServer)
            {
                // As with other explosions, zombies come to look.
                GameManager.Instance.World.aiDirector?.OnSoundPlayedAtPosition(ownerId, centre, kind.StartSound, 1f);
            }

            Update();
        }

        private void Update()
        {
            var world = GameManager.Instance ? GameManager.Instance.World : null;
            var age = Time.time - startTime;
            if (world == null || age >= kind.Duration)
            {
                Destroy(gameObject);
                return;
            }

            // The game moves its origin as the player travels.
            transform.position = centre - Origin.position;

            var grown = Mathf.Clamp01(age / GrowTime);
            var fade = Mathf.Clamp01((kind.Duration - age) / FadeTime);
            if (dome != null)
            {
                dome.localScale = Vector3.one * Mathf.Lerp(0.15f, 1f, 1f - (1f - grown) * (1f - grown));
                domeProperties.SetFloat(FadeId, fade);
                domeRenderer.SetPropertyBlock(domeProperties);
            }

            var flash = lightning != null && grown >= 1f ? lightning.Update(Time.time, fade) : 0f;
            glow.intensity = glowIntensity * fade * (1f + flash * 0.35f);

            if (isServer && Time.time >= nextBuffTime)
            {
                nextBuffTime = Time.time + BuffInterval;
                AddBuffs(world);
            }
        }

        private void AddBuffs(World _world)
        {
            Nearby.Clear();
            _world.GetEntitiesInBounds(typeof(EntityAlive), new Bounds(centre, Vector3.one * (radius * 2f)), Nearby);
            foreach (var entity in Nearby)
            {
                // Leaves out vehicles, turrets, drones, traders and supply crates, which are also EntityAlive.
                if (!(entity is EntityPlayer || entity is EntityEnemy || entity is EntityAnimal) || entity.IsDead() ||
                    entity.boundingBox.SqrDistance(centre) > radius * radius ||
                    (alreadyBuffed != null && alreadyBuffed.Contains(entity.entityId)))
                {
                    continue;
                }

                var status = ((EntityAlive)entity).Buffs.AddBuff(kind.Buff, ownerId);
                if (status == EntityBuffs.BuffStatus.Added)
                {
                    alreadyBuffed?.Add(entity.entityId);
                }
            }

            Nearby.Clear();
        }

        private void OnDestroy()
        {
            if (kind?.LoopSound != null)
            {
                Manager.Stop(centre, kind.LoopSound);
            }
        }
    }
}
