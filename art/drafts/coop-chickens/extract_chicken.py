# Extract the vanilla chicken, skinned into a standing or pecking pose (wings folded by hand; the mesh is stored with wings spread).
# Usage: uv run --with UnityPy --with numpy python -I extract_chicken.py <game>/Data/Addressables/Standalone/automatic_assets_entities/animals.bundle vanilla/chicken stand|peck|sit
# Output is vanilla game content: it stays out of git (see .gitignore).
import sys, os, UnityPy, numpy as np
from UnityPy.helpers.MeshHelper import MeshHandler
bundle, out, pose = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
env = UnityPy.load(bundle)
def quat(q):
    x,y,z,w = q.x,q.y,q.z,q.w
    return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def trs(t):
    m=np.eye(4); p=t.m_LocalPosition; s=t.m_LocalScale
    m[:3,:3]=quat(t.m_LocalRotation)@np.diag([s.x,s.y,s.z]); m[:3,3]=[p.x,p.y,p.z]; return m
world={}  # transform path_id -> world matrix
smr=None
def rot(axis, deg):
    a=np.radians(deg); c,s_=np.cos(a),np.sin(a); x,y,z=axis
    R=np.eye(4); R[:3,:3]=np.array([[c+x*x*(1-c),x*y*(1-c)-z*s_,x*z*(1-c)+y*s_],[y*x*(1-c)+z*s_,c+y*y*(1-c),y*z*(1-c)-x*s_],[z*x*(1-c)-y*s_,z*y*(1-c)+x*s_,c+z*z*(1-c)]]); return R
POSES={"stand":{"LeftWing1":[((0,1,0),-88),((0,0,1),-12)],"RightWing1":[((0,1,0),88),((0,0,1),12)],"LeftWing3":[((0,1,0),-15)],"RightWing3":[((0,1,0),15)]},
       "peck":{"LeftWing1":[((0,1,0),-88),((0,0,1),-12)],"RightWing1":[((0,1,0),88),((0,0,1),12)],"Spine2":[((1,0,0),35)],"Neck1":[((1,0,0),45)]},
       "sit":{"LeftWing1":[((0,1,0),-88),((0,0,1),-12)],"RightWing1":[((0,1,0),88),((0,0,1),12)],"LeftWing3":[((0,1,0),-15)],"RightWing3":[((0,1,0),15)],"LeftLeg1":[("scale",0.05)],"RightLeg1":[("scale",0.05)],"Spine2":[((1,0,0),-8)]}}
def walk(tr, parentM):
    M=parentM@trs(tr)
    nm=tr.m_GameObject.read().m_Name
    for axis,deg in POSES[pose].get(nm,[]):
        p=M[:3,3].copy(); T=np.eye(4); T[:3,3]=p; Ti=np.eye(4); Ti[:3,3]=-p
        R = np.diag([deg,deg,deg,1.0]) if axis=="scale" else rot(axis,deg)  # ("scale", f) shrinks a limb into its joint
        M=T@R@Ti@M
    world[tr.object_reader.path_id]=M
    global smr
    go=tr.m_GameObject.read()
    for c in go.m_Component:
        co=c.component.read()
        if co.object_reader.type.name=="SkinnedMeshRenderer": smr=(co,M)
    for ch in tr.m_Children: walk(ch.read(), M)
for obj in env.objects:
    if obj.type.name=="GameObject":
        go=obj.read()
        if go.m_Name=="animalBirdChickenPrefab":
            for c in go.m_Component:
                co=c.component.read()
                if co.object_reader.type.name=="Transform": walk(co, np.eye(4))
            break
r,rendM=smr
mesh=r.m_Mesh.read()
h=MeshHandler(mesh); h.process()
V=np.array(h.m_Vertices,dtype=float).reshape(-1,3)
UV=np.array(h.m_UV0,dtype=float).reshape(-1,2)
bind=[np.array([[bp.e00,bp.e01,bp.e02,bp.e03],[bp.e10,bp.e11,bp.e12,bp.e13],[bp.e20,bp.e21,bp.e22,bp.e23],[0,0,0,1]]) for bp in mesh.m_BindPose]
bones=[world[b.path_id] for b in r.m_Bones]
skin=[bones[i]@bind[i] for i in range(len(bind))]
out_v=np.zeros_like(V)
Vh=np.c_[V,np.ones(len(V))]
for i,bw in enumerate(h.m_BoneWeights):
    acc=np.zeros(4)
    for w,bi in zip(bw,h.m_BoneIndices[i]):
        if w>0: acc+=w*(skin[bi]@Vh[i])
    out_v[i]=acc[:3]
tris=h.get_triangles()
lo=out_v.min(0); hi=out_v.max(0); print("posed unity bounds", lo.round(3), hi.round(3))
with open(os.path.join(out,f"chicken_{pose}.obj"),"w") as f:
    f.write(f"mtllib chicken.mtl\no chicken_{pose}\nusemtl chickenFeather\n")
    for ux,uy,uz in out_v: f.write(f"v {-ux:.5f} {-uz:.5f} {uy-lo[1]:.5f}\n")
    for u,v in UV: f.write(f"vt {u:.5f} {v:.5f}\n")
    for sub in tris:
        for a,b,c in sub: f.write(f"f {c+1}/{c+1} {b+1}/{b+1} {a+1}/{a+1}\n")
for k,v in r.m_Materials[0].read().m_SavedProperties.m_TexEnvs:
    if k=="_MainTex": v.m_Texture.read().image.save(os.path.join(out,"chickenFeather.png"))
open(os.path.join(out,"chicken.mtl"),"w").write("newmtl chickenFeather\nmap_Kd chickenFeather.png\n")
