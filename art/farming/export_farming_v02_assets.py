"""Export the approved plant meshes and game-ready albedo maps.

Run Blender in the background with farming-v0.2-models.blend open, passing
--python-exit-code 1 --python this_file.py -- <Unity FarmingV02/Source path>.
"""

import sys
from pathlib import Path

import bpy
import numpy as np


STAGES = (
    'TomatoSeedling', 'TomatoGrowth', 'TomatoHarvest',
    'AppleSapling', 'AppleYoung', 'AppleFruiting',
    'CoconutSapling', 'CoconutYoung', 'CoconutFruiting',
    'CocoaSapling', 'CocoaYoung', 'CocoaFruiting',
    'SunflowerWild', 'FlaxWild', 'SesameWild',
)
FOLIAGE = 'FarmingV02Foliage'


def select_only(objects):
    bpy.ops.object.select_all(action='DESELECT')
    for obj in objects:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]


def save_png(image, directory):
    image.file_format = 'PNG'
    image.filepath_raw = str(directory / (image.name + '.png'))
    image.save()


def make_foliage_atlas(directory):
    cutouts = sorted((mat for mat in bpy.data.materials if mat.name.endswith(' cutout')),
                     key=lambda mat: mat.name)
    assert 0 < len(cutouts) <= 16
    tile, padding = 512, 8
    size = tile * 4
    pixels = np.zeros((size, size, 4), dtype=np.float32)
    regions = {}
    for index, material in enumerate(cutouts):
        source = next(node.image for node in material.node_tree.nodes if node.type == 'TEX_IMAGE').copy()
        content = tile - 2 * padding
        source.scale(content, content)
        rgba = np.empty((content, content, 4), dtype=np.float32)
        source.pixels.foreach_get(rgba.ravel())
        bpy.data.images.remove(source)
        x, y = index % 4 * tile, index // 4 * tile
        pixels[y:y+tile, x:x+tile] = np.pad(rgba, ((padding, padding), (padding, padding), (0, 0)),
                                            mode='edge')
        regions[material] = ((x + padding) / size, (y + padding) / size, content / size)
    atlas = bpy.data.images.new(FOLIAGE, size, size, alpha=True)
    atlas.pixels.foreach_set(pixels.ravel())
    save_png(atlas, directory)
    return regions


def round_canopy_normals(mesh):
    """Light the leaf cards as one rounded canopy, not as separate flat cards."""
    points = np.array([vertex.co for vertex in mesh.vertices])
    low, high = points.min(axis=0), points.max(axis=0)
    center = (low + high) / 2
    center[2] = low[2] + (high[2] - low[2]) * 0.3
    normals = (points - center) / np.maximum((high - low) / 2, 0.01)
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-6)
    normals[:, 2] += 0.4
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-6)
    mesh.normals_split_custom_set_from_vertices(normals.tolist())


def split_mesh(source, name, scene, regions, leaf_material=None):
    mesh = source.data
    source_uv = mesh.uv_layers.active.data
    vertices, indices, faces, uvs, settings, materials = [], {}, [], [], [], []
    for polygon in mesh.polygons:
        material = mesh.materials[polygon.material_index]
        region = regions.get(material)
        if (region is None) != (leaf_material is None):
            continue
        face = []
        for i in polygon.loop_indices:
            index = mesh.loops[i].vertex_index
            if index not in indices:
                indices[index] = len(vertices)
                vertices.append(mesh.vertices[index].co.copy())
            face.append(indices[index])
            u, v = source_uv[i].uv
            if region:
                x, y, scale = region
                u, v = x + u * scale, y + v * scale
            uvs.append((u, v))
        faces.append(face)
        material = leaf_material or material
        if material not in materials:
            materials.append(material)
        settings.append((materials.index(material), polygon.use_smooth))
    assert faces, name
    result = bpy.data.meshes.new(name)
    result.from_pydata(vertices, [], faces)
    for material in materials:
        result.materials.append(material)
    for polygon, (index, smooth) in zip(result.polygons, settings):
        polygon.material_index = index
        polygon.use_smooth = smooth
    result.uv_layers.new(name='UVMap').data.foreach_set('uv', np.array(uvs, dtype=np.float32).ravel())
    result.update()
    if leaf_material and source.name.split('_')[0].endswith(('Young', 'Fruiting')):
        round_canopy_normals(result)
    obj = bpy.data.objects.new(name, result)
    scene.collection.objects.link(obj)
    return obj


def check_uv_coverage(obj):
    uv = obj.data.uv_layers.active.data
    area = 0
    for polygon in obj.data.polygons:
        points = [uv[i].uv for i in polygon.loop_indices]
        area += abs(sum(a.x * b.y - b.x * a.y for a, b in zip(points, points[1:] + points[:1]))) / 2
    print(f'  {obj.name}: UVs cover {area:.1%}', flush=True)
    if area < 0.02:
        raise RuntimeError(f'{obj.name}: UVs cover only {area:.2%} of its texture.')


def check_painted(image):
    pixels = np.empty(len(image.pixels), dtype=np.float32)
    image.pixels.foreach_get(pixels)
    painted = (pixels.reshape(-1, 4)[:, :3].max(axis=1) > 0.005).mean()
    if painted < 0.02:
        raise RuntimeError(f'{image.name}: only {painted:.2%} of the bake is painted.')


def bake_albedo(obj, directory, name, size):
    select_only([obj])
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    # Keep the gaps near 1.5 pixels. With a big fixed fraction, the hundreds of islands
    # on a full-size tree leave no room and shrink to nothing, so the bake is black.
    bpy.ops.uv.smart_project(island_margin=1.5 / size, margin_method='FRACTION')
    bpy.ops.object.mode_set(mode='OBJECT')
    check_uv_coverage(obj)

    image = bpy.data.images.new(name, size, size, alpha=False)
    materials = list(obj.data.materials)
    changes = []
    for material in materials:
        tree = material.node_tree
        surface = next(node for node in tree.nodes if node.type == 'OUTPUT_MATERIAL').inputs['Surface']
        original = surface.links[0].from_socket
        base = original.node.inputs['Base Color']
        emission = tree.nodes.new('ShaderNodeEmission')
        if base.is_linked:
            tree.links.new(base.links[0].from_socket, emission.inputs[0])
        else:
            emission.inputs[0].default_value = base.default_value
        tree.links.new(emission.outputs[0], surface)
        target = tree.nodes.new('ShaderNodeTexImage')
        target.image = image
        tree.nodes.active = target
        changes.append((tree, surface, original, emission, target))
    try:
        bpy.ops.object.bake(type='EMIT', margin=max(2, size // 128), margin_type='EXTEND')
        check_painted(image)
        save_png(image, directory)
    finally:
        for tree, surface, original, emission, target in changes:
            tree.links.new(original, surface)
            tree.nodes.remove(emission)
            tree.nodes.remove(target)
        bpy.data.images.remove(image)
    obj.data.materials.clear()
    obj.data.materials.append(bpy.data.materials.new(name))


def main(directory):
    directory.mkdir(parents=True, exist_ok=True)
    regions = make_foliage_atlas(directory)
    leaf_material = bpy.data.materials.new(FOLIAGE)
    scene = bpy.data.scenes.new('Farming export')
    bpy.context.window.scene = scene
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 1
    for stage in STAGES:
        print(f'Exporting {stage}', flush=True)
        objects = []
        for lod in range(3):
            original = bpy.data.collections[stage].objects[f'{stage}_LOD{lod}']
            assert original.matrix_local.is_identity, original.name
            solid = split_mesh(original, f'{stage}_Solid_LOD{lod}', scene, regions)
            leaves = split_mesh(original, f'{stage}_Leaves_LOD{lod}', scene, regions, leaf_material)
            assert len(solid.data.polygons) + len(leaves.data.polygons) == len(original.data.polygons)
            largest = stage.endswith(('Harvest', 'Fruiting', 'Wild'))
            size = (512 if largest else 256, 256, 128)[lod]
            if stage.endswith(('Young', 'Fruiting')):
                size = (1024, 1024, 512)[lod]
            bake_albedo(solid, directory, f'{stage}Albedo{lod}', size)
            objects.extend((solid, leaves))
        select_only(objects)
        bpy.ops.export_scene.fbx(
            filepath=str(directory / (stage + '.fbx')), use_selection=True,
            object_types={'MESH'}, apply_scale_options='FBX_SCALE_ALL',
            axis_forward='-Z', axis_up='Y', bake_space_transform=True,
            mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP',
        )
        for obj in objects:
            bpy.data.objects.remove(obj, do_unlink=True)


if __name__ == '__main__':
    main(Path(sys.argv[sys.argv.index('--') + 1]).resolve())
