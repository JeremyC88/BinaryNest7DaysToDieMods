# Extract the vanilla chicken coop prefab (all mod parts) as OBJ in Blender coordinates, for layout previews.
# Usage: uv run --with UnityPy --with numpy python -I extract_coop.py <game>/Data/Addressables/Standalone/automatic_assets_entities/crafting.bundle ChickenCoopPrefab vanilla/coop
# Objects are named <mod part>__<mesh>: Base, 0 (sign), 1 (nesting box), 2 (lamp), 3 (chicken run). Props from other bundles are skipped.
# Output is vanilla game content: it stays out of git (see .gitignore).
import sys, os, UnityPy, numpy as np
bundle, root_name, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
env = UnityPy.load(bundle)
def quat(q):
    x,y,z,w = q.x,q.y,q.z,q.w
    return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def trs(t):
    m = np.eye(4); p=t.m_LocalPosition; s=t.m_LocalScale
    m[:3,:3] = quat(t.m_LocalRotation) @ np.diag([s.x,s.y,s.z]); m[:3,3]=[p.x,p.y,p.z]; return m
texdone = {}
def tex_for(mat):
    try:
        for k,v in mat.m_SavedProperties.m_TexEnvs:
            if k in ("_MainTex","_BaseColorMap","_Albedo") and v.m_Texture.path_id:
                t = v.m_Texture.read(); fn = t.m_Name+".png"
                if fn not in texdone:
                    t.image.save(os.path.join(out,fn)); texdone[fn]=1
                return fn
    except Exception as e: print("tex fail", e)
    return None
mtl = open(os.path.join(out,"model.mtl"),"w")
mtlnames=set()
lines=[]; vcount=[0]; tcount=[0]
def export_mesh(name, group, mesh, mats, M):
    txt = mesh.export()
    vs=[]; vts=[]; faces=[]; cur=None; sub=-1
    for ln in txt.splitlines():
        if ln.startswith("v "):
            _,x,y,z = ln.split(); vs.append((-float(x),float(y),float(z)))
        elif ln.startswith("vt "):
            p=ln.split(); vts.append((float(p[1]),float(p[2])))
        elif ln.startswith("g ") or ln.startswith("usemtl"):
            if ln.startswith("g "): sub+=1
        elif ln.startswith("f "):
            faces.append((sub, [tuple(int(a) for a in c.split("/")[:2]) for c in ln.split()[1:]]))
    V = np.array(vs); V = (M[:3,:3] @ V.T).T + M[:3,3]
    lines.append(f"o {group}__{name}")
    for ux,uy,uz in V: lines.append(f"v {-ux:.5f} {-uz:.5f} {uy:.5f}")
    for u,v in vts: lines.append(f"vt {u:.5f} {v:.5f}")
    last=None
    for s,f in faces:
        si = min(max(s,0), len(mats)-1)
        mn = None
        if si >= 0 and mats[si].path_id:
            try: m = mats[si].read()
            except FileNotFoundError: m = None
            mn = m.m_Name.replace(" ","_") if m else "external"
            if mn not in mtlnames:
                mtlnames.add(mn); tf = tex_for(m) if m else None
                mtl.write(f"newmtl {mn}\nKd 0.7 0.7 0.7\n" + (f"map_Kd {tf}\n" if tf else "") + "\n")
        if mn and mn!=last: lines.append(f"usemtl {mn}"); last=mn
        lines.append("f " + " ".join(f"{a+vcount[0]}/{(b+tcount[0]) if vts else ''}".rstrip("/") for a,b in f))
    vcount[0]+=len(vs); tcount[0]+=len(vts)
    lo=V.min(0); hi=V.max(0)
    print(f"{group}/{name}: unity min={lo.round(3)} max={hi.round(3)}")
def walk(go, parentM, group, depth):
    tr=None; mf=None; mr=None; smr=None
    for c in go.m_Component:
        co=c.component.read(); t=co.object_reader.type.name
        if t=="Transform": tr=co
        elif t=="MeshFilter": mf=co
        elif t=="MeshRenderer": mr=co
        elif t=="SkinnedMeshRenderer": smr=co
    M = parentM @ trs(tr)
    if depth==1: group=go.m_Name
    skip = ("LOD1" in go.m_Name) or ("LOD2" in go.m_Name) or go.m_Name in ("LOD1","LOD2")
    if not skip:
        try:
            if mf and mr and mf.m_Mesh.path_id: export_mesh(go.m_Name, group, mf.m_Mesh.read(), mr.m_Materials, M)
        except FileNotFoundError as e: print("SKIP external", group, go.m_Name)
        if smr and smr.m_Mesh.path_id: export_mesh(go.m_Name, group, smr.m_Mesh.read(), smr.m_Materials, M)
    for ch in tr.m_Children: walk(ch.read().m_GameObject.read(), M, group, depth+1)
for obj in env.objects:
    if obj.type.name=="GameObject":
        go=obj.read()
        if go.m_Name==root_name:
            walk(go, np.eye(4), "root", 0); break
mtl.close()
open(os.path.join(out,"model.obj"),"w").write("mtllib model.mtl\n"+"\n".join(lines))
