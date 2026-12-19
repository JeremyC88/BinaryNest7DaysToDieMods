"""Rotate the prefab joints before linear blend skinning. Angles in studio axes."""
import numpy as np


class Hunch:
    basis = np.array([[-1,0,0],[0,0,-1],[0,1,0]])

    def __init__(self):
        self.joints = {}
        self.angles = {
            'Spine': (4,0,0), 'Spine1': (8,0,0), 'Spine2': (11,0,0),
            'Spine3': (15,0,-5), 'Neck': (1,0,-21), 'Head': (-21,-6,-37),
            'LeftArm': (-32,32,1), 'RightArm': (-31,-34,-6),
            'LeftForeArm': (-16,5,0), 'RightForeArm': (-18,-3,0),
            'LeftHand': (-4,2,14), 'RightHand': (-5,2,-14),
            'LeftUpLeg': (-14,0,0), 'LeftLeg': (19,0,0), 'LeftFoot': (-5,0,0),
            'RightUpLeg': (-4,0,0), 'RightLeg': (17,0,0), 'RightFoot': (-13,0,0),
        }

        for side,sign in [('Right',-1),('Left',1)]:
            for finger,curl in [('Pinky',29),('Ring',28),('Middle',22),('Index',15)]:
                for segment,amount in enumerate([.68,1,.62],1):
                    self.angles[f'{side}Hand{finger}{segment}'] = (3,sign*curl*amount,0)
            self.angles[side+'HandThumb1'] = (13,0,sign*10)

    def __call__(self, name, mat):
        if name in self.angles:
            x,y,z = np.deg2rad(self.angles[name])
            cx,cy,cz = np.cos([x,y,z])
            sx,sy,sz = np.sin([x,y,z])
            rx = np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
            ry = np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])
            rz = np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
            rotation = rz @ rx @ ry if 'Arm' in name else rz @ ry @ rx
            mat[:3,:3] = self.basis.T @ rotation @ self.basis @ mat[:3,:3]
        if name in self.angles or name == 'Hips':
            self.joints[name] = self.basis @ mat[:3,3]
        return mat

    def landmarks(self, floor):
        return {'joint_'+k: v-[0,0,floor] for k,v in self.joints.items()}
