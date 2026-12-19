using System;
using System.IO;
using System.IO.Compression;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

namespace BinaryNest.NewZombies
{
    // Compiled into both the test mod and Unity's editor validation pass.
    // The resource has only our extra geometry, palette and fabric selection.
    public sealed class GlassbackSkin
    {
        readonly string[] joints;
        readonly Mesh mesh;
        readonly byte[] mask;
        readonly Material material, cracked, impact;
        Texture2D yellow;
        Texture original;

        public GlassbackSkin(Stream data, Material source)
        {
            using var reader = new BinaryReader(new GZipStream(data, CompressionMode.Decompress));
            if (new string(reader.ReadChars(4)) != "GB01") throw new InvalidDataException("Glassback mesh version");
            joints = new string[reader.ReadByte()];
            var colors = new Color[reader.ReadByte()];
            var bind = new Matrix4x4[joints.Length];
            for (int i=0;i<joints.Length;++i)
            {
                joints[i] = new string(reader.ReadChars(reader.ReadByte()));
                for (int r=0;r<4;++r)
                    for (int c=0;c<4;++c)
                        bind[i][r,c] = reader.ReadSingle();
            }
            for (int i=0;i<colors.Length;++i)
                colors[i] = new Color(reader.ReadSingle(),reader.ReadSingle(),reader.ReadSingle(),reader.ReadSingle());
            int count = reader.ReadInt32();
            var triangles = new int[reader.ReadInt32()];
            var positions = new Vector3[count];
            var normals = new Vector3[count];
            var uv = new Vector2[count];
            var weights = new BoneWeight[count];
            Vector3 Vec() => new Vector3(reader.ReadSingle(),reader.ReadSingle(),reader.ReadSingle());
            for (int i=0;i<count;++i)
            {
                positions[i] = Vec();
                normals[i] = Vec();
                uv[i] = new Vector2(reader.ReadSingle(),reader.ReadSingle());
                weights[i] = new BoneWeight {
                    boneIndex0=reader.ReadByte(),boneIndex1=reader.ReadByte(),boneIndex2=reader.ReadByte(),boneIndex3=reader.ReadByte(),
                    weight0=reader.ReadSingle(),weight1=reader.ReadSingle(),weight2=reader.ReadSingle(),weight3=reader.ReadSingle()
                };
            }
            for (int i=0;i<triangles.Length;++i) triangles[i] = reader.ReadUInt16();
            mask = reader.ReadBytes(512*512);
            if (mask.Length!=512*512) throw new EndOfStreamException();
            mesh = new Mesh {
                name="Glassback growth and sleeves", vertices=positions, normals=normals,
                uv=uv, triangles=triangles, bindposes=bind, boneWeights=weights
            };
            mesh.RecalculateTangents();
            mesh.RecalculateBounds();
            material = MakeMaterial(source,colors,out cracked,out impact);
        }

        static Material MakeMaterial(Material source,Color[] colors,out Material cracked,out Material impact)
        {
            const int size = 512;
            var albedo = new Texture2D(size,size,TextureFormat.RGBA32,true);
            var gloss = new Texture2D(size,size,TextureFormat.RGBA32,true,true);
            var pixels = new Color32[size*size];
            var shine = new Color32[pixels.Length];
            var rng = new System.Random(704);
            for (int y=0;y<size;y++)
            for (int x=0;x<size;x++)
            {
                int i = y*size+x;
                int tile = (y/128)*4+x/128;
                if (tile>=colors.Length) continue;
                Color pigment = colors[tile];
                float noise = .32f + .86f*Mathf.PerlinNoise(x*.06f,y*.06f)
                    + .30f*Mathf.PerlinNoise(x*.21f,y*.21f) + .18f*(float)rng.NextDouble();
                Color color = (pigment*noise).gamma;
                color.a=1;
                pixels[i]=color;
                shine[i]=new Color(pigment.a>.4f?.2f:0,0,0,pigment.a);
            }
            albedo.SetPixels32(pixels);
            albedo.Apply(true,true);
            var split = FractureMap(pixels,colors,false);
            var flash = FractureMap(pixels,colors,true);
            var shader = Shader.Find("Standard");
            if (shader && shader.isSupported)
            {
                var m = new Material(shader) {name="Glassback minerals",mainTexture=albedo};
                gloss.SetPixels32(shine);
                gloss.Apply(true,true);
                m.SetTexture("_MetallicGlossMap",gloss);
                m.EnableKeyword("_METALLICGLOSSMAP");
                cracked = new Material(m) {name="Fractured Trinitite",mainTexture=split};
                impact = new Material(m) {name="Trinitite impact",mainTexture=flash};
                return m;
            }
            // Some game builds strip the built-in Standard shader.
            var fallback = new Material(source) {name="Glassback minerals"};
            for (int i=0;i<shine.Length;i++)
                shine[i]=new Color32((byte)(255-shine[i].a),shine[i].r,255,0);
            gloss.SetPixels32(shine);
            gloss.Apply(true,true);
            fallback.SetTexture("_Albedo",albedo);
            fallback.SetTexture("_RMOE",gloss);
            fallback.SetTexture("_Normal",null);
            cracked = new Material(fallback) {name="Fractured Trinitite"};
            cracked.SetTexture("_Albedo",split);
            impact = new Material(fallback) {name="Trinitite impact"};
            impact.SetTexture("_Albedo",flash);
            return fallback;
        }

        // The exporter packs each pigment into a 128px tile. Only glass has
        // high gloss. Leave sleeves, tape, torn cloth and wounds untouched.
        static Texture2D FractureMap(Color32[] original, Color[] palette, bool flash)
        {
            var pixels=(Color32[])original.Clone();
            var rng=new System.Random(481);
            for (int tile=0;tile<palette.Length;tile++)
            {
                if (palette[tile].a<.4f) continue;
                var sites=new Vector2[23];
                for (int i=0;i<sites.Length;i++)
                    sites[i]=new Vector2(rng.Next(128),rng.Next(128));
                for (int y=0;y<128;y++)
                for (int x=0;x<128;x++)
                {
                    // Offset the cell edges to leave irregular, tapered veins
                    // with a dark channel and a bright chipped lip.
                    float u=x+2.7f*Mathf.PerlinNoise(x*.19f,y*.19f);
                    float v=y+3.1f*Mathf.PerlinNoise(y*.13f,x*.13f);
                    float first=float.MaxValue,second=float.MaxValue;
                    int face=0;
                    for (int i=0;i<sites.Length;i++)
                    {
                        float dx=u-sites[i].x,dy=v-sites[i].y,d=dx*dx+dy*dy;
                        if (d<first) { second=first; first=d; face=i; }
                        else if (d<second) second=d;
                    }
                    float gap=Mathf.Sqrt(second)-Mathf.Sqrt(first);
                    int index=(tile/4*128+y)*512+tile%4*128+x;
                    Color baseColor=original[index];
                    float width=.95f+1.6f*Mathf.PerlinNoise(.065f*u,.065f*v);
                    Color facet=Color.Lerp(baseColor,new Color(.63f,.78f,.68f),flash?.65f:.12f+.06f*(face%4));
                    float edge=Mathf.SmoothStep(0,1,Mathf.Clamp01((gap-width)/2.4f));
                    Color shadow=Color.Lerp(new Color(.035f,.055f,.036f),facet,edge);
                    pixels[index]=Color.Lerp(shadow,new Color(.94f,1f,.88f),Mathf.Clamp01(width+.35f-gap));
                }
            }
            var texture=new Texture2D(512,512,TextureFormat.RGBA32,true);
            texture.SetPixels32(pixels);
            texture.Apply(true,true);
            return texture;
        }

        public ShellState CreateShell(SkinnedMeshRenderer growth) => new ShellState(this,growth);

        // Materials are precomputed once. Timing and the selected material
        // belong to this particular zombie, never to the shared atlas.
        public sealed class ShellState
        {
            readonly GlassbackSkin skin;
            readonly SkinnedMeshRenderer growth;
            bool broken;
            float flashUntil;

            internal ShellState(GlassbackSkin skin,SkinnedMeshRenderer growth)
            {
                this.skin=skin;
                this.growth=growth;
            }

            public void Impact(float now)
            {
                broken=true;
                flashUntil=now+.16f;
                growth.sharedMaterial=skin.impact;
            }

            public void Update(bool hasCrack,bool dead,float now)
            {
                if (hasCrack && !broken) Impact(now);
                if (now<flashUntil) return;
                if (!dead) broken=hasCrack;
                var next=broken ? skin.cracked : skin.material;
                if (growth.sharedMaterial!=next) growth.sharedMaterial=next;
            }
        }

        public SkinnedMeshRenderer Attach(Transform model,SkinnedMeshRenderer body,Dictionary<string,Transform> map)
        {
            var bones = joints.Select(name=>map[name]).ToArray();
            var child = new GameObject("BN_Glassback") {layer=body.gameObject.layer};
            child.transform.SetParent(model,false);
            var skin = child.AddComponent<SkinnedMeshRenderer>();
            skin.sharedMesh = mesh;
            skin.bones = bones;
            skin.rootBone = map["Origin"];
            skin.localBounds = new Bounds(Vector3.up, new Vector3(3,3,3));
            skin.sharedMaterial = material;
            skin.quality = SkinQuality.Bone4;
            return skin;
        }

        // Match the Blender cloth shader in linear space. Red-dominant stains
        // keep their original colour, and the band across each shin is grey.
        public void Dye(Color32[] pixels,int size)
        {
            float[] linear = new float[256];
            for (int i=0;i<256;i++) linear[i]=Mathf.GammaToLinearSpace(i/255f);
            for (int i=0;i<pixels.Length;i++)
            {
                int zone = mask[(i/size*512/size)*512+(i%size)*512/size];
                if (zone==0) continue;
                var p=pixels[i];
                float b=linear[p.b], r=linear[p.r];
                float amount=Mathf.Clamp01(.8f+39*(b-r));
                if (amount==0) continue;
                var color=Color.Lerp(new Color(r,linear[p.g],b),new Color(4.25f*b,2.1f*b,.38f*b),amount);
                if (zone==2) color=Color.Lerp(color,new Color(color.r*.78f,color.g*1.46f,color.b*7.8f),amount);
                color=color.gamma;
                color.a=p.a/255f;
                pixels[i]=color;
            }
        }

        public Workwear Dress(Transform model,SkinnedMeshRenderer body)
        {
            var src = body.sharedMaterial.GetTexture("_Albedo");
            if (!src) throw new InvalidDataException("Mechanic albedo missing");
            if (!yellow || original!=src)
            {
                const int size=1024;
                var previous = RenderTexture.active;
                var rt=RenderTexture.GetTemporary(size,size,0,RenderTextureFormat.ARGB32,RenderTextureReadWrite.sRGB);
                try
                {
                    Graphics.Blit(src,rt);
                    RenderTexture.active=rt;
                    var tex=new Texture2D(size,size,TextureFormat.RGBA32,true);
                    tex.ReadPixels(new Rect(0,0,size,size),0,0,false);
                    var pixels=tex.GetPixels32();
                    Dye(pixels,size);
                    tex.SetPixels32(pixels);
                    tex.Apply(true,true);
                    original=src;
                    yellow=tex;
                }
                finally
                {
                    RenderTexture.active=previous;
                    RenderTexture.ReleaseTemporary(rt);
                }
            }
            return new Workwear(model,yellow);
        }

        // EModelBase.SetFade replaces the whole MaterialPropertyBlock. Keep
        // _Albedo on private copies instead, leaving the game's block alone.
        public sealed class Workwear : IDisposable
        {
            readonly List<(Renderer renderer, Material original, Material dyed)> copies = new();
            readonly Texture2D yellow;
            readonly MaterialPropertyBlock block = new();
            static readonly int Albedo = Shader.PropertyToID("_Albedo");
            public int Count => copies.Count;

            internal Workwear(Transform model,Texture2D texture)
            {
                yellow=texture;
                foreach (string name in new[]{"LOD0","LOD1","LOD2"})
                {
                    var lod = model.Find(name);
                    if (!lod || !lod.TryGetComponent<SkinnedMeshRenderer>(out var renderer)) continue;
                    var source = renderer.sharedMaterial;
                    if (!source) continue;
                    var dyed = new Material(source) { name=source.name };
                    dyed.SetTexture("_Albedo",texture);
                    copies.Add((renderer,source,dyed));
                    renderer.sharedMaterial=dyed;
                }
            }

            // Damage can replace all three suit materials with gibs_mechanic.
            // Keep the controller's material and its live limb masks. Override
            // only the fabric texture, including after a later SetFade call.
            public void Refresh()
            {
                foreach (var (renderer,_,dyed) in copies)
                {
                    if (!renderer || renderer.sharedMaterial==dyed) continue;
                    renderer.GetPropertyBlock(block);
                    if (block.GetTexture(Albedo)==yellow) continue;
                    block.SetTexture(Albedo,yellow);
                    renderer.SetPropertyBlock(block);
                }
            }

            public void Dispose()
            {
                foreach (var (renderer,original,dyed) in copies)
                {
                    if (renderer)
                    {
                        if (renderer.sharedMaterial==dyed) renderer.sharedMaterial=original;
                        renderer.GetPropertyBlock(block);
                        if (block.GetTexture(Albedo)==yellow && original)
                        {
                            block.SetTexture(Albedo,original.GetTexture(Albedo));
                            renderer.SetPropertyBlock(block);
                        }
                    }
                    if (Application.isPlaying) UnityEngine.Object.Destroy(dyed);
                    else UnityEngine.Object.DestroyImmediate(dyed);
                }
                copies.Clear();
            }
        }
    }

    public sealed class GlassbackPose
    {
        static readonly string[] Names={"Spine","Spine1","Spine2","Spine3","Neck","Head","LeftArm","RightArm"};
        static readonly float[] Factors={.22f,.29f,.41f,.48f,-.28f,-.34f,-.88f,-.88f};
        readonly Transform[] joints;
        readonly Quaternion[] saved=new Quaternion[Names.Length], applied=new Quaternion[Names.Length];
        readonly Transform hips, basis;
        bool bent;

        public GlassbackPose(Transform model,Dictionary<string,Transform> map)
        {
            basis=model;
            hips=map["Hips"];
            joints=Names.Select(n=>map[n]).ToArray();
        }

        public void Restore()
        {
            if (!bent) return;
            for (int i=0;i<joints.Length;i++)
                if (joints[i] && joints[i].localRotation==applied[i]) joints[i].localRotation=saved[i];
            bent=false;
        }

        public void Bend()
        {
            var axis=basis.InverseTransformDirection(joints[4].position-hips.position);
            float lean=Mathf.Atan2(axis.z,axis.y)*Mathf.Rad2Deg;
            float correction=Mathf.Clamp(22f-.74f*lean,0f,39f);
            var right=basis.right;
            for (int i=0;i<joints.Length;i++)
            {
                var joint=joints[i];
                saved[i]=joint.localRotation;
                joint.rotation=Quaternion.AngleAxis(correction*Factors[i],right)*joint.rotation;
                applied[i]=joint.localRotation;
            }
            bent=true;
        }
    }
}
