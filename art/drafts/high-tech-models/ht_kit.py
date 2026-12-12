"""Shared materials and shape helpers for the High Tech model drafts.

Units are metres (1 Blender unit = 1 game block). Colours are sRGB hex values,
converted to linear for Blender, like the cooking and farming scripts.

The look, matched to the vanilla 7 Days to Die weapons and stations: salvaged
pre-war hardware that has been used hard. Paint is chipped through to bare
metal on every edge, there's rust and oily grime in the corners, dust on the
tops, scratches everywhere, and repairs made with tape, wire and odd bolts.
Nothing is glossy except glass and the glowing Power Core parts.

Shapes get their definition from rounded, smooth-shaded bevels, filleted
outlines, and real holes, slots and vents cut with booleans (see `cut`).
"""

import math
import random

import bmesh
import bpy
from mathutils import Matrix, Quaternion, Vector, noise

TAU = math.tau
RNG = random.Random(4417)
TARGET = None
ASSETS = {}

# Boolean cutters live here, outside the asset collections, so they never render.
CUTTERS = bpy.data.collections.new('Boolean cutters')
CUTTERS.hide_render = True


def rgb(hex_color, alpha=1):
    srgb = (int(hex_color[n:n + 2], 16) / 255 for n in (0, 2, 4))
    return tuple(c / 12.92 if c < 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb) + (alpha,)


def mix_hex(a, b, t):
    pa = [int(a[n:n + 2], 16) for n in (0, 2, 4)]
    pb = [int(b[n:n + 2], 16) for n in (0, 2, 4)]
    return ''.join(f'{round(x + (y - x) * t):02x}' for x, y in zip(pa, pb))


# ---------------------------------------------------------------- material nodes

class Graph:
    """Small helper for building shader node trees."""

    def __init__(self, mat):
        mat.use_nodes = True
        self.tree = mat.node_tree
        self.nodes = self.tree.nodes
        self.shader = self.nodes.get('Principled BSDF')
        self.coords = self.nodes.new('ShaderNodeTexCoord').outputs['Object']

    def link(self, a, b):
        self.tree.links.new(a, b)

    def set(self, socket, value):
        if isinstance(value, (int, float, tuple)):
            socket.default_value = value
        else:
            self.link(value, socket)

    def noise(self, scale, axes=(1, 1, 1), detail=3, roughness=.55, distortion=0.0, offset=0.0):
        vector = self.coords
        if axes != (1, 1, 1) or offset:
            stretch = self.nodes.new('ShaderNodeVectorMath')
            stretch.operation = 'MULTIPLY_ADD'
            self.link(self.coords, stretch.inputs[0])
            stretch.inputs[1].default_value = axes
            stretch.inputs[2].default_value = (offset, offset * 1.7, offset * 2.3)
            vector = stretch.outputs['Vector']
        texture = self.nodes.new('ShaderNodeTexNoise')
        texture.inputs['Scale'].default_value = scale
        texture.inputs['Detail'].default_value = detail
        texture.inputs['Roughness'].default_value = roughness
        texture.inputs['Distortion'].default_value = distortion
        self.link(vector, texture.inputs['Vector'])
        return texture.outputs['Fac']

    def remap(self, value, low, high, to_low=0.0, to_high=1.0):
        node = self.nodes.new('ShaderNodeMapRange')
        node.clamp = True
        self.link(value, node.inputs['Value'])
        node.inputs['From Min'].default_value = low
        node.inputs['From Max'].default_value = high
        self.set(node.inputs['To Min'], to_low)
        self.set(node.inputs['To Max'], to_high)
        return node.outputs['Result']

    def math(self, operation, a, b=0.0):
        node = self.nodes.new('ShaderNodeMath')
        node.operation = operation
        node.use_clamp = operation in {'MULTIPLY', 'ADD'} and False
        self.set(node.inputs[0], a)
        self.set(node.inputs[1], b)
        return node.outputs[0]

    def mul(self, a, b):
        return self.math('MULTIPLY', a, b)

    def add(self, a, b):
        return self.math('ADD', a, b)

    def fmix(self, factor, a, b):
        """Mix two floats (or float sockets)."""
        return self.remap(factor, 0, 1, a, b)

    def mix(self, factor, a, b, blend='MIX'):
        node = self.nodes.new('ShaderNodeMixRGB')
        node.blend_type = blend
        self.set(node.inputs[0], factor)
        self.set(node.inputs[1], rgb(a) if isinstance(a, str) else a)
        self.set(node.inputs[2], rgb(b) if isinstance(b, str) else b)
        return node.outputs['Color']

    def ramp(self, value, stops):
        node = self.nodes.new('ShaderNodeValToRGB')
        gradient = node.color_ramp
        gradient.elements.remove(gradient.elements[1])
        for index, (position, color) in enumerate(stops):
            entry = gradient.elements[0] if index == 0 else gradient.elements.new(position)
            entry.position = position
            entry.color = rgb(color)
        self.link(value, node.inputs['Fac'])
        return node.outputs['Color']

    def edges(self, radius):
        """1 on rounded-over edges, 0 on flat faces (bevel normal vs true normal)."""
        rounded = self.nodes.new('ShaderNodeBevel')
        rounded.samples = 8
        rounded.inputs['Radius'].default_value = radius
        flat = self.nodes.new('ShaderNodeNewGeometry')
        facing = self.nodes.new('ShaderNodeVectorMath')
        facing.operation = 'DOT_PRODUCT'
        self.link(rounded.outputs['Normal'], facing.inputs[0])
        self.link(flat.outputs['Normal'], facing.inputs[1])
        return self.remap(facing.outputs['Value'], .997, .93)

    def cavity(self, distance):
        """1 in corners and crevices, 0 in the open."""
        occlusion = self.nodes.new('ShaderNodeAmbientOcclusion')
        occlusion.samples = 12
        occlusion.only_local = True
        occlusion.inputs['Distance'].default_value = distance
        return self.remap(occlusion.outputs['AO'], .96, .45)

    def facing_up(self):
        geometry = self.nodes.new('ShaderNodeNewGeometry')
        split = self.nodes.new('ShaderNodeSeparateXYZ')
        self.link(geometry.outputs['Normal'], split.inputs[0])
        return self.remap(split.outputs['Z'], .35, .9)


def weathered(name, colors, scale, roughness, metal=0.0, grain=(1, 1, 1), bump=.0012,
              marks=None, threshold=.61, mark_grain=(1, 1, 1), fine=.16, fine_scale=1.0,
              edge=None, edge_amount=.6, streaks=0.0, cavity=.6,
              under=None, chips=0.0, rust=0.0, dust=.2, scratches=0.0, edge_radius=.008,
              variation=.75):
    """A used, matte surface in layers, like vanilla's painted metal:

    colour variation at three scales, then paint chipped through to `under`
    (hex, metallic, roughness) along edges and in patches, rust in chips and
    corners, oily grime in crevices, dust on upward faces, and fine scratches.
    Edges of unpainted materials get a lighter, worn highlight instead.
    """
    dark, mid, light = colors
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = rgb(mid)
    g = Graph(mat)

    # Base colour: broad blotches, mid-scale mottling and fine speckle.
    broad = g.noise(scale * .2, grain, 3)
    color = g.ramp(broad, [(.28, mix_hex(mid, dark, .55)), (.5, mid), (.72, mix_hex(mid, light, .45))])
    mottle = g.noise(scale * 1.1, grain, 5, .6)
    color = g.mix(g.remap(mottle, .3, .7, 0, variation), color, mix_hex(mid, dark, .7), 'MULTIPLY')
    if fine:
        speck = g.noise(scale * 3 * fine_scale, grain, 6, .7)
        color = g.mix(g.mul(g.remap(speck, .5, .7), fine), color, dark)
    if streaks:
        drips = g.remap(g.noise(scale * .5, (12, 12, .15), 4), .58, .74)
        sources = g.remap(g.noise(scale * .3, (1, 1, .5), 2), .46, .6)
        color = g.mix(g.mul(g.mul(drips, sources), streaks), color, mix_hex(dark, '1a120a', .5))
    if marks:
        flecks = g.remap(g.noise(scale * 2.3, mark_grain, 4), threshold - .05, threshold)
        cluster = g.remap(g.noise(scale * .35, (1, 1, 1), 2), .48, .62)
        color = g.mix(g.mul(flecks, cluster), color, marks)

    metallic, rough = metal, roughness
    grit = g.noise(scale * 9, grain, 4, .6)
    rough = g.remap(grit, .3, .7, max(.05, roughness - .1), min(1, roughness + .1))
    height = g.mul(grit, .15)

    edge_mask = g.edges(edge_radius)
    chip_noise = g.noise(scale * 2.6, (1, 1, 1), 8, .62, offset=3.1)
    if under:
        under_hex, under_metal, under_rough = under
        # Paint chips: frayed along edges, plus a few random patches.
        along_edges = g.remap(g.add(g.mul(edge_mask, .55 + chips * .35), chip_noise), 1.0, 1.04)
        patches = g.remap(g.noise(scale * .7, (1, 1, 1), 7, .65, offset=7.7), .76 - chips * .08,
                          .77 - chips * .08)
        chipped = g.math('MAXIMUM', along_edges, g.mul(patches, chips * .7))
        bare = g.ramp(g.noise(scale * 4, (1, 1, 1), 5), [(.35, mix_hex(under_hex, '000000', .35)),
                                                         (.65, mix_hex(under_hex, 'ffffff', .12))])
        color = g.mix(chipped, color, bare)
        metallic = g.fmix(chipped, metal, under_metal)
        rough = g.fmix(chipped, rough, under_rough)
        height = g.add(height, g.mul(g.math('SUBTRACT', 1, chipped), .5))
    else:
        chipped = None
        if edge_amount:
            worn = g.mul(g.mul(edge_mask, g.remap(chip_noise, .35, .6)), edge_amount)
            color = g.mix(worn, color, edge or mix_hex(light, 'ffffff', .15))
            rough = g.fmix(worn, rough, max(.08, roughness - .15))

    if scratches:
        lines_x = g.remap(g.noise(scale * 2.5, (.06, 1, 1), 2, .4, offset=1.3), .615, .63)
        lines_y = g.remap(g.noise(scale * 2.5, (1, .06, 1), 2, .4, offset=5.9), .615, .63)
        where = g.remap(g.noise(scale * .4, (1, 1, 1), 2, offset=2.2), .45, .62)
        scratch = g.mul(g.mul(g.math('MAXIMUM', lines_x, lines_y), where), scratches)
        shine = under[0] if under else mix_hex(light, 'ffffff', .25)
        color = g.mix(scratch, color, mix_hex(shine, 'ffffff', .1))
        if under:
            metallic = g.fmix(scratch, metallic, under[1])
        rough = g.fmix(scratch, rough, max(.15, roughness - .2))
        height = g.math('SUBTRACT', height, g.mul(scratch, .3))

    crevice = g.cavity(.06)
    if rust:
        spread = g.noise(scale * .8, (1, 1, 1), 6, .6, offset=4.4)
        seed = g.add(spread, g.mul(g.add(crevice, chipped if chipped else g.mul(edge_mask, .5)), .35))
        rusty = g.mul(g.remap(seed, .92 - rust * .3, 1.0 - rust * .3), min(1, rust * 1.5))
        rust_tone = g.ramp(g.noise(scale * 3.5, (1, 1, 1), 6), [(.3, '2c160b'), (.55, '5e2e14'), (.78, '8f5427')])
        color = g.mix(rusty, color, rust_tone)
        metallic = g.fmix(rusty, metallic, 0.0)
        rough = g.fmix(rusty, rough, .95)
        height = g.add(height, g.mul(g.mul(rusty, spread), .5))
    if cavity:
        grime = g.mul(crevice, cavity)
        color = g.mix(grime, color, mix_hex(dark, '140f0a', .6))
        rough = g.fmix(g.mul(grime, .6), rough, .9)
    if dust:
        dusty = g.mul(g.mul(g.facing_up(), g.remap(g.noise(scale * .6, (1, 1, 1), 4, offset=9.3), .42, .7)),
                      dust)
        color = g.mix(dusty, color, '857b68')
        rough = g.fmix(dusty, rough, .95)

    g.link(color, g.shader.inputs['Base Color'])
    g.set(g.shader.inputs['Metallic'], metallic)
    g.set(g.shader.inputs['Roughness'], rough)
    relief = g.nodes.new('ShaderNodeBump')
    relief.inputs['Strength'].default_value = .35
    relief.inputs['Distance'].default_value = bump
    g.link(height, relief.inputs['Height'])
    g.link(relief.outputs['Normal'], g.shader.inputs['Normal'])
    return mat


def glowing(name, base_hex, glow_hex, strength, roughness=.25, alpha=1.0):
    """A self-lit material: Power Core glass, indicator lamps, the laser blade.
    In game these become the shader's emission map."""
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = rgb(glow_hex)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value = rgb(base_hex)
    shader.inputs['Roughness'].default_value = roughness
    shader.inputs['Emission Color'].default_value = rgb(glow_hex)
    shader.inputs['Emission Strength'].default_value = strength
    if alpha < 1:
        shader.inputs['Alpha'].default_value = alpha
        mat.surface_render_method = 'BLENDED'
    return mat


def grimy_glass(name, tint='4a5a52', glow=None, strength=0.0, alpha=.35):
    """Dirty glass: see-through, with smudges and dust that make it rougher."""
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = rgb(tint)
    g = Graph(mat)
    smudge = g.remap(g.noise(14, (1, 1, 1), 5), .4, .7)
    g.set(g.shader.inputs['Base Color'], g.mix(smudge, tint, '6a6250'))
    g.set(g.shader.inputs['Roughness'], g.remap(smudge, 0, 1, .06, .45))
    g.set(g.shader.inputs['Alpha'], g.remap(smudge, 0, 1, alpha, min(1, alpha + .35)))
    if glow:
        g.shader.inputs['Emission Color'].default_value = rgb(glow)
        g.shader.inputs['Emission Strength'].default_value = strength
    mat.surface_render_method = 'BLENDED'
    return mat


def trinitite_glass(name, deep='0b120b', bright='3a5528', glow='7dff6a', glow_strength=.35):
    """Trinitite: dark bottle-green fused glass full of bubbles, glassy where it
    broke and dull and dusty where it weathered. A faint inner glow where it's thin."""
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = rgb(bright)
    g = Graph(mat)
    cloud = g.noise(9, (1, 1, 1), 6, .6, distortion=.6)
    tone = g.ramp(cloud, [(.32, deep), (.55, mix_hex(deep, bright, .55)), (.72, bright)])
    weathered_skin = g.mul(g.remap(g.facing_up(), 0, 1, .35, 1), g.remap(g.noise(5, (1, 1, 1), 4, offset=2.0), .42, .58))
    g.link(g.mix(g.mul(weathered_skin, .3), tone, '3a3d2c'), g.shader.inputs['Base Color'])
    g.set(g.shader.inputs['Roughness'], g.fmix(weathered_skin, g.remap(cloud, .3, .7, .12, .35), .8))
    g.shader.inputs['Transmission Weight'].default_value = .15
    g.shader.inputs['IOR'].default_value = 1.5
    bubbles = g.nodes.new('ShaderNodeTexVoronoi')
    bubbles.inputs['Scale'].default_value = 120
    g.link(g.coords, bubbles.inputs['Vector'])
    fractures = g.noise(22, (1, 1, 1), 2, .3, distortion=2.5)
    height = g.add(g.mul(bubbles.outputs['Distance'], .6), g.mul(g.remap(fractures, .49, .5), .08))
    pits = g.nodes.new('ShaderNodeBump')
    pits.inputs['Strength'].default_value = .45
    pits.inputs['Distance'].default_value = .0008
    g.link(height, pits.inputs['Height'])
    g.link(pits.outputs['Normal'], g.shader.inputs['Normal'])
    g.shader.inputs['Emission Color'].default_value = rgb(glow)
    g.link(g.remap(cloud, .58, .78, 0, glow_strength), g.shader.inputs['Emission Strength'])
    return mat


def decal_stripes(name, a_hex, b_hex, width=.05):
    """Diagonal hazard stripes as a texture, worn like the paints."""
    mat = weathered(name, (mix_hex(a_hex, '000000', .3), a_hex, mix_hex(a_hex, 'ffffff', .15)), 22, .62,
                    under=('5a5852', .85, .5), chips=.6, rust=.2, scratches=.3)
    g = Graph.__new__(Graph)
    g.tree = mat.node_tree
    g.nodes = g.tree.nodes
    g.shader = g.nodes.get('Principled BSDF')
    g.coords = g.nodes.new('ShaderNodeTexCoord').outputs['Object']
    # Replace the paint mid-tone with stripes by masking the base colour.
    wave = g.nodes.new('ShaderNodeTexWave')
    wave.wave_type = 'BANDS'
    wave.bands_direction = 'DIAGONAL'
    wave.wave_profile = 'SAW'
    wave.inputs['Scale'].default_value = 1 / (width * 2)
    g.link(g.coords, wave.inputs['Vector'])
    stripe = g.remap(wave.outputs['Fac'], .49, .51)
    base = g.shader.inputs['Base Color'].links[0].from_socket
    darker = g.mix(stripe, base, g.mix(.85, base, b_hex))
    g.link(darker, g.shader.inputs['Base Color'])
    return mat


# Shared palette. Each asset can still make its own materials.
BARE = ('6d6a62', .9, .42)          # bare steel showing through chipped paint
PRIMER = ('6b4a35', 0, .8)          # red-brown primer under some paints

GUNMETAL = weathered('Worn gunmetal', ('16181a', '2a2e30', '4c5256'), 30, .5, .8,
                     marks='3a2f25', threshold=.7, fine=.2, edge='8d8f8c', edge_amount=.8,
                     rust=.25, scratches=.35, cavity=.7)
STEEL = weathered('Scuffed steel', ('3a3a36', '6a6a63', '9a988c'), 26, .5, .8, marks='4f4033',
                  threshold=.7, mark_grain=(.6, 15, 12), fine=.2, rust=.3, scratches=.5)
PARKERIZED = weathered('Parkerized steel', ('1d1e1c', '33352f', '4d4f46'), 34, .7, .55, fine=.25,
                       edge='7e7d75', edge_amount=.9, rust=.3, scratches=.35)
HARDWARE = weathered('Dulled fasteners', ('3f3d36', '76705f', 'a39b84'), 43, .5, .75, fine=.2,
                     cavity=.4, rust=.45, edge_amount=.4)
RUST_STEEL = weathered('Rust-bloomed steel', ('3a1e10', '5a3a28', '7a6a5a'), 18, .8, .45, fine=.3,
                       rust=.8, scratches=.2)
RUBBER = weathered('Cracked black rubber', ('0d0d0d', '191918', '2e2d2a'), 60, .85, fine=.35,
                   edge='3a3833', edge_amount=.35, dust=.5)
GRIP = weathered('Stippled grip polymer', ('121312', '1f201e', '33342f'), 140, .8, fine=.6,
                 edge='4a4943', edge_amount=.5, bump=.0006, dust=.4)
CLOTH = weathered('Dusty cloth wrap', ('3f3123', '6a5642', '8f7a60'), 80, .95, grain=(1, 1, 9),
                  marks='34281c', threshold=.66, bump=.0008, edge_amount=0, fine=.5, dust=.5)
TERRACOTTA = weathered('Faded red cloth wrap', ('4a251a', '7a3d2c', '9a5c45'), 80, .95, grain=(1, 1, 9),
                       marks='3a2018', threshold=.66, edge_amount=0, fine=.5, dust=.5)
DUCT_TAPE = weathered('Grey duct tape', ('48494a', '6f706e', '8d8d88'), 60, .7, grain=(1, 6, 1),
                      fine=.4, marks='3d3428', threshold=.64, edge='a3a39c', dust=.4)
BLACK_TAPE = weathered('Black electrical tape', ('0c0c0c', '1a1a1a', '303030'), 50, .45, fine=.3,
                       edge='4a4a4a', edge_amount=.5, dust=.3)
LEATHER = weathered('Oil-dark leather', ('1b120c', '38281b', '57412e'), 50, .7, fine=.45,
                    edge='6a5038', edge_amount=.7, scratches=.3)
CERAMIC = weathered('Chipped ceramic', ('7e786a', 'b7af9b', 'd5cdb8'), 30, .55, fine=.15,
                    marks='4d463d', threshold=.7, edge='5d574d', cavity=.8, bump=.0006, dust=.4)
COPPER = weathered('Tarnished copper', ('321c10', '7a4224', 'b06c3e'), 40, .45, .9,
                   marks='3a5848', threshold=.66, fine=.3, edge='d08d62', cavity=.8, scratches=.2)
BRASS = weathered('Worn brass', ('3d3016', '7f652f', 'b39352'), 40, .42, .9, fine=.25,
                  edge='d4b874', marks='37402e', threshold=.7, cavity=.7, scratches=.3)
YELLOW = weathered('Chipped machine yellow', ('5a4214', '9c7520', 'bf933a'), 22, .65,
                   marks='4b3a25', threshold=.7, mark_grain=(4, 4, .7), fine=.12, streaks=.4,
                   under=BARE, chips=.55, rust=.35, scratches=.35)
IVORY = weathered('Chipped ivory enamel', ('847c68', 'b4ab92', 'cfc6ad'), 22, .6,
                  marks='4f493e', threshold=.69, fine=.12, streaks=.4, under=BARE, chips=.5,
                  rust=.3, scratches=.35)
OLIVE = weathered('Weathered olive drab', ('29301e', '475033', '626c4a'), 22, .72,
                  marks='4a3e2c', threshold=.69, fine=.15, streaks=.3, under=PRIMER, chips=.45,
                  rust=.2, scratches=.4)
TEAL = weathered('Faded workshop teal', ('1d3230', '32514b', '50756b'), 20, .68,
                 marks='4c3f30', threshold=.7, fine=.12, streaks=.4, under=BARE, chips=.55,
                 rust=.4, scratches=.3)
OXBLOOD = weathered('Flaking oxblood paint', ('2a1513', '552822', '763f34'), 24, .65,
                    marks='4a4540', threshold=.66, mark_grain=(3, 3, .65), under=BARE, chips=.6,
                    rust=.45, scratches=.3)
ORANGE = weathered('Faded safety orange', ('5e2810', 'a3501e', 'c2733e'), 22, .62,
                   marks='4b3a2b', threshold=.7, fine=.12, under=BARE, chips=.5, rust=.3, scratches=.35)
HAZARD_BLACK = weathered('Black enamel', ('0e0e0e', '1a1a19', '2b2a28'), 22, .62,
                         under=BARE, chips=.45, rust=.2, scratches=.3)
ALLOY = weathered('Trinitite alloy', ('0a0f0b', '18221a', '2f4034'), 34, .42, .85,
                  marks='3d6a3e', threshold=.66, fine=.3, edge='6f9476', edge_amount=.9, bump=.0006,
                  scratches=.4, cavity=.8)
WOOD = weathered('Grimy hardwood', ('281b11', '4a3320', '6a4d31'), 12, .72,
                 grain=(.5, 14, 9), marks='3a2a1e', threshold=.66, mark_grain=(.7, 6, 9),
                 fine=.5, edge='8a6a48', edge_amount=.8, scratches=.3)
PLYWOOD = weathered('Stained plywood', ('3e2e1c', '6a5236', '8c7150'), 10, .8, grain=(.4, 10, 10),
                    marks='2e2216', threshold=.63, fine=.4, edge='a08865', cavity=.7)
ROCK = weathered('Wasteland rock', ('121110', '24211d', '3d3830'), 6, .92, fine=.7, fine_scale=2.5,
                 marks='3a2414', threshold=.6, bump=.012, edge='5a5448', edge_amount=.35,
                 edge_radius=.03, cavity=.9, dust=.25)
TRINITITE = trinitite_glass('Trinitite glass')
CORE_GLASS = glowing('Power Core glow', '3a7a3a', '8dff74', 9, .1)
CORE_DIM = glowing('Power Core window', '1c3a20', '7aff68', 2.5, .15)
LAMP_WARM = glowing('Warm work lamp', 'ffe2b0', 'ffcf8a', 14, .3)
LENS_BLUE = glowing('Salvaged optic lens', '0b1a24', '3f7fa8', .35, .04)
DIAL_FACE = weathered('Yellowed dial face', ('9a8f70', 'c4b998', 'ddd4b6'), 30, .55, fine=.15,
                      edge_amount=0, cavity=.6, marks='6a5a40', threshold=.66)
BLACK_GLASS = weathered('Dark dial glass', ('080909', '111313', '222626'), 10, .15, fine=.1,
                        edge_amount=0, cavity=.3, dust=.5)
BLUED = weathered('Heat-blued steel', ('14151c', '2a2836', '4f4234'), 18, .5, .85, fine=.3, edge='8a8a86',
                  edge_amount=.9, rust=.2, scratches=.4, variation=1.0, marks='6a4a2a', threshold=.62)
ANODISED = weathered('Scratched grey anodising', ('26282a', '404346', '5d6165'), 26, .55, .6, fine=.25,
                     edge='b4b6b2', edge_amount=1.0, scratches=.8, cavity=.75, dust=.3, marks='2e2a24',
                     threshold=.66)
# Sprayed stencil paints: patchy, with the surface showing through.
STENCIL_WHITE = weathered('Stencil white', ('7a776c', 'b8b4a6', 'd0cdc0'), 90, .8, fine=.9, fine_scale=2,
                          edge_amount=0, cavity=0, dust=0)
STENCIL_BLACK = weathered('Stencil black', ('0a0a0a', '161616', '262626'), 90, .8, fine=.9, fine_scale=2,
                          edge_amount=0, cavity=0, dust=0)
STENCIL_RED = weathered('Stencil red', ('4a1210', '7a2018', '93362a'), 90, .8, fine=.9, fine_scale=2,
                        edge_amount=0, cavity=0, dust=0)
LABEL_PAPER = weathered('Faded label', ('8f8466', 'c2b78f', 'dbd2ad'), 25, .85, fine=.35, marks='6a5638',
                        threshold=.6, edge='6a604a', edge_amount=.8, cavity=.3, dust=0)
BLUE = weathered('Faded utility blue', ('1a2630', '2f4558', '4d6578'), 22, .66, marks='4b3f30', threshold=.7,
                 fine=.12, streaks=.35, under=BARE, chips=.5, rust=.35, scratches=.35)
CHROME = weathered('Pitted chrome rod', ('5a5c5e', '9a9da0', 'c8cacb'), 40, .28, .95, fine=.15, rust=.15,
                   scratches=.5, edge_amount=.2, cavity=.5, dust=.1)
# Indicator lamps and energy parts. Keep these moderate: bright glows are effects.
ARC = glowing('Arc discharge', 'd8ecff', '8fc8ff', 6, .2)
STASIS = glowing('Stasis emitter', 'c4f6ff', '5fe0ff', 4, .15)
LAMP_RED = glowing('Red indicator lamp', '5a1008', 'ff3a1a', 2.5, .2)
LAMP_AMBER = glowing('Amber indicator lamp', '5a3a08', 'ffb030', 2.5, .2)
LAMP_OFF = weathered('Unlit lamp lens', ('140808', '221412', '3a2a26'), 20, .2, fine=.1, edge_amount=0, cavity=.3,
                     dust=.3)
PILOT_FLAME = glowing('Pilot flame', 'ffd2a0', 'ff8a30', 5, .4, alpha=.6)
CAUSTIC_FLUID = grimy_glass('Caustic fluid window', '5a6a18', 'c8ff3a', 1.2, .5)
STASIS_GLASS = grimy_glass('Stasis coolant window', '3a5a66', '7fe8ff', 1.0, .4)


# ---------------------------------------------------------------- meshes

def _link(obj):
    TARGET.objects.link(obj)
    return obj


def mesh(name, verts, faces, mat, smooth=True, sharp_angle=35):
    """A mesh with outward normals, smooth shading and sharp edges above
    `sharp_angle`, so the bevels read as rounded and flat faces stay flat."""
    data = bpy.data.meshes.new(name)
    data.from_pydata([tuple(v) for v in verts], [], faces)
    bm = bmesh.new()
    bm.from_mesh(data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-7)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    limit = math.radians(sharp_angle)
    for face in bm.faces:
        face.smooth = smooth
    for edge in bm.edges:
        if len(edge.link_faces) == 2 and edge.calc_face_angle(0) > limit:
            edge.smooth = False
    bm.to_mesh(data)
    bm.free()
    obj = _link(bpy.data.objects.new(name, data))
    if mat:
        data.materials.append(mat)
    return obj


def bevel(obj, radius, segments=2):
    """Rounded edges with hardened normals: the main source of a 'machined' look."""
    if radius:
        edge = obj.modifiers.new('Rounded worn edges', 'BEVEL')
        edge.width, edge.segments = radius, segments
        edge.limit_method = 'ANGLE'
        edge.angle_limit = math.radians(30)
        edge.harden_normals = True
        normal = obj.modifiers.new('Face-weighted normals', 'WEIGHTED_NORMAL')
        normal.keep_sharp = True
        normal.weight = 50
    return obj


def box(name, p, dims, mat, edge=.003, rot=(0, 0, 0), seg=2):
    x, y, z = (d * .5 for d in dims)
    verts = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z),
             (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    faces = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    obj = mesh(name, verts, faces, mat)
    obj.location = p
    obj.rotation_euler = rot
    return bevel(obj, min(edge, min(dims) * .45), seg)


def rings(name, profile, mat, p=(0, 0, 0), n=32, assign=None, smooth=True, rot=(0, 0, 0)):
    """Revolve (radius, z) pairs around Z. Radius 0 makes a pole; open ends are capped."""
    verts, rows = [], []
    for radius, z in profile:
        if radius < 1e-6:
            rows.append([len(verts)])
            verts.append((0, 0, z))
        else:
            rows.append(list(range(len(verts), len(verts) + n)))
            verts.extend((radius * math.cos(TAU * i / n), radius * math.sin(TAU * i / n), z) for i in range(n))
    faces, bands = [], []
    for j in range(len(rows) - 1):
        a, b = rows[j], rows[j + 1]
        band = []
        for i in range(n):
            k = (i + 1) % n
            if len(a) == 1 and len(b) == 1:
                continue
            if len(a) == 1:
                band.append((a[0], b[k], b[i]))
            elif len(b) == 1:
                band.append((a[i], a[k], b[0]))
            else:
                band.append((a[i], a[k], b[k], b[i]))
        bands.append(band)
        faces.extend(band)
    if len(rows[0]) > 1:
        faces.append(tuple(reversed(rows[0])))
    if len(rows[-1]) > 1:
        faces.append(tuple(rows[-1]))
    obj = mesh(name, verts, faces, mat, smooth)
    obj.location = p
    obj.rotation_euler = rot
    if assign:
        for material in assign.values():
            if material.name not in obj.data.materials:
                obj.data.materials.append(material)
        start = 0
        offsets = []
        for band in bands:
            offsets.append(start)
            start += len(band)
        for row, material in assign.items():
            for poly in obj.data.polygons[offsets[row]:offsets[row] + len(bands[row])]:
                poly.material_index = obj.data.materials.find(material.name)
    return obj


def hoop(name, profile, mat, p=(0, 0, 0), n=32, rot=(0, 0, 0), smooth=True):
    """Revolve a closed (radius, z) loop around Z: a true ring with an open middle
    (washers, flywheel rims, coils, muzzle crowns). rings() caps its ends instead."""
    verts, faces, m = [], [], len(profile)
    for radius, z in profile:
        verts.extend((radius * math.cos(TAU * i / n), radius * math.sin(TAU * i / n), z) for i in range(n))
    for j in range(m):
        a, b = j * n, ((j + 1) % m) * n
        for i in range(n):
            faces.append((a + i, a + (i + 1) % n, b + (i + 1) % n, b + i))
    obj = mesh(name, verts, faces, mat, smooth)
    obj.location = p
    obj.rotation_euler = rot
    return obj


def torus(name, p, axis, radius, thickness, mat, n=32, m=8):
    """A round hoop around `axis`: coil turns, guard rings, emitter loops."""
    profile = [(radius + thickness * math.cos(TAU * i / m), thickness * math.sin(TAU * i / m)) for i in range(m)]
    obj = hoop(name, profile, mat, p, n)
    obj.rotation_euler = Vector(axis).normalized().to_track_quat('Z', 'Y').to_euler()
    return obj


def pipe(name, a, b, outer, inner, mat, n=24):
    """A truly hollow pipe from a to b (tube() is capped inside): sleeves, bores,
    launcher tubes, anything you should be able to see into or cut through."""
    a, b = Vector(a), Vector(b)
    h = (b - a).length / 2
    lip = min(.002, (outer - inner) * .3)
    obj = hoop(name, [(inner, -h), (outer - lip, -h), (outer, -h + lip), (outer, h - lip), (outer - lip, h),
                      (inner, h)], mat, (a + b) / 2, n)
    return orient(obj, a, b)


def turned(name, profile, mat, p, axis=(1, 0, 0), n=24):
    """rings() pointed along `axis` instead of Z: turned parts on a weapon's bore line."""
    obj = rings(name, profile, mat, p, n)
    obj.rotation_euler = Vector(axis).normalized().to_track_quat('Z', 'Y').to_euler()
    return obj


def spin(p, angle, axis='X', centre=(0, 0, 0)):
    """Rotate point `p` by `angle` around an axis through `centre` (for radial parts)."""
    v = Vector(p) - Vector(centre)
    v.rotate(Quaternion(Vector({'X': (1, 0, 0), 'Y': (0, 1, 0), 'Z': (0, 0, 1)}[axis]), angle))
    return v + Vector(centre)


def orient(obj, a, b):
    obj.rotation_euler = (Vector(b) - Vector(a)).to_track_quat('Z', 'Y').to_euler()
    return obj


def cylinder(name, a, b, radius, mat, n=20, rim=None):
    """A cylinder from point a to point b with slightly rounded rims."""
    a, b = Vector(a), Vector(b)
    length = (b - a).length
    rim = min(length * .2, radius * .15) if rim is None else rim
    if rim > 0:
        profile = [(radius - rim, -length / 2), (radius, -length / 2 + rim),
                   (radius, length / 2 - rim), (radius - rim, length / 2)]
    else:
        profile = [(radius, -length / 2), (radius, length / 2)]
    obj = rings(name, profile, mat, (a + b) / 2, n)
    return orient(obj, a, b)


def tube(name, a, b, outer, inner, mat, n=24):
    """A hollow pipe: barrels, scope tubes, sleeves."""
    a, b = Vector(a), Vector(b)
    h = (b - a).length / 2
    lip = min(.0015, (outer - inner) * .3)
    obj = rings(name, [(inner, -h), (outer - lip, -h), (outer, -h + lip), (outer, h - lip), (outer - lip, h),
                       (inner, h), (inner, h - .002)], mat, (a + b) / 2, n)
    return orient(obj, a, b)


def fillet(outline, radius, steps=3):
    """Round the corners of a 2D outline. Points may be (x, z) or (x, z, r) for
    a per-corner radius; r = 0 keeps a sharp corner."""
    pts = [(Vector((p[0], p[1])), p[2] if len(p) > 2 else radius) for p in outline]
    out = []
    count = len(pts)
    for i, (p, r) in enumerate(pts):
        if r <= 0:
            out.append((p.x, p.y))
            continue
        prev, nxt = pts[i - 1][0], pts[(i + 1) % count][0]
        d1, d2 = prev - p, nxt - p
        l1, l2 = d1.length, d2.length
        if l1 < 1e-6 or l2 < 1e-6:
            out.append((p.x, p.y))
            continue
        d1, d2 = d1 / l1, d2 / l2
        cos_a = max(-1, min(1, d1.dot(d2)))
        angle = math.acos(cos_a)
        if angle > math.pi - .05:
            out.append((p.x, p.y))
            continue
        t = min(r / math.tan(angle / 2), l1 * .45, l2 * .45)
        a, b = p + d1 * t, p + d2 * t
        for s in range(steps + 1):
            u = s / steps
            q = a * (1 - u) ** 2 + p * 2 * u * (1 - u) + b * u ** 2
            out.append((q.x, q.y))
    return out


def slab(name, outline, depth, mat, y=0, edge=.002, seg=2, round_corners=0.0):
    """Extrude a side-profile outline (x, z points) through `depth` along Y,
    centred on `y`. Weapon bodies, blades and guards use this."""
    if round_corners:
        outline = fillet(outline, round_corners)
    outline = [(p[0], p[1]) for p in outline]
    count = len(outline)
    front = [(x, y - depth / 2, z) for x, z in outline]
    back = [(x, y + depth / 2, z) for x, z in outline]
    faces = [tuple(range(count)), tuple(reversed(range(count, 2 * count)))]
    for i in range(count):
        k = (i + 1) % count
        faces.append((k, i, count + i, count + k))
    obj = mesh(name, front + back, faces, mat)
    return bevel(obj, edge, seg)


def tapered_slab(name, outline, depth_back, depth_front, mat, y=0, edge=.0015, round_corners=0.0):
    """Like slab, but the -Z (cutting) edge of a blade is thinner: depth runs from
    depth_back at the top of the outline to depth_front at the bottom."""
    if round_corners:
        outline = fillet(outline, round_corners)
    zs = [p[1] for p in outline]
    low, high = min(zs), max(zs)
    count = len(outline)
    verts = []
    for side in (-1, 1):
        for x, z, *_ in outline:
            t = (z - low) / max(high - low, 1e-6)
            d = depth_front + (depth_back - depth_front) * min(1, t * 1.6)
            verts.append((x, y + side * d / 2, z))
    faces = [tuple(range(count)), tuple(reversed(range(count, 2 * count)))]
    for i in range(count):
        k = (i + 1) % count
        faces.append((k, i, count + i, count + k))
    obj = mesh(name, verts, faces, mat)
    return bevel(obj, edge, 2)


def sweep(name, path, section, mat, closed=False, twist=0.0):
    """Sweep a 2D cross-section (u, v points around the path) along a 3D path.
    Used for curved stocks, limbs and handles that need real thickness."""
    path = [Vector(p) for p in path]
    verts, faces = [], []
    m = len(section)
    up = Vector((0, 0, 1))
    for i, p in enumerate(path):
        tangent = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        side = tangent.cross(up)
        if side.length < 1e-4:
            side = tangent.cross(Vector((0, 1, 0)))
        side.normalize()
        normal = side.cross(tangent).normalized()
        for u, v in section:
            verts.append(p + side * u + normal * v)
    for i in range(len(path) - 1):
        for j in range(m):
            k = (j + 1) % m
            faces.append((i * m + j, i * m + k, (i + 1) * m + k, (i + 1) * m + j))
    if not closed:
        faces.append(tuple(reversed(range(m))))
        faces.append(tuple(range((len(path) - 1) * m, len(path) * m)))
    return mesh(name, verts, faces, mat)


def round_section(radius, n=10):
    return [(radius * math.cos(TAU * i / n), radius * math.sin(TAU * i / n)) for i in range(n)]


def rect_section(w, h, r=0.0):
    pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    return fillet(pts, r, 2) if r else pts


def helix(name, center, radius, height, turns, wire, mat, axis=(0, 0, 1), points_per_turn=24):
    pts = []
    total = int(turns * points_per_turn)
    for i in range(total + 1):
        a = TAU * i / points_per_turn
        pts.append((radius * math.cos(a), radius * math.sin(a), -height / 2 + height * i / total))
    obj = line(name, pts, wire, mat)
    obj.location = center
    obj.rotation_euler = Vector(axis).to_track_quat('Z', 'Y').to_euler()
    return obj


def line(name, points, radius, mat, resolution=2):
    curve = bpy.data.curves.new(name, 'CURVE')
    curve.dimensions = '3D'
    curve.bevel_depth, curve.bevel_resolution = radius, resolution
    curve.use_fill_caps = True
    spline = curve.splines.new('POLY')
    spline.points.add(len(points) - 1)
    for pt, coord in zip(spline.points, points):
        pt.co = (*coord, 1)
    obj = _link(bpy.data.objects.new(name, curve))
    curve.materials.append(mat)
    return obj


def cable(name, points, radius, mat):
    """A sagging cable through control points (smooth curve)."""
    curve = bpy.data.curves.new(name, 'CURVE')
    curve.dimensions = '3D'
    curve.bevel_depth, curve.bevel_resolution = radius, 2
    curve.use_fill_caps = True
    spline = curve.splines.new('NURBS')
    spline.points.add(len(points) - 1)
    for pt, coord in zip(spline.points, points):
        pt.co = (*coord, 1)
    spline.use_endpoint_u = True
    spline.order_u = 3
    obj = _link(bpy.data.objects.new(name, curve))
    curve.materials.append(mat)
    return obj


# ---------------------------------------------------------------- booleans

def _boolean_solver(modifier):
    for solver in ('MANIFOLD', 'EXACT'):
        try:
            modifier.solver = solver
            return
        except TypeError:
            continue


def cut(obj, *shapes, split=False):
    """Cut holes, slots, vents and grooves out of `obj`. Shapes:
    ('box', centre, dims[, rot]) or ('cyl', a, b, radius[, sides]).
    The cut happens before the bevel, so cut edges get rounded too.
    `split` triangulates the cut faces first. Use it when the rounding folds a face with several holes
    over itself, which flickers in game."""
    global TARGET
    keep = TARGET
    TARGET = bpy.data.collections.new('Cuts in ' + obj.name)
    CUTTERS.children.link(TARGET)
    for shape in shapes:
        if shape[0] == 'box':
            c = box('Cutter', shape[1], shape[2], None, 0, rot=shape[3] if len(shape) > 3 else (0, 0, 0))
        else:
            c = cylinder('Cutter', shape[1], shape[2], shape[3], None, shape[4] if len(shape) > 4 else 16, rim=0)
        c.display_type = 'WIRE'
    holes = TARGET
    TARGET = keep
    modifier = obj.modifiers.new('Cut details', 'BOOLEAN')
    modifier.operation = 'DIFFERENCE'
    modifier.operand_type = 'COLLECTION'
    modifier.collection = holes
    _boolean_solver(modifier)
    obj.modifiers.move(len(obj.modifiers) - 1, 0)
    if split:
        obj.modifiers.new('Split cut faces', 'TRIANGULATE')
        obj.modifiers.move(len(obj.modifiers) - 1, 1)
    # Cut faces need face-weighted normals, or smooth shading smears across them.
    if not any(m.type == 'WEIGHTED_NORMAL' for m in obj.modifiers):
        normal = obj.modifiers.new('Face-weighted normals', 'WEIGHTED_NORMAL')
        normal.keep_sharp = True
        normal.weight = 100
    return obj


def refit(scale, offset):
    """Scale the current asset about its origin, then move it, to fit the hand. Takes its cutters along."""
    fit = Matrix.Translation(offset) @ Matrix.Scale(scale, 4)
    objects = set(TARGET.all_objects)
    for obj in TARGET.all_objects:
        for modifier in obj.modifiers:
            if modifier.type == 'BOOLEAN' and modifier.collection:
                objects.update(modifier.collection.all_objects)
    for obj in objects:
        if not obj.parent:
            obj.matrix_basis = fit @ obj.matrix_basis


def vents(x0, x1, count, z, y, width, height, depth=.05, axis='Y'):
    """Evenly spaced slot cutters along X."""
    step = (x1 - x0) / max(count - 1, 1)
    return [('box', (x0 + i * step, y, z), (width, depth, height)) for i in range(count)]


def stadium(x0, x1, z, r, y=0.0, depth=.3):
    """A rounded slot cutter running along X, through Y. Use a small depth centred
    on a face for a recessed pocket instead of a through-slot."""
    return [('cyl', (x0, y - depth / 2, z), (x0, y + depth / 2, z), r, 16),
            ('cyl', (x1, y - depth / 2, z), (x1, y + depth / 2, z), r, 16),
            ('box', ((x0 + x1) / 2, y, z), (x1 - x0, depth, r * 2))]


def holes(points, a_offset, b_offset, radius, sides=14):
    return [('cyl', Vector(p) + Vector(a_offset), Vector(p) + Vector(b_offset), radius, sides) for p in points]


# ---------------------------------------------------------------- small details

def screw(p, normal=(0, -1, 0), radius=.004, mat=None, slot=True):
    """A domed screw head with a slot."""
    p, nrm = Vector(p), Vector(normal).normalized()
    head = rings('Screw head', [(radius * .98, 0), (radius, radius * .2), (radius * .75, radius * .55),
                                (0, radius * .65)], mat or HARDWARE, p, 10)
    head.rotation_euler = nrm.to_track_quat('Z', 'Y').to_euler()
    if slot:
        q = nrm.to_track_quat('Z', 'Y')
        s = box('Screw slot', p + nrm * radius * .6, (radius * 1.7, radius * .3, radius * .25), HAZARD_BLACK, 0)
        s.rotation_euler = q.to_euler()
        s.rotation_euler.rotate_axis('Z', RNG.uniform(0, TAU))
    return head


def bolt(p, normal=(0, -1, 0), radius=.006, mat=None):
    """Hex bolt head with a washer."""
    p, nrm = Vector(p), Vector(normal).normalized()
    cylinder('Washer', p, p + nrm * radius * .2, radius * 1.45, mat or HARDWARE, 14, rim=radius * .05)
    head = cylinder('Hex bolt', p + nrm * radius * .15, p + nrm * radius * .8, radius, mat or HARDWARE, 6,
                    rim=radius * .15)
    head.rotation_euler.rotate_axis('Z', RNG.uniform(0, 1))
    return head


def rivet(p, normal=(0, -1, 0), radius=.003, mat=None):
    p, nrm = Vector(p), Vector(normal).normalized()
    r = rings('Rivet', [(radius, 0), (radius * .9, radius * .35), (radius * .55, radius * .6), (0, radius * .68)],
              mat or HARDWARE, p, 8)
    r.rotation_euler = nrm.to_track_quat('Z', 'Y').to_euler()
    return r


def rail(x0, x1, z, y=0.0, width=.021, mat=None):
    """A Picatinny-style rail along X with cross slots: instant 'gun' definition."""
    length = x1 - x0
    body = box('Accessory rail', ((x0 + x1) / 2, y, z + .004), (length, width, .008), mat or PARKERIZED, .0012)
    top = slab('Rail crown', fillet([(x0, z + .008), (x1, z + .008), (x1, z + .014), (x0, z + .014)], .0015),
               width * .78, mat or PARKERIZED, y, edge=.0008)
    count = int(length / .01)
    cut(top, *[('box', (x0 + .006 + i * .01, y, z + .013), (.005, width * 1.2, .008)) for i in range(count)])
    return body


def tape(name, a, b, radius, mat=None, turns=5, seed=0):
    """Tape wound round a shaft: overlapping, slightly skewed bands with a loose tail."""
    r = random.Random(seed)
    a, b = Vector(a), Vector(b)
    axis = (b - a)
    for i in range(turns):
        t0, t1 = i / turns, min(1, (i + 1.3) / turns)
        p0, p1 = a.lerp(b, t0), a.lerp(b, t1)
        band = cylinder(name, p0, p1, radius * (1.02 + .035 * r.random()), mat or DUCT_TAPE, 18,
                        rim=radius * .04)
        band.rotation_euler.rotate_axis('X', r.uniform(-.06, .06))
        band.rotation_euler.rotate_axis('Y', r.uniform(-.06, .06))
    side = axis.orthogonal().normalized()
    tail = box(name + ' tail', b + side * radius * 1.04 - axis.normalized() * .006,
               (radius * .9, .0012, axis.length / turns * 1.1), mat or DUCT_TAPE, 0)
    tail.rotation_euler = axis.to_track_quat('Z', 'Y').to_euler()
    tail.rotation_euler.rotate_axis('Z', .25)
    return tail


def wire_wrap(name, a, b, radius, turns, wire=.0012, mat=None):
    a, b = Vector(a), Vector(b)
    length = (b - a).length
    return helix(name, (a + b) / 2, radius + wire, length, turns, wire, mat or COPPER,
                 axis=tuple(b - a), points_per_turn=16)


def hose_clamp(p, axis, radius, mat=None):
    """A worm-drive hose clamp: band plus screw housing."""
    p, axis = Vector(p), Vector(axis).normalized()
    cylinder('Hose clamp band', p - axis * .004, p + axis * .004, radius + .0012, mat or STEEL, 20, rim=.0004)
    side = axis.orthogonal().normalized()
    housing = box('Hose clamp screw', p + side * (radius + .004), (.012, .009, .007), mat or STEEL, .001)
    housing.rotation_euler = axis.to_track_quat('X', 'Z').to_euler()
    return housing


def zip_tie(p, axis, radius, mat=None):
    p, axis = Vector(p), Vector(axis).normalized()
    cylinder('Zip tie', p - axis * .002, p + axis * .002, radius + .0011, mat or RUBBER, 16, rim=.0003)
    side = axis.orthogonal().normalized()
    box('Zip tie head', p + side * (radius + .002), (.005, .005, .006), mat or RUBBER, .0008)


def lump(name, p, size, mat, seed, roughness=.35, subdiv=3, flatten=1.0, smooth=True, octaves=3):
    """An irregular rock or glass lump from a noise-displaced icosphere."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=1)
    offset = Vector((seed * 3.7, seed * 1.3, seed * 2.1))
    for v in bm.verts:
        d = v.co.normalized()
        n = 0
        amp, freq = roughness, 1.3
        for _ in range(octaves):
            n += noise.noise(d * freq + offset) * amp
            amp, freq = amp * .45, freq * 2.3
        # Flatten the base so rocks sit on the ground.
        z = d.z * size[2] * flatten
        v.co = Vector((d.x * size[0], d.y * size[1], z)) * (1 + n)
        if v.co.z < -size[2] * .55:
            v.co.z = -size[2] * .55 + (v.co.z + size[2] * .55) * .2
    data = bpy.data.meshes.new(name)
    bm.to_mesh(data)
    bm.free()
    obj = _link(bpy.data.objects.new(name, data))
    data.materials.append(mat)
    for poly in data.polygons:
        poly.use_smooth = smooth
    obj.location = p
    return obj


def shard(name, base, direction, length, width, mat, sides=6, seed=0):
    """A pointed glass crystal growing out of a surface: a hexagonal prism with a
    faceted tip, slightly irregular."""
    r = random.Random(seed)
    base, direction = Vector(base), Vector(direction).normalized()
    profile = [(width * .85, -length * .1), (width, length * .05), (width * r.uniform(.85, 1.05), length * .62),
               (width * .35, length * .9), (0.0, length)]
    obj = rings(name, profile, mat, base, sides, smooth=False)
    obj.rotation_euler = direction.to_track_quat('Z', 'Y').to_euler()
    obj.rotation_euler.rotate_axis('Z', r.uniform(0, TAU))
    return obj


def stencil(text, p, size, mat=None, rot=(math.pi / 2, 0, 0), depth=.0002, spacing=1.1):
    """Painted or stamped lettering. The default rotation reads from -Y (weapon side views)."""
    curve = bpy.data.curves.new('Stencil', 'FONT')
    curve.body = text
    curve.size = size
    curve.extrude = depth
    curve.align_x = 'CENTER'
    curve.align_y = 'CENTER'
    curve.space_character = spacing
    obj = _link(bpy.data.objects.new('Stencil ' + text, curve))
    curve.materials.append(mat or STENCIL_BLACK)
    obj.location = p
    obj.rotation_euler = rot
    return obj


def label(p, width, height, text='', text_mat=None, paper=None, rot=(0, 0, 0)):
    """A stuck-on warning or serial label on a -Y facing surface, with a printed line."""
    p = Vector(p)
    box('Label', p, (width, .0012, height), paper or LABEL_PAPER, .0004, rot=rot)
    if text:
        stencil(text, p + Vector((0, -.0008, 0)), height * .5, text_mat or STENCIL_BLACK,
                rot=(math.pi / 2 + rot[0], rot[1], rot[2]))


def faces_to(obj, mat, test):
    """Give the faces whose centre and normal pass `test` a second material."""
    data = obj.data
    if mat.name not in data.materials:
        data.materials.append(mat)
    index = data.materials.find(mat.name)
    for poly in data.polygons:
        if test(poly.center, poly.normal):
            poly.material_index = index


# ---------------------------------------------------------------- assets

def begin(name, label, center, size, group, side_view=False):
    """Start a new asset collection. `center` and `size` frame the preview camera."""
    global TARGET
    TARGET = bpy.data.collections.new(name)
    TARGET['Display name'] = label
    TARGET['Pivot'] = 'See ht README: weapons along +X (muzzle/tip), stations bottom centre, front -Y.'
    TARGET.asset_mark()
    ASSETS[name] = dict(collection=TARGET, center=Vector(center), size=size, group=group,
                        label=label, side=side_view)
    return TARGET


def socket(name, at):
    empty = bpy.data.objects.new(name, None)
    empty.empty_display_type = 'CIRCLE'
    empty.empty_display_size = .04
    empty.location = at
    TARGET.objects.link(empty)
    return empty


def triangles(collection):
    """Triangle count after modifiers, for the budget table."""
    depsgraph = bpy.context.evaluated_depsgraph_get()
    total = 0
    for obj in collection.all_objects:
        if obj.type not in {'MESH', 'CURVE', 'FONT'}:
            continue
        evaluated = obj.evaluated_get(depsgraph)
        data = evaluated.to_mesh()
        if data:
            data.calc_loop_triangles()
            total += len(data.loop_triangles)
            evaluated.to_mesh_clear()
    return total
