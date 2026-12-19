"""Extract original LOD0 skin influences and the two modelling transforms."""
from pathlib import Path
import sys
import numpy as np
import UnityPy
from UnityPy.helpers.MeshHelper import MeshHandler

sys.path.insert(0,str(Path(__file__).resolve().parent))
from extract import ROOT, OUT, walk
from pose import Hunch


def capture():
    env = UnityPy.load(str(ROOT/'mechanic.bundle'))
    root = next(o.read() for o in env.objects
                if o.type.name=='GameObject' and o.peek_name()=='ZMechanic')
    tree = root.m_Component[0].component.read()
    rest, design = {}, {}
    walk(tree, np.eye(4),rest)
    walk(tree, np.eye(4),design,Hunch())
    body = next(o.read() for o in env.objects if o.type.name=='SkinnedMeshRenderer'
                and o.read().m_GameObject.read().m_Name=='LOD0'
                and o.read().m_GameObject.read().m_Component[0].component.path_id in rest)
    h = MeshHandler(body.m_Mesh.read())
    h.process()
    names = [b.read().m_GameObject.read().m_Name if b.path_id else '' for b in body.m_Bones]
    groups = np.zeros((len(h.m_Vertices),len(names)))
    for i,(indices,weights) in enumerate(zip(h.m_BoneIndices,h.m_BoneWeights)):
        for bone,weight in zip(indices,weights):
            groups[i,bone] += weight
    assert np.allclose(groups.sum(axis=1),1,atol=.002)
    assert not groups[:,np.array(names)==''].any()
    basis = np.eye(4)
    basis[:3,:3] = Hunch.basis
    def transforms(world):
        return np.array([basis @ world[b.path_id] @ basis.T if b.path_id else np.eye(4)
                         for b in body.m_Bones])
    bind = transforms(rest)
    posed = transforms(design)
    # Calculate exact vertical offsets introduced by floor placement in extract.py.
    data = {}
    for key,world,mesh in [('rest',rest,'Mechanic'),('pose',design,'Hunched')]:
        from extract import skinned
        raw = skinned(body,world)[0]
        offset = raw[:,2].min()
        assert np.allclose(raw-[0,0,offset],np.load(OUT/(mesh+'.npz'))['Body'])
        data[key+'_floor'] = offset
    np.savez(OUT/'Skin.npz',names=names,weights=groups,bind=bind,design=posed,**data)


if __name__ == '__main__':
    capture()
