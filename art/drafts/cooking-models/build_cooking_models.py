"""Build the editable cooking prop drafts and render their review views in Blender."""

import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector


HERE = Path(__file__).resolve().parent
OUTPUT = Path(sys.argv[sys.argv.index('--') + 1]) if '--' in sys.argv else HERE
OUTPUT.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version = 0
KITCHEN = bpy.context.scene
KITCHEN.name = 'Kitchen preview'
KITCHEN.unit_settings.system = 'METRIC'
TARGET = KITCHEN.collection
RNG = random.Random(214)
TAU = math.tau


def rgb(hex_color):
    srgb = (int(hex_color[n:n + 2], 16) / 255 for n in (0, 2, 4))
    return tuple(c / 12.92 if c < 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb) + (1,)


def mix_hex(a, b, t):
    """Blend two sRGB hex colours, t=0 gives a and t=1 gives b."""
    pa = [int(a[n:n + 2], 16) for n in (0, 2, 4)]
    pb = [int(b[n:n + 2], 16) for n in (0, 2, 4)]
    return ''.join(f'{round(x + (y - x) * t):02x}' for x, y in zip(pa, pb))


def weathered(name, colors, scale, roughness, metal=0, grain=(1, 1, 1), bump=.0015,
              marks=None, threshold=.61, mark_grain=(1, 1, 1), fine=.16, fine_scale=1.0,
              edge=None, edge_amount=.85, streaks=0, cavity=.55):
    """Mostly even surface colour, with wear placed where real use puts it.

    The vanilla kitchen props read as clean painted or wooden panels with damage at
    the edges, grime in the corners and drips down the fronts. An even cloud of
    noise over every surface looked computer-made, so the broad colour change here
    is soft and large, and the strong wear comes from the shape:
      - edge: colour revealed at worn edges and corners (Cycles Bevel node)
      - cavity: dark grime in corners and seams (Cycles AO node)
      - streaks: vertical drip stains, for painted appliance panels
      - marks: sparse flecks that cluster in patches instead of covering everything
    All of these are Cycles nodes and bake into the exported texture.
    """
    dark, mid, light = colors
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = rgb(mid)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    link = mat.node_tree.links.new
    shader = nodes.get('Principled BSDF')
    shader.inputs['Metallic'].default_value = metal
    coords = nodes.new('ShaderNodeTexCoord')

    def noise(scale_value, axes, detail):
        stretch = nodes.new('ShaderNodeVectorMath')
        stretch.operation = 'MULTIPLY'
        link(coords.outputs['Object'], stretch.inputs[0])
        stretch.inputs[1].default_value = axes
        texture = nodes.new('ShaderNodeTexNoise')
        texture.inputs['Scale'].default_value = scale_value
        texture.inputs['Detail'].default_value = detail
        link(stretch.outputs['Vector'], texture.inputs['Vector'])
        return texture.outputs['Fac']

    def remap(socket, low, high, to_low=0, to_high=1):
        node = nodes.new('ShaderNodeMapRange')
        link(socket, node.inputs['Value'])
        node.inputs['From Min'].default_value = low
        node.inputs['From Max'].default_value = high
        node.inputs['To Min'].default_value = to_low
        node.inputs['To Max'].default_value = to_high
        return node.outputs['Result']

    def multiply(a, b):
        node = nodes.new('ShaderNodeMath')
        node.operation = 'MULTIPLY'
        link(a, node.inputs[0])
        if isinstance(b, float) or isinstance(b, int):
            node.inputs[1].default_value = b
        else:
            link(b, node.inputs[1])
        return node.outputs[0]

    def paint(color_socket, mask, hex_color):
        blend = nodes.new('ShaderNodeMixRGB')
        link(mask, blend.inputs[0])
        link(color_socket, blend.inputs[1])
        blend.inputs[2].default_value = rgb(hex_color)
        return blend.outputs['Color']

    def ramp(socket, stops):
        node = nodes.new('ShaderNodeValToRGB')
        gradient = node.color_ramp
        gradient.elements.remove(gradient.elements[1])
        for index, (position, color) in enumerate(stops):
            entry = gradient.elements[0] if index == 0 else gradient.elements.new(position)
            entry.position = position
            entry.color = rgb(color)
        link(socket, node.inputs['Fac'])
        return node.outputs['Color']

    # Large, gentle tone change: mostly the middle colour.
    broad = noise(scale * .28, grain, 2)
    color = ramp(broad, [(.30, mix_hex(mid, dark, .35)), (.50, mid), (.72, mix_hex(mid, light, .30))])
    # Fine texture: wood grain, granite speckle or paint orange-peel. Kept light by default.
    if fine:
        detail = noise(scale * fine_scale, grain, 4)
        color = paint(color, multiply(remap(detail, .38, .66), fine), dark)
    if streaks:
        # Drips run down from a few places, not over the whole panel.
        drips = remap(noise(scale * .5, (10, 10, .16), 3), .60, .78)
        sources = remap(noise(scale * .3, (1, 1, .5), 2), .48, .60)
        color = paint(color, multiply(multiply(drips, sources), streaks), mix_hex(dark, '000000', .25))
    if marks:
        flecks = remap(noise(scale * 2.3, mark_grain, 3), threshold - .045, threshold)
        cluster = remap(noise(scale * .35, (1, 1, 1), 2), .50, .62)
        color = paint(color, multiply(flecks, cluster), marks)
    if cavity:
        occlusion = nodes.new('ShaderNodeAmbientOcclusion')
        occlusion.samples = 12
        occlusion.only_local = True
        occlusion.inputs['Distance'].default_value = .045
        color = paint(color, multiply(remap(occlusion.outputs['AO'], .95, .35), cavity),
                      mix_hex(dark, '000000', .45))
    edge_color = edge or mix_hex(light, 'ffffff', .12)
    if edge_amount:
        rounded = nodes.new('ShaderNodeBevel')
        rounded.samples = 8
        rounded.inputs['Radius'].default_value = .009
        flat = nodes.new('ShaderNodeNewGeometry')
        facing = nodes.new('ShaderNodeVectorMath')
        facing.operation = 'DOT_PRODUCT'
        link(rounded.outputs['Normal'], facing.inputs[0])
        link(flat.outputs['Normal'], facing.inputs[1])
        worn = remap(facing.outputs['Value'], .998, .955)
        chips = remap(noise(scale * 4.5, (1, 1, 1), 4), .36, .58)
        color = paint(color, multiply(multiply(worn, chips), edge_amount), edge_color)
    link(color, shader.inputs['Base Color'])

    grit = noise(scale * 15, grain, 2)
    link(remap(grit, 0, 1, max(.16, roughness - .08), min(1, roughness + .08)), shader.inputs['Roughness'])
    normal = nodes.new('ShaderNodeBump')
    normal.inputs['Strength'].default_value = .14
    normal.inputs['Distance'].default_value = bump
    link(grit, normal.inputs['Height'])
    link(normal.outputs['Normal'], shader.inputs['Normal'])
    return mat


WOOD = weathered('Salvaged chopping board', ('362a1d', '62472c', '967349'), 12, .66,
                 grain=(.55, 12, 8), marks='513c2e', threshold=.66, mark_grain=(.7, 6, 9),
                 fine=.45, edge='a2835c')
SAGE = weathered('Worn gray-green appliance paint', ('323a36', '4d5852', '67756b'), 27, .58,
                 marks='564d3f', threshold=.70, mark_grain=(4, 4, .65), bump=.001,
                 streaks=.30, edge='6f6457')
TRIM = weathered('Rubbed espresso cabinet rails', ('23201a', '3f3529', '665541'), 15, .65,
                 grain=(1, 7, 1), fine=.30, edge='7c6247')
DARKWOOD = weathered('Water-stained cabinet veneer', ('201b16', '3a2e22', '5a4531'), 16, .74,
                     grain=(6, 7, .43), fine=.45, marks='5f4a37', threshold=.72,
                     mark_grain=(6, 6, .37), edge='6e573f')
LAMINATE = weathered('Speckled dark granite-effect worktop', ('2e302e', '3d3f3b', '4f504b'), 36, .62,
                     fine=.55, fine_scale=5.0, edge='77756c', bump=.0008, cavity=.35)
ENAMEL = weathered('Chipped harvest ochre stove enamel', ('55412a', '85693f', 'a68a55'), 16, .44,
                   marks='4a3a2b', threshold=.72, mark_grain=(5, 4, .75), bump=.0006,
                   fine=.04, streaks=.55, edge='4c3b2e')
PATCH = weathered('Dark gray salvaged appliance panel', ('2d3133', '4e5352', '707470'), 15, .55,
                  marks='5c3e2a', threshold=.72, mark_grain=(4, 4, .7), fine=.08,
                  streaks=.30, edge='8a857a')
IRON = weathered('Pitted black cast iron', ('151717', '2b2e2d', '4d504c'), 38, .67, .43,
                 marks='5a4030', threshold=.71, bump=.0011, fine=.25, edge='65665f')
RUST = weathered('Rust at rubbed edges', ('33291e', '69452f', '9a6749'), 24, .74, .25, fine=.35)
STEEL = weathered('Scored dull sheet steel', ('3e403c', '777a74', 'a5a59b'), 26, .40, .69,
                  marks='564738', threshold=.71, mark_grain=(.68, 15, 12), bump=.0006, fine=.10)
HARDWARE = weathered('Dulled fasteners', ('53534b', '938d7a', 'b5ad94'), 43, .48, .65, fine=.10,
                     cavity=0, edge_amount=0)
SOOT = weathered('Soot and ash', ('171715', '242421', '3e3d38'), 28, .85, fine=.20, edge_amount=0)
GLASS = weathered('Smoke-darkened oven glass', ('111311', '1d201e', '3a3d39'), 11, .30, .16,
                  bump=.00015, fine=.12, streaks=.25, edge_amount=0)
STONE = weathered('Fractured dark granite', ('292b29', '484a47', '777a70'), 66, .83,
                  marks='2d302f', threshold=.67, bump=.0025)
STAVE = weathered('Old fruit press staves', ('563a28', '936a46', 'b28a60'), 21, .69,
                  grain=(4, 4, .5), marks='543c29', threshold=.66, mark_grain=(6, 6, .7))
CLAY = weathered('Banded soot-stained stoneware', ('493e2d', '786a51', '9b8b6d'), 34, .60,
                 marks='534432', threshold=.67, bump=.001)
GLAZE = weathered('Gray-green fired glaze', ('292e29', '464f43', '686f59'), 34, .43,
                  marks='514333', threshold=.71, mark_grain=(2, 2, .55))
CLOTH = weathered('Stained seal cloth', ('544836', '877a61', 'ae9e80'), 48, .93,
                  marks='6a5b43', threshold=.69, bump=.0005)
RED_STEEL = weathered('Flaking red machinery paint', ('362521', '683a2e', '885144'), 32, .58, .2,
                      marks='484740', threshold=.64, mark_grain=(3, 3, .65))
BAKE = weathered('Seasoned baking steel', ('242520', '484940', '777369'), 17, .60, .47,
                 marks='503929', threshold=.66)
PIZZA = weathered('Scorched refractory slab', ('655748', '95846b', 'ae9a79'), 46, .84,
                  marks='5f5140', threshold=.67, bump=.0018)


def scorch_stone(material):
    nodes = material.node_tree.nodes
    link = material.node_tree.links.new
    coords = nodes.new('ShaderNodeTexCoord').outputs['Object']
    distance = nodes.new('ShaderNodeVectorMath')
    distance.operation = 'DISTANCE'
    distance.inputs[1].default_value = (-.036, .015, .028)
    link(coords, distance.inputs[0])
    variation = nodes.new('ShaderNodeTexNoise')
    variation.inputs['Scale'].default_value = 21
    variation.inputs['Detail'].default_value = 3
    link(coords, variation.inputs['Vector'])
    jitter = nodes.new('ShaderNodeMath')
    jitter.operation = 'MULTIPLY_ADD'
    link(variation.outputs['Fac'], jitter.inputs[0])
    jitter.inputs[1].default_value = .082
    link(distance.outputs['Value'], jitter.inputs[2])
    mask = nodes.new('ShaderNodeMapRange')
    link(jitter.outputs[0], mask.inputs['Value'])
    mask.inputs['From Min'].default_value = .041
    mask.inputs['From Max'].default_value = .141
    mask.inputs['To Min'].default_value = .91
    mask.inputs['To Max'].default_value = 0
    base = nodes.get('Principled BSDF').inputs['Base Color']
    blend = nodes.new('ShaderNodeMixRGB')
    link(mask.outputs['Result'], blend.inputs[0])
    link(base.links[0].from_socket, blend.inputs[1])
    blend.inputs[2].default_value = rgb('5e5140')
    link(blend.outputs[0], base)


scorch_stone(PIZZA)


def mesh(name, verts, faces, mat, smooth=False):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    data.update()
    obj = bpy.data.objects.new(name, data)
    TARGET.objects.link(obj)
    if mat:
        data.materials.append(mat)
    if smooth:
        for polygon in data.polygons:
            polygon.use_smooth = True
    return obj


def bevel(obj, radius, segments=1):
    if radius:
        edge = obj.modifiers.new('Rounded worn edges', 'BEVEL')
        edge.width, edge.segments = radius, segments
        edge.harden_normals = True
        normal = obj.modifiers.new('Face-weighted normals', 'WEIGHTED_NORMAL')
        normal.keep_sharp = True
    return obj


def box(name, p, dims, mat, edge=.003, turn=0, seg=1):
    x, y, z = (d * .5 for d in dims)
    verts = [(-x,-y,-z), (x,-y,-z), (x,y,-z), (-x,y,-z),
             (-x,-y,z), (x,-y,z), (x,y,z), (-x,y,z)]
    faces = [(3,2,1,0), (4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)]
    obj = mesh(name, verts, faces, mat)
    obj.location = p
    obj.rotation_euler.z = turn
    return bevel(obj, edge, seg)


def rings(name, profile, mat, p=(0, 0, 0), n=40, irregular=0, assign=None, loop=False,
          smooth=True):
    """Revolve a connected cross section, with sealed first and last rings."""
    verts = []
    for radius, z in profile:
        for i in range(n):
            a = TAU * i / n
            ripple = irregular * (math.sin(a * 5 + 1.2) + .43 * math.sin(a * 13 + z * 12))
            r = radius * (1 + ripple)
            verts.append((r * math.cos(a), r * math.sin(a), z + irregular * radius * .4 * math.sin(a * 7)))
    faces = []
    for j in range(len(profile) if loop else len(profile) - 1):
        next_ring = (j + 1) % len(profile) * n
        for i in range(n):
            next_i = (i + 1) % n
            faces.append((j * n + i, j * n + next_i, next_ring + next_i, next_ring + i))
    if not loop:
        faces.extend([tuple(reversed(range(n))), tuple(range(len(verts) - n, len(verts)))])
    obj = mesh(name, verts, faces, mat, smooth)
    obj.location = p
    if not loop:
        for poly in obj.data.polygons[-2:]:
            poly.use_smooth = False
    if assign:
        for material in assign.values():
            if material.name not in obj.data.materials:
                obj.data.materials.append(material)
        for row, material in assign.items():
            for poly in obj.data.polygons[row*n:(row+1)*n]:
                poly.material_index = obj.data.materials.find(material.name)
    return obj


def disk(name, p, radius, depth, mat, n=32):
    rim = min(depth * .22, radius * .09)
    return rings(name, [(radius-rim,-depth/2), (radius,-depth/2+rim),
                        (radius,depth/2-rim), (radius-rim,depth/2)], mat, p, n)


def rod(name, a, b, radius, mat, n=16):
    a, b = Vector(a), Vector(b)
    obj = disk(name, (a+b)/2, radius, (b-a).length, mat, n)
    obj.rotation_euler = (b-a).to_track_quat('Z', 'Y').to_euler()
    return obj


def line(name, points, radius, mat, resolution=2):
    curve = bpy.data.curves.new(name, 'CURVE')
    curve.dimensions = '3D'
    curve.bevel_depth, curve.bevel_resolution = radius, resolution
    curve.use_fill_caps = True
    spline = curve.splines.new('POLY')
    spline.points.add(len(points)-1)
    for pt, coord in zip(spline.points, points):
        pt.co = (*coord, 1)
    obj = bpy.data.objects.new(name, curve)
    TARGET.objects.link(obj)
    curve.materials.append(mat)
    return obj


def bolt(x, y, z, radius=.007, side='front', mat=HARDWARE):
    direction = {'front': (0, -.004, 0), 'side': (.004, 0, 0), 'top': (0, 0, .004)}[side]
    p = Vector((x, y, z))
    rod('Hex fastener', p, p + Vector(direction), radius, mat, 6)


ASSETS = {}


def begin(name, label, center, size):
    global TARGET
    TARGET = bpy.data.collections.new(name)
    TARGET['Display name'] = label
    TARGET['Pivot'] = 'Bottom center. Front faces local -Y. Units are metres.'
    TARGET.asset_mark()
    ASSETS[name] = (TARGET, center, size)


def socket(name, at):
    empty = bpy.data.objects.new(name, None)
    empty.empty_display_type = 'CIRCLE'
    empty.empty_display_size = .055
    empty.location = at
    TARGET.objects.link(empty)


# Where each tool add-on stands on its station (bottom centre of the tool, metres).
# export_cooking_assets.py uses the same values for the in-game tool slots.
PREP_TOOL_ANCHORS = {
    'FruitPress': (-.735, .135, .846),
    'Mortar': (-.355, -.150, .846),
    'PastaMaker': (.395, .115, .846),
    'Crock': (.745, -.130, .846),
}
OVEN_TOOL_ANCHORS = {
    'BakingTray': (-.215, -.160, .930),
    'PizzaStone': (.205, -.160, .932),
}


def prep_station():
    """Two blocks wide, like the workbench it extends: a reclaimed kitchen base unit.

    Left: a cupboard. Middle: a bank of mismatched drawers. Right: open shelves.
    The worktop is long enough that the four tools have room between them.
    """
    begin('foodPrepStation', 'Food Preparation Station', (0, 0, .45), 2.30)
    sides = (-.948, -.322, .318, .948)
    box('Carcass back', (0,.296,.447), (1.90,.022,.722), DARKWOOD)
    for x in sides:
        box('Bearing side or divider', (x,.005,.432), (.038,.584,.748), TRIM, .004, seg=2)
    box('Recessed toe kick', (0,-.016,.060), (1.89,.519,.102), SOOT, .003)
    for x in sides:
        for y in (-.229,.247):
            box('Square timber foot', (x,y,.046), (.062,.062,.092), DARKWOOD, .004)

    # Worktop: one long speckled slab with a rounded, chipped front edge.
    box('Speckled worktop', (0,.003,.824), (1.98,.690,.044), LAMINATE, .012, seg=3)
    box('Worktop back upstand', (0,.336,.878), (1.98,.020,.085), LAMINATE, .006, seg=2)
    for x, width in [(-.55,.20),(.62,.13)]:
        box('Chipped worktop edge showing board', (x,-.341,.812), (width,.006,.016), WOOD, .002)

    # Left cupboard.
    cx, cw = -.635, .590
    box('Dark cupboard recess', (cx,-.273,.374), (cw,.018,.527), SOOT)
    box('Cupboard door panel', (cx,-.312,.372), (cw-.07,.030,.470), DARKWOOD, .004, seg=2)
    for x in (cx-cw/2+.025, cx+cw/2-.025):
        box('Cupboard door stile', (x,-.326,.374), (.050,.026,.528), TRIM, .006, seg=2)
    for z in (.128,.618):
        box('Cupboard door rail', (cx,-.326,z), (cw-.05,.026,.046), TRIM, .006, seg=2)
    for z in (.210,.540):
        box('Cupboard hinge', (cx-cw/2+.004,-.341,z), (.026,.010,.052), IRON, .002)
    box('Cupboard top drawer', (cx,-.312,.714), (cw,.034,.108), DARKWOOD, .008, seg=3)
    line('Cupboard drawer pull', [(cx-.07,-.329,.725),(cx-.065,-.355,.725),
         (cx+.065,-.355,.725),(cx+.07,-.329,.725)], .0065, HARDWARE, 2)
    line('Cupboard door pull', [(cx+.225,-.338,.430),(cx+.225,-.362,.433),
         (cx+.225,-.362,.530),(cx+.225,-.338,.533)], .0065, HARDWARE, 2)

    # Middle drawers: salvaged from different units, so they don't quite match.
    mx, mw = -.002, .600
    drawers = [(.714,.120,TRIM), (.520,.240,SAGE), (.252,.270,DARKWOOD)]
    for z, height, finish in drawers:
        box('Drawer front', (mx,-.312,z), (mw,.034,height-.012), finish, .008, seg=3)
        line('Drawer pull', [(mx-.07,-.329,z+height*.18),(mx-.065,-.355,z+height*.18),
             (mx+.065,-.355,z+height*.18),(mx+.07,-.329,z+height*.18)], .0065, HARDWARE, 2)
    box('Drawer bank shadow gap', (mx,-.292,.455), (mw+.004,.010,.68), SOOT)

    # Right: open shelves, with a drawer above to match the others.
    sx, sw = .633, .595
    box('Top drawer front', (sx,-.312,.714), (sw,.034,.108), SAGE, .008, seg=3)
    line('Top drawer pull', [(sx-.07,-.329,.725),(sx-.065,-.355,.725),
         (sx+.065,-.355,.725),(sx+.07,-.329,.725)], .0065, HARDWARE, 2)
    for z in (.130,.395):
        box('Open shelf', (sx,-.003,z), (sw,.551,.026), DARKWOOD, .004, seg=2)
        box('Worn shelf front edge', (sx,-.280,z+.001), (sw-.004,.012,.026), TRIM, .003)
    box('Shelf lip under drawer', (sx,-.285,.645), (sw,.014,.030), TRIM, .003)

    # A few signs of a hard life, kept to the side panels where they read as repairs.
    brace = box('Riveted diagonal side repair', (.976,.015,.400), (.012,.538,.046), RUST, .003)
    brace.rotation_euler.x = .72
    for y, z in [(-.155,.25),(.015,.40),(.181,.55)]:
        bolt(.984,y,z,.006,'side')
    box('Patched left side panel', (-.973,-.10,.30), (.010,.30,.24), PATCH, .004, seg=2)

    # Chopping board in the middle of the worktop, between the tools.
    box('Scored chopping board', (.010,-.115,.860), (.360,.240,.027), WOOD, .006, -.06, seg=2)
    for _ in range(14):
        x, y = RNG.uniform(-.13,.14), RNG.uniform(-.19,-.05)
        line('Knife scoring on chopping board', [(x,y,.874),(x+.022,y+.012,.874)], .0005, DARKWOOD, 1)
    for name, at in PREP_TOOL_ANCHORS.items():
        socket('ToolAnchor_' + name, at)


def oven():
    """A full-size retro range, like the vanilla kitchen ovens, refitted to burn wood.

    It fills the block (the vanilla stoves do), with rounded enamel corners. The
    conversion shows in the iron cooktop, the flue on the rear plate, the heavy
    door and the ash drawer, instead of patches and bolts everywhere.
    """
    begin('cookingOven', 'Wood-Fired Oven', (0, 0, .58), 1.62)
    # Body: rounded retro shell standing on a recessed plinth.
    box('Rounded enamel range body', (0,.020,.480), (.945,.800,.800), ENAMEL, .030, seg=4)
    box('Recessed plinth', (0,.050,.045), (.900,.700,.090), SOOT, .006, seg=2)
    box('Chrome kick strip', (0,-.296,.070), (.880,.010,.026), STEEL, .004, seg=2)

    # Cooktop: heavy cast-iron plate with rounded edges and two lids.
    box('Cast iron cooktop', (0,.010,.893), (.958,.830,.036), IRON, .012, seg=3)
    box('Enamel lip under cooktop', (0,-.394,.866), (.945,.020,.026), ENAMEL, .008, seg=2)
    for x, y, r in [(-.215,-.160,.140),(.205,-.160,.150)]:
        disk('Cast hotplate lid', (x,y,.920), r, .018, IRON, 48)
        for ratio in (.64,.88):
            line('Seated cast lid channel', [(x+r*ratio*math.cos(a),y+r*ratio*math.sin(a),.929)
                 for a in (TAU*i/56 for i in range(57))], .0018, SOOT, 1)
        box('Lifter slot in lid', (x,y,.930), (.056,.011,.003), SOOT, .001)
    box('Rear warming plate', (-.215,.185,.917), (.300,.200,.012), PATCH, .006, seg=2)
    box('Flue plate', (.205,.185,.918), (.250,.200,.014), SOOT, .006, seg=2)
    rings('Flue collar', [(.066,0),(.066,.020),(.054,.024),(.050,.024),(.048,.006)], RUST,
          (.205,.185,.924), 36, loop=True)
    rings('Short stovepipe', [(.052,0),(.050,.140),(.051,.146),(.046,.146),(.046,0)], IRON,
          (.205,.185,.938), 36, loop=True)
    rings('Stovepipe join band', [(.053,0),(.053,.016),(.050,.016),(.050,0)], STEEL,
          (.205,.185,1.010), 36, loop=True)

    # Backguard with the original (dead) controls, like the vanilla retro stoves.
    box('Rounded backguard', (0,.395,1.000), (.945,.070,.190), ENAMEL, .022, seg=4)
    box('Control fascia', (0,.358,.995), (.870,.010,.120), PATCH, .010, seg=3)
    box('Dead clock bezel', (0,.351,1.000), (.200,.010,.070), STEEL, .008, seg=2)
    box('Sun-faded clock face', (0,.345,1.000), (.170,.004,.046), GLASS, .004)
    for x in (-.330,-.220,.220,.330):
        rod('Range dial', (x,.355,.995), (x,.326,.995), .026, IRON, 20)
        box('Dial pointer', (x,.325,1.007), (.004,.002,.012), HARDWARE, 0)

    # Front: enamel control band, heavy oven door, ash drawer.
    box('Door surround', (0,-.383,.470), (.870,.020,.580), SOOT, .010, seg=2)
    box('Heavy oven door', (0,-.404,.472), (.840,.042,.548), ENAMEL, .022, seg=4)
    box('Door window frame', (0,-.428,.505), (.560,.012,.270), STEEL, .014, seg=3)
    box('Soot-stained door glass', (0,-.434,.505), (.500,.006,.210), GLASS, .010, seg=2)
    line('Chrome oven door handle', [(-.300,-.426,.705),(-.296,-.462,.708),
         (.296,-.462,.708),(.300,-.426,.705)], .012, STEEL, 3)
    box('Firebox latch', (.385,-.430,.560), (.022,.016,.120), IRON, .005, seg=2)
    rod('Latch knob', (.385,-.438,.605), (.385,-.470,.605), .012, HARDWARE, 12)
    box('Ash drawer opening', (0,-.383,.135), (.870,.020,.100), SOOT, .006)
    box('Ash drawer', (0,-.400,.137), (.840,.032,.088), ENAMEL, .012, seg=3)
    box('Air vent slider', (0,-.418,.140), (.300,.010,.040), IRON, .008, seg=2)
    for x in (-.110,-.066,-.022,.022,.066,.110):
        box('Air slot', (x,-.424,.141), (.020,.002,.020), SOOT, .003)
    for name, at in OVEN_TOOL_ANCHORS.items():
        socket('ToolAnchor_' + name, at)


def mortar():
    begin('toolMortarAndPestle', 'Mortar and Pestle', (0,0,.101), .45)
    bowl=rings('Chisel-cut granite bowl', [(.076,0),(.098,.006),(.113,.031),(.129,.064),(.129,.112),
               (.125,.128),(.109,.129),(.103,.112),(.097,.086),(.074,.055),(.038,.041),(.005,.040)],
               STONE,n=12,irregular=.043,smooth=False)
    for polygon in bowl.data.polygons[7*12:-2]:
        polygon.use_smooth=True
    pestle=rings('Reused hardwood tool handle', [(.017,0),(.024,.006),(.025,.039),(.019,.067),(.015,.119),
               (.016,.173),(.020,.183),(.018,.197),(.010,.201)],
                 WOOD,(-.044,-.026,.047),n=18,irregular=.012)
    pestle.rotation_euler=Vector((.66,.19,.80)).to_track_quat('Z','Y').to_euler()


def pasta_maker():
    begin('toolPastaMaker', 'Pasta Maker', (.028,0,.086), .43)
    box('Dented angle-braced base', (-.021,0,.010), (.225,.168,.018), IRON, .002)
    box('Raised steel feed deck', (-.020,-.007,.030), (.186,.137,.009), STEEL, .002)
    for x in (-.112,.080):
        box('Industrial cheek plate with chipped red paint', (x,.001,.082), (.021,.124,.139), RED_STEEL, .003)
        disk_end = disk('Circular roller bearing', (x+(.015 if x>0 else -.015),-.013,.108), .029,.012,IRON,24)
        disk_end.rotation_euler.y = math.pi/2
        for y in (-.043,.044):
            bolt(x,y,.153,.0045,'top')
    for z,y in [(.083,-.035),(.123,-.019)]:
        rod('Steel dough roller', (-.105,y,z),(.075,y,z),.016,STEEL,24)
        for x in (-.090,.050):
            rod('Dark collar on roller', (x,y,z),(x+.006,y,z),.0165,IRON,18)
    box('Folded steel roller guard', (-.017,.027,.151), (.186,.064,.009), PATCH, .002)
    box('Scuffed exit plate', (-.017,-.057,.061), (.169,.049,.008), STEEL, .002)
    box('Ersatz stabilizing clamp', (-.120,-.067,.016), (.025,.051,.016), RUST, .001)
    line('Repaired hand crank', [(.093,-.010,.116),(.130,-.010,.116),(.140,.008,.131),
                                 (.140,.047,.179),(.153,.057,.185),(.175,.057,.185)],.007,HARDWARE)
    rod('Crank wood grip', (.170,.057,.185),(.227,.057,.185),.013,DARKWOOD,24)


def fruit_press():
    begin('toolFruitPress', 'Fruit Press', (0,0,.208), .60)
    for x in (-.126,.126):
        box('Bolted angle stock foot', (x,0,.011), (.075,.165,.022), IRON, .002)
        box('Rectangular welded upright', (x,.012,.172), (.026,.035,.320), IRON, .002)
        for y in (-.055,.052):
            bolt(x,y,.024,.006,'top',RUST)
        gusset=box('Side brace of scavenged angle stock', (x,.045,.065), (.014,.095,.027), RUST, .001)
        gusset.rotation_euler.x=-.82
    box('Heavy welded top cross member', (0,.012,.324), (.287,.044,.036), IRON, .003)
    for x in (-.114,.112):
        box('Flat repair plate over top weld', (x,-.013,.320), (.045,.010,.052), PATCH, .001)
        bolt(x,-.019,.321,.006,'front')
    rings('Pressed steel drain basin', [(.107,.031),(.114,.037),(.111,.056),(.103,.058),(.098,.047),(.010,.044)], IRON, n=48)
    box('Juice outlet lip', (.018,-.127,.043), (.039,.055,.009), STEEL, .003)
    for i in range(18):
        a=TAU*i/18
        r=.092
        box('Oak basket stave', (r*math.cos(a),r*math.sin(a),.126),
            (.013,.027,.149+RNG.uniform(-.003,.003)), STAVE if i != 13 else DARKWOOD, .0015, a)
    for z in (.079,.172):
        rings('Riveted iron basket band', [(.101,z-.008),(.102,z-.006),(.102,z+.006),
              (.101,z+.008),(.096,z+.008),(.096,z-.008)], IRON, n=48, loop=True)
        for x in (-.042,.047):
            y=-math.sqrt(.102**2-x*x)
            bolt(x,y,z,.005)
    disk('Oak press plate', (0,0,.184), .081,.020, WOOD, 40)
    disk('Thread stop cast collar', (0,.012,.337), .029,.038, RUST, 8)
    rod('Press screw', (0,.012,.191),(0,.012,.401),.013,STEEL)
    thread=[]
    for i in range(195):
        a=i*TAU/16
        thread.append((.013*math.cos(a),.012+.013*math.sin(a),.197+i*.00078))
    line('Visible coarse screw thread',thread,.0023,IRON,2)
    rod('Sliding T handle', (-.102,.012,.394),(.104,.012,.394),.007,STEEL)
    for x in (-.108,.110):
        rod('T handle end stop', (x-.006,.012,.394),(x+.006,.012,.394),.014,RUST)


def crock():
    begin('toolFermentingCrock', 'Fermenting Crock', (0,0,.109), .37)
    rings('Straight-sided glazed fermentation jar', [(.085,0),(.097,.006),(.102,.017),(.104,.024),(.104,.143),
               (.102,.157),(.087,.174),(.087,.193),(.080,.195),(.073,.189),(.070,.062),(.005,.045)],
          CLAY,n=36,irregular=.008,assign={2:GLAZE,3:GLAZE,4:GLAZE,5:GLAZE,6:GLAZE,7:GLAZE,8:GLAZE})
    for s in (-1,1):
        line('Squarish ceramic carry handle', [(s*.097,0,.149),(s*.117,0,.149),(s*.124,0,.136),
              (s*.122,0,.120),(s*.111,0,.112),(s*.101,0,.112)],.009,GLAZE,1)
    rings('Cloth gasket beneath metal lid', [(.085,.184),(.091,.185),(.092,.193),(.086,.196)],
          CLOTH,n=38,irregular=.021)
    rings('Scavenged stamped lid', [(.091,.192),(.094,.194),(.094,.202),(.090,.205),(.075,.204),
          (.071,.209),(.064,.211),(.008,.211)],PATCH,n=38,irregular=.012)
    rings('Clamp band at the neck', [(.089,.182),(.090,.190),(.087,.190),(.086,.182)],IRON,n=36,loop=True)
    box('External wire clasp bracket', (.055,-.080,.187), (.028,.010,.019), STEEL, .001, .50)
    line('Clasp lever on aged lid',[(.059,-.087,.181),(.067,-.080,.191),(.067,-.067,.211),
         (.055,-.053,.216),(.049,-.047,.212)],.0026,HARDWARE,1)


def tray():
    begin('toolBakingTray', 'Baking Tray', (0,0,.015), .62)
    verts=[]
    profile=[(.214,.139,.014,.004),(.231,.154,.016,.027),(.228,.153,.014,.030),
             (.220,.146,.012,.028),(.207,.133,.010,.009),(.203,.129,.010,.008)]
    steps=5
    for x,y,r,z in profile:
        for corner in range(4):
            center=(corner+.5)*math.pi/2
            ox=math.copysign(x-r,math.cos(center))
            oy=math.copysign(y-r,math.sin(center))
            for j in range(steps):
                a=(corner+j/(steps-1))*math.pi/2
                dent = -.004*math.exp(-((corner+j/(steps-1)-2.15)/.18)**2)
                verts.append((ox+r*math.cos(a),oy+r*math.sin(a)+dent*.68,z+dent*.45))
    n=steps*4
    faces=[tuple(reversed(range(n)))]
    for row in range(len(profile)-1):
        for i in range(n):
            a,b=row*n+i,row*n+(i+1)%n
            faces.append((a,b,b+n,a+n))
    faces.append(tuple(range(len(verts)-n,len(verts))))
    pan=mesh('Pressed steel tray with rolled lip',verts,faces,BAKE)
    pan.data.materials.append(IRON)
    for polygon in pan.data.polygons[1+n:1+3*n]:
        polygon.material_index=1
    bevel(pan,.0015,2)


def pizza_stone():
    begin('toolPizzaStone', 'Pizza Stone', (0,0,.014), .56)
    outline=[(-.179,-.148),(-.158,-.163),(.144,-.163),(.170,-.147),(.178,-.120),(.179,.123),
             (.157,.158),(-.018,.161),(-.126,.160),(-.143,.151),(-.164,.131),(-.181,.118)]
    verts=[(x*scale,y*scale,z) for scale,z in [(.988,.001),(1,.005),(1,.021),(.982,.026)] for x,y in outline]
    n=len(outline)
    faces=[tuple(reversed(range(n)))]
    for level in range(3):
        for i in range(n):
            a=level*n+i
            b=level*n+(i+1)%n
            faces.append((a,b,b+n,a+n))
    faces.append(tuple(range(3*n,4*n)))
    mesh('Cut-to-size chipped rectangular refractory stone',verts,faces,PIZZA)


prep_station()
oven()
mortar()
pasta_maker()
fruit_press()
crock()
tray()
pizza_stone()


def instance(scene, asset, position=(0,0,0), turn=0):
    collection=ASSETS[asset][0]
    obj=bpy.data.objects.new(collection['Display name'],None)
    obj.instance_type='COLLECTION'
    obj.instance_collection=collection
    obj.empty_display_size=.1
    obj.location=position
    obj.rotation_euler.z=turn
    scene.collection.objects.link(obj)
    return obj


def light(scene, name, p, target, energy, size, color):
    data=bpy.data.lights.new(name,'AREA')
    data.energy, data.shape, data.size, data.color=energy,'DISK',size,color
    obj=bpy.data.objects.new(name,data)
    obj.location=p
    obj.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    scene.collection.objects.link(obj)
    return obj


def camera(scene, p, target, orthographic=None, lens=48):
    data=bpy.data.cameras.new(scene.name)
    obj=bpy.data.objects.new('Preview camera',data)
    scene.collection.objects.link(obj)
    scene.camera=obj
    aim(obj,p,target)
    data.lens=lens
    if orthographic:
        data.type='ORTHO'
        data.ortho_scale=orthographic
    return obj


def aim(obj,p,target):
    obj.location=p
    obj.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler()


def setup(scene,samples):
    scene.render.engine='CYCLES'
    scene.cycles.samples=samples
    scene.cycles.use_denoising=True
    scene.cycles.max_bounces=5
    scene.render.image_settings.file_format='PNG'
    scene.render.image_settings.color_mode='RGB'
    scene.render.resolution_percentage=100
    world=bpy.data.worlds.new(scene.name+' ambient')
    world.use_nodes=True
    world.node_tree.nodes['Background'].inputs[0].default_value=(.59,.64,.70,1)
    world.node_tree.nodes['Background'].inputs[1].default_value=.32
    scene.world=world


def build_kitchen():
    global TARGET
    TARGET=bpy.data.collections.new('Kitchen set dressing — preview only')
    KITCHEN.collection.children.link(TARGET)
    plaster=weathered('Water-stained plaster',('3b3c39','5f6054','79786d'),7,.93,marks='4b4538',threshold=.69)
    grout=weathered('Old tile grout',('3a3934','4a4840','605e55'),13,.91)
    floor=weathered('Old dark vinyl floor',('353937','5f615a','7d7e70'),9,.77,marks='514a3d',threshold=.63)
    tiles=[weathered('Mismatched backsplash '+str(i), colors, 17,.65,marks='777067',threshold=.71)
           for i,colors in enumerate([('4b463f','777468','908a7d'),('484b47','6d7067','888a80'),
                                      ('51493d','81735c','978971'),('414845','65726b','818882')])]
    box('Back wall plaster', (0,.518,1.44), (12,.13,3), plaster,0)
    box('Grout bed', (0,.435,1.177), (8.01,.012,.695), grout,0)
    for row in range(5):
        for col in range(53):
            x=(col-26)*.151
            z=.896+row*.14
            box('Old ceramic backsplash tile',(x,.427+RNG.uniform(-.001,.001),z),(.146,.017,.135),RNG.choice(tiles),.002)
    for x,z in [(-1.12,1.177),(-.84,1.316),(.52,1.176),(1.35,.896),(1.72,1.457)]:
        line('Hairline tile fracture',[(x-.06,.417,z+.047),(x-.024,.416,z+.011),(x+.012,.416,z+.020),
                                      (x+.033,.416,z-.025),(x+.060,.417,z-.041)],.0009,grout,1)
    box('Floor substrate', (0,-1,-.051), (8,7,.100), grout,0)
    for col in range(14):
        for row in range(10):
            box('Worn floor tile', ((col-7)*.38,-3.03+row*.38,-.004),(.376,.376,.008),floor,.001)
    lx = -2.350  # plain kitchen counter to the left of the prep station
    box('Left reclaimed counter',(lx,.032,.438),(.653,.64,.836),DARKWOOD,.012)
    box('Left counter edge',(lx,.007,.836),(.675,.688,.043),PATCH,.005)
    for z in (.222,.653):
        box('Old side cabinet inset',(lx,-.300,z),(.59,.031,.126 if z>.5 else .565),DARKWOOD,.005)
        box('Salvaged handle',(lx+.001,-.326,z+.038),(.128,.018,.018),HARDWARE,.004)
    box('Countertop washing basin',(lx-.019,.016,.866),(.452,.405,.020),STEEL,.033)
    box('Dark basin recess',(lx-.018,.010,.879),(.346,.290,.010),IRON,.029)
    line('Old tap', [(lx-.025,.174,.880),(lx-.025,.174,1.026),(lx-.025,.148,1.080),
                     (lx-.025,.084,1.096),(lx-.025,.033,1.061),(lx-.025,.026,1.020)],.010,HARDWARE)
    for i in range(8):
        x = -2.342 + i * .493
        box('Upper cabinet', (x,.331,1.898),(.481,.219,.650),DARKWOOD,.009)
        box('Framed upper door', (x,.212,1.898),(.447,.032,.607),TRIM,.008)
        box('Recessed upper door panel', (x,.190,1.898),(.370,.020,.530),DARKWOOD,.006)
        rod('Salvaged upper pull', (x+.150,.169,1.676),(x+.150,.169,1.763),.006,HARDWARE)
    # Stations sit on the block grid: the prep station spans two blocks, the oven one.
    prep, range_ = Vector((-1.0,.039,0)), Vector((.5,.042,0))
    instance(KITCHEN,'foodPrepStation',prep)
    instance(KITCHEN,'cookingOven',range_)
    # Tools where the game shows them, with the same yaw as CookingBundleBuilder.cs.
    for anchor, asset, yaw in [('Mortar','toolMortarAndPestle',-12),('PastaMaker','toolPastaMaker',0),
                               ('FruitPress','toolFruitPress',-8),('Crock','toolFermentingCrock',18)]:
        instance(KITCHEN,asset,prep+Vector(PREP_TOOL_ANCHORS[anchor]),-math.radians(yaw))
    for anchor, asset, yaw in [('BakingTray','toolBakingTray',90),('PizzaStone','toolPizzaStone',0)]:
        instance(KITCHEN,asset,range_+Vector(OVEN_TOOL_ANCHORS[anchor]),-math.radians(yaw))
    setup(KITCHEN,42)
    KITCHEN.world.node_tree.nodes['Background'].inputs[1].default_value=.13
    KITCHEN.view_settings.exposure=-.35
    camera(KITCHEN,(1.75,-4.95,1.95),(-.62,.015,.78),lens=44)
    light(KITCHEN,'Window daylight',(-3.30,-1.06,2.59),(-.90,.08,.65),235,.85,(1,.90,.79))
    light(KITCHEN,'Cool doorway bounce',(1.90,-2.92,2.08),(-.12,.12,.71),66,1.40,(.78,.86,1))
    light(KITCHEN,'High reflected light',(.6,.07,2.97),(0,-.12,.7),56,.75,(1,.94,.83))


build_kitchen()


STUDIO = bpy.data.scenes.new('Individual asset review')
STUDIO.unit_settings.system='METRIC'
setup(STUDIO,32)
TARGET = STUDIO.collection
studio_floor=weathered('Neutral worn concrete',('323533','494d49','63655e'),6,.82)
review_backdrop=box('Review backdrop', (0,0,-.022), (200,200,.042), studio_floor,0)
studio_cam=camera(STUDIO,(2,-3,2),(0,0,.3),orthographic=1.3)
studio_lights=[light(STUDIO,'Key',(-1,-1.5,2), (0,0,.2),100,1.5,(1,.91,.81)),
               light(STUDIO,'Fill',(1,-1,1), (0,0,.2),60,1.7,(.81,.91,1)),
               light(STUDIO,'Rim',(.8,1.4,2), (0,0,.2),100,1.4,(1,.92,.81))]
instances={name:instance(STUDIO,name) for name in ASSETS}


def render(scene, name, width, height):
    bpy.context.window.scene=scene
    scene.render.resolution_x=width
    scene.render.resolution_y=height
    scene.render.filepath=str(OUTPUT / (name+'.png'))
    bpy.ops.render.render(write_still=True)


def configure_view(name):
    _, center, size=ASSETS[name]
    aim(studio_cam,(center[0]+2.0*size,center[1]-3.0*size,center[2]+1.75*size),center)
    studio_cam.data.ortho_scale=size
    for light_obj, direction, power, width in zip(studio_lights,
            [(-1,-1.5,2),(1,-1,1),(.8,1.4,2)],[114,46,84],[.85,1.08,.88]):
        aim(light_obj,Vector(center)+Vector(direction)*size,center)
        light_obj.data.energy=power*size**2
        light_obj.data.size=width*size
    for asset,obj in instances.items():
        obj.hide_render=asset!=name
        obj.hide_viewport=asset!=name


for asset, (collection, center, size) in ASSETS.items():
    # Each source scene links the original geometry at its origin for direct editing.
    editable = bpy.data.scenes.new('Model · ' + collection['Display name'])
    editable.unit_settings.system = 'METRIC'
    editable.collection.children.link(collection)
    setup(editable,20)
    camera(editable, Vector(center) + Vector((2,-3,1.75))*size, center, orthographic=size)
    light(editable,'Editor key', Vector(center)+Vector((-1,-1.5,2))*size, center,
          105*size**2,1.25*size,(1,.91,.81))


configure_view('foodPrepStation')
bpy.context.window.scene=KITCHEN
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.region_3d.view_perspective='CAMERA'
bpy.ops.wm.save_as_mainfile(filepath=str(HERE/'cooking-stations-and-tools.blend'))
render(KITCHEN,'kitchen-preview',1500,960)
for asset in ASSETS:
    configure_view(asset)
    render(STUDIO,asset,432,432)
STUDIO.render.film_transparent=True
STUDIO.render.image_settings.color_mode='RGBA'
review_backdrop.hide_render=True
for asset in ASSETS:
    configure_view(asset)
    render(STUDIO,asset+'-icon-ref',720,720)
