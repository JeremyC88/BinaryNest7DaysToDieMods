"""Build the Glassback armature on top of the local v2 scene in Blender."""
import sys
import math
from pathlib import Path
import bpy
import numpy as np
from mathutils import Matrix, Vector

sys.path.insert(0,str(Path(__file__).resolve().parent))
from motion import OUT, read, world, bend

SKIN = np.load(OUT/'Skin.npz')
BONES = list(SKIN['names'])
WEIGHTS = SKIN['weights']
REST = np.load(OUT/'Mechanic.npz')
CLIPS = ['walkForward','walkForwardB','walkForwardA','walkForwardC']
NAMES,PARENTS,BIND,_ = read(CLIPS[0])
DESIGN = SKIN['design'] @ np.linalg.inv(SKIN['bind'])
for name,m in zip(BONES,SKIN['bind']):
    if name:
        assert np.allclose(m,BIND[NAMES.index(name)],atol=1e-5),name


def skeleton(group):
    arm = bpy.data.armatures.new('ZMechanic')
    rig = bpy.data.objects.new('Glassback | Mechanic rig',arm)
    group.objects.link(rig)
    arm.display_type = 'STICK'
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    for i,name in enumerate(NAMES):
        bone = arm.edit_bones.new(name)
        bone.head = BIND[i,:3,3]
        if PARENTS[i]>=0:
            bone.parent = arm.edit_bones[NAMES[PARENTS[i]]]
        kids = [j for j,p in enumerate(PARENTS) if p==i and 'Gore' not in NAMES[j]]
        if name in ('Hips','Spine3'):
            kids = [NAMES.index('Spine' if name=='Hips' else 'Neck')]
        tail = Vector(BIND[kids[0],:3,3]) if kids else bone.head+Vector((0,0,.026))
        bone.tail = tail if (tail-bone.head).length>.004 else bone.head+Vector((0,0,.018))
        bone.use_deform = name in BONES
    bpy.ops.object.mode_set(mode='OBJECT')
    return rig


def sleeve_weights(pos,side):
    joints = SKIN['design']
    def joint(b):
        return joints[BONES.index(side+b),:3,3]
    elbow = joint('ForeArm')
    axis = joint('Hand')-joint('Arm')
    s = (pos-elbow) @ (axis/np.linalg.norm(axis))
    # Blend twist joints continuously through the gathered sleeve.
    knots = [-.21,-.096,.051,.202,.279]
    values = np.eye(len(knots))
    weights = np.zeros((len(pos),len(BONES)))
    for k,bone in enumerate(['Arm','ArmRoll','ForeArm','ForeArmRoll','Hand']):
        weights[:,BONES.index(side+bone)] = np.interp(s,knots,values[k])
    return weights


def bind_piece(ob,rig):
    count = len(ob.data.vertices)
    p = np.array([v.co[:] for v in ob.data.vertices])+np.array(ob.location)
    p[:,2] += SKIN['pose_floor']
    if ob.name.startswith('Mechanic '):
        part = ob.name.split()[-1]
        rest = REST[part].copy()
        rest[:,2] += SKIN['rest_floor']
        w = np.zeros((count,len(BONES)))
        if part=='Body':
            w = WEIGHTS
        else:
            w[:,BONES.index('Head')] = 1
    else:
        if 'sleeve' in ob.name.lower():
            side = 'Right' if p[:,0].mean()<0 else 'Left'
            w = sleeve_weights(p,side)
            if 'tear' in ob.name:
                w[:] = w.mean(0)
        else:
            # One blend per rigid plate, sampled at the embedded root.
            root = np.array(ob.location) if ob.location.length>.1 else p.mean(0)
            z = root[2]
            w = np.zeros((count,len(BONES)))
            for j,bone in enumerate(['Spine','Spine1','Spine2','Spine3']):
                w[:,BONES.index(bone)] = np.interp(z,[1.02,1.116,1.204,1.31],np.eye(4)[j])
            # Share the outer mantle with the clavicle. Fan the trailing
            # edges away from the backswing while keeping the roots embedded.
            side = 'Left' if root[0]>0 else 'Right'
            outer = np.clip((abs(root[0])-.103)/.085,0.,1.)
            shoulder = .54*outer*np.clip((z-1.23)/.17,0.,1.)
            w *= 1-shoulder
            w[:,BONES.index(side+'Shoulder')] = shoulder
            if ob.location.length>.1:
                depth = np.clip((root[2]+SKIN['pose_floor']-p[:,2])/.17,0.,1.)
                p[:,1] += .066*outer*depth
        skin = (w @ DESIGN.reshape(len(BONES),16)).reshape(-1,4,4)
        rest = (np.linalg.inv(skin) @ np.c_[p,np.ones(count)][:,:,None])[:,:3,0]
    assert np.allclose(w.sum(1),1,atol=.001)
    ob.parent = rig
    ob.matrix_parent_inverse.identity()
    ob.matrix_basis = Matrix.Identity(4)
    ob.data.vertices.foreach_set('co',rest.astype('f').ravel())
    ob.data.update()
    for j in np.flatnonzero(w.max(0)>0):
        group = ob.vertex_groups.new(name=BONES[j])
        for i in np.flatnonzero(w[:,j]>0):
            group.add([int(i)],float(w[i,j]),'REPLACE')
    mod = ob.modifiers.new('Mechanic deformation','ARMATURE')
    mod.object = rig


def ground(matrices):
    # Re-seat the boots using the actual skinned sole, retaining the leg motion.
    select = REST['Body'][:,2]<.16
    v = REST['Body'][select]+[0,0,SKIN['rest_floor']]
    h = np.c_[v,np.ones(len(v))]
    height = np.zeros((len(matrices),len(v)))
    for j in np.flatnonzero(WEIGHTS[select].max(0)>0):
        i = NAMES.index(BONES[j])
        height += ((matrices[:,i,2,:] @ np.linalg.inv(BIND[i])) @ h.T)*WEIGHTS[select,j]
    matrices[:,:,2,3] -= height.min(1)[:,None]


def animate(rig,name,frames):
    matrices = world(frames,PARENTS)
    ground(matrices)
    assert np.max(np.abs(matrices[0]-matrices[-1]))<.0002
    # Correct for Blender's Y-along-bone basis without altering Unity's joint axes.
    edit = np.array([rig.data.bones[n].matrix_local[:] for n in NAMES])
    pose = matrices @ np.linalg.inv(BIND) @ edit
    action = bpy.data.actions.new(name)
    action.use_fake_user = True
    rig.animation_data_create()
    rig.animation_data.action = action
    for i,n in enumerate(NAMES):
        p = PARENTS[i]
        basis = np.linalg.inv(edit[i]) @ pose[:,i] if p<0 else (
            np.linalg.inv(edit[i]) @ edit[p] @ np.linalg.inv(pose[:,p]) @ pose[:,i])
        bone = rig.pose.bones[n]
        prev = None
        for frame,mat in enumerate(basis,1):
            q = Matrix(mat).to_quaternion()
            if prev is not None and prev.dot(q)<0:
                q.negate()
            bone.rotation_quaternion = q
            bone.location = mat[:3,3]
            bone.keyframe_insert('rotation_quaternion',frame=frame,group=n)
            bone.keyframe_insert('location',frame=frame,group=n)
            prev = q
    print(name,len(frames)-1,'frames',flush=True)
    return action


def build():
    scene = bpy.context.scene
    scene.name = 'Glassback | motion'
    scene.timeline_markers.clear()
    root = bpy.data.objects['Glassback']
    root.animation_data_clear()
    root.rotation_euler.z = 0
    group = bpy.data.collections.new('Glassback | character')
    scene.collection.children.link(group)
    rig = skeleton(group)
    for label in ('01 / Glassback in workwear','02 / Trinitite growth'):
        col = bpy.data.collections[label]
        group.children.link(col)
        scene.collection.children.unlink(col)
        for ob in list(col.objects):
            if ob.type=='MESH':
                bind_piece(ob,rig)
    bpy.data.objects.remove(root,do_unlink=True)
    actions = {}
    for clip in CLIPS:
        names,parents,_,frames = read(clip)
        assert names==NAMES and parents==PARENTS
        for key,data in [('Vanilla',frames),('Glassback',bend(names,parents,frames))]:
            actions[key,clip] = animate(rig,key+' | '+clip,data)
    rig.animation_data.action = actions['Glassback',CLIPS[0]]
    scene.frame_start = 1
    scene.frame_end = int(rig.animation_data.action.frame_range[1])-1
    scene.render.fps = 30
    scene.frame_set(1)
    rig['Motion source'] = 'ZMechanic / vanilla zombie.bundle / 30 fps'
    rig['Posture'] = 'Switch between Glassback and Vanilla actions in the Action Editor'
    # Keep one editable character and use a linked second view for the preview.
    other = bpy.data.objects.new('Rear view | linked instance',None)
    bpy.data.collections['Studio'].objects.link(other)
    other.instance_type = 'COLLECTION'
    other.instance_collection = group
    rig.location.x = -.72
    rig.rotation_euler.z = math.radians(42)
    other.rotation_euler.z = math.radians(142-42)
    other.location = Vector((.72,0,0))-other.rotation_euler.to_matrix() @ rig.location
    cam = scene.camera = bpy.data.objects['Lineup']
    cam.data.ortho_scale = 3.05
    cam.location = (0,-10,1.96)
    cam.rotation_euler = (Vector((0,0,.89))-cam.location).to_track_quat('-Z','Y').to_euler()
    scene.render.resolution_x = 1024
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.use_persistent_data = True
    scene.cycles.samples = 4
    scene.cycles.use_denoising = True
    scene.cycles.device = 'GPU'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    try:
        prefs.compute_device_type = 'CUDA'
        prefs.refresh_devices()
        for d in prefs.devices:
            d.use = d.type=='CUDA'
        if not any(d.use for d in prefs.devices):
            scene.cycles.device = 'CPU'
    except TypeError:
        scene.cycles.device = 'CPU'
    scene.render.filepath = str(OUT/'frames'/'walk-')
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Glassback-rig.blend'))
    if '--test' in sys.argv:
        scene.render.resolution_percentage = 65
        for f in (1,28,63):
            scene.frame_set(f)
            scene.render.filepath = str(OUT/f'test-{f}.png')
            bpy.ops.render.render(write_still=True)
    if '--render' in sys.argv:
        bpy.ops.render.render(animation=True)


build()
