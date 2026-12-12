"""Prototype Bench, its three add-ons, the Trinitite boulder and the crafting materials.

Stations and add-ons: origin at the bottom centre, front faces -Y, like the
cooking stations. Items: origin at the bottom centre.

Style target: the vanilla workbench and chemistry station. Busy, lived-in
stations covered in tools, parts and mess, built from angle iron and salvage.
"""

import math
import random

from mathutils import Vector

import ht_kit as k
from ht_kit import (ALLOY, BLACK_GLASS, BLACK_TAPE, BRASS, CERAMIC, CLOTH, COPPER, CORE_DIM, CORE_GLASS,
                    DIAL_FACE, DUCT_TAPE, GUNMETAL, HARDWARE, HAZARD_BLACK, IVORY, LAMP_WARM, OLIVE, ORANGE,
                    OXBLOOD, PARKERIZED, PLYWOOD, ROCK, RUBBER, RUST_STEEL, STEEL, TEAL, TRINITITE, WOOD,
                    YELLOW, bolt, box, cable, cut, cylinder, fillet, helix, hose_clamp, line, lump, rings, rivet,
                    rect_section, round_section, screw, shard, slab, socket, sweep, tape, tube, zip_tie)

# Where each add-on stands on the bench worktop (bottom centre, metres). The
# Unity builder will use the same values for the tool slots.
BENCH_TOOL_ANCHORS = {
    'InductionCoil': (-.56, -.06, .96),
    'PrecisionLathe': (.04, -.08, .96),
    'CoreCalibrator': (.62, -.04, .96),
}

SCREEN = k.glowing('Oscilloscope trace', '0a1a0c', '6dff7a', 3.0, .1)
BIN_RED = k.weathered('Faded red plastic', ('4a1612', '7e2a22', '9c463a'), 30, .6, fine=.2, edge='b06a5a',
                      edge_amount=.5, cavity=.8, dust=.4)
BIN_BLUE = k.weathered('Faded blue plastic', ('15263a', '254261', '3e5f80'), 30, .6, fine=.2, edge='7090b0',
                       edge_amount=.5, cavity=.8, dust=.4)
PAPER = k.weathered('Grubby paper', ('8f8670', 'bdb497', 'd6ceb2'), 25, .9, fine=.3, marks='6a5a44',
                    threshold=.62, edge_amount=0, cavity=.3, dust=0)
RAG = k.weathered('Oily rag', ('3a2c22', '6b5640', '8f7a5e'), 50, .95, fine=.6, marks='1e1510', threshold=.6,
                  edge_amount=0, dust=.2)


def pegboard_material():
    """Oil-stained hardboard with a grid of punched holes."""
    mat = k.weathered('Perforated pegboard', ('2a2219', '45382a', '5e4d3a'), 9, .85, marks='231c15',
                      threshold=.64, fine=.35, cavity=.4)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    shader = nodes.get('Principled BSDF')
    coords = nodes.new('ShaderNodeTexCoord').outputs['Object']
    grid = nodes.new('ShaderNodeVectorMath')
    grid.operation = 'MULTIPLY'
    grid.inputs[1].default_value = (40, 0, 40)
    links.new(coords, grid.inputs[0])
    frac = nodes.new('ShaderNodeVectorMath')
    frac.operation = 'FRACTION'
    links.new(grid.outputs[0], frac.inputs[0])
    centre = nodes.new('ShaderNodeVectorMath')
    centre.operation = 'SUBTRACT'
    centre.inputs[1].default_value = (.5, 0, .5)
    links.new(frac.outputs[0], centre.inputs[0])
    dist = nodes.new('ShaderNodeVectorMath')
    dist.operation = 'LENGTH'
    links.new(centre.outputs[0], dist.inputs[0])
    hole = nodes.new('ShaderNodeMapRange')
    hole.inputs['From Min'].default_value = .17
    hole.inputs['From Max'].default_value = .14
    links.new(dist.outputs['Value'], hole.inputs['Value'])
    darken = nodes.new('ShaderNodeMixRGB')
    links.new(hole.outputs['Result'], darken.inputs[0])
    links.new(shader.inputs['Base Color'].links[0].from_socket, darken.inputs[1])
    darken.inputs[2].default_value = k.rgb('060504')
    links.new(darken.outputs['Color'], shader.inputs['Base Color'])
    return mat


def hazard_strip(x0, x1, z0, z1, y, stripe=.05):
    """Diagonal yellow and black stripes on a front edge."""
    x, i = x0, 0
    while x < x1:
        w = min(stripe, x1 - x)
        lean = (z1 - z0) * .8
        outline = [(x, z0), (x + w, z0), (min(x + w + lean, x1), z1), (min(x + lean, x1), z1)]
        slab('Hazard stripe', outline, .004, YELLOW if i % 2 == 0 else HAZARD_BLACK, y, edge=0)
        x += w
        i += 1


def angle_iron(name, a, b, size, mat, facing=(1, 1)):
    """An L-section steel member from a to b (vertical or horizontal)."""
    s, t = size, size * .16
    fx, fy = facing
    section = [(0, 0), (s * fx, 0), (s * fx, t * fy), (t * fx, t * fy), (t * fx, s * fy), (0, s * fy)]
    obj = sweep(name, [a, b], section, mat)
    return k.bevel(obj, .0015)


def dial(p, radius, normal=(0, -1, 0)):
    p, nrm = Vector(p), Vector(normal)
    cylinder('Dial bezel', p, p + nrm * .008, radius, GUNMETAL, 24)
    cylinder('Dial face', p + nrm * .004, p + nrm * .0085, radius * .84, DIAL_FACE, 24)
    for i in range(7):
        a = math.radians(-60 + i * 20)
        tick = Vector((math.sin(a), 0, math.cos(a))) * radius * .68
        box('Dial tick', p + nrm * .0088 + tick, (radius * .04, .0006, radius * .14), HAZARD_BLACK, 0,
            rot=(0, a, 0))
    needle = box('Dial needle', p + nrm * .0095 + Vector((radius * .2, 0, radius * .25)),
                 (radius * .9, .001, .0025), OXBLOOD, 0, rot=(0, math.radians(-40), 0))
    cylinder('Dial glass', p + nrm * .0088, p + nrm * .0102, radius * .84,
             k.grimy_glass('Dial glass', '5a6260', None, 0, .15), 24, rim=0)
    return needle


def knob(p, radius=.012, normal=(0, -1, 0)):
    p, nrm = Vector(p), Vector(normal)
    k_obj = rings('Knob', [(radius, 0), (radius, radius * .9), (radius * .8, radius * 1.3), (0, radius * 1.35)],
                  RUBBER, p, 14)
    k_obj.rotation_euler = nrm.to_track_quat('Z', 'Y').to_euler()
    cut(k_obj, *[('box', p + nrm * radius * .6 + Vector((math.cos(a), 0, math.sin(a))) * radius,
                  (radius * .3, radius * .3, radius * .3)) for a in [i * math.tau / 10 for i in range(10)]])


def lamp(p, radius=.008, normal=(0, -1, 0), mat=None):
    p, nrm = Vector(p), Vector(normal)
    cylinder('Indicator bezel', p, p + nrm * .006, radius * 1.4, HARDWARE, 12)
    rings('Indicator lamp', [(radius, 0), (radius, .003), (radius * .7, .006), (0, .007)], mat or CORE_DIM,
          p + nrm * .004, 12).rotation_euler = nrm.to_track_quat('Z', 'Y').to_euler()


def toggle(p, normal=(0, -1, 0)):
    p, nrm = Vector(p), Vector(normal)
    cylinder('Toggle nut', p, p + nrm * .004, .006, HARDWARE, 6)
    cylinder('Toggle lever', p + nrm * .003, p + nrm * .02 + Vector((0, 0, .006)), .0018, STEEL, 8)


def wrench(x, z, length, y):
    slab('Hanging wrench', fillet([(x - .012, z - length), (x + .012, z - length), (x + .012, z - .03),
                                   (x + .028, z - .01), (x + .02, z + .02), (x + .006, z + .004),
                                   (x - .006, z + .004), (x - .02, z + .02), (x - .028, z - .01),
                                   (x - .012, z - .03)], .004), .006, STEEL, y, edge=.0012)


def screwdriver(p, length, mat):
    p = Vector(p)
    rings('Screwdriver handle', [(.0, 0), (.011, 0), (.013, .015), (.012, .07), (.009, .085), (.0, .088)], mat, p,
          10, rot=(math.pi, 0, 0))
    cylinder('Screwdriver shaft', p, p - Vector((0, 0, length)), .003, STEEL, 8)


def spray_can(p, mat, height=.17):
    rings('Spray can', [(.0, 0), (.029, 0), (.032, .006), (.032, height - .02), (.026, height - .008),
                        (.012, height), (.0, height)], mat, p, 20)
    cylinder('Spray nozzle', Vector(p) + Vector((0, 0, height)), Vector(p) + Vector((0, 0, height + .012)), .008,
             HAZARD_BLACK, 10)


def coffee_can(p, contents=True):
    p = Vector(p)
    tube('Coffee can of bolts', p, p + Vector((0, 0, .12)), .05, .047, RUST_STEEL, 20)
    cylinder('Can base', p, p + Vector((0, 0, .004)), .049, RUST_STEEL, 20)
    if contents:
        r = random.Random(int(p.x * 1000))
        for i in range(7):
            q = p + Vector((r.uniform(-.025, .025), r.uniform(-.025, .025), .1 + r.uniform(0, .02)))
            cylinder('Loose bolt', q, q + Vector((r.uniform(-.02, .02), r.uniform(-.02, .02), .04)), .004,
                     HARDWARE, 6)


def parts_bin(p, mat, w=.12, d=.18, h=.08):
    """A stackable open-fronted plastic parts bin, half full."""
    p = Vector(p)
    body = slab('Parts bin', fillet([(-d / 2, 0), (d / 2, 0), (d / 2, h), (-d / 2 + .03, h), (-d / 2, h * .55)],
                                    .006), w, mat, 0, edge=.002)
    body.rotation_euler.z = math.pi / 2
    body.location = p
    cut(body, ('box', p + Vector((0, .005, h * .6)), (w - .008, d - .01, h)))
    box('Bin label', p + Vector((0, -d / 2 - .004, h * .3)), (w * .5, .002, .02), PAPER, 0)
    box('Bin contents', p + Vector((0, .01, h * .3)), (w - .012, d - .03, h * .45), HARDWARE, .004)


def power_core(base, scale=1.0, lit=True):
    """Upright Power Core: steel end caps, glass tube, a bright core rod and a cage.
    About 0.2 m tall at scale 1."""
    b = Vector(base)
    s = scale
    for z0, flip in ((0, 1), (.2 * s, -1)):
        cap = rings('Power Core end cap', [(.0, 0), (.036 * s, 0), (.04 * s, .004 * s), (.04 * s, .03 * s),
                                           (.034 * s, .036 * s), (.0, .036 * s)], STEEL, b + Vector((0, 0, z0)), 24,
                    rot=(0 if flip > 0 else math.pi, 0, 0))
        cut(cap, *[('box', b + Vector((math.cos(a) * .04 * s, math.sin(a) * .04 * s, z0 + flip * .018 * s)),
                    (.006 * s, .006 * s, .022 * s), (0, 0, a)) for a in [i * math.tau / 12 for i in range(12)]])
    glass = k.grimy_glass('Power Core tube', '2f5a33', '7aff68', 1.2 if lit else .2, .35)
    rings('Power Core glass tube', [(.029 * s, 0), (.03 * s, .002 * s), (.03 * s, .126 * s),
                                    (.029 * s, .128 * s)], glass, b + Vector((0, 0, .036 * s)), 24)
    rings('Power Core rod', [(.0, 0), (.012 * s, .004 * s), (.014 * s, .06 * s),
                             (.012 * s, .124 * s), (.0, .128 * s)],
          CORE_GLASS if lit else CORE_DIM, b + Vector((0, 0, .036 * s)), 16)
    for i in range(4):
        a = math.tau * (i + .5) / 4
        off = Vector((math.cos(a), math.sin(a), 0)) * .034 * s
        cylinder('Power Core cage bar', b + off + Vector((0, 0, .03 * s)),
                 b + off + Vector((0, 0, .17 * s)), .0035 * s, PARKERIZED, 8)
    rings('Power Core contact', [(.0, 0), (.011 * s, 0), (.011 * s, .006 * s), (.008 * s, .012 * s), (.0, .013 * s)],
          COPPER, b + Vector((0, 0, .2 * s)), 12)
    box('Power Core label', b + Vector((0, -.0405 * s, .018 * s)), (.03 * s, .002, .01 * s), YELLOW, 0)


# ---------------------------------------------------------------- Prototype Bench

def prototype_bench():
    k.begin('prototypeBench', 'Prototype Bench', (0, 0, .95), 2.35, 'Workshop')
    frame = TEAL
    # Angle-iron frame with braces, foot plates and bolts
    for x, fx in ((-.97, 1), (.97, -1)):
        for y, fy in ((-.45, 1), (.45, -1)):
            angle_iron('Angle-iron leg', (x, y, .01), (x, y, .9), .06, frame, (fx, fy))
            box('Foot plate', (x + fx * .03, y + fy * .03, .005), (.1, .1, .01), GUNMETAL, .002)
            bolt((x + fx * .03, y + fy * .03 - fy * .035, .012), (0, 0, 1), .006)
        angle_iron('Floor rail', (x, -.45, .08), (x, .45, .08), .05, frame, (fx, 1))
        sweep('Side brace', [(x + fx * .01, -.42, .12), (x + fx * .01, .42, .82)], rect_section(.006, .04, .002), frame)
        for y in (-.4, .4):
            bolt((x - fx * .004, y, .12 if y < 0 else .82), (-fx, 0, 0), .007)
    for y in (-.45, .45):
        angle_iron('Front rail', (-.97, y, .84), (.97, y, .84), .06, frame, (1, 1 if y < 0 else -1))
    # Worktop: plywood on a steel plate, with a steel edge lip and hazard strip
    box('Worktop steel plate', (0, 0, .9), (2.0, .98, .02), GUNMETAL, .004)
    top = box('Worktop plywood', (0, .0, .93), (1.96, .94, .04), PLYWOOD, .006)
    cut(top, ('box', (-.2, -.2, .95), (.5, .004, .01)), ('box', (.45, .2, .95), (.004, .3, .01)))
    box('Steel edge lip', (0, -.49, .925), (2.02, .012, .07), PARKERIZED, .003)
    hazard_strip(-.98, .98, .9, .95, -.497)
    for x in (-.9, -.45, 0, .45, .9):
        screw((x, -.4975, .935), (0, -1, 0), .005)
    box('Lower shelf', (-.34, .02, .22), (1.18, .84, .025), PLYWOOD, .004)
    angle_iron('Shelf rail', (-.94, -.42, .2), (.25, -.42, .2), .04, frame, (1, 1))
    # Back frame, pegboard, shelf and gantry
    for x, fx in ((-.97, 1), (.97, -1)):
        angle_iron('Back upright', (x, .45, .9), (x, .45, 2.0), .06, frame, (fx, -1))
    gantry = box('Gantry beam', (0, .42, 2.0), (2.0, .1, .07), frame, .006)
    cut(gantry, *[('cyl', (x, .3, 2.0), (x, .55, 2.0), .018, 14) for x in (-.75, -.45, -.15, .15, .45, .75)])
    box('Pegboard', (0, .47, 1.33), (1.86, .02, .72), pegboard_material(), .003)
    for i, (x, length) in enumerate([(-.8, .2), (-.74, .24), (-.68, .28), (-.62, .31)]):
        wrench(x, 1.58, length, .455)
    slab('Hanging hammer head', fillet([(-.33, 1.46), (-.2, 1.46), (-.2, 1.51), (-.33, 1.51)], .006), .03, STEEL,
         .44, edge=.002)
    cylinder('Hanging hammer handle', (-.26, .44, 1.47), (-.26, .44, 1.2), .012, WOOD, 10)
    for i, (x, mat) in enumerate([(-.1, BIN_RED), (-.06, YELLOW), (-.02, BIN_BLUE), (.02, HAZARD_BLACK)]):
        screwdriver((x, .44, 1.52), .1 + i * .02, mat)
    slab('Calipers', [(.38, 1.25), (.40, 1.25), (.40, 1.55), (.46, 1.55), (.46, 1.57), (.36, 1.57),
                      (.36, 1.55), (.38, 1.55)], .006, STEEL, .452, edge=.001)
    for x in (.6, .72):
        sweep('Coiled extension lead', [(x + .05 * math.cos(a), .44, 1.4 + .05 * math.sin(a)) for a in
                                        [i * .4 for i in range(17)]], round_section(.006, 8), OXBLOOD)
    box('Wiring diagram', (.15, .456, 1.38), (.2, .002, .26), PAPER, 0, rot=(0, .04, 0))
    box('Taped note', (-.45, .456, 1.25), (.09, .002, .07), PAPER, 0, rot=(0, -.1, 0))
    box('Note tape', (-.45, .454, 1.288), (.04, .002, .012), DUCT_TAPE, 0)
    box('Upper shelf', (0, .36, 1.68), (1.92, .22, .025), PLYWOOD, .003)
    for x in (-.7, 0, .7):
        slab('Shelf bracket', [(x - .01, 1.55), (x + .01, 1.55), (x + .01, 1.667), (x - .01, 1.667)],
             .2, frame, .36, edge=.002)
    # Trinitite sample jar, spare cores, oscilloscope, spray cans
    jar_glass = k.grimy_glass('Sample jar glass', '6a7a70', '9fd99a', .15, .3)
    rings('Sample jar', [(.0, 0), (.07, 0), (.075, .01), (.075, .17), (.06, .19), (.0, .19)],
          jar_glass, (-.45, .36, 1.693), 24)
    rings('Jar lid', [(.0, 0), (.062, 0), (.064, .02), (.0, .02)], BRASS, (-.45, .36, 1.88), 24)
    for i in range(5):
        lump('Trinitite sample', (-.45 + (i - 2) * .018, .36 + (i % 2) * .02, 1.72 + i * .012),
             (.03, .025, .022), TRINITITE, 40 + i, .4, 2)
    for x in (-.15, -.06):
        power_core((x, .37, 1.693), .9, lit=x > -.1)
    osc = box('Oscilloscope case', (.5, .36, 1.8), (.34, .2, .22), IVORY, .012, seg=3)
    cut(osc, ('box', (.45, .26, 1.81), (.18, .02, .14)), *[('box', (.5 + i * .025 - .1, .36, 1.91), (.01, .14, .02))
                                                          for i in range(9)])
    # Set back from the case front, so the two surfaces don't fight for the same spot.
    box('Oscilloscope screen', (.45, .267, 1.81), (.17, .004, .13), SCREEN, .002)
    for z in (1.85, 1.77):
        knob((.6, .258, z), .012)
    toggle((.6, .258, 1.72))
    sweep('Oscilloscope handle', [(.36, .36, 1.91), (.38, .36, 1.95), (.62, .36, 1.95), (.64, .36, 1.91)],
          rect_section(.02, .008, .003), GUNMETAL)
    spray_can((.82, .36, 1.693), ORANGE)
    spray_can((.88, .34, 1.693), YELLOW, .15)
    # Hanging work lamp
    cable('Lamp cable', [(-.3, .36, 1.95), (-.3, .2, 1.9), (-.3, .05, 1.82)], .005, RUBBER)
    shade = rings('Lamp shade', [(.012, .0), (.03, -.01), (.11, -.1), (.115, -.105), (.11, -.103), (.028, -.012),
                                 (.012, -.004)], TEAL, (-.3, .05, 1.82), 28)
    k.bevel(shade, .002)
    rings('Lamp bulb', [(.0, 0), (.03, -.01), (.035, -.04), (.0, -.06)], LAMP_WARM, (-.3, .05, 1.79), 16)
    # Right-hand power cabinet under the worktop, louvred, with dials and switches
    cab = box('Power cabinet', (.6, .02, .46), (.62, .8, .8), frame, .01, seg=2)
    cut(cab, *[('box', (.92, .02 + y, .62 - i * .03), (.03, .25, .012)) for i in range(6) for y in (-.2, .2)])
    door = box('Cabinet door', (.6, -.385, .47), (.54, .02, .68), frame, .006)
    cut(door, ('box', (.6, -.395, .47), (.5, .004, .003)), ('box', (.6, -.395, .8), (.5, .004, .003)))
    for z in (.2, .72):
        cylinder('Door hinge', (.32, -.396, z - .04), (.32, -.396, z + .04), .01, HARDWARE, 10)
    sweep('Door handle', [(.84, -.39, .5), (.86, -.42, .51), (.86, -.42, .6), (.84, -.39, .61)],
          round_section(.006, 8), HARDWARE)
    box('Warning plate', (.66, -.396, .74), (.16, .004, .08), YELLOW, .002)
    box('Warning glyph', (.66, -.399, .74), (.03, .002, .03), HAZARD_BLACK, 0, rot=(0, math.pi / 4, 0))
    for i, x in enumerate((.52, .62, .72)):
        lamp((x, -.396, .64), .009, mat=CORE_DIM if i != 1 else LAMP_WARM)
    dial((.5, -.396, .45), .045)
    dial((.66, -.396, .45), .035)
    for x in (.76, .8):
        toggle((x, -.396, .45))
    for x in (.42, .52, .62, .72, .8):
        for z in (.3, .26):
            screw((x, -.396, z), (0, -1, 0), .004)
    box('Cabinet socket box', (.98, -.2, .7), (.03, .12, .14), GUNMETAL, .004)
    # Lower-shelf clutter: crate, parts bins, toolbox, cable spool
    crate = box('Parts crate', (-.62, .05, .37), (.48, .38, .27), OLIVE, .008)
    cut(crate, *[('box', (-.62 + dx, -.14, .44), (.08, .03, .025)) for dx in (-.21, .21)])
    box('Crate lid', (-.62, .05, .51), (.5, .4, .02), OLIVE, .004)
    box('Stencil', (-.62, -.141, .34), (.2, .002, .06), IVORY, 0)
    for dx in (-.24, .24):
        for dz in (.26, .48):
            rivet((-.62 + dx, -.141, dz), (0, -1, 0), .004)
    for i, mat in enumerate((BIN_RED, BIN_BLUE, BIN_RED)):
        parts_bin((-.85 + i * .13, -.2, .233), mat)
    rings('Cable spool flange', [(.0, 0), (.14, 0), (.14, .02), (.0, .02)], WOOD,
          (-.05, .1, .235), 24, rot=(math.pi / 2, 0, 0))
    rings('Cable spool flange', [(.0, 0), (.14, 0), (.14, .02), (.0, .02)], WOOD,
          (-.05, -.08, .235), 24, rot=(math.pi / 2, 0, 0))
    cylinder('Wound cable', (-.05, .09, .375), (-.05, -.06, .375), .1, OXBLOOD, 24)
    # Worktop clutter around the add-on slots
    coffee_can((-.85, .3, .95))
    box('Oily rag', (-.25, -.3, .955), (.16, .12, .012), RAG, .004, rot=(0, 0, .5))
    box('Notebook', (.33, .3, .955), (.16, .22, .012), PAPER, .002, rot=(0, 0, -.2))
    box('Notebook cover', (.33, .3, .949), (.165, .225, .004), OXBLOOD, .001, rot=(0, 0, -.2))
    rings('Solder spool', [(.006, -.012), (.03, -.012), (.03, .012), (.006, .012)], STEEL, (-.25, .3, .965), 16,
          rot=(math.pi / 2, 0, 0))
    cylinder('Solder wire', (-.25, .2892, .965), (-.25, .3108, .965), .026, k.weathered('Solder', ('5a5a58', '8a8a86', 'b0b0aa'), 60, .4, .9), 16)
    box('Multimeter', (.95, .25, .985), (.09, .16, .045), YELLOW, .01, seg=3)
    box('Multimeter screen', (.95, .2, 1.008), (.06, .04, .002), BLACK_GLASS, 0)
    # Vice at the left end, and power cables up the back
    box('Vice body', (-.85, -.36, 1.0), (.12, .1, .07), OXBLOOD, .008)
    box('Vice jaw', (-.85, -.42, 1.04), (.13, .03, .06), GUNMETAL, .004)
    cylinder('Vice screw', (-.85, -.36, 1.0), (-.85, -.52, 1.0), .008, STEEL, 10)
    cylinder('Vice handle', (-.9, -.52, 1.0), (-.8, -.52, 1.0), .006, STEEL, 8)
    cable('Power feed', [(.85, .3, .7), (.88, .45, .95), (.86, .46, 1.3), (.6, .44, 1.62)], .012, RUBBER)
    cable('Power feed', [(.8, .3, .7), (.84, .43, .95), (.82, .44, 1.25), (.3, .45, 1.64)], .009, OXBLOOD)
    for z in (1.1, 1.3):
        zip_tie((.86, .455, z), (0, 0, 1), .012)
    for name, anchor in BENCH_TOOL_ANCHORS.items():
        socket('Tool_' + name, anchor)


# ---------------------------------------------------------------- Add-ons

def induction_coil():
    k.begin('toolInductionCoil', 'Induction Coil', (0, 0, .15), .5, 'Workshop')
    base = box('Base plate', (0, 0, .02), (.34, .26, .03), GUNMETAL, .005)
    cut(base, *[('box', (-.1 + i * .05, .08, .035), (.012, .06, .012)) for i in range(5)])
    for x in (-.15, .15):
        for y in (-.11, .11):
            rings('Rubber foot', [(.0, 0), (.014, 0), (.016, .005), (.0, .006)], RUBBER, (x, y, .0), 10)
            bolt((x, y, .035), (0, 0, 1), .005)
    box('Base hazard plate', (.0, -.131, .02), (.16, .003, .018), YELLOW, .001)
    for x in (-.115, .115):
        rings('Ceramic insulator', [(.0, 0), (.035, 0), (.03, .02), (.036, .03), (.028, .05),
                                    (.034, .06), (.026, .08), (.03, .1), (.022, .13), (.0, .13)],
              CERAMIC, (x, 0, .035), 20)
        clamp = slab('Coil clamp', fillet([(x - .016, .14), (x + .016, .14), (x + .016, .22), (x - .016, .22)], .008),
                     .1, PARKERIZED, edge=.003)
        cut(clamp, ('cyl', (x - .03, 0, .175), (x + .03, 0, .175), .044, 24))
        bolt((x, -.051, .2), (0, -1, 0), .004)
    tube('Ceramic former', (-.1, 0, .175), (.1, 0, .175), .043, .02, CERAMIC, 24)
    helix('Copper induction winding', (0, 0, .175), .052, .16, 8.5, .0075, COPPER, axis=(1, 0, 0))
    cylinder('Glowing field core', (-.125, 0, .175), (.125, 0, .175), .018, CORE_GLASS, 16)
    for x in (-.13, .13):
        rings('Terminal post', [(.0, 0), (.008, 0), (.008, .02), (.011, .022), (.011, .03), (.0, .032)], BRASS,
              (x, -.08, .035), 10)
    ctrl = box('Control box', (.1, .095, .08), (.1, .06, .09), IVORY, .006, seg=3)
    cut(ctrl, *[('box', (.1, .126, .06 + i * .015), (.07, .01, .006)) for i in range(4)])
    dial((.08, .064, .085), .018)
    knob((.125, .064, .095), .008)
    toggle((.125, .064, .06))
    cable('Coil lead', [(.13, .1, .1), (.16, .05, .18), (.1, .0, .22)], .005, RUBBER)
    cable('Coil lead', [(-.13, -.08, .065), (-.16, .02, .12), (-.1, .0, .2)], .005, OXBLOOD)


def precision_lathe():
    k.begin('toolPrecisionLathe', 'Precision Lathe', (0, 0, .14), .62, 'Workshop')
    for x in (-.22, .22):
        foot = slab('Lathe foot', fillet([(x - .045, 0), (x + .045, 0), (x + .035, .045), (x - .035, .045)], .006),
                    .16, PARKERIZED, edge=.003)
        cut(foot, ('cyl', (x, -.06, -.01), (x, -.06, .06), .006, 10), ('cyl', (x, .06, -.01), (x, .06, .06), .006, 10))
    bed = box('Lathe bed', (0, 0, .07), (.56, .12, .06), GUNMETAL, .004)
    cut(bed, ('box', (0, 0, .1), (.5, .03, .02)), *[('box', (-.2 + i * .1, -.061, .07), (.05, .004, .03))
                                                   for i in range(5)])
    for y in (-.042, .042):
        box('Bed way', (0, y, .104), (.54, .02, .01), STEEL, .002)
    cylinder('Lead screw', (-.27, -.065, .06), (.27, -.065, .06), .005, STEEL, 10)
    helix('Lead screw thread', (0, -.065, .06), .0055, .5, 60, .0012, STEEL, axis=(1, 0, 0), points_per_turn=8)
    head = box('Headstock', (-.2, 0, .17), (.16, .15, .14), IVORY, .012, seg=3)
    cut(head, *[('box', (-.2, -.076, .2 - i * .015), (.1, .01, .006)) for i in range(3)],
        ('box', (-.2, -.076, .135), (.06, .01, .03)))
    box('Readout window', (-.2, -.072, .135), (.056, .004, .026), CORE_DIM, .002)
    for x in (-.26, -.14):
        for z in (.11, .23):
            screw((x, -.0755, z), (0, -1, 0), .003)
    guard = box('Belt guard', (-.2, .09, .2), (.14, .03, .16), IVORY, .01, seg=3)
    cut(guard, *[('cyl', (-.2 + dx, .07, .2), (-.2 + dx, .11, .2), .008, 12) for dx in (-.04, 0, .04)])
    motor = cylinder('Drive motor', (-.29, .1, .1), (-.15, .1, .1), .045, OXBLOOD, 20)
    for i in range(6):
        rings('Motor fin', [(.045, -.002), (.05, -.0015), (.05, .0015), (.045, .002)], OXBLOOD,
              (-.27 + i * .022, .1, .1), 20, rot=(0, math.pi / 2, 0))
    rings('Spindle chuck', [(.0, 0), (.048, 0), (.05, .004), (.05, .03), (.046, .035), (.02, .035), (.0, .035)], STEEL,
          (-.12, 0, .18), 24, rot=(0, math.pi / 2, 0))
    for a in range(3):
        angle = a * math.tau / 3
        box('Chuck jaw', (-.078, math.cos(angle) * .028, .18 + math.sin(angle) * .028),
            (.018, .014, .016), PARKERIZED, .002, rot=(angle, 0, 0))
    cylinder('Trinitite alloy workpiece', (-.08, 0, .18), (.14, 0, .18), .016, ALLOY, 16)
    box('Saddle', (.02, 0, .12), (.11, .16, .03), IVORY, .005)
    box('Tool post', (.02, -.035, .15), (.04, .04, .04), PARKERIZED, .004)
    box('Cutting tool', (.0, -.025, .165), (.07, .01, .008), STEEL, .001, rot=(0, 0, math.radians(20)))
    for p, axis, r in [((.02, -.09, .12), (0, -1, 0), .028), ((.25, 0, .18), (1, 0, 0), .035)]:
        p, axis = Vector(p), Vector(axis)
        wheel = cylinder('Handwheel', p, p + axis * .012, r, STEEL, 24)
        side = axis.orthogonal().normalized()
        spokes = [_rotate(side, axis, a) * r * .55 for a in (0, 2.09, 4.19)]
        cut(wheel, *[('cyl', p - axis * .01 + s, p + axis * .03 + s, r * .25, 10) for s in spokes])
        handle_at = p + axis * .012 + _rotate(side, axis, 1) * r * .8
        cylinder('Wheel handle', handle_at, handle_at + axis * .03, .005, RUBBER, 8)
    box('Tailstock', (.2, 0, .14), (.09, .1, .08), IVORY, .008, seg=3)
    cylinder('Tailstock quill', (.2, 0, .18), (.14, 0, .18), .015, STEEL, 16)
    rings('Tailstock centre', [(.0, 0), (.008, 0), (.0, .014)], STEEL, (.14, 0, .18), 10, rot=(0, -math.pi / 2, 0))
    cable('Motor lead', [(-.29, .1, .1), (-.31, .08, .06), (-.27, .07, .04)], .005, RUBBER)


def _rotate(v, axis, angle):
    from mathutils import Quaternion
    out = Vector(v)
    out.rotate(Quaternion(Vector(axis).normalized(), angle))
    return out


def core_calibrator():
    k.begin('toolCoreCalibrator', 'Core Calibrator', (0, 0, .2), .58, 'Workshop')
    base = box('Calibrator base', (0, 0, .03), (.32, .26, .06), PARKERIZED, .005)
    cut(base, *[('box', (-.12 + i * .03, -.131, .03), (.012, .01, .03)) for i in range(9)])
    housing = box('Instrument housing', (0, .02, .13), (.3, .2, .14), OLIVE, .012, seg=3)
    cut(housing, *[('box', (.151, .02 + (i - 3) * .022, .14), (.01, .01, .09)) for i in range(7)],
        *[('box', (-.151, .02 + (i - 3) * .022, .14), (.01, .01, .09)) for i in range(7)])
    slab('Front panel', fillet([(-.14, .07), (.14, .07), (.14, .185), (-.14, .185)], .008), .006, PARKERIZED, -.083,
         edge=.0015)
    for x in (-.135, .135):
        for z in (.075, .18):
            screw((x, -.0865, z), (0, -1, 0), .003)
    dial((-.08, -.086, .14), .03)
    dial((.0, -.086, .14), .03)
    for x in (.07, .11):
        knob((x, -.086, .155), .01)
    for x in (.06, .09, .12):
        lamp((x, -.086, .1), .005, mat=CORE_DIM if x < .1 else LAMP_WARM)
    box('Label plate', (-.04, -.087, .09), (.12, .003, .018), DIAL_FACE, .001)
    for x in (-.17, .17):
        sweep('Carry handle', [(x * .9, -.04, .17), (x * 1.08, -.04, .2), (x * 1.08, .08, .2), (x * .9, .08, .17)],
              round_section(.006, 8), HARDWARE)
    rings('Cradle collar', [(.0, 0), (.06, 0), (.06, .015), (.05, .02), (.0, .02)], STEEL,
          (0, .02, .2), 24)
    power_core((0, .02, .215), 1.0, lit=True)
    for i in range(3):
        a = math.tau * i / 3 + .5
        p = Vector((math.cos(a) * .065, .02 + math.sin(a) * .065, .21))
        cylinder('Calibration probe post', p, p + Vector((0, 0, .26)), .005, COPPER, 8)
        for z in (.08, .18):
            rings('Post insulator', [(.0, -.006), (.009, -.004), (.009, .004), (.0, .006)], CERAMIC,
                  p + Vector((0, 0, z)), 10)
    rings('Probe ring', [(.06, -.004), (.07, -.004), (.07, .004), (.06, .004)], COPPER,
          (0, .02, .47), 24)
    rings('Top electrode', [(.0, 0), (.014, 0), (.014, .03), (.008, .045), (.0, .05)], CERAMIC, (0, .02, .43), 12)
    cable('Probe lead', [(.0, .02, .48), (.07, .12, .5), (.14, .12, .2), (.14, .08, .12)], .004, OXBLOOD)


# ---------------------------------------------------------------- Ore and materials

def glass_crust(name, p, size, seed):
    """A flattened, partly buried lump of fused Trinitite glass."""
    return lump(name, p, size, TRINITITE, seed, .35, 3, octaves=3, smooth=False)


def crystal_cluster(base, up, count, length, seed):
    r = random.Random(seed)
    base, up = Vector(base), Vector(up).normalized()
    for i in range(count):
        tilt = Vector((r.uniform(-.6, .6), r.uniform(-.6, .6), 0))
        d = (up + tilt).normalized()
        offset = Vector((r.uniform(-1, 1), r.uniform(-1, 1), 0)) * length * .25
        size = length * r.uniform(.45, 1)
        shard('Trinitite crystal', base + offset - d * size * .1, d, size, size * .18, TRINITITE, 6, seed * 10 + i)


def trinitite_boulder():
    """A wasteland rock with veins and crusts of fused green glass and crystal
    clusters, about the size of the vanilla ore boulders."""
    k.begin('oreTrinititeBoulder', 'Trinitite boulder', (.05, 0, .32), 1.75, 'Ore')
    lump('Main rock', (0, 0, .3), (.6, .5, .42), ROCK, 3, .4, 4, octaves=5)
    lump('Side rock', (.52, .26, .15), (.3, .28, .2), ROCK, 7, .3, 3, octaves=4)
    lump('Small rock', (-.46, -.3, .1), (.22, .2, .14), ROCK, 11, .35, 3, octaves=4)
    glass_crust('Glass crust', (.05, -.05, .62), (.34, .28, .12), 21)
    glass_crust('Glass crust', (-.3, .15, .5), (.2, .18, .1), 22)
    glass_crust('Glass crust', (.5, .22, .3), (.17, .14, .07), 23)
    glass_crust('Glass vein', (.25, -.38, .32), (.22, .06, .1), 24)
    crystal_cluster((.08, -.05, .7), (0, -.2, 1), 6, .2, 1)
    crystal_cluster((-.3, .15, .56), (-.4, .2, 1), 4, .14, 2)
    crystal_cluster((.52, .22, .34), (.4, .2, 1), 3, .1, 3)
    crystal_cluster((.28, -.42, .34), (.1, -1, .6), 3, .1, 4)


def trinitite_item():
    k.begin('resourceTrinitite', 'Trinitite', (0, 0, .045), .2, 'Materials')
    lump('Trinitite chunk', (0, 0, .04), (.075, .06, .045), TRINITITE, 21, .3, 3, octaves=4, smooth=False)
    lump('Rock base', (.01, .0, .018), (.06, .05, .022), ROCK, 26, .3, 2, octaves=3)
    crystal_cluster((0, 0, .07), (0, 0, 1), 4, .045, 8)


def alloy_ingot():
    k.begin('resourceTrinititeAlloy', 'Trinitite Alloy', (0, 0, .02), .2, 'Materials')
    lx, ly, tx, ty, h = .08, .036, .066, .026, .034
    verts = [(-lx, -ly, 0), (lx, -ly, 0), (lx, ly, 0), (-lx, ly, 0),
             (-tx, -ty, h), (tx, -ty, h), (tx, ty, h), (-tx, ty, h)]
    faces = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    ingot = k.bevel(k.mesh('Alloy ingot', verts, faces, ALLOY), .004, 3)
    cut(ingot, ('box', (0, 0, h), (.09, .03, .006)), ('box', (-.05, -.03, .02), (.02, .02, .012), (.4, 0, 0)))
    sheen = k.glowing('Faint alloy sheen', '1a3a22', '5fd36a', .4)
    box('Stamped mark', (0, 0, h - .0025), (.03, .012, .002), sheen, 0)
    for x in (-.03, .03):
        box('Stamped bar', (x, 0, h - .0025), (.008, .02, .002), sheen, 0)


def power_core_item():
    k.begin('resourcePowerCore', 'Power Core', (0, 0, .1), .3, 'Materials')
    power_core((0, 0, 0))


def prototype_components():
    k.begin('resourcePrototypeComponents', 'Prototype Components', (0, 0, .04), .24, 'Materials')
    board = k.weathered('Green circuit board', ('0f2416', '1e3d26', '2f5a3a'), 30, .6, fine=.3,
                        edge='a08a50', edge_amount=.8, marks='3a3022', threshold=.64)
    box('Steel bracket', (0, 0, .006), (.18, .12, .012), PARKERIZED, .002)
    pcb = box('Circuit board', (0, 0, .018), (.17, .11, .004), board, .001)
    cut(pcb, *[('cyl', (x, y, .01), (x, y, .03), .003, 8) for x in (-.078, .078) for y in (-.048, .048)])
    for x in (-.078, .078):
        for y in (-.048, .048):
            screw((x, y, .02), (0, 0, 1), .0035)
    for i in range(8):
        box('Trace', (-.03 + i * .012, -.01, .0202), (.002, .06, .0003), COPPER, 0)
    rings('Vacuum tube glass', [(.0, 0), (.013, 0), (.014, .03), (.01, .05), (.0, .055)],
          k.glowing('Tube glow', '5a4a3a', 'ffa860', 1.5, .05, alpha=.6), (-.05, .02, .021), 16)
    cylinder('Tube base', (-.05, .02, .021), (-.05, .02, .03), .015, BLACK_GLASS, 16)
    for x, y, r, h, mat in [(.0, .03, .009, .025, OXBLOOD), (.025, .03, .007, .02, TEAL),
                            (.05, -.03, .006, .018, OXBLOOD), (.065, .02, .008, .022, IVORY)]:
        rings('Capacitor', [(.0, 0), (r, 0), (r, h - .002), (r * .85, h), (.0, h)], mat, (x, y, .021), 12)
    helix('Small coil', (.02, -.03, .03), .011, .03, 6, .0022, COPPER, axis=(1, 0, 0))
    box('Relay', (-.055, -.035, .032), (.03, .025, .022), IVORY, .003)
    box('Trinitite chip', (.06, -.035, .024), (.025, .025, .006), CORE_DIM, .001)
    cable('Loose lead', [(.08, .0, .025), (.1, .04, .04), (.07, .06, .05)], .002, OXBLOOD)
    cable('Loose lead', [(-.08, -.0, .025), (-.1, -.05, .03), (-.06, -.06, .045)], .002, YELLOW)
    zip_tie((.09, .02, .035), (1, .5, .3), .003)


def build_all():
    prototype_bench()
    induction_coil()
    precision_lathe()
    core_calibrator()
    trinitite_boulder()
    trinitite_item()
    alloy_ingot()
    power_core_item()
    prototype_components()
