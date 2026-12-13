using System.Collections.Generic;
using UnityEngine;

namespace BinaryNest.CoopChickens
{
    /// <summary>A UV rectangle in a texture atlas: u and v from 0 to 1, v counted from the bottom.</summary>
    public struct UvRect
    {
        public float U0, V0, U1, V1;
        public UvRect(float u0, float v0, float u1, float v1) { U0 = u0; V0 = v0; U1 = u1; V1 = v1; }
        public Vector2 At(float s, float t) => new Vector2(Mathf.Lerp(U0, U1, s), Mathf.Lerp(V0, V1, t));
    }

    /// <summary>Builds a mesh with one submesh per material from boxes and quads. Only used while building.</summary>
    public class MeshKit
    {
        readonly List<Vector3> verts = new List<Vector3>();
        readonly List<Vector2> uvs = new List<Vector2>();
        readonly List<List<int>> tris = new List<List<int>>();

        public MeshKit(int submeshes)
        {
            for (int i = 0; i < submeshes; i++)
                tris.Add(new List<int>());
        }

        /// <summary>A quad a-b-c-d with UVs. It faces the side that (b - a) x (c - a) points to.</summary>
        public void Quad(int sub, Vector3 a, Vector3 b, Vector3 c, Vector3 d, Vector2 ua, Vector2 ub, Vector2 uc, Vector2 ud, bool twoSided = false)
        {
            int i = verts.Count;
            verts.Add(a); verts.Add(b); verts.Add(c); verts.Add(d);
            uvs.Add(ua); uvs.Add(ub); uvs.Add(uc); uvs.Add(ud);
            var t = tris[sub];
            t.Add(i); t.Add(i + 1); t.Add(i + 2);
            t.Add(i); t.Add(i + 2); t.Add(i + 3);
            if (twoSided)
                Quad(sub, d, c, b, a, ud, uc, ub, ua);
        }

        /// <summary>
        /// A box from min to max. Each face shows the whole UV rectangle, with its longer side along u,
        /// so a long plank stretches along the post or rail.
        /// </summary>
        public void Box(int sub, Vector3 min, Vector3 max, UvRect uv)
        {
            Vector3 s = max - min;
            // Each face: corner, the two edges, in an order that faces outwards.
            Face(sub, new Vector3(min.x, min.y, max.z), new Vector3(s.x, 0, 0), new Vector3(0, s.y, 0), uv); // front (+z)
            Face(sub, new Vector3(max.x, min.y, min.z), new Vector3(-s.x, 0, 0), new Vector3(0, s.y, 0), uv); // back (-z)
            Face(sub, new Vector3(max.x, min.y, max.z), new Vector3(0, 0, -s.z), new Vector3(0, s.y, 0), uv); // right (+x)
            Face(sub, new Vector3(min.x, min.y, min.z), new Vector3(0, 0, s.z), new Vector3(0, s.y, 0), uv); // left (-x)
            Face(sub, new Vector3(min.x, max.y, max.z), new Vector3(s.x, 0, 0), new Vector3(0, 0, -s.z), uv); // top
            Face(sub, new Vector3(min.x, min.y, min.z), new Vector3(s.x, 0, 0), new Vector3(0, 0, s.z), uv); // bottom
        }

        void Face(int sub, Vector3 o, Vector3 e1, Vector3 e2, UvRect uv)
        {
            Vector3 a = o, b = o + e1, c = o + e1 + e2, d = o + e2;
            // e1 x e2 points outwards for every face above, so a, b, c, d faces out.
            if (e1.sqrMagnitude >= e2.sqrMagnitude)
                Quad(sub, a, b, c, d, uv.At(0, 0), uv.At(1, 0), uv.At(1, 1), uv.At(0, 1));
            else
                Quad(sub, a, b, c, d, uv.At(0, 0), uv.At(0, 1), uv.At(1, 1), uv.At(1, 0));
        }

        public Mesh Build(string name)
        {
            var mesh = new Mesh { name = name };
            mesh.SetVertices(verts);
            mesh.SetUVs(0, uvs);
            mesh.subMeshCount = tris.Count;
            for (int i = 0; i < tris.Count; i++)
                mesh.SetTriangles(tris[i], i);
            mesh.RecalculateNormals();
            mesh.RecalculateTangents();
            mesh.RecalculateBounds();
            return mesh;
        }
    }
}
