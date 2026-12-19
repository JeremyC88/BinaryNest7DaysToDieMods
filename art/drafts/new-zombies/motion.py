"""Unity local samples -> right-handed, Z-up Blender bone transforms in metres."""
import json
from pathlib import Path
import numpy as np
from pose import Hunch

OUT = Path(__file__).resolve().parent/'local'


def matrices(sample):
    x,y,z,w = np.array([[q[c] for c in 'xyzw'] for q in sample['rotations']]).T
    m = np.tile(np.eye(4),(len(x),1,1))
    m[:,:3,:3] = np.array([
        [1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)],
        [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
        [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]).transpose(2,0,1)
    m[:,:3,3] = [[p[c] for c in 'xyz'] for p in sample['positions']]
    basis = np.eye(4)
    basis[:3,:3] = Hunch.basis
    return basis @ m @ basis.T


def world(local,parents):
    result = local.copy()
    for i,p in enumerate(parents):
        if p>=0:
            result[...,i,:,:] = result[...,p,:,:] @ local[...,i,:,:]
    return result


def read(name):
    data = json.loads((OUT/(name+'.json')).read_text())
    names,parents = data['bones'],data['parents']
    rest = world(matrices(data['rest']),parents)
    frames = np.stack([matrices(sample) for sample in data['frames']])
    return names,parents,rest,frames


def flex(x):
    a = np.broadcast_to(np.eye(4),(len(x),4,4)).copy()
    a[:,1,1] = a[:,2,2] = np.cos(x)
    a[:,1,2],a[:,2,1] = -np.sin(x),np.sin(x)
    return a


def bend(names,parents,local,strength=1.):
    """Keep the original sway. Add less curvature on deeply bent steps."""
    at = names.index
    result = local.copy()
    original = world(local,parents)
    d = original[:,at('Neck'),:3,3] - original[:,at('Hips'),:3,3]
    lean = np.arctan2(-d[:,1],d[:,2])
    delta = np.clip(np.deg2rad(22)-.74*lean,0,np.deg2rad(39))*strength
    # Apply around the studio lateral axis, converted to each parent space.
    for bone,amount in [('Spine',.22),('Spine1',.29),('Spine2',.41),('Spine3',.48),
                        ('Neck',-.28),('Head',-.34),('LeftArm',-.88),('RightArm',-.88)]:
        i = at(bone)
        parent = original[:,parents[i],:3,:3]
        offset = parent.transpose(0,2,1) @ flex(amount*delta)[:,:3,:3] @ parent
        result[:,i,:3,:3] = offset @ local[:,i,:3,:3]
    return result
