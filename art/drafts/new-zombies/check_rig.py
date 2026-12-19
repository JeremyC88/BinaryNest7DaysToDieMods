"""Export rig geometry and sparse posed samples for a Unity skinning round trip."""
from pathlib import Path
import bpy
import json
import numpy as np
from mathutils import Vector

OUT = Path(__file__).resolve().parent/'local'
scene = bpy.context.scene
rig = bpy.data.objects['Glassback | Mechanic rig']
bones = [bone.name for bone in rig.data.bones]
objects = sorted((o for o in rig.children if o.type=='MESH'),key=lambda ob: ob.name)


def unity(v):
    return {'x':-v.x,'y':v.z,'z':-v.y}


def export():
    v,indices,weights,faces = [],[],[],[]
    for ob in objects:
        start = len(v)
        for vert in ob.data.vertices:
            pairs = [(bones.index(ob.vertex_groups[g.group].name),g.weight) for g in vert.groups if g.weight>0]
            assert 0<len(pairs)<=4 and abs(sum(w for _,w in pairs)-1)<.001
            pairs.extend([(0,0.)]*(4-len(pairs)))
            v.append(unity(vert.co))
            indices.extend(i for i,_ in pairs)
            weights.extend(w for _,w in pairs)
        for tri in ob.data.loop_triangles:
            faces.extend(start+i for i in reversed(tri.vertices))
    return dict(names=bones,vertices=v,triangles=faces,indices=indices,weights=weights)


def snapshot(frame):
    scene.frame_set(frame)
    deps = bpy.context.evaluated_depsgraph_get()
    hip = rig.pose.bones['Hips'].head.copy()
    result = []
    for ob in objects:
        mesh = ob.evaluated_get(deps).data
        result.extend(unity(v.co-hip) for v in mesh.vertices)
    return dict(frame=frame,points=result)


data = export()
(OUT/'Rig.json').write_text(json.dumps(data,separators=(',',':')))
print(len(bones),'joints',len(data['vertices']),'vertices',len(data['triangles'])//3,'triangles')
for action in bpy.data.actions:
    if not action.name.startswith('Glassback | '):
        continue
    rig.animation_data.action = action
    clip = action.name.split(' | ')[1]
    end = int(action.frame_range[1])-1
    frames = [snapshot(i) for i in [1,1+end//3,1+2*end//3,end]]
    seam = snapshot(end+1)
    delta = max(abs(a[k]-b[k]) for a,b in zip(frames[0]['points'],seam['points']) for k in 'xyz')
    print(clip,'stride',end,'seam (m)',delta,flush=True)
    assert delta<.0001
    (OUT/(clip+'-check.json')).write_text(json.dumps(dict(samples=frames),separators=(',',':')))
