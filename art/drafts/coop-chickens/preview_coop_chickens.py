# Layout previews for Visible Coop Chickens: where the chickens stand, with and without the Chicken Run.
#
# Needs the vanilla models extracted first (see extract_coop.py and extract_chicken.py), into vanilla/coop and vanilla/chicken.
# Run: blender --background --factory-startup --python art/drafts/coop-chickens/preview_coop_chickens.py
# Writes PNGs to art/drafts/coop-chickens/previews/.
#
# Units: 1 Blender unit = 1 metre = 1 block. Ground is z = 0. The front of the coop faces -Y.
# The coop's footprint (MultiBlockDim 3,2,2) is x -1.5..1.5, y -1.45..0.55, z 0..2 in these coordinates.

import bpy, math, os, mathutils

HERE = os.path.dirname(os.path.abspath(__file__))
VAN = os.path.join(HERE, "vanilla")
OUT = os.path.join(HERE, "previews")
os.makedirs(OUT, exist_ok=True)

FOOT = dict(x0=-1.5, x1=1.5, y0=-1.45, y1=0.55, h=2.0)

# Chicken spots: (x, y, yaw degrees, pose). Yaw 0 faces the front (-Y).
# 1-3 are used with the 3 basic slots, 4-6 are added by the Nesting Box.
# Roof spots sit on whatever is under them; ground spots ignore anything higher than the ramp.
SPOTS = [
    (-0.19, -0.92, 10, "stand"),   # 1: on the ramp, coming down
    (0.38, -1.20, -90, "peck"),    # 2: in front of the feeder, pecking spilled feed
    (1.12, -0.92, -95, "peck"),    # 3: front right
    (0.30, 0.05, 90, "sit"),       # 4: sitting on the ridge of the playhouse roof
    (-1.04, -0.95, -70, "peck"),   # 5: front left
    (1.02, -0.06, 20, "sit"),      # 6: sitting on the Nesting Box roof
]
ROOF_POSES = {"sit"}
# Six chickens squeezed into the vanilla run, to show why it's too small.
CRAMMED = [
    (-0.19, -0.92, 10, "stand"), (0.34, -1.12, 185, "peck"), (-0.55, -0.72, 90, "stand"),
    (-0.52, -1.10, -60, "peck"), (0.05, -1.18, 120, "peck"), (0.62, -0.62, -90, "stand"),
]

# Our wide run (option A): inside the footprint, enclosing the ramp and feeder like the vanilla run.
RUN = dict(x0=-1.44, x1=1.44, front=-1.40, back=-0.44, h=1.05)


def srgb(c):
    return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c)


def mat_flat(name, rgb, rough=0.8, metal=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*srgb(rgb), 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    return m


def mat_wire(name):
    """See-through chicken wire: a fine brick pattern, where the mortar lines are the wire."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*srgb((0.42, 0.42, 0.40)), 1)
    b.inputs["Metallic"].default_value = 0.6
    b.inputs["Roughness"].default_value = 0.5
    tc = nt.nodes.new("ShaderNodeTexCoord")
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 28
    br.inputs["Mortar Size"].default_value = 0.012
    br.inputs["Color1"].default_value = (0, 0, 0, 1)
    br.inputs["Color2"].default_value = (0, 0, 0, 1)
    br.inputs["Mortar"].default_value = (1, 1, 1, 1)
    # Brick is 2D, so map (x+y, y+z): every face, whichever way it faces, gets both sets of lines.
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    u = nt.nodes.new("ShaderNodeMath"); u.operation = "ADD"
    v = nt.nodes.new("ShaderNodeMath"); v.operation = "ADD"
    nt.links.new(sep.outputs["X"], u.inputs[0]); nt.links.new(sep.outputs["Y"], u.inputs[1])
    nt.links.new(sep.outputs["Y"], v.inputs[0]); nt.links.new(sep.outputs["Z"], v.inputs[1])
    comb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(u.outputs[0], comb.inputs["X"]); nt.links.new(v.outputs[0], comb.inputs["Y"])
    nt.links.new(comb.outputs[0], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], b.inputs["Alpha"])
    return m


def import_obj(path):
    before = set(bpy.data.objects)
    bpy.ops.wm.obj_import(filepath=path, up_axis="Z", forward_axis="Y")
    objs = [o for o in bpy.data.objects if o not in before]
    # Point texture nodes at absolute paths, so images load wherever Blender was started.
    for o in objs:
        for slot in o.material_slots:
            if slot.material and slot.material.use_nodes:
                for n in slot.material.node_tree.nodes:
                    if n.type == "TEX_IMAGE" and n.image:
                        n.image.filepath = os.path.join(os.path.dirname(path), os.path.basename(n.image.filepath))
                        n.image.reload()
    return objs


def collection(name):
    c = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(c)
    return c


def move_to(objs, coll):
    for o in objs:
        for c in o.users_collection:
            c.objects.unlink(o)
        coll.objects.link(o)


def box(name, coll, size, loc, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(mat)
    move_to([o], coll)
    return o


def panel(name, coll, p0, p1, z0, z1, mat):
    """A thin vertical wire panel from p0 to p1 (x, y)."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    length = math.hypot(dx, dy)
    o = box(name, coll, (length, 0.004, z1 - z0), ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (z0 + z1) / 2), mat)
    o.rotation_euler.z = math.atan2(dy, dx)
    return o


# ---------------------------------------------------------------- scene

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.film_transparent = False

world = bpy.data.worlds.new("World")
sc.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (*srgb((0.55, 0.60, 0.66)), 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.9

bpy.ops.object.light_add(type="SUN", rotation=(math.radians(48), 0, math.radians(-35)))
sun = bpy.context.object
sun.data.energy = 3.2
sun.data.angle = math.radians(4)

# Coop parts
coop_objs = import_obj(os.path.join(VAN, "coop", "model.obj"))
parts = {}
for o in coop_objs:
    o.location.z += 0.5  # the prefab's ground is at -0.5
    parts.setdefault(o.name.split("__")[0], []).append(o)
wire = mat_wire("ChickenWire")
for o in coop_objs:
    for slot in o.material_slots:
        if slot.material and slot.material.name.startswith("external"):
            slot.material = wire  # the vanilla run's wire material lives in another bundle

# Ground
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
ground = bpy.context.object
ground.data.materials.append(mat_flat("Ground", (0.30, 0.31, 0.22), rough=1.0))

# Footprint guide (plan views only)
guide = collection("Footprint")
gmat = mat_flat("Guide", (0.95, 0.85, 0.2), rough=1)
gmat.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (*srgb((0.95, 0.85, 0.2)), 1)
gmat.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.0
fx = (FOOT["x0"] + FOOT["x1"]) / 2
fy = (FOOT["y0"] + FOOT["y1"]) / 2
for i, (sx, sy, lx, ly) in enumerate([
    (FOOT["x1"] - FOOT["x0"], 0.015, fx, FOOT["y0"]), (FOOT["x1"] - FOOT["x0"], 0.015, fx, FOOT["y1"]),
    (0.015, FOOT["y1"] - FOOT["y0"], FOOT["x0"], fy), (0.015, FOOT["y1"] - FOOT["y0"], FOOT["x1"], fy),
]):
    box(f"guide{i}", guide, (sx, sy, 0.01), (lx, ly, 0.005), gmat)
# Block grid lines (1 m)
for x in (-0.5, 0.5):
    box(f"gridx{x}", guide, (0.006, FOOT["y1"] - FOOT["y0"], 0.006), (x, fy, 0.004), gmat)
box("gridy", guide, (FOOT["x1"] - FOOT["x0"], 0.006, 0.006), (fx, -0.45, 0.004), gmat)

# Our wide run (option A)
widerun = collection("WideRun")
wood = mat_flat("RunWood", (0.34, 0.25, 0.16), rough=0.9)
r = RUN
post = 0.06
for x in (r["x0"], -0.78, 0.80, r["x1"]):
    box(f"postF{x}", widerun, (post, post, r["h"]), (x, r["front"], r["h"] / 2), wood)
for x in (r["x0"], r["x1"]):
    box(f"postB{x}", widerun, (post, post, r["h"]), (x, r["back"], r["h"] / 2), wood)
box("railF", widerun, (r["x1"] - r["x0"], post, post), (0, r["front"], r["h"]), wood)
box("railFlow", widerun, (r["x1"] - r["x0"], post, 0.08), (0, r["front"], 0.04), wood)
for x in (r["x0"], r["x1"]):
    box(f"railS{x}", widerun, (post, r["back"] - r["front"], post), (x, (r["front"] + r["back"]) / 2, r["h"]), wood)
box("railBL", widerun, (-0.78 - r["x0"], post, post), ((r["x0"] - 0.78) / 2, r["back"], r["h"]), wood)
box("railBR", widerun, (r["x1"] - 0.80, post, post), ((r["x1"] + 0.80) / 2, r["back"], r["h"]), wood)
panel("wireF", widerun, (r["x0"], r["front"]), (r["x1"], r["front"]), 0.08, r["h"], wire)
panel("wireL", widerun, (r["x0"], r["front"]), (r["x0"], r["back"]), 0.0, r["h"], wire)
panel("wireR", widerun, (r["x1"], r["front"]), (r["x1"], r["back"]), 0.0, r["h"], wire)
panel("wireBL", widerun, (r["x0"], r["back"]), (-0.78, r["back"]), 0.0, r["h"], wire)
panel("wireBR", widerun, (0.80, r["back"]), (r["x1"], r["back"]), 0.0, r["h"], wire)
roof = box("wireTop", widerun, (r["x1"] - r["x0"], r["back"] - r["front"], 0.004),
           (0, (r["front"] + r["back"]) / 2, r["h"]), wire)
# A small door in the front panel, left of centre
for dx in (-1.20, -0.86):
    box(f"door{dx}", widerun, (0.04, 0.05, 0.62), (dx, r["front"] - 0.03, 0.39), wood)
box("doorTop", widerun, (0.38, 0.05, 0.04), (-1.03, r["front"] - 0.03, 0.70), wood)

# Chickens
CHICK = {p: os.path.join(VAN, "chicken", f"chicken_{p}.obj") for p in ("stand", "peck", "sit")}
chick_coll = collection("Chickens")
depsgraph_ready = False


def surface_z(x, y, roof=False):
    """Height of the coop (ramp, ground) under a point, so a chicken on the ramp stands on it."""
    hidden = [o for o in sc.objects if o.name.startswith(("wire", "rail", "post", "door", "guide", "grid", "chick", "label"))]
    for o in hidden:
        o.hide_set(True)
    dg = bpy.context.evaluated_depsgraph_get()
    hit, loc, *_ = sc.ray_cast(dg, mathutils.Vector((x, y, 3.0)), mathutils.Vector((0, 0, -1)))
    for o in hidden:
        o.hide_set(False)
    if not hit:
        return 0.0
    return loc.z if roof or loc.z < 0.6 else 0.0


def place_chickens(spots, labels=False):
    for o in list(chick_coll.objects):
        bpy.data.objects.remove(o)
    for i, (x, y, yaw, pose) in enumerate(spots):
        z = surface_z(x, y, roof=pose in ROOF_POSES)
        objs = import_obj(CHICK[pose])
        for o in objs:
            o.name = f"chick{i + 1}"
            o.location = (x, y, z)
            o.rotation_euler.z = math.radians(yaw)
        move_to(objs, chick_coll)
        if labels:
            bpy.ops.object.text_add(location=(x - 0.05, y - 0.05, max(1.2, z + 0.75)))
            t = bpy.context.object
            t.name = f"label{i + 1}"
            t.data.body = str(i + 1)
            t.data.size = 0.22
            t.data.extrude = 0.01
            t.data.materials.append(gmat)
            move_to([t], chick_coll)


def show(objs, on):
    for o in objs:
        o.hide_render = not on
        o.hide_viewport = not on


def setup(run, nesting, lamp=True, footprint=False):
    show(parts.get("3", []), run == "vanilla")
    show(widerun.objects, run == "wide")
    show(parts.get("1", []), nesting)
    show(parts.get("2", []), lamp)
    show(guide.objects, footprint)


def camera(name, loc, target, lens=40, ortho=None, res=(1600, 1000)):
    cam_data = bpy.data.cameras.new(name)
    cam = bpy.data.objects.new(name, cam_data)
    sc.collection.objects.link(cam)
    cam.location = loc
    cam.rotation_euler = (mathutils.Vector(target) - mathutils.Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if ortho:
        cam_data.type = "ORTHO"
        cam_data.ortho_scale = ortho
    else:
        cam_data.lens = lens
    sc.camera = cam
    sc.render.resolution_x, sc.render.resolution_y = res
    return cam


def render(fname):
    sc.render.filepath = os.path.join(OUT, fname)
    bpy.ops.render.render(write_still=True)
    print("WROTE", fname)


def front34():
    camera("cam34", (3.3, -5.0, 2.5), (0.0, -0.55, 0.45), lens=38)


def plan():
    camera("camTop", (0, -0.45, 8), (0, -0.45, 0), ortho=3.5, res=(1500, 1000))


# ---------------------------------------------------------------- previews

# 1. The problem: six chickens in the vanilla run
setup("vanilla", nesting=True)
place_chickens(CRAMMED)
front34(); render("01-vanilla-run-6-chickens.png")
plan(); setup("vanilla", nesting=True, footprint=True); render("01-vanilla-run-6-chickens-top.png")

# 2. No run, 3 slots
setup(None, nesting=False)
place_chickens(SPOTS[:3])
front34(); render("02-no-run-3-chickens.png")

# 3. No run, Nesting Box, 6 slots
setup(None, nesting=True)
place_chickens(SPOTS)
front34(); render("03-no-run-6-chickens.png")

# 4. Option A: our wide run, 6 chickens
setup("wide", nesting=True)
place_chickens(SPOTS)
front34(); render("04-wide-run-6-chickens.png")
camera("camSide", (-4.2, -3.8, 1.6), (0, -0.7, 0.5), lens=40); render("04-wide-run-6-chickens-left.png")

# 5. Plan view of option A with the footprint and numbered spots
setup("wide", nesting=True, footprint=True)
place_chickens(SPOTS, labels=True)
plan(); render("05-wide-run-plan.png")

# 6. Option A with only the 3 basic slots
setup("wide", nesting=False)
place_chickens(SPOTS[:3])
front34(); render("06-wide-run-3-chickens.png")
