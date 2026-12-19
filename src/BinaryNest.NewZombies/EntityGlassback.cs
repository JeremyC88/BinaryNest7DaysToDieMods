using System;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

namespace BinaryNest.NewZombies
{
    public sealed class ModApi : IModApi
    {
        public void InitMod(Mod mod) => Log.Out("[BinaryNest.NewZombies] Glassback playtest loaded");
    }

    // Only the new XML entity gets this component. Vanilla Janitors are unchanged.
    public sealed class EntityGlassback : EntityZombie
    {
        static GlassbackSkin skin;
        GlassbackMotion posture;
        const string Fracture = "buffBNGlassbackFracture";
        static readonly FastTags<TagGroup.Global> Blunt = FastTags<TagGroup.Global>.Parse("blunt");

        // Mirror the XML requirement, including optional High Tech hammer buffs.
        public bool ShellCracked => Buffs.HasBuff(Fracture) || Buffs.HasBuff("buffBNCrack") ||
                                    Buffs.HasBuff("buffBNCrackRocket");

        // Both direct hits and received damage packets use this path. Only the
        // host starts the replicated buff. A lethal blow can still crack the mesh.
        public override void ProcessDamageResponseLocal(DamageResponse hit)
        {
            int before = Health;
            base.ProcessDamageResponseLocal(hit);
            if (before<=0 || Health>=before || hit.Source==null || hit.Source.BuffClass!=null ||
                hit.Source.ItemClass?.HasAnyTags(Blunt)!=true) return;

            if (!world.IsRemote() && !IsDead())
                Buffs.AddBuff(Fracture,hit.Source.getEntityId());
            if (posture) posture.Shell.Impact(Time.time);
        }

        public override void PostInit()
        {
            base.PostInit();
            if (GameManager.IsDedicatedServer || posture) return;
            try
            {
                var model=emodel.GetModelTransform();
                var origin=model.Find("Origin");
                if (!origin)
                {
                    origin=model.GetComponentsInChildren<Transform>(true).First(t=>t.name=="Origin");
                    model=origin.parent;
                }
                var map=new Dictionary<string,Transform>();
                foreach (var t in origin.GetComponentsInChildren<Transform>(true))
                    if (!map.ContainsKey(t.name)) map.Add(t.name,t);
                var body=model.Find("LOD0").GetComponent<SkinnedMeshRenderer>();
                if (skin==null)
                    skin=new GlassbackSkin(typeof(EntityGlassback).Assembly.GetManifestResourceStream("glassback.gz"),body.sharedMaterial);
                var pose=new GlassbackPose(model,map);
                var growth=skin.Attach(model,body,map);
                posture=model.gameObject.AddComponent<GlassbackMotion>();
                posture.Setup(this,model.GetComponent<Animator>(),pose,growth,skin.CreateShell(growth));
                posture.Suit=skin.Dress(model,body);
                Log.Out($"[BinaryNest.NewZombies] Glassback {entityId} wearing Trinitite, yellow suit on {posture.Suit.Count} LODs");
            }
            catch (Exception ex)
            {
                Log.Error("[BinaryNest.NewZombies] Could not finish Glassback visuals: "+ex);
            }
        }

        public override void OnEntityUnload()
        {
            if (posture) posture.Detach();
            base.OnEntityUnload();
        }
    }

    public sealed class GlassbackMotion : MonoBehaviour
    {
        EntityGlassback owner;
        Animator animator;
        GlassbackPose pose;
        SkinnedMeshRenderer growth;
        public GlassbackSkin.Workwear Suit { get; set; }
        public GlassbackSkin.ShellState Shell { get; private set; }

        public void Setup(EntityGlassback entity,Animator controller,GlassbackPose posture,SkinnedMeshRenderer renderer,
                          GlassbackSkin.ShellState shell)
        {
            owner=entity;
            animator=controller;
            pose=posture;
            growth=renderer;
            Shell=shell;
        }

        // Restore before animation evaluation, even on frames when Unity culls
        // the animator. Skip physics-controlled bones and dead entities.
        void Update() => pose?.Restore();

        void LateUpdate()
        {
            // Corpse renderers still change materials after animation stops.
            Suit?.Refresh();
            if (owner && growth) Shell.Update(owner.ShellCracked,owner.IsDead(),Time.time);
            if (!owner || !animator || !animator.isActiveAndEnabled || owner.IsDead()
                || owner.emodel==null || owner.emodel.IsRagdollActive) return;
            pose.Bend();
        }

        void OnDisable() => pose?.Restore();
        void OnDestroy() => Suit?.Dispose();

        public void Detach()
        {
            enabled=false;
            Suit?.Dispose();
            Suit=null;
            if (growth) Destroy(growth.gameObject);
            Destroy(this);
        }
    }
}
