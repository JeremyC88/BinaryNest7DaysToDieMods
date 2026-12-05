"""Build the High Tech model drafts and render review previews.

Run from the repo root:
  blender --background --factory-startup --python art/drafts/high-tech-models/build_high_tech_models.py
  blender ... --python build_high_tech_models.py -- gunRifleT4Judgement prototypeBench

Names after `--` render only those assets (everything is still built and saved).
Previews go to previews/, and the editable file to high-tech-models.blend.
"""

import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ONLY = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
PREVIEWS = HERE / 'previews'
PREVIEWS.mkdir(exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version = 0

import ht_kit as k  # noqa: E402  (materials need the fresh file)
import assets_workshop  # noqa: E402
import assets_weapons  # noqa: E402
import assets_melee  # noqa: E402
import assets_guns  # noqa: E402
import assets_explosives  # noqa: E402

LIBRARY = bpy.context.scene
LIBRARY.name = 'Asset library'
assets_workshop.build_all()
assets_weapons.build_all()
assets_melee.build_all()
assets_guns.build_all()
assets_explosives.build_all()
for info in k.ASSETS.values():
    LIBRARY.collection.children.link(info['collection'])
LIBRARY.collection.children.link(k.CUTTERS)


def use_gpu(scene):
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences
        for kind in ('HIP', 'OPTIX', 'CUDA', 'ONEAPI'):
            try:
                prefs.compute_device_type = kind
            except TypeError:
                continue
            prefs.get_devices()
            gpus = [d for d in prefs.devices if d.type == kind]
            if gpus:
                for d in prefs.devices:
                    d.use = d.type == kind
                scene.cycles.device = 'GPU'
                print(f'Rendering on {kind}: {", ".join(d.name for d in gpus)}')
                return
    except Exception as error:  # fall back to the CPU
        print('GPU setup failed:', error)
    print('Rendering on the CPU')


def setup(scene, samples):
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 6
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'
    scene.view_settings.view_transform = 'AgX'
    for look in ('AgX - Medium High Contrast', 'Medium High Contrast'):
        try:
            scene.view_settings.look = look
            break
        except TypeError:
            continue
    world = bpy.data.worlds.new(scene.name + ' ambient')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (.55, .58, .62, 1)
    world.node_tree.nodes['Background'].inputs[1].default_value = .22
    scene.world = world
    use_gpu(scene)


def bounds(collection):
    depsgraph = bpy.context.evaluated_depsgraph_get()
    low, high = Vector((1e9,) * 3), Vector((-1e9,) * 3)
    for obj in collection.all_objects:
        if obj.type not in {'MESH', 'CURVE', 'FONT'}:
            continue
        # Curves report a placeholder bounding box, so measure the real geometry.
        evaluated = obj.evaluated_get(depsgraph)
        data = evaluated.to_mesh()
        for vertex in data.vertices:
            p = evaluated.matrix_world @ vertex.co
            low = Vector(map(min, low, p))
            high = Vector(map(max, high, p))
        evaluated.to_mesh_clear()
    return low, high


def place(scene, collection, location=(0, 0, 0), turn=0):
    obj = bpy.data.objects.new(collection['Display name'], None)
    obj.instance_type = 'COLLECTION'
    obj.instance_collection = collection
    obj.location = location
    obj.rotation_euler.z = turn
    scene.collection.objects.link(obj)
    return obj


def light(scene, name, p, target, energy, size, color):
    data = bpy.data.lights.new(name, 'AREA')
    data.energy, data.shape, data.size, data.color = energy, 'DISK', size, color
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    aim(obj, p, target)
    return obj


def aim(obj, p, target):
    obj.location = p
    obj.rotation_euler = (Vector(target) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()


def camera(scene, ortho=None, lens=50):
    data = bpy.data.cameras.new(scene.name)
    obj = bpy.data.objects.new('Preview camera', data)
    scene.collection.objects.link(obj)
    scene.camera = obj
    if ortho:
        data.type = 'ORTHO'
        data.ortho_scale = ortho
    data.lens = lens
    data.clip_end = 200
    return obj


def render(scene, name, width, height):
    scene.render.resolution_x, scene.render.resolution_y = width, height
    scene.render.resolution_percentage = 100
    scene.render.filepath = str(PREVIEWS / (name + '.png'))
    with bpy.context.temp_override(scene=scene):
        bpy.ops.render.render(write_still=True)
    print('Rendered', name)


# ---------------------------------------------------------------- studio

STUDIO = bpy.data.scenes.new('Asset review')
setup(STUDIO, 48)
k.TARGET = STUDIO.collection
floor_mat = k.weathered('Studio floor', ('262726', '303130', '3a3b3a'), 5, .9, dust=0, edge_amount=0, cavity=0)
wall_mat = k.weathered('Studio backdrop', ('262726', '2c2d2c', '323332'), 3, .9, edge_amount=0, dust=0, cavity=0, variation=0, fine=0)
floor = k.box('Studio floor', (0, 0, -.05), (60, 60, .1), floor_mat, 0)
wall = k.box('Side-view backdrop', (0, 8, 0), (60, .1, 60), wall_mat, 0)
cam = camera(STUDIO, ortho=1)
lights = [light(STUDIO, 'Key', (-1, -1.5, 2), (0, 0, 0), 100, 1, (1, .92, .83)),
          light(STUDIO, 'Fill', (1.2, -1, .8), (0, 0, 0), 50, 1, (.82, .9, 1)),
          light(STUDIO, 'Rim', (.6, 1.5, 1.8), (0, 0, 0), 90, 1, (1, .93, .84))]
placed = {}
for name, info in k.ASSETS.items():
    low, high = bounds(info['collection'])
    lift = -low.z + .002
    placed[name] = place(STUDIO, info['collection'], (0, 0, lift))
    info['lift'] = lift
    info['bounds'] = (low, high)


def frame(name, side=False):
    info = k.ASSETS[name]
    low, high = info['bounds']
    centre = (low + high) / 2 + Vector((0, 0, info['lift']))
    extent = high - low
    if side:
        size = max(extent.x * 1.12, extent.z * 2.75)
        aim(cam, centre + Vector((0, -10, 0)), centre)
        floor.hide_render = True
        wall.hide_render = False
    else:
        size = max(extent.length * .92, .12)
        aim(cam, centre + Vector((2, -3, 1.75)).normalized() * 10, centre)
        floor.hide_render = False
        wall.hide_render = True
    cam.data.ortho_scale = size
    for obj, direction, power, width in zip(lights, [(-1, -1.5, 2), (1.2, -1, .8), (.6, 1.5, 1.8)],
                                            [120, 45, 90], [.9, 1.1, .8]):
        d = Vector(direction).normalized() * size * 1.6
        aim(obj, centre + d, centre)
        obj.data.energy = power * size ** 2
        obj.data.size = width * size
    for other, obj in placed.items():
        obj.hide_render = other != name


# ---------------------------------------------------------------- workshop scene

def workshop_scene():
    scene = bpy.data.scenes.new('Workshop preview')
    setup(scene, 64)
    k.TARGET = scene.collection
    concrete = k.weathered('Stained workshop concrete', ('2b2a26', '45433d', '5f5b52'), 4, .8,
                           marks='2e2a22', threshold=.62, variation=.3)
    brick = k.weathered('Sooty block wall', ('2f2a25', '4a423a', '625849'), 6, .9, marks='2a2520', variation=.3,
                        threshold=.64)
    k.box('Floor', (0, 0, -.05), (14, 14, .1), concrete, 0)
    k.box('Back wall', (0, .62, 1.6), (14, .1, 3.2), brick, 0)
    place(scene, k.ASSETS['prototypeBench']['collection'])
    for anchor, asset in [('InductionCoil', 'toolInductionCoil'), ('PrecisionLathe', 'toolPrecisionLathe'),
                          ('CoreCalibrator', 'toolCoreCalibrator')]:
        place(scene, k.ASSETS[asset]['collection'], assets_workshop.BENCH_TOOL_ANCHORS[anchor])
    place(scene, k.ASSETS['oreTrinititeBoulder']['collection'], (1.75, -.15, 0), .6)
    place(scene, k.ASSETS['meleeWpnBladeT4PowerScythe']['collection'], (-1.55, .42, 0), math.pi)
    cam_obj = camera(scene, lens=34)
    aim(cam_obj, (1.9, -3.9, 1.75), (.25, 0, .95))
    light(scene, 'Dusty skylight', (-2.2, -1.6, 3.4), (0, 0, .9), 900, 1.5, (1, .9, .78))
    light(scene, 'Cool bounce', (2.8, -2.6, 1.6), (0, 0, .9), 260, 2.5, (.75, .85, 1))
    scene.view_settings.exposure = -.2
    return scene


WORKSHOP = workshop_scene()
bpy.ops.wm.save_as_mainfile(filepath=str(HERE / 'high-tech-models.blend'))

counts = {name: k.triangles(info['collection']) for name, info in k.ASSETS.items()}
with open(PREVIEWS / 'triangles.txt', 'w') as out:
    for name, count in counts.items():
        out.write(f'{name}\t{count}\n')
        print(f'{name}: {count} triangles')

for name, info in k.ASSETS.items():
    if ONLY and name not in ONLY:
        continue
    frame(name)
    render(STUDIO, name, 720, 720)
    if info['side']:
        frame(name, side=True)
        render(STUDIO, name + '-side', 1400, 600)
if not ONLY or 'workshop' in ONLY:
    render(WORKSHOP, 'workshop-scene', 1600, 1000)
