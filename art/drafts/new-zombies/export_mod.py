"""Export just the procedural accessories plus a two-bit workwear dye mask."""
import gzip
from pathlib import Path
import struct
import bpy
import numpy as np
from mathutils import Matrix

HERE = Path(__file__).resolve().parent
DEST = HERE.parents[2]/'src/BinaryNest.NewZombies/glassback.gz'
DEST.parent.mkdir(exist_ok=True)
rig = bpy.data.objects['Glassback | Mechanic rig']
flip = Matrix(((-1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1)))
pieces = [ob for ob in rig.children if ob.type=='MESH' and
          (ob.users_collection[0].name=='02 / Trinitite growth' or 'gathered sleeve' in ob.name)]
assert len(pieces)==58 and all('Mechanic' not in ob.name for ob in pieces)
bones = sorted({g.name for ob in pieces for g in ob.vertex_groups})
palette = sorted({m for ob in pieces for m in ob.data.materials},key=lambda m:m.name)
assert len(palette)<=16


def mask():
    # Project the two authored fabric zones into UV space. No vanilla pixels
    # or body mesh are copied. Colour is reconstructed from game data at spawn.
    mesh = bpy.data.objects['Mechanic Body'].data
    uv = mesh.uv_layers.active.data
    heights = mesh.attributes['Cut height'].data
    dye = np.zeros((512,512),dtype=np.uint8)
    for tri in mesh.loop_triangles:
        if tri.material_index != 1:
            continue
        coords = np.array([uv[i].uv[:] for i in tri.loops])*512-.5
        a,b,c = coords
        edges = np.column_stack((b-a,c-a))
        if abs(np.linalg.det(edges))<1e-7:
            continue
        x,y = np.maximum(0,np.floor(coords.min(0)).astype(int))
        X,Y = np.minimum(512,np.ceil(coords.max(0)).astype(int)+1)
        yy,xx = np.mgrid[y:Y,x:X]
        s,t = np.linalg.inv(edges) @ np.vstack((xx.ravel()-a[0],yy.ravel()-a[1]))
        inside = (s>=0)&(t>=0)&(s+t<=1)
        h,k,l = [heights[i].value for i in tri.vertices]
        z = h+(k-h)*s+(l-h)*t
        dye[yy.ravel()[inside],xx.ravel()[inside]] = 1+(abs(z[inside]-.324)<.031).astype('u1')
    # One texel of seam bleed.
    border = np.maximum.reduce([np.roll(dye,d,axis=i) for i in (0,1) for d in (-1,1)])
    return np.where(dye,dye,border).tobytes()


vertices,triangles = [],[]
for ob in sorted(pieces,key=lambda o:o.name):
    mesh = ob.data
    lookup = {}
    plate_uv = None
    if ob.name.startswith(('Vertebral plate','Scapula','Impact rosette')):
        # Use a single local plane per plate. A folded per-triangle mapping
        # stretches fracture lines whenever adjacent corners straddle a fold.
        points = np.array([vertex.co[:] for vertex in mesh.vertices])
        points -= points.mean(axis=0)
        _,_,axes = np.linalg.svd(points,full_matrices=False)
        planar = points @ axes[:2].T
        plate_uv = .05+.9*(planar-planar.min(axis=0))/np.ptp(planar,axis=0)
    for tri in mesh.loop_triangles:
        mat = mesh.materials[tri.material_index]
        slot = palette.index(mat)
        axis = int(np.argmax(np.abs(tri.normal)))
        for loop in reversed(tri.loops):
            corner = mesh.loops[loop]
            v = mesh.vertices[corner.vertex_index]
            n = mesh.corner_normals[loop].vector
            key = (v.index,tuple(n),slot,axis)
            if key not in lookup:
                lookup[key] = len(vertices)
                weights = sorted([(g.weight,bones.index(ob.vertex_groups[g.group].name))
                                  for g in v.groups if g.weight>0],reverse=True)
                assert 1<=len(weights)<=4 and abs(sum(w for w,_ in weights)-1)<.001
                weights.extend([(0.,0)]*(4-len(weights)))
                # Each material uses a quarter-atlas tile. Fold coordinates
                # at the tile boundaries to avoid UV wrapping into other tiles.
                u,vv = [c for j,c in enumerate(v.co) if j!=axis]
                def tile(x):
                    return .04+.92*abs((x*4)%2-1)
                s,t = plate_uv[v.index] if plate_uv is not None else (tile(u),tile(vv))
                uv = ((slot%4+s)*.25,(slot//4+t)*.25)
                vertices.append(struct.pack('<8f4B4f',*(flip @ v.co),*(flip.to_3x3() @ n),
                                            *uv,*[i for w,i in weights],*[w for w,i in weights]))
            triangles.append(lookup[key])
assert len(vertices)<65535
with gzip.open(DEST,'wb') as stream:
    stream.write(b'GB01')
    stream.write(bytes([len(bones),len(palette)]))
    for name in bones:
        txt = name.encode('ascii')
        # The orientation of Blender's edit bones differs from the Unity joint axes.
        with np.load(HERE/'local/Skin.npz') as skin:
            joint = Matrix(skin['bind'][list(skin['names']).index(name)])
        bind = (flip @ joint @ flip.transposed()).inverted()
        stream.write(bytes([len(txt)])+txt+struct.pack('<16f',*[v for row in bind for v in row]))
    for mat in palette:
        color = mat.diffuse_color[:3]
        glass = mat.name.startswith('Trinitite')
        gain = .44 if glass and 'break' not in mat.name else .7
        stream.write(struct.pack('<4f',*[gain*c for c in color],.57 if glass else .21))
    stream.write(struct.pack('<ii',len(vertices),len(triangles)))
    stream.write(b''.join(vertices))
    stream.write(np.asarray(triangles,dtype='<u2').tobytes())
    stream.write(mask())
print('Glassback',len(vertices),'vertices',len(triangles)//3,'triangles',bones,len(palette),DEST.stat().st_size)
