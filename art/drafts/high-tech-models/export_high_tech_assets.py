"""Bake the approved High Tech models to metre-scale FBX files and Unity PBR texture sets.

Run from the repo root, with the model file open:
  blender -b art/drafts/high-tech-models/high-tech-models.blend --python art/drafts/high-tech-models/export_high_tech_assets.py -- unity/BinaryNestModAssets/Assets/HighTech/Source [names...]

For each asset it writes <name>.fbx, <name>_BaseColor.png, <name>_Metallic.png (metallic in R,
smoothness in A), <name>_Normal.png and <name>_Emission.png, plus <name>.json with the glow
strength and anchor points. HighTechBundleBuilder.cs turns them into prefabs.

Stencil lettering (text objects) is left out: it doubles the triangle count. It should be baked
into the base colour and normal maps when the models are finished.
"""

import json
import subprocess
import sys
from pathlib import Path

import bmesh
import bpy
import numpy as np
from mathutils import Vector

BLEND = bpy.data.filepath

# Texture size per asset. Everything not listed uses 512.
SIZES = {'prototypeBench': 2048, 'oreTrinititeBoulder': 1024}
for _name in ('gunBowT4TorsionBow', 'gunBowT4VolleyCrossbow', 'gunHandgunT4CoilPistol', 'gunHandgunT4FlechetteSMG',
              'gunMGT4SpoolGun', 'gunMGT4BurstCarbine', 'gunRifleT4Judgement', 'gunRifleT4Farsight',
              'gunShotgunT4Scorcher', 'gunShotgunT4FBITacticalShotgun', 'gunExplosivesT4Hailstorm',
              'gunExplosivesT4Tankbuster', 'meleeWpnClubT4Skullbreaker', 'meleeWpnClubT4GyroBat',
              'meleeWpnSledgeT4SeismicHammer', 'meleeWpnSledgeT4RocketHammer', 'meleeWpnSpearT4RailLance',
              'meleeWpnSpearT4StasisPike', 'meleeWpnKnucklesT4HydraulicGauntlets',
              'meleeWpnKnucklesT4ReactiveGauntlets', 'meleeWpnBatonT4ArcBaton', 'meleeWpnBatonT4OverloadRod',
              'meleeWpnBladeT4PowerScythe', 'meleeWpnBladeT4LaserSword'):
    SIZES[_name] = 1024
# The tops of these fill a lot of the screen in first person.
for _name in ('gunHandgunT4FlechetteSMG', 'gunMGT4SpoolGun', 'gunRifleT4Judgement'):
    SIZES[_name] = 2048

# Guns get muzzle markers at the front face of the barrel. A gun listed here gets two, one each side.
TWIN_MUZZLES = set()


def use_gpu(scene):
    """Bake on the GPU when there is one: it's several times faster than the CPU."""
    scene.cycles.device = 'CPU'
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences
        for kind in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI'):
            try:
                prefs.compute_device_type = kind
            except TypeError:
                continue
            prefs.get_devices()
            gpus = [d for d in prefs.devices if d.type == kind]
            if gpus:
                for device in prefs.devices:
                    device.use = device.type == kind
                scene.cycles.device = 'GPU'
                return
    except Exception as error:  # fall back to the CPU
        print('GPU setup failed:', error)


def library_assets():
    scene = bpy.data.scenes['Asset library']
    return [c.name for c in scene.collection.children if c.name != 'Boolean cutters']


def isolate(scene, name):
    """Leave only this asset in the view layer, so the AO and bevel bakes see no other models."""
    for layer in scene.view_layers[0].layer_collection.children:
        layer.exclude = layer.name not in (name, 'Boolean cutters')
    for obj in bpy.data.collections['Boolean cutters'].objects:
        if obj:
            obj.hide_render = True


def combine_mesh(collection, name):
    models = [obj for obj in collection.all_objects
              if obj.type in {'MESH', 'CURVE'} and not obj.hide_render and obj.visible_get()
              and not obj.name.startswith('Lens glass')]  # the bundle builder makes its own see-through glass
    bpy.ops.object.select_all(action='DESELECT')
    for obj in models:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = models[0]
    bpy.ops.object.convert(target='MESH')
    for obj in bpy.context.selected_objects:
        # Store each part's local coordinates so its procedural grain survives the join.
        positions = obj.data.attributes.new('BakePartPosition', 'FLOAT_VECTOR', 'POINT')
        for vertex, position in zip(obj.data.vertices, positions.data):
            position.vector = vertex.co
    bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    if len(bpy.context.selected_objects) > 1:
        bpy.ops.object.join()
    model = bpy.context.object
    model.name = name
    model.data.name = name
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=.006)
    bpy.ops.uv.pack_islands(rotate=True, margin_method='FRACTION', margin=.004)
    bpy.ops.object.mode_set(mode='OBJECT')
    triangulate(model)
    return model


def triangulate(model):
    """Split every face into triangles, keeping its shading.

    Cut-outs leave large faces with many corners. Unity splits those itself, and gets some wrong: it
    covers holes or drops whole faces. Splitting them here leaves it nothing to guess."""
    data = model.data
    # New corners copy the attributes of the corner they came from, so this carries the normals across.
    normals = np.empty(len(data.loops) * 3, dtype=np.float32)
    data.corner_normals.foreach_get('vector', normals)
    data.attributes.new('ExportNormal', 'FLOAT_VECTOR', 'CORNER').data.foreach_set('vector', normals)
    bm = bmesh.new()
    bm.from_mesh(data)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.to_mesh(data)
    bm.free()
    normals = np.empty(len(data.loops) * 3, dtype=np.float32)
    data.attributes['ExportNormal'].data.foreach_get('vector', normals)
    data.normals_split_custom_set(normals.reshape(-1, 3).tolist())
    data.attributes.remove(data.attributes['ExportNormal'])


def keep_part_coordinates(material):
    tree = material.node_tree
    if tree.nodes.get('Bake local placement'):
        return
    placement = tree.nodes.new('ShaderNodeAttribute')
    placement.name = 'Bake local placement'
    placement.attribute_name = 'BakePartPosition'
    for coords in [node for node in tree.nodes if node.type == 'TEX_COORD']:
        for link in list(coords.outputs['Object'].links):
            tree.links.new(placement.outputs['Vector'], link.to_socket)


def set_bake_targets(materials, image):
    for material in materials:
        nodes = material.node_tree.nodes
        target = nodes.get('Bake output') or nodes.new('ShaderNodeTexImage')
        target.name = 'Bake output'
        target.image = image
        nodes.active = target


def use_emission(material, properties):
    """Route base colour or metallic/roughness through an Emission shader, so an EMIT bake captures it."""
    tree = material.node_tree
    shader = tree.nodes.get('Principled BSDF')
    surface = next(node for node in tree.nodes if node.type == 'OUTPUT_MATERIAL' and node.is_active_output).inputs['Surface']
    original = surface.links[0].from_socket if surface.links else None
    emission = tree.nodes.new('ShaderNodeEmission')
    tree.links.new(emission.outputs[0], surface)
    temporary = [emission]

    def copy_input(source, target):
        if source.is_linked:
            tree.links.new(source.links[0].from_socket, target)
        else:
            target.default_value = source.default_value

    if not shader:
        emission.inputs['Color'].default_value = (.5, .5, .5, 1) if properties == 'base' else (0, .6, 0, 1)
    elif properties == 'base':
        copy_input(shader.inputs['Base Color'], emission.inputs['Color'])
    else:
        channels = tree.nodes.new('ShaderNodeCombineColor')
        temporary.append(channels)
        copy_input(shader.inputs['Metallic'], channels.inputs['Red'])
        copy_input(shader.inputs['Roughness'], channels.inputs['Green'])
        tree.links.new(channels.outputs[0], emission.inputs['Color'])
    return tree, original, surface, temporary


def bake(materials, directory, name, size, kind, bake_type):
    """Bake one map. Returns the glow strength for the emission map, else None."""
    image = bpy.data.images.new(name, width=size, height=size, alpha=True, float_buffer=kind == 'emission')
    if kind not in ('base', 'emission'):
        image.colorspace_settings.name = 'Non-Color'
    set_bake_targets(materials, image)
    changes = [use_emission(material, kind) for material in materials] if kind in ('base', 'metallic') else []
    try:
        bpy.ops.object.bake(type=bake_type, margin=5 if size >= 1024 else 3, margin_type='EXTEND')
    finally:
        for tree, original, surface, temporary in changes:
            if original:
                tree.links.new(original, surface)
            for node in temporary:
                tree.nodes.remove(node)

    strength = None
    pixels = np.empty((size * size, 4), dtype=np.float32)
    image.pixels.foreach_get(pixels.ravel())
    if kind == 'metallic':
        # Unity expects metallic in R and smoothness (1 - roughness) in A.
        pixels[:, 3] = 1 - pixels[:, 1]
        pixels[:, 1:3] = 0
    elif kind == 'emission':
        # Store the glow colour at full range, and its strength separately for the material.
        strength = float(pixels[:, :3].max())
        if strength > 0:
            pixels[:, :3] /= strength
        pixels[:, 3] = 1
    image.pixels.foreach_set(pixels.ravel())
    if kind == 'emission':
        saved = bpy.data.images.new(name + ' 8-bit', width=size, height=size, alpha=True)
        saved.pixels.foreach_set(pixels.ravel())
        bpy.data.images.remove(image)
        image = saved
    image.filepath_raw = str(directory / (name + '.png'))
    image.file_format = 'PNG'
    image.save()
    for material in materials:
        material.node_tree.nodes['Bake output'].image = None
    bpy.data.images.remove(image)
    return strength


def muzzles(model, name):
    """Find the centre of the barrel's front face (+X end), in Blender coordinates."""
    vertices = np.empty(len(model.data.vertices) * 3, dtype=np.float32)
    model.data.vertices.foreach_get('co', vertices)
    vertices = vertices.reshape(-1, 3)
    front = vertices[vertices[:, 0] > vertices[:, 0].max() - .012]
    if name in TWIN_MUZZLES:
        left, right = front[front[:, 1] >= 0], front[front[:, 1] < 0]
        return {'Muzzle_L': left.mean(axis=0).tolist(), 'Muzzle_R': right.mean(axis=0).tolist(),
                'Muzzle': front.mean(axis=0).tolist()}
    return {'Muzzle': front.mean(axis=0).tolist()}


def export_asset(directory, name):
    scene = bpy.data.scenes['Asset library']
    bpy.context.window.scene = scene
    isolate(scene, name)
    scene.render.engine = 'CYCLES'
    # Edge wear (Bevel) and corner grime (AO) are sampled, so bake enough samples to avoid speckle.
    scene.cycles.samples = 64
    use_gpu(scene)
    scene.render.bake.normal_space = 'TANGENT'
    collection = bpy.data.collections[name]
    # Blender adds .001 and so on when two models use the same anchor name.
    anchors = {obj.name.split('.')[0]: list(obj.matrix_world.translation) for obj in collection.all_objects if obj.type == 'EMPTY'}

    model = combine_mesh(collection, name)
    size = SIZES.get(name, 512)
    materials = [m for m in dict.fromkeys(model.data.materials) if m and m.use_nodes]
    for material in materials:
        keep_part_coordinates(material)
    bake(materials, directory, name + '_BaseColor', size, 'base', 'EMIT')
    bake(materials, directory, name + '_Metallic', size, 'metallic', 'EMIT')
    bake(materials, directory, name + '_Normal', size, 'normal', 'NORMAL')
    glow = bake(materials, directory, name + '_Emission', size, 'emission', 'EMIT')

    if name.startswith('gun'):
        anchors.update(muzzles(model, name))
    low = Vector(map(min, *(v.co for v in model.data.vertices)))
    high = Vector(map(max, *(v.co for v in model.data.vertices)))
    triangles = sum(len(p.vertices) - 2 for p in model.data.polygons)

    model.data.materials.clear()
    model.data.materials.append(bpy.data.materials.new(name + '_Baked'))
    model.data.attributes.remove(model.data.attributes['BakePartPosition'])
    bpy.ops.object.select_all(action='DESELECT')
    model.select_set(True)
    bpy.ops.export_scene.fbx(
        filepath=str(directory / (name + '.fbx')),
        use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL',
        axis_forward='-Z', axis_up='Y', bake_space_transform=True,
        mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP',
        object_types={'MESH'},
    )
    info = {'glow': glow or 0, 'triangles': triangles, 'size': size,
            'min': list(low), 'max': list(high), 'anchors': anchors}
    (directory / (name + '.json')).write_text(json.dumps(info, indent=1))
    print(f'Exported {name}: {triangles} triangles, {size}px maps, glow {glow or 0:.2f}', flush=True)


def main():
    arguments = sys.argv[sys.argv.index('--') + 1:]
    output = Path(arguments[0]).resolve()
    output.mkdir(parents=True, exist_ok=True)
    names = arguments[1:] or library_assets()
    if len(names) == 1:
        export_asset(output, names[0])
        return
    # Bake each asset in a fresh Blender, so every bake starts from the saved file.
    failed = []
    for name in names:
        result = subprocess.run([bpy.app.binary_path, '-b', BLEND, '--python', __file__, '--', str(output), name])
        if result.returncode:
            failed.append(name)
    if failed:
        raise RuntimeError('Failed to export: ' + ', '.join(failed))


main()
