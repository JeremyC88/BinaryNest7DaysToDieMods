"""Blender background build. See README for the reference and Glassback passes."""
import bpy
import sys
import math
import numpy as np
from pathlib import Path
from mathutils import Vector

HERE = Path(__file__).resolve().parent
OUT = HERE / 'local'
SECOND = '--glass-v2' in sys.argv
GLASS = '--glass' in sys.argv or SECOND
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.name = 'Glassback-v2' if SECOND else 'Glassback' if GLASS else 'Vanilla'
scene.render.engine = 'CYCLES'
scene.cycles.samples = 8
scene.cycles.use_denoising = True
scene.cycles.max_bounces = 3
prefs = bpy.context.preferences.addons['cycles'].preferences
try:
    prefs.compute_device_type = 'CUDA'
    prefs.refresh_devices()
    for device in prefs.devices:
        device.use = device.type == 'CUDA'
    if any(d.use for d in prefs.devices):
        scene.cycles.device = 'GPU'
except TypeError:
    pass
scene.world = bpy.data.worlds.new('Studio')
scene.world.color = (.32,.36,.41)
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'
scene.render.resolution_percentage = 100
if '--proof' in sys.argv:
    scene.render.resolution_percentage = 55
    scene.cycles.samples = 4
scene.render.image_settings.file_format = 'PNG'
scene.render.resolution_x, scene.render.resolution_y = (2000,1100) if GLASS else (3200,960)
scene.render.filepath = str(OUT / scene.name)
studio = bpy.data.collections.new('Studio')
scene.collection.children.link(studio)


def material(name, color):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color,1)
    bs = m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value = (*color,1)
    return m, bs


def skin(name, hair):
    m, bs = material(name,(.32,.29,.26))
    nodes, link = m.node_tree.nodes, m.node_tree.links.new

    def image(suffix, y):
        tex = nodes.new('ShaderNodeTexImage')
        tex.location = (-880,y)
        tex.image = bpy.data.images.load(str(OUT / (name+suffix+'.png')))
        if suffix:
            tex.image.colorspace_settings.name = 'Non-Color'
        return tex.outputs

    color = image('',350)
    if hair:
        link(color['Alpha'],bs.inputs['Alpha'])
        link(color[0],bs.inputs['Base Color'])
        return m
    channels = nodes.new('ShaderNodeSeparateColor')
    channels.location = (-510,0)
    mask = image('_mask',0)
    mask[0].node.image.alpha_mode = 'CHANNEL_PACKED'
    link(mask[0],channels.inputs[0])
    link(channels.outputs[0],bs.inputs['Roughness'])
    link(channels.outputs[1],bs.inputs['Metallic'])
    ao = nodes.new('ShaderNodeMixRGB')
    ao.location = (-310,380)
    ao.blend_type = 'MULTIPLY'
    ao.inputs[0].default_value = .65
    link(color[0],ao.inputs[1])
    link(channels.outputs[2],ao.inputs[2])
    if GLASS:
        link(ao.outputs[0],bs.inputs['Base Color'])
    else:
        wire = nodes.new('ShaderNodeWireframe')
        wire.inputs['Size'].default_value = .0015
        wire.location = (-700,670)
        grid = nodes.new('ShaderNodeMixRGB')
        grid.location = (-485,670)
        grid.inputs[1].default_value = (.42,.49,.5,1)
        grid.inputs[2].default_value = (.004,.007,.008,1)
        link(wire.outputs[0],grid.inputs[0])
        switch = nodes.new('ShaderNodeMixRGB')
        switch.location = (-270,670)
        link(ao.outputs[0],switch.inputs[1])
        link(grid.outputs[0],switch.inputs[2])
        for frame,value in [(4,0),(5,1)]:
            switch.inputs[0].default_value = value
            switch.inputs[0].keyframe_insert('default_value', frame=frame)
        link(switch.outputs[0],bs.inputs['Base Color'])
    normal = nodes.new('ShaderNodeNormalMap')
    normal.location = (-480,-330)
    link(image('_normal',-340)[0],normal.inputs['Color'])
    link(normal.outputs[0],bs.inputs['Normal'])
    return m


def obj(group, name, data, parent=None):
    ob = bpy.data.objects.new(name,data)
    group.objects.link(ob)
    ob.parent = parent
    return ob


def character(name, x, angle=0):
    group = bpy.data.collections.new(name)
    scene.collection.children.link(group)
    root = obj(group,name,None)
    root.location.x = x
    root.rotation_euler.z = math.radians(angle)
    root.empty_display_size = .08
    data = np.load(OUT / ('Hunched.npz' if SECOND else name+'.npz'))
    body = skin(name,False)
    for part in ('Body','Eyes','Hair'):
        if part not in data:
            continue
        mesh = bpy.data.meshes.new(name+' '+part)
        verts = data[part].copy()
        if name == 'Spider':
            verts[:,1] -= .32
        faces = data[part+'_faces']
        mesh.from_pydata(verts.tolist(),[],faces.tolist())
        mesh.update()
        mesh.uv_layers.new().data.foreach_set('uv',data[part+'_uv'][faces].astype('f').ravel())
        mesh.polygons.foreach_set('use_smooth',np.ones(len(faces),dtype=bool))
        mesh.materials.append(skin(name+'_Hair',True) if part=='Hair' else body)
        obj(group,mesh.name,mesh,root)
        if part == 'Body':
            root['Body triangles'] = len(faces)
            root['Height (m)'] = round(float(verts[:,2].max()),3)
    return root


def aim(ob, target):
    ob.rotation_euler = (Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()


def light(name, pos, watts, size, color):
    data = bpy.data.lights.new(name,'AREA')
    data.energy, data.shape, data.size, data.color = watts, 'DISK', size, color
    ob = obj(studio,name,data)
    ob.location = pos
    aim(ob,(0,0,1))


def camera(name, target, span, elevation):
    cam = obj(studio,name,bpy.data.cameras.new(name))
    cam.data.type = 'ORTHO'
    cam.data.ortho_scale = span
    cam.location = Vector(target) + Vector((0,-10,elevation))
    aim(cam,target)
    return cam


light('Softbox',(-3,-4,5),650,5,(1,.88,.74))
light('Fill',(4,-3,3),370,4,(.77,.87,1))
light('Edge',(0,2,4),620,4,(.83,.92,1))
floor = bpy.data.meshes.new('Floor')
floor.from_pydata([(-100,-100,0),(100,-100,0),(100,100,0),(-100,100,0)],[],[(0,1,2,3)])
floor.materials.append(material('Slate',(.105,.125,.14))[0])
obj(studio,'Floor',floor)
scene.camera = camera('Lineup',(0,0,.88),4.15 if GLASS else 8.15,1.05)
ink = material('Lettering',(.006,.009,.012))[0]


def caption(x, text):
    font = bpy.data.curves.new(text,'FONT')
    font.body = text
    font.align_x = 'CENTER'
    font.size = .065 if GLASS else .062
    font.space_character = 1.12
    label = obj(studio,text,font)
    label.location = (x,-1.27,.008)
    label.rotation_euler = scene.camera.rotation_euler
    font.materials.append(ink)
    label.visible_shadow = False


if SECOND:
    sys.path.insert(0,str(HERE))
    from glassback import build
    build(character,camera,material,obj)
elif GLASS:
    sys.path.insert(0,str(HERE))
    from shell import build
    build(character,caption,camera,material,obj)
else:
    views = [('Front',0),('Three-quarter',-45),('Side',-90),('Rear',180),('Wire',0)]
    scene.frame_end = len(views)
    for frame,(title,angle) in enumerate(views,1):
        scene.timeline_markers.new(title,frame=frame)
    for i,name in enumerate(['Mechanic','Worker','Hazmat','Nurse','Spider']):
        x = (i-2)*1.61
        root = character(name,x)
        caption(x,f"{name.upper()}   /   {root['Body triangles']:,} TRI")
        for frame,(_,angle) in enumerate(views,1):
            root.rotation_euler.z = math.radians(angle)
            root.keyframe_insert('rotation_euler',frame=frame)
            for child in root.children:
                child.show_wire = frame == 5
                child.show_all_edges = True
                child.keyframe_insert('show_wire',frame=frame)
    scene.frame_set(1)

for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        space = area.spaces.active
        space.region_3d.view_perspective = 'CAMERA'
        space.overlay.show_extras = False
        space.overlay.show_floor = False
        space.overlay.show_axis_x = space.overlay.show_axis_y = False
        space.shading.color_type = 'TEXTURE'
        space.shading.light = 'STUDIO'
        if SECOND:
            space.shading.type = 'MATERIAL'
            space.shading.use_scene_lights = True
            space.shading.use_scene_world = True
            space.overlay.show_overlays = False
bpy.ops.file.pack_all()
bpy.context.preferences.filepaths.save_version = 0
proof = '--proof' in sys.argv
if not proof:
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / (scene.name+'.blend')))
for frame in range(1,scene.frame_end+1):
    scene.frame_set(frame)
    scene.render.filepath = str(OUT / (('proof' if proof else scene.name)+str(frame)+'.png'))
    bpy.ops.render.render(write_still=True)
