"""Extract static, skinned preview meshes from an installed game. Keep local."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image
import UnityPy
from UnityPy.helpers.MeshHelper import MeshHandler

OUT = Path(__file__).resolve().parent / "local"
OUT.mkdir(exist_ok=True)
ROOT = Path(sys.argv[1]) / "Data/Addressables/Standalone/zombies_assets_entities/zombies"


def transform(t):
    q, p, s = t.m_LocalRotation, t.m_LocalPosition, t.m_LocalScale
    x, y, z, w = q.x, q.y, q.z, q.w
    mat = np.eye(4)
    mat[:3, :3] = np.array([
        [1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)],
        [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
        [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]) @ np.diag([s.x,s.y,s.z])
    mat[:3, 3] = p.x, p.y, p.z
    return mat


def walk(t, parent, world, pose=None):
    mat = parent @ transform(t)
    if pose:
        mat = pose(t.m_GameObject.read().m_Name, mat)
    world[t.object_reader.path_id] = mat
    for child in t.m_Children:
        walk(child.read(), mat, world, pose)


def skinned(renderer, world):
    mesh = renderer.m_Mesh.read()
    h = MeshHandler(mesh)
    h.process()
    vertices = np.asarray(h.m_Vertices).reshape(-1, 3)
    v = np.column_stack((vertices, np.ones(len(vertices))))
    result = np.zeros_like(v)
    ids, weights = np.array(h.m_BoneIndices), np.array(h.m_BoneWeights)
    if h.m_BoneWeights is None:
        head = next(i for i,b in enumerate(renderer.m_Bones)
                    if b.path_id and 'Head' in b.read().m_GameObject.read().m_Name)
        ids = np.full((len(v),1), head)
        weights = np.ones_like(ids)
    for i, (bone, bp) in enumerate(zip(renderer.m_Bones, mesh.m_BindPose)):
        rows, slots = np.where((ids == i) & (weights > 0))
        if not len(rows):
            continue
        bind = np.array([[getattr(bp, f'e{a}{b}') for b in range(4)] for a in range(4)])
        result[rows] += (v[rows] @ (world[bone.path_id] @ bind).T) * weights[rows, slots, None]
    assert np.allclose(result[:, 3], 1, atol=.002)
    xyz = result[:, [0,2,1]] * [-1,-1,1]
    return xyz, np.array(h.m_UV0).reshape(-1,2), np.vstack(h.get_triangles())[:, ::-1]


def textures(renderer, name):
    material = renderer.m_Materials[0]
    if material.file_id:
        shared = UnityPy.load(str(ROOT / "cocktailwaitress.bundle"))
        material = next(o for o in shared.objects if o.path_id == material.path_id)
    maps = dict(material.read().m_SavedProperties.m_TexEnvs)
    if name.endswith('_Hair'):
        maps['_MainTex'].m_Texture.read().image.save(OUT / f'{name}.png')
        return
    maps['_Albedo'].m_Texture.read().image.save(OUT / f'{name}.png')
    maps['_RMOE'].m_Texture.read().image.save(OUT / f'{name}_mask.png')
    # Unity DXT5nm stores tangent X in alpha and Y in green.
    im = maps['_Normal'].m_Texture.read().image
    im.thumbnail((2048,2048))
    _, g, _, a = np.asarray(im).astype(np.float32).transpose(2,0,1)
    blue = 127.5 * (1 + np.sqrt(np.maximum(0, 1-(a/127.5-1)**2-(g/127.5-1)**2)))
    Image.fromarray(np.stack([a,g,blue],axis=2).astype('uint8')).save(OUT / f'{name}_normal.png')


def extract(name, pose=None, output=None):
    env = UnityPy.load(str(ROOT / (name.lower()+'.bundle')))
    parts = {}
    for o in env.objects:
        if o.type.name != 'SkinnedMeshRenderer':
            continue
        r = o.read()
        label = r.m_Mesh.read().m_Name
        if not (label.endswith('LOD0') or label == 'NormalEye'):
            continue
        root = r.m_GameObject.read().m_Component[0].component.read()
        while root.m_Father.path_id:
            root = root.m_Father.read()
        if root.m_GameObject.read().m_Name != 'Z'+name:
            continue
        world = {}
        walk(root, np.eye(4), world, pose)
        part = 'Hair' if 'Hair' in label else 'Eyes' if label == 'NormalEye' else 'Body'
        parts[part] = skinned(r, world)
        if part != 'Eyes' and not pose:
            textures(r, name + ('_Hair' if part == 'Hair' else ''))
    body = parts['Body'][0]
    print(name, body.min(0).round(3), body.max(0).round(3), flush=True)
    data = {}
    for part, (v, uv, faces) in parts.items():
        data[part] = v - [0,0,body[:,2].min()]
        data[part+'_uv'] = uv
        data[part+'_faces'] = faces
    if pose:
        data.update(pose.landmarks(body[:,2].min()))
    np.savez(OUT / ((output or name)+'.npz'), **data)


if __name__ == '__main__':
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    from pose import Hunch
    for zombie in ['Worker','Mechanic','Hazmat','Nurse','Spider']:
        extract(zombie)
    extract('Mechanic', Hunch(), 'Hunched')
