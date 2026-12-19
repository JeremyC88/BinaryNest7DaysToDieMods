using System;
using System.IO;
using System.Linq;
using BinaryNest.NewZombies;
using UnityEngine;
using UnityEngine.Playables;
using UnityEngine.Animations;

namespace BinaryNest.Editor
{
    public static class GlassbackSpawnCheck
    {
        static Color32[] ReadBack(Texture texture)
        {
            var old=RenderTexture.active;
            var rt=RenderTexture.GetTemporary(512,512,0,RenderTextureFormat.ARGB32,RenderTextureReadWrite.sRGB);
            var tex=new Texture2D(512,512,TextureFormat.RGBA32,false);
            try
            {
                Graphics.Blit(texture,rt);
                RenderTexture.active=rt;
                tex.ReadPixels(new Rect(0,0,512,512),0,0,false);
                return tex.GetPixels32();
            }
            finally
            {
                RenderTexture.active=old;
                RenderTexture.ReleaseTemporary(rt);
                UnityEngine.Object.DestroyImmediate(tex);
            }
        }

        static void CheckShell(GlassbackSkin skin,SkinnedMeshRenderer renderer)
        {
            var shell=skin.CreateShell(renderer);
            var intact=renderer.sharedMaterial;
            shell.Impact(1f);
            var flash=renderer.sharedMaterial;
            shell.Update(true,false,1.3f);
            var cracked=renderer.sharedMaterial;
            if (intact==flash || flash==cracked || cracked==intact) throw new Exception("Missing fracture stage");
            var a=ReadBack(intact.mainTexture);
            var b=ReadBack(cracked.mainTexture);
            int changed=0;
            for (int i=0;i<a.Length;i++)
            {
                if (a[i].Equals(b[i])) continue;
                int tile=i/512/128*4+i%512/128;
                if (tile<6 || tile>12) throw new Exception("Fabric changed during fracture");
                changed++;
            }
            if (changed<50000) throw new Exception("Cracked glass did not change");
            shell.Impact(4);
            shell.Update(true,false,7.5f);
            if (renderer.sharedMaterial!=cracked) throw new Exception("Crack refresh failed");
            shell.Update(false,false,10.1f);
            if (renderer.sharedMaterial!=intact) throw new Exception("Shell did not recover");
            shell.Update(true,false,11);
            shell.Update(false,true,12);
            if (renderer.sharedMaterial!=cracked) throw new Exception("Lethal fracture did not persist");
            renderer.sharedMaterial=intact;
            Debug.Log($"[Glassback] Impact, refresh, recovery and lethal fracture passed, {changed} changed glass texels");
        }

        static void CheckSuit(GlassbackSkin skin,Transform model,SkinnedMeshRenderer body,Material damage)
        {
            var original=body.sharedMaterial;
            var blue=original.GetTexture("_Albedo");
            var fade=new MaterialPropertyBlock();
            using (var suit=skin.Dress(model,body))
            {
                if (suit.Count!=3) throw new Exception("Missing workwear LODs");
                var dyed=body.sharedMaterial.GetTexture("_Albedo");
                if (!dyed || dyed==blue || original.GetTexture("_Albedo")!=blue)
                    throw new Exception("Glassback must have a separate suit from the Janitor");
                for (int i=0;i<3;i++)
                {
                    var lod=model.Find("LOD"+i).GetComponent<SkinnedMeshRenderer>();
                    foreach (float f in new[]{0f,.5f,1f})
                    {
                        fade.SetFloat("_Fade",f);
                        lod.SetPropertyBlock(fade);
                        if (lod.sharedMaterial.GetTexture("_Albedo")!=dyed)
                            throw new Exception("Spawn fade lost suit at LOD"+i);
                    }
                }
                var before=ReadBack(blue);
                var after=ReadBack(dyed);
                int upper=0, lower=0;
                for (int i=0;i<after.Length;i++)
                {
                    var p=after[i];
                    if (p.r<=before[i].r+20 || p.r<=p.g || p.g<=p.b+18) continue;
                    if (i/512<135) lower++;
                    else upper++;
                }
                Debug.Log($"[Glassback] Dye after fade on 3 LODs. Upper suit {upper}, trousers {lower} yellow texels");
                if (upper<10000 || lower<10000) throw new Exception("Missing yellow workwear");
                var animator=model.GetComponent<Animator>();
                animator.enabled=false;
                var lods=Enumerable.Range(0,3).Select(i=>model.Find("LOD"+i).GetComponent<SkinnedMeshRenderer>()).ToArray();
                var living=lods.Select(l=>l.sharedMaterial).ToArray();
                var corpse=new Material(damage);
                if (corpse.GetTexture("_Albedo")!=blue) throw new Exception("Unexpected Mechanic damage texture");
                foreach (var lod in lods) lod.sharedMaterial=corpse;
                var read=new MaterialPropertyBlock();
                foreach (float f in new[]{1f,.6f,.2f})
                {
                    fade.SetFloat("_Fade",f);
                    foreach (var lod in lods) lod.SetPropertyBlock(fade);
                    suit.Refresh();
                    foreach (var lod in lods)
                    {
                        lod.GetPropertyBlock(read);
                        if (lod.sharedMaterial!=corpse || read.GetTexture("_Albedo")!=dyed ||
                            read.GetFloat("_Fade")!=f || corpse.GetTexture("_Albedo")!=blue)
                            throw new Exception("Corpse lost dye, damage material or fade at "+lod.name);
                    }
                }
                for (int i=0;i<lods.Length;i++) lods[i].sharedMaterial=living[i];
                UnityEngine.Object.DestroyImmediate(corpse);
                animator.enabled=true;
                Debug.Log("[Glassback] Damage material and corpse fade passed on all 3 LODs with animator disabled");
            }
            if (body.sharedMaterial!=original) throw new Exception("Did not restore original material");
            body.GetPropertyBlock(fade);
            if (fade.GetTexture("_Albedo")!=blue) throw new Exception("Stale dye on cleanup");
        }

        public static void Validate()
        {
            var args = Environment.GetCommandLineArgs();
            string folder=args[Array.IndexOf(args,"-bnGame")+1];
            string dir=Path.Combine(folder,"Data/Addressables/Standalone");
            var actors=AssetBundle.LoadFromFile(Path.Combine(dir,"zombies_assets_entities/zombies/mechanic.bundle"));
            var motion=AssetBundle.LoadFromFile(Path.Combine(dir,"animations_assets_animations/zombie.bundle"));
            var actor=UnityEngine.Object.Instantiate(actors.LoadAsset<GameObject>("Assets/AssetBundles/Zombies/Mechanic/ZMechanic.prefab"));
            var model=actor.transform;
            var map=model.Find("Origin").GetComponentsInChildren<Transform>(true).ToDictionary(b=>b.name);
            var body=model.Find("LOD0").GetComponent<SkinnedMeshRenderer>();
            var file=Path.Combine(Application.dataPath,"../../../src/BinaryNest.NewZombies/glassback.gz");
            var skin=new GlassbackSkin(File.OpenRead(file),body.sharedMaterial);
            var renderer=skin.Attach(model,body,map);
            var pose=new GlassbackPose(model,map);
            var animator=actor.GetComponent<Animator>();
            animator.runtimeAnimatorController=null;
            animator.enabled=true;
            animator.applyRootMotion=true;
            animator.cullingMode=AnimatorCullingMode.AlwaysAnimate;
            Debug.Log($"[Glassback] {renderer.sharedMesh.vertexCount} vertices, {renderer.bones.Length} joints, {renderer.sharedMaterial.shader.name}");
            if (SystemInfo.graphicsDeviceType!=UnityEngine.Rendering.GraphicsDeviceType.Null)
            {
                CheckShell(skin,renderer);
                CheckSuit(skin,model,body,actors.LoadAsset<Material>(
                    "Assets/AssetBundles/Zombies/Mechanic/Dismemberment/gibs_mechanic.mat"));
            }
            var baked=new Mesh();
            foreach (var key in new[]{"walkForwardB","meleeForwardA","meleeForwardB","meleeForwardC","meleeMovingB","meleeWallA"})
            {
                var clip=motion.LoadAssetWithSubAssets<AnimationClip>("Assets/AssetBundles/Animations/Zombie/Base/Combat/"+key+".fbx")
                    .First(a=>a.name==(key=="meleeForwardA" ? "meleeForwardAL" : key));
                var graph=PlayableGraph.Create("Glassback test");
                try
                {
                    var player=AnimationClipPlayable.Create(graph,clip);
                    AnimationPlayableOutput.Create(graph,"Mechanic",animator).SetSourcePlayable(player);
                    graph.SetTimeUpdateMode(DirectorUpdateMode.Manual);
                    graph.Play();
                    Vector3 start=default;
                    float travel=0;
                    for (int i=0;i<20;i++)
                    {
                        player.SetTime(i*clip.length/20.0);
                        graph.Evaluate(0);
                        var before=map["Spine3"].localRotation;
                        pose.Bend();
                        int output=Array.IndexOf(args,"-bnOut");
                        if (output>=0 && key=="walkForwardB" && i==6)
                            GlassbackPreview.Render(args[output+1],skin,model,body,renderer,map["Spine3"]);
                        renderer.BakeMesh(baked);
                        if (baked.vertexCount!=renderer.sharedMesh.vertexCount || !(baked.bounds.size.magnitude<4f))
                            throw new Exception("Invalid skin deformation");
                        var hand=model.InverseTransformPoint(map["RightHand"].position);
                        if (i==0) start=hand;
                        travel=Mathf.Max(travel,(hand-start).magnitude);
                        pose.Restore();
                        if (Quaternion.Angle(before,map["Spine3"].localRotation)>.1f)
                            throw new Exception("Pose drift");
                    }
                    if (travel<.025f) throw new Exception("No animation");
                    Debug.Log($"[Glassback] {key} passed. Hand travel {travel} m");
                }
                finally {graph.Destroy();}
            }
            UnityEngine.Object.DestroyImmediate(baked);
            UnityEngine.Object.DestroyImmediate(actor);
            actors.Unload(true);
            motion.Unload(true);
        }
    }
}
