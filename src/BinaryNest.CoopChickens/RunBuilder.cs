using UnityEngine;

namespace BinaryNest.CoopChickens
{
    /// <summary>
    /// Builds the wide Chicken Run and the feed pile from the coop's own materials, in the coop
    /// prefab's space: +x is to the left as you face the coop, y is up with the ground at -0.5, +z is the front.
    /// </summary>
    public static class RunBuilder
    {
        const float Ground = -0.5f;
        const float Height = 1.05f;
        const float Top = Ground + Height;
        const float Front = 1.40f;
        const float Back = 0.44f;
        const float Left = -1.44f;
        const float Right = 1.44f;
        // Where the playhouse and its lean-to stop, so the back only has wire at the ends.
        const float BackGapNeg = -0.80f;
        const float BackGapPos = 0.78f;
        const float Skirt = 0.20f;
        const float Post = 0.06f;
        const float Rail = 0.05f;
        // Vanilla's chicken wire repeats 8 times a metre.
        const float WireRepeat = 8f;

        // Regions of the coop's texture atlases (see the v0.1 spec's technical findings).
        static readonly UvRect Plank = new UvRect(0.00f, 0.22f, 0.56f, 0.27f);
        static readonly UvRect Corrugated = new UvRect(0.00f, 0.12f, 0.65f, 0.21f);
        static readonly UvRect Straw = new UvRect(0.27f, 0.27f, 0.53f, 0.40f);

        public static readonly Vector3 PileCentre = new Vector3(-0.30f, Ground, 1.07f);

        const int WireSub = 0, WoodSub = 1;

        public static GameObject BuildRun(Transform parent, Material wire, Material mods)
        {
            var kit = new MeshKit(2);

            // Wire: front and sides above the skirt, the two ends of the back, and the roof.
            WireZ(kit, Front, Left, Right, Ground + Skirt, Top);
            WireX(kit, Left, Back, Front, Ground + Skirt, Top);
            WireX(kit, Right, Back, Front, Ground + Skirt, Top);
            WireZ(kit, Back, Left, BackGapNeg, Ground, Top);
            WireZ(kit, Back, BackGapPos, Right, Ground, Top);
            kit.Quad(WireSub,
                new Vector3(Left, Top, Back), new Vector3(Left, Top, Front), new Vector3(Right, Top, Front), new Vector3(Right, Top, Back),
                new Vector2(Left * WireRepeat, Back * WireRepeat), new Vector2(Left * WireRepeat, Front * WireRepeat),
                new Vector2(Right * WireRepeat, Front * WireRepeat), new Vector2(Right * WireRepeat, Back * WireRepeat), twoSided: true);

            // Corrugated skirt along the bottom of the front and sides, one sheet per bay.
            SkirtZ(kit, Front + 0.004f, Left, BackGapNeg);
            SkirtZ(kit, Front + 0.004f, BackGapNeg, BackGapPos);
            SkirtZ(kit, Front + 0.004f, BackGapPos, Right);
            SkirtX(kit, Left - 0.004f, Back, Front);
            SkirtX(kit, Right + 0.004f, Back, Front);

            // Posts: the corners, and either side of the playhouse on the front.
            foreach (float x in new[] { Left, BackGapNeg, BackGapPos, Right })
                PostAt(kit, x, Front);
            PostAt(kit, Left, Back);
            PostAt(kit, Right, Back);

            // Top rails all round, and the back rails at the two ends.
            kit.Box(WoodSub, new Vector3(Left, Top - Rail, Front - Rail / 2), new Vector3(Right, Top, Front + Rail / 2), Plank);
            kit.Box(WoodSub, new Vector3(Left - Rail / 2, Top - Rail, Back), new Vector3(Left + Rail / 2, Top, Front), Plank);
            kit.Box(WoodSub, new Vector3(Right - Rail / 2, Top - Rail, Back), new Vector3(Right + Rail / 2, Top, Front), Plank);
            kit.Box(WoodSub, new Vector3(Left, Top - Rail, Back - Rail / 2), new Vector3(BackGapNeg, Top, Back + Rail / 2), Plank);
            kit.Box(WoodSub, new Vector3(BackGapPos, Top - Rail, Back - Rail / 2), new Vector3(Right, Top, Back + Rail / 2), Plank);

            // A small door frame on the front, left of centre as you face the coop.
            const float doorA = 0.86f, doorB = 1.20f, doorTop = Ground + 0.62f, z = Front + 0.03f;
            kit.Box(WoodSub, new Vector3(doorA - 0.02f, Ground + Skirt, z - 0.025f), new Vector3(doorA + 0.02f, doorTop, z + 0.025f), Plank);
            kit.Box(WoodSub, new Vector3(doorB - 0.02f, Ground + Skirt, z - 0.025f), new Vector3(doorB + 0.02f, doorTop, z + 0.025f), Plank);
            kit.Box(WoodSub, new Vector3(doorA - 0.02f, doorTop - 0.04f, z - 0.025f), new Vector3(doorB + 0.02f, doorTop, z + 0.025f), Plank);

            return MakeObject("BNWideRun", parent, kit.Build("BNWideRun"), new[] { wire, mods });
        }

        public static GameObject BuildPile(Transform parent, Material coop)
        {
            // A low mound: a ring of rings, highest in the middle, a little uneven so it looks poured.
            const int rings = 4, segments = 14;
            const float radius = 0.15f, height = 0.05f;
            var kit = new MeshKit(1);
            Vector3 P(int ring, int seg)
            {
                float r = radius * ring / rings;
                float a = Mathf.PI * 2f * seg / segments;
                float wobble = ring == rings ? 1f + 0.12f * Mathf.Sin(a * 3f + 1.3f) : 1f;
                float h = height * (1f - (float)ring / rings * ring / rings) * (1f + 0.15f * Mathf.Sin(a * 5f));
                return new Vector3(Mathf.Cos(a) * r * wobble, Mathf.Max(h, 0.002f), Mathf.Sin(a) * r * wobble);
            }
            Vector2 U(Vector3 p) => Straw.At(p.x / (2 * radius) + 0.5f, p.z / (2 * radius) + 0.5f);
            for (int ring = 0; ring < rings; ring++)
                for (int seg = 0; seg < segments; seg++)
                {
                    Vector3 a = P(ring, seg), b = P(ring + 1, seg), c = P(ring + 1, seg + 1), d = P(ring, seg + 1);
                    // Seen from above, this order faces up.
                    kit.Quad(0, a, d, c, b, U(a), U(d), U(c), U(b));
                }
            var go = MakeObject("BNFeedPile", parent, kit.Build("BNFeedPile"), new[] { coop });
            go.transform.localPosition = PileCentre;
            return go;
        }

        static void WireZ(MeshKit kit, float z, float x0, float x1, float y0, float y1)
        {
            kit.Quad(WireSub,
                new Vector3(x0, y0, z), new Vector3(x1, y0, z), new Vector3(x1, y1, z), new Vector3(x0, y1, z),
                new Vector2(x0 * WireRepeat, y0 * WireRepeat), new Vector2(x1 * WireRepeat, y0 * WireRepeat),
                new Vector2(x1 * WireRepeat, y1 * WireRepeat), new Vector2(x0 * WireRepeat, y1 * WireRepeat), twoSided: true);
        }

        static void WireX(MeshKit kit, float x, float z0, float z1, float y0, float y1)
        {
            kit.Quad(WireSub,
                new Vector3(x, y0, z0), new Vector3(x, y0, z1), new Vector3(x, y1, z1), new Vector3(x, y1, z0),
                new Vector2(z0 * WireRepeat, y0 * WireRepeat), new Vector2(z1 * WireRepeat, y0 * WireRepeat),
                new Vector2(z1 * WireRepeat, y1 * WireRepeat), new Vector2(z0 * WireRepeat, y1 * WireRepeat), twoSided: true);
        }

        static void SkirtZ(MeshKit kit, float z, float x0, float x1)
        {
            kit.Quad(WoodSub,
                new Vector3(x0, Ground, z), new Vector3(x1, Ground, z), new Vector3(x1, Ground + Skirt, z), new Vector3(x0, Ground + Skirt, z),
                Corrugated.At(0, 0), Corrugated.At(1, 0), Corrugated.At(1, 1), Corrugated.At(0, 1), twoSided: true);
        }

        static void SkirtX(MeshKit kit, float x, float z0, float z1)
        {
            kit.Quad(WoodSub,
                new Vector3(x, Ground, z0), new Vector3(x, Ground, z1), new Vector3(x, Ground + Skirt, z1), new Vector3(x, Ground + Skirt, z0),
                Corrugated.At(0, 0), Corrugated.At(1, 0), Corrugated.At(1, 1), Corrugated.At(0, 1), twoSided: true);
        }

        static void PostAt(MeshKit kit, float x, float z)
        {
            kit.Box(WoodSub, new Vector3(x - Post / 2, Ground, z - Post / 2), new Vector3(x + Post / 2, Top, z + Post / 2), Plank);
        }

        static GameObject MakeObject(string name, Transform parent, Mesh mesh, Material[] materials)
        {
            var go = new GameObject(name);
            go.layer = parent.gameObject.layer;
            go.transform.SetParent(parent, false);
            go.AddComponent<MeshFilter>().sharedMesh = mesh;
            go.AddComponent<MeshRenderer>().sharedMaterials = materials;
            return go;
        }
    }
}
