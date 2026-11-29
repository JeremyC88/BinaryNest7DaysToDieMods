"""Bake the cooking Blender models to metre-scale FBX and Unity PBR texture sets.

Run Blender in background mode with the approved .blend open, then pass this script
with --python and the Unity asset directory after --.
"""

import sys
from pathlib import Path

import bpy
import numpy as np


ASSETS = {
    'foodPrepStation': ('Food Preparation Station', 2048),
    'cookingOven': ('Wood-Fired Oven', 1024),
    'toolMortarAndPestle': ('Mortar and Pestle', 512),
    'toolPastaMaker': ('Pasta Maker', 512),
    'toolFruitPress': ('Fruit Press', 512),
    'toolFermentingCrock': ('Fermenting Crock', 512),
    'toolBakingTray': ('Baking Tray', 512),
    'toolPizzaStone': ('Pizza Stone', 512),
}

# Must match PREP_TOOL_ANCHORS and OVEN_TOOL_ANCHORS in build_cooking_models.py.
# The prep station is two blocks wide, so its four tools have room along the worktop.
# The oven tools sit on its two hotplates so both are visible from the front.
TOOL_ANCHORS = {
    'foodPrepStation': {
        'FruitPress': (-.735, .135, .846),
        'Mortar': (-.355, -.150, .846),
        'PastaMaker': (.395, .115, .846),
        'Crock': (.745, -.130, .846),
    },
    'cookingOven': {
        'BakingTray': (-.215, -.160, .930),
        'PizzaStone': (.205, -.160, .932),
    },
}


def combine_mesh(collection, name):
    models = [obj for obj in collection.objects if obj.type in {'MESH', 'CURVE'}]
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
    return model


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
    tree = material.node_tree
    shader = tree.nodes.get('Principled BSDF')
    surface = next(node for node in tree.nodes if node.type == 'OUTPUT_MATERIAL').inputs['Surface']
    original = surface.links[0].from_socket
    emission = tree.nodes.new('ShaderNodeEmission')
    tree.links.new(emission.outputs[0], surface)
    temporary = [emission]

    def copy_input(source, target):
        if source.is_linked:
            tree.links.new(source.links[0].from_socket, target)
        else:
            target.default_value = source.default_value

    if properties == 'base':
        copy_input(shader.inputs['Base Color'], emission.inputs['Color'])
    else:
        channels = tree.nodes.new('ShaderNodeCombineColor')
        temporary.append(channels)
        copy_input(shader.inputs['Metallic'], channels.inputs['Red'])
        copy_input(shader.inputs['Roughness'], channels.inputs['Green'])
        tree.links.new(channels.outputs[0], emission.inputs['Color'])
    return tree, original, surface, temporary


def bake(materials, directory, name, size, kind, bake_type):
    image = bpy.data.images.new(name, width=size, height=size, alpha=True)
    if kind != 'base':
        image.colorspace_settings.name = 'Non-Color'
    set_bake_targets(materials, image)
    changes = [use_emission(material, kind) for material in materials] if bake_type == 'EMIT' else []
    try:
        bpy.ops.object.bake(type=bake_type, margin=5 if size >= 1024 else 3, margin_type='EXTEND')
    finally:
        for tree, original, surface, temporary in changes:
            tree.links.new(original, surface)
            for node in temporary:
                tree.nodes.remove(node)

    if kind == 'metallic':
        pixels = np.empty((size * size, 4), dtype=np.float32)
        image.pixels.foreach_get(pixels.ravel())
        # Unity Standard expects metallic in R and smoothness (1 - roughness) in A.
        pixels[:, 3] = 1 - pixels[:, 1]
        pixels[:, 1:3] = 0
        image.pixels.foreach_set(pixels.ravel())
    image.filepath_raw = str(directory / (name + '.png'))
    image.file_format = 'PNG'
    image.save()
    for material in materials:
        material.node_tree.nodes['Bake output'].image = None
    bpy.data.images.remove(image)


def export_asset(directory, name, label, size):
    collection = bpy.data.collections[name]
    bpy.context.window.scene = bpy.data.scenes['Model · ' + label]
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    # Edge wear (Bevel) and corner grime (AO) are sampled, so bake enough samples to avoid speckle.
    scene.cycles.samples = 64
    scene.render.bake.normal_space = 'TANGENT'

    model = combine_mesh(collection, name)
    materials = list(dict.fromkeys(model.data.materials))
    for material in materials:
        keep_part_coordinates(material)
    bake(materials, directory, name + '_BaseColor', size, 'base', 'EMIT')
    bake(materials, directory, name + '_Metallic', size, 'metallic', 'EMIT')
    bake(materials, directory, name + '_Normal', size, 'normal', 'NORMAL')

    model.data.materials.clear()
    model.data.materials.append(bpy.data.materials.new(name + '_Baked'))
    model.data.attributes.remove(model.data.attributes['BakePartPosition'])
    for tool, position in TOOL_ANCHORS.get(name, {}).items():
        anchor = collection.objects.get('ToolAnchor_' + tool)
        if not anchor:
            raise RuntimeError(f'{name} is missing its {tool} anchor')
        anchor.location = position
        anchor.select_set(True)
    bpy.ops.export_scene.fbx(
        filepath=str(directory / (name + '.fbx')),
        use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL',
        axis_forward='-Z', axis_up='Y', bake_space_transform=True,
        mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP',
        object_types={'EMPTY', 'MESH'},
    )
    print(f'Exported {name} and three {size}px maps', flush=True)


def main():
    arguments = sys.argv[sys.argv.index('--') + 1:]
    output = Path(arguments[0]).resolve()
    output.mkdir(parents=True, exist_ok=True)
    names = arguments[1:] or ASSETS
    for name in names:
        export_asset(output, name, *ASSETS[name])


main()
