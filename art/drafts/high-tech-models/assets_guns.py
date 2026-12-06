"""High Tech guns, bow and launchers, plus the two launcher rockets.

Same layout as assets_weapons.py: muzzle along +X, up +Z, side view from -Y,
origin at the main grip. The rockets stand along +Z like the Trinitite Slug.
"""

import math

from mathutils import Vector

import ht_kit as k
from ht_kit import (ALLOY, ANODISED, BLACK_TAPE, BLUE, BLUED, BRASS, CERAMIC, CHROME, CLOTH, COPPER, CORE_DIM,
                    CORE_GLASS, DUCT_TAPE, GRIP, GUNMETAL, HARDWARE, HAZARD_BLACK, IVORY, LAMP_RED, LEATHER,
                    LENS_BLUE, OLIVE, ORANGE, OXBLOOD, PARKERIZED, RUBBER, STEEL, TEAL, TERRACOTTA, WOOD, YELLOW,
                    bolt, box, cable, cut, cylinder, hose_clamp, line, rail, rect_section, rings, rivet,
                    round_section, screw, slab, spin, stadium, sweep, tape, torus, tube, turned, zip_tie)
from assets_melee import dial, lamps
from assets_weapons import HOSE, core_chamber, ribbed_grip

X = (1, 0, 0)
Z = (0, 0, 1)
HALF = math.pi / 2
AXES = {'X': Vector((1, 0, 0)), 'Z': Vector((0, 0, 1))}
BLACK_POLYMER = k.weathered('Matte black polymer', ('070707', '0e0e0e', '1a1a19'), 60, .72, fine=.4,
                            edge='34342f', edge_amount=.3, dust=.08, scratches=.08)
NITRIDE = k.weathered('Black nitride steel', ('090a0b', '121416', '23262a'), 30, .45, .8, fine=.2,
                      edge='5a5c5e', edge_amount=.6, dust=.08, scratches=.2)
STRING = k.weathered('Waxed bowstring', ('2a251d', '4a4232', '6a604a'), 80, .8, edge_amount=0)


def pistol_grip(x, z, mat=GRIP, depth=.04, guard=PARKERIZED):
    """A raked pistol grip with finger grooves, trigger and guard. (x, z) is the
    top-front corner of the grip, where it meets the receiver."""
    pts = [(0, 0), (.004, -.03), (-.004, -.045), (.0, -.06), (-.008, -.075), (-.004, -.09), (-.012, -.112),
           (-.05, -.118), (-.062, -.1), (-.056, -.03), (-.046, 0)]
    slab('Pistol grip', [(x + a, z + b) for a, b in pts], depth, mat, edge=.004, round_corners=.006)
    for dz in (-.035, -.08):
        screw((x - .028, -depth / 2 - .0003, z + dz), (0, -1, 0), .003)
    slab('Trigger', [(x + .024, z - .004), (x + .032, z - .004), (x + .03, z - .028), (x + .02, z - .034)], .007,
         STEEL, edge=.001, round_corners=.002)
    sweep('Trigger guard', [(x + .002, 0, z - .036), (x + .01, 0, z - .05), (x + .04, 0, z - .052),
                            (x + .058, 0, z - .04), (x + .062, 0, z - .003)], rect_section(.008, .004, .0015), guard)


def foregrip(x, z, length=.085, mat=GRIP):
    """A vertical foregrip hanging from (x, z)."""
    box('Foregrip clamp', (x, 0, z - .006), (.04, .04, .014), PARKERIZED, .003)
    rings('Foregrip', [(.0, 0), (.016, 0), (.018, .01), (.017, length * .65), (.019, length * .88), (.016, length),
                       (.0, length + .002)], mat, (x, 0, z - .012 - length), 16)


def fins(p, axis, at, count, size, mat, offset=0.0):
    """Radial fins around a rocket or nozzle: `size` = (length, thickness, height)."""
    p, a = Vector(p), AXES[axis]
    length, thick, height = size
    for i in range(count):
        ang = math.tau * i / count + offset
        radial = Vector((1, 0, 0)) if axis == 'Z' else Vector((0, 0, 1))
        centre = p + a * at + spin(radial * height, ang, axis)
        if axis == 'Z':
            box('Fin', centre, (height, thick, length), mat, .0008, rot=(0, 0, ang))
        else:
            box('Fin', centre, (length, thick, height), mat, .0008, rot=(ang, 0, 0))


# ---------------------------------------------------------------- rockets (shared by launchers and ammo)

def hail_rocket(p, axis='Z', warhead_only=False):
    """Small rocket, about 30 cm: olive motor, orange warhead, four fins."""
    p, a = Vector(p), AXES[axis]
    if not warhead_only:
        turned('Rocket nozzle', [(.0, .004), (.009, .004), (.012, -.004), (.011, -.008), (.0, -.002)], BLUED, p,
               a, 16)
        turned('Rocket motor', [(.0, 0), (.012, 0), (.015, .008), (.016, .014), (.016, .2), (.0, .2)], OLIVE, p, a,
               20)
        fins(p, axis, .03, 4, (.045, .002, .02), PARKERIZED, math.pi / 4)
        k.hoop('Motor band', [(.0158, -.003), (.017, -.003), (.017, .003), (.0158, .003)], k.STENCIL_WHITE,
               p + a * .17, 20).rotation_euler = a.to_track_quat('Z', 'Y').to_euler()
    turned('Warhead', [(.0, 0), (.0165, 0), (.0165, .03), (.013, .056), (.007, .075), (.0, .08)], ORANGE,
           p + a * .2, a, 20)
    turned('Impact fuze', [(.0, 0), (.004, 0), (.004, .008), (.0, .01)], ALLOY, p + a * .278, a, 10)


def tank_rocket(p, axis='Z', warhead_only=False):
    """Big rocket, about 50 cm: an anti-armour warhead with a stand-off probe."""
    p, a = Vector(p), AXES[axis]
    if not warhead_only:
        turned('Rocket nozzle', [(.0, .006), (.018, .006), (.024, -.008), (.022, -.012), (.0, -.004)], BLUED, p,
               a, 20)
        turned('Rocket motor', [(.0, 0), (.024, 0), (.028, .012), (.03, .02), (.03, .2), (.0, .2)], IVORY, p, a,
               28)
        fins(p, axis, .05, 6, (.08, .002, .033), PARKERIZED)
        decal = k.decal_stripes('Rocket hazard stripes', 'c8a020', '141414', .008)
        turned('Hazard band', [(.0, 0), (.0305, 0), (.0305, .03), (.0, .03)], decal, p + a * .12, a, 28)
    turned('Warhead', [(.0, 0), (.03, 0), (.044, .025), (.046, .04), (.046, .1), (.036, .145), (.02, .175),
                       (.0, .18)], ORANGE, p + a * .2, a, 32)
    k.hoop('Warhead ring', [(.0455, -.004), (.048, -.004), (.048, .004), (.0455, .004)], ALLOY, p + a * .24, 32) \
        .rotation_euler = a.to_track_quat('Z', 'Y').to_euler()
    cylinder('Stand-off probe', p + a * .37, p + a * .47, .0065, STEEL, 12)
    turned('Probe tip', [(.0, 0), (.009, 0), (.009, .008), (.004, .016), (.0, .018)], COPPER, p + a * .47, a, 12)


# ---------------------------------------------------------------- pistols

def coil_pistol():
    """Stealth: coil-wound barrel seen through a slotted shroud, ending in a baffle can."""
    k.begin('gunHandgunT4CoilPistol', 'Coil Pistol', (.12, 0, -.02), .6, 'Weapons', side_view=True)
    frame = slab('Polymer frame', [(-.09, -.016), (.03, -.016), (.05, -.022), (.15, -.022), (.15, .004),
                                   (-.09, .004)], .028, GUNMETAL, edge=.004, round_corners=.004)
    cut(frame, ('box', (.1, -.014, -.009), (.08, .004, .0025)))
    pistol_grip(-.02, -.016, GRIP, .032)
    box('Magazine base', (-.05, 0, -.137), (.05, .034, .008), PARKERIZED, .003)
    slide = slab('Slide', [(-.095, .004), (.152, .004), (.158, .012), (.152, .042), (-.085, .044), (-.095, .036)],
                 .03, BLUED, edge=.005, seg=3, round_corners=.006)
    cut(slide, *[('box', (-.08 + i * .008, y, .024), (.003, .006, .03)) for i in range(5) for y in (-.015, .015)],
        ('box', (.06, -.015, .025), (.07, .008, .014)))
    for i in range(4):
        torus('Coil turn', (.032 + i * .019, 0, .025), X, .0105, .0035, COPPER, 20, 6)
    k.stencil('COIL-9', (-.02, -.0152, .026), .0105, k.STENCIL_WHITE)
    box('Rear sight', (-.075, 0, .048), (.012, .03, .01), PARKERIZED, .002)
    box('Front sight', (.145, 0, .047), (.008, .006, .008), PARKERIZED, .0015)
    turned('Capacitor cap', [(.0, 0), (.012, 0), (.013, .004), (.01, .01), (.0, .012)], ANODISED, (-.095, 0, .024),
           (-1, 0, 0), 16)
    lamps([(-.06, -.0155, .012), (-.048, -.0155, .012), (-.036, -.0155, .012)], 2, (0, -1, 0), .0032)
    # Slotted coil shroud and baffle can
    shroud = k.pipe('Coil shroud', (.15, 0, .024), (.27, 0, .024), .019, .015, GUNMETAL, 24)
    cut(shroud, *[s for i in range(3) for s in stadium(.165 + i * .035, .185 + i * .035, .024, .006, depth=.05)])
    cylinder('Inner barrel', (.14, 0, .024), (.28, 0, .024), .006, PARKERIZED, 12)
    for i in range(9):
        torus('Accelerator coil', (.16 + i * .012, 0, .024), X, .011, .0035, COPPER, 20, 6)
    can = turned('Baffle can', [(.0, 0), (.021, 0), (.023, .004), (.023, .084), (.019, .09), (.006, .09),
                                (.006, .086), (.0, .086)], ALLOY, (.27, 0, .024), X, 28)
    cut(can, *[('box', (.29 + i * .016, 0, .024), (.003, .06, .06)) for i in range(4)])
    cylinder('Capacitor', (.16, 0, -.008), (.26, 0, -.008), .009, TEAL, 16)
    for x in (.175, .245):
        box('Capacitor strap', (x, 0, .002), (.008, .022, .03), PARKERIZED, .002)


def flechette_smg():
    """Bleed damage: a dart magazine you can see into, perforated shroud, wire stock."""
    k.begin('gunHandgunT4FlechetteSMG', 'Flechette SMG', (.0, 0, -.01), .85, 'Weapons', side_view=True)
    receiver = slab('Receiver', [(-.14, -.012), (.22, -.012), (.24, .0), (.24, .05), (.2, .058), (-.1, .058),
                                 (-.14, .04)], .042, OLIVE, edge=.008, seg=3, round_corners=.01)
    cut(receiver, ('box', (.07, -.021, .036), (.07, .008, .016)),
        *stadium(-.11, -.03, .018, .007, -.021, .006), *stadium(-.11, -.03, .018, .007, .021, .006))
    box('Bolt face', (.07, -.014, .036), (.066, .006, .012), STEEL, .002)
    box('Charging handle', (.15, -.026, .04), (.02, .014, .01), PARKERIZED, .002)
    k.stencil('FLECHETTE', (.08, -.0212, .008), .011, k.STENCIL_WHITE)
    pistol_grip(-.02, -.012, GRIP, .036)
    # Magazine with a window onto the darts
    mag = slab('Dart magazine', [(.06, -.012), (.108, -.012), (.118, -.165), (.074, -.165)], .028, PARKERIZED,
               edge=.003, round_corners=.005)
    cut(mag, ('box', (.09, -.014, -.088), (.024, .006, .11), (0, -.07, 0)))
    for i in range(7):
        z = -.042 - i * .015
        x = .083 + (-z) * .07
        cylinder('Flechette', (x - .012, -.0115, z), (x + .014, -.0115, z), .0014, STEEL, 6)
        box('Flechette fins', (x - .01, -.0115, z), (.008, .001, .007), ORANGE, 0)
    box('Magazine base', (.096, 0, -.168), (.05, .034, .008), GUNMETAL, .003)
    # Barrel, perforated shroud and flash hider
    tube('Barrel', (.22, 0, .03), (.37, 0, .03), .009, .003, PARKERIZED, 16)
    shroud = k.pipe('Perforated shroud', (.235, 0, .03), (.33, 0, .03), .018, .0148, GUNMETAL, 24)
    cut(shroud, *[('cyl', (.25 + i * .014, -.03, .03 + dz), (.25 + i * .014, .03, .03 + dz), .004, 10)
                  for i in range(6) for dz in (-.008, .008)])
    hider = turned('Flash hider', [(.0, 0), (.012, 0), (.013, .004), (.013, .04), (.0, .04)], PARKERIZED,
                   (.33, 0, .03), X, 16)
    cut(hider, *[('box', (.36, 0, .03), (.03, .004, .04), (a, 0, 0)) for a in (0, HALF / 2, HALF, 3 * HALF / 2)])
    box('Hand stop', (.2, 0, -.02), (.025, .03, .022), GRIP, .005, rot=(0, -.3, 0))
    # Folding wire stock
    for y in (-.016, .016):
        sweep('Wire stock', [(-.13, y, .04), (-.3, y, .034), (-.335, y, .024), (-.34, y, -.04), (-.325, y, -.06),
                             (-.2, y, -.022), (-.135, y, -.004)], round_section(.0045, 10), BLUED)
    box('Stock hinge', (-.145, 0, .035), (.025, .046, .03), GUNMETAL, .004)
    slab('Butt plate', [(-.355, -.07), (-.34, -.07), (-.34, .03), (-.355, .03)], .045, RUBBER, edge=.004,
         round_corners=.006)
    tape('Stock tape', (-.3, -.016, .034), (-.23, -.016, .037), .005, BLACK_TAPE, turns=3, seed=71)
    # Rail and reflex sight
    rail(-.09, .2, .058)
    box('Sight base', (.02, 0, .078), (.05, .03, .01), PARKERIZED, .002)
    k.pipe('Reflex hood', (.0, 0, .097), (.045, 0, .097), .017, .014, GUNMETAL, 24)
    cylinder('Reflex glass', (.04, 0, .097), (.042, 0, .097), .0142, LENS_BLUE, 24, rim=0)
    k.label((-.075, -.0215, .04), .05, .014, 'BLEED')


# ---------------------------------------------------------------- machine guns

def spool_gun():
    """Horde defence: six-barrel spool, motor housing, a drum and an RPM gauge."""
    k.begin('gunMGT4SpoolGun', 'Spool Gun', (.18, 0, -.01), 1.4, 'Weapons', side_view=True)
    receiver = slab('Receiver', [(-.22, -.03), (.16, -.03), (.18, -.015), (.18, .07), (-.19, .07), (-.22, .05)],
                    .07, BLUE, edge=.01, seg=3, round_corners=.014)
    cut(receiver, ('box', (-.02, -.035, .045), (.3, .004, .0025)), ('box', (-.02, -.035, -.005), (.3, .004, .0025)),
        *[('box', (-.17 + i * .016, 0, .07), (.007, .05, .02)) for i in range(5)])
    for x in (-.2, .16):
        for z in (-.018, .058):
            bolt((x, -.036, z), (0, -1, 0), .0045)
    k.stencil('SPOOL GUN', (.0, -.0353, .02), .016, k.STENCIL_WHITE)
    dial((.11, -.036, .02), .016)
    lamps([(.06 + i * .013, -.036, .055) for i in range(5)], 3)
    pistol_grip(-.1, -.03, GRIP, .044)
    # Skeleton stock
    cylinder('Upper stock tube', (-.21, 0, .045), (-.45, 0, .035), .012, BLUED, 18)
    cylinder('Lower stock tube', (-.21, 0, -.02), (-.44, 0, -.06), .011, BLUED, 18)
    slab('Butt plate', [(-.47, -.09), (-.44, -.09), (-.44, .06), (-.47, .055)], .06, RUBBER, edge=.005,
         round_corners=.008)
    tape('Stock tape', (-.36, 0, .037), (-.27, 0, .041), .0122, DUCT_TAPE, turns=4, seed=81)
    # Drum magazine and feed neck
    drum = cylinder('Drum magazine', (.02, -.034, -.12), (.02, .034, -.12), .08, ORANGE, 40)
    k.bevel(drum, .006)
    for y in (-.035, .035):
        k.hoop('Drum rib', [(.05, y - .002), (.056, y - .002), (.056, y + .002), (.05, y + .002)], PARKERIZED,
               (.02, 0, -.12), 36, rot=(HALF, 0, 0))
    cylinder('Winding hub', (.02, -.034, -.12), (.02, -.044, -.12), .018, GUNMETAL, 20)
    slab('Winding key', [(.0, -.123), (.04, -.123), (.04, -.117), (.0, -.117)], .006, BRASS, -.047, edge=.001)
    box('Feed neck', (.02, 0, -.035), (.06, .05, .03), GUNMETAL, .004)
    k.label((.02, -.0345, -.075), .05, .014, '600 RND')
    # Motor housing, spindle, six barrels and two clamps
    housing = turned('Motor housing', [(.0, 0), (.05, 0), (.056, .01), (.056, .1), (.05, .11), (.0, .11)],
                     GUNMETAL, (.17, 0, .02), X, 32)
    cut(housing, *[('box', spin((.225, 0, .076), a, 'X', (0, 0, .02)), (.07, .012, .02), (a, 0, 0))
                   for a in [math.tau * (i + .5) / 8 for i in range(8)]])
    k.hoop('Housing band', [(.0555, -.006), (.059, -.006), (.059, .006), (.0555, .006)], YELLOW, (.2, 0, .02), 32,
           rot=(0, HALF, 0))
    cylinder('Spindle', (.28, 0, .02), (.8, 0, .02), .011, STEEL, 16)
    for i in range(6):
        a = math.tau * i / 6
        c = spin((0, 0, .025), a, 'X') + Vector((0, 0, .02))
        k.pipe('Barrel', c + Vector((.28, 0, 0)), c + Vector((.82, 0, 0)), .008, .004, PARKERIZED, 14)
    for x in (.45, .78):
        clamp = turned('Barrel clamp', [(.0, 0), (.038, 0), (.04, .004), (.04, .016), (.038, .02), (.0, .02)], STEEL,
                       (x, 0, .02), X, 32)
        cut(clamp, *[('cyl', spin((x - .01, 0, .03), a, 'X') + Vector((0, 0, .02)),
                      spin((x + .03, 0, .03), a, 'X') + Vector((0, 0, .02)), .005, 10)
                     for a in [math.tau * (i + .5) / 6 for i in range(6)]])
    # Carry handle, rear sight, forward grip and power lead
    for x in (-.12, .08):
        box('Handle post', (x, 0, .082), (.022, .026, .026), PARKERIZED, .003)
    sweep('Carry handle', [(-.12, 0, .09), (-.11, 0, .125), (-.07, 0, .135), (.04, 0, .135), (.07, 0, .125),
                           (.08, 0, .09)], rect_section(.016, .012, .004), PARKERIZED)
    tape('Handle tape', (-.06, 0, .135), (.03, 0, .135), .0095, CLOTH, turns=5, seed=82)
    foregrip(.24, -.036, .09, GRIP)
    cable('Motor lead', [(.17, .03, .06), (.2, .05, .085), (.24, .05, .08), (.27, .03, .07)], .005, HOSE)


def burst_carbine():
    """POIs: a compact carbine with a red dot, short magazine and a burst selector."""
    k.begin('gunMGT4BurstCarbine', 'Burst Carbine', (.08, 0, -.01), 1.05, 'Weapons', side_view=True)
    lower = slab('Lower receiver', [(-.14, -.03), (.08, -.03), (.1, -.015), (.1, .0), (-.14, .0)], .05, TEAL,
                 edge=.006, round_corners=.008)
    cut(lower, ('box', (-.02, -.025, -.016), (.07, .006, .016)))
    upper = slab('Upper receiver', [(-.15, .0), (.13, .0), (.13, .05), (-.13, .05), (-.15, .035)], .046,
                 PARKERIZED, edge=.005, round_corners=.006)
    cut(upper, ('box', (.04, -.023, .025), (.07, .008, .018)), ('box', (-.06, -.023, .012), (.12, .004, .0025)))
    box('Bolt carrier', (.04, -.017, .025), (.066, .006, .014), BRASS, .002)
    box('Charging handle', (-.155, 0, .042), (.02, .04, .01), PARKERIZED, .002)
    pistol_grip(-.07, -.03, GRIP, .036)
    # Burst selector
    cylinder('Selector', (-.09, -.025, -.012), (-.09, -.029, -.012), .006, STEEL, 12)
    box('Selector lever', (-.084, -.0295, -.006), (.012, .002, .004), ORANGE, 0, rot=(0, -.6, 0))
    k.stencil('S  1  3', (-.105, -.0255, -.023), .0075, k.STENCIL_WHITE)
    k.stencil('HT-B3', (.03, -.0255, -.016), .0105, k.STENCIL_WHITE)
    # Short curved magazine
    mag = sweep('Magazine', [(.035, 0, -.03), (.037, 0, -.07), (.046, 0, -.11), (.06, 0, -.145)],
                rect_section(.024, .038, .004), PARKERIZED)
    k.bevel(mag, .0015)
    box('Magazine base', (.062, 0, -.15), (.05, .03, .008), GUNMETAL, .003, rot=(0, -.35, 0))
    # Telescoping stock on a buffer tube
    cylinder('Buffer tube', (-.15, 0, .022), (-.33, 0, .022), .014, BLUED, 20)
    stock = slab('Stock', [(-.24, -.01), (-.36, -.075), (-.385, -.075), (-.385, .045), (-.36, .05), (-.24, .042)],
                 .044, HAZARD_BLACK, edge=.008, seg=3, round_corners=.01)
    cut(stock, ('cyl', (-.22, 0, .022), (-.4, 0, .022), .0145, 18), *stadium(-.36, -.3, -.03, .012))
    slab('Butt pad', [(-.4, -.077), (-.385, -.077), (-.385, .047), (-.398, .045)], .05, RUBBER, edge=.004,
         round_corners=.006)
    box('Stock lever', (-.27, 0, -.012), (.05, .012, .008), PARKERIZED, .002, rot=(0, .3, 0))
    # Handguard, barrel, muzzle device
    guard = sweep('Handguard', [(.125, 0, .025), (.42, 0, .025)], rect_section(.05, .05, .014), TEAL)
    k.bevel(guard, .003)
    cut(guard, *[s for i in range(4) for s in stadium(.16 + i * .065, .2 + i * .065, .02, .007, depth=.08)])
    rail(-.13, .42, .05)
    tube('Barrel', (.42, 0, .025), (.53, 0, .025), .009, .003, PARKERIZED, 16)
    brake = turned('Muzzle brake', [(.0, 0), (.014, 0), (.015, .004), (.015, .05), (.012, .055), (.0, .055)],
                   ALLOY, (.5, 0, .025), X, 20)
    cut(brake, *[('box', (.515 + i * .012, 0, .025 + dz), (.006, .05, .008)) for i in range(3) for dz in (-.008, .008)])
    box('Front sight', (.4, 0, .078), (.014, .012, .03), PARKERIZED, .002)
    # Red dot sight
    box('Sight mount', (-.01, 0, .066), (.05, .03, .012), PARKERIZED, .002)
    k.pipe('Red dot tube', (-.04, 0, .092), (.025, 0, .092), .018, .0155, GUNMETAL, 24)
    cylinder('Red dot lens', (.022, 0, .092), (.024, 0, .092), .0155, LENS_BLUE, 24, rim=0)
    cylinder('Red dot', (.015, 0, .092), (.016, 0, .092), .0015, LAMP_RED, 8, rim=0)
    rings('Brightness knob', [(.0, 0), (.007, 0), (.007, .008), (.0, .009)], PARKERIZED, (-.01, -.018, .092), 12) \
        .rotation_euler = (HALF, 0, 0)
    foregrip(.3, .0, .07, GRIP)
    k.label((.27, -.0255, .033), .07, .016, 'BURST')


# ---------------------------------------------------------------- shotguns

def scorcher():
    """Groups: a fuel tank under the barrel, heat shield and a pilot light at the muzzle."""
    k.begin('gunShotgunT4Scorcher', 'Scorcher', (.16, 0, -.02), 1.3, 'Weapons', side_view=True)
    stock = slab('Wooden stock', [(-.47, -.1), (-.45, -.106), (-.3, -.062), (-.2, -.048), (-.16, -.052),
                                  (-.13, -.135), (-.092, -.14), (-.082, -.042), (-.055, -.022), (-.055, .03),
                                  (-.2, .036), (-.31, .046), (-.46, .042)], .044, WOOD, edge=.01, seg=3,
                 round_corners=.012)
    cut(stock, *stadium(-.4, -.3, -.02, .006, -.022, .008))
    slab('Butt pad', [(-.49, -.104), (-.47, -.106), (-.46, .044), (-.48, .046)], .048, RUBBER, edge=.004,
         round_corners=.006)
    tape('Wrist wrap', (-.19, 0, -.02), (-.13, 0, -.04), .027, LEATHER, turns=4, seed=91)
    receiver = slab('Receiver', [(-.06, -.035), (.17, -.035), (.17, .04), (-.04, .046), (-.06, .03)], .052,
                    GUNMETAL, edge=.007, seg=3, round_corners=.01)
    cut(receiver, ('box', (.06, -.026, .015), (.07, .008, .024)))
    box('Bolt', (.06, -.019, .015), (.066, .006, .02), STEEL, .002)
    for x in (-.04, .15):
        screw((x, -.0265, .025), (0, -1, 0), .0032)
    sweep('Trigger guard', [(-.08, 0, -.035), (-.075, 0, -.065), (-.045, 0, -.07), (-.015, 0, -.062),
                            (-.005, 0, -.035)], rect_section(.008, .004, .0015), PARKERIZED)
    slab('Trigger', [(-.05, -.036), (-.043, -.036), (-.045, -.056), (-.053, -.062)], .006, STEEL, edge=.001)
    k.stencil('SCORCHER', (.1, -.0265, -.02), .011, k.STENCIL_WHITE)
    # Shell carrier on the side
    box('Shell carrier', (-.0, -.031, .0), (.06, .006, .05), PARKERIZED, .002)
    for i in range(4):
        x = -.021 + i * .014
        cylinder('Shell', (x, -.04, -.02), (x, -.04, .02), .0065, OXBLOOD, 14)
        cylinder('Shell head', (x, -.04, -.026), (x, -.04, -.02), .0068, BRASS, 14)
    # Barrel, heat shield and the flame nozzle
    tube('Barrel', (.17, 0, .02), (.78, 0, .02), .015, .01, BLUED, 20)
    shield = k.pipe('Heat shield', (.22, 0, .02), (.7, 0, .02), .023, .0195, PARKERIZED, 28)
    cut(shield, *[('cyl', (.24 + i * .03, -.04, .02 + dz), (.24 + i * .03, .04, .02 + dz), .0055, 10)
                  for i in range(15) for dz in ((-.008, .008) if i % 2 else (0,))])
    turned('Flame nozzle', [(.0, 0), (.019, 0), (.022, .02), (.03, .045), (.031, .05), (.026, .05), (.014, .036),
                            (.0, .03)], BLUED, (.76, 0, .02), X, 28)
    k.hoop('Heat-stained ring', [(.0222, -.004), (.024, -.004), (.024, .004), (.0222, .004)], k.RUST_STEEL,
           (.785, 0, .02), 28, rot=(0, HALF, 0))
    # Fuel tank under the barrel
    cylinder('Fuel tank', (.2, 0, -.045), (.6, 0, -.045), .026, OXBLOOD, 28)
    turned('Tank cap', [(.0, 0), (.02, 0), (.022, .006), (.014, .016), (.0, .018)], BRASS, (.6, 0, -.045), X, 16)
    k.label((.4, -.0265, -.045), .13, .018, 'FLAMMABLE', k.STENCIL_RED)
    for x in (.24, .56):
        hose_clamp((x, 0, -.045), X, .026, STEEL)
    cylinder('Gauge stem', (.27, 0, -.07), (.27, 0, -.085), .004, BRASS, 10)
    dial((.27, -.008, -.093), .012)
    box('Pump forend', (.4, 0, -.005), (.14, .052, .024), RUBBER, .006, seg=3)
    cable('Fuel line', [(.618, 0, -.045), (.66, -.005, -.04), (.72, -.01, -.022), (.755, -.008, -.012)], .004, HOSE)
    box('Igniter', (.765, 0, -.006), (.03, .02, .016), ALLOY, .003)
    turned('Pilot nozzle', [(.0, 0), (.004, 0), (.004, .012), (.0, .013)], BRASS, (.78, 0, -.006), X, 10)
    turned('Pilot flame', [(.0, 0), (.005, .002), (.004, .012), (.0, .022)], k.PILOT_FLAME, (.792, 0, -.006), X, 12)


def fbi_tactical_shotgun():
    """Emergencies: an all-black pump shotgun with a narrow top barrel and a wide grenade barrel under it.

    Built like a real tactical pump shotgun, from round parts: a receiver with a rounded top, round
    barrels held by a front clamp, a round neck into a buffer tube, and an M4-style skeleton stock.
    Laid out like the vanilla pump shotgun, whose origin sits ahead of the trigger: trigger at x -0.155,
    pump around the grenade barrel at x 0.13 to 0.3, top barrel muzzle at (0.445, 0.044), butt at x -0.6.
    """
    k.begin('gunShotgunT4FBITacticalShotgun', 'FBI Tactical Shotgun', (-.08, 0, -.02), 1.15, 'Weapons',
            side_view=True)
    # Screws use the shared random generator. Keep it where the old model left it, so the models built
    # after this one come out exactly as before.
    state = k.RNG.getstate()
    top, low, tube_z = .044, -.008, .026  # bore heights of the two barrels, and the buffer tube's axis
    # Receiver: flat sides and a fully rounded top, like a real pump shotgun's
    arc = [(.026 * math.cos(a), .038 + .026 * math.sin(a)) for a in [i * math.pi / 10 for i in range(11)]]
    section = k.fillet([(.026, -.038), (.026, .038)] + arc[1:-1] + [(-.026, .038), (-.026, -.038)], .008, 3)
    receiver = sweep('Receiver', [(-.215, 0, 0), (.035, 0, 0)], section, BLACK_POLYMER)
    k.bevel(receiver, .003)
    cut(receiver, *stadium(-.115, -.055, .036, .008, -.026, .006))
    box('Bolt face', (-.085, -.0235, .036), (.06, .004, .014), NITRIDE, .002)
    rail(-.205, .025, .062, mat=NITRIDE)
    for x in (-.2, .015):
        screw((x, -.0262, -.02), (0, -1, 0), .003)
    # Round neck from the back of the receiver into the buffer tube, with a castle nut
    turned('Receiver neck', [(.0, 0), (.019, 0), (.02, .012), (.025, .03), (.033, .046), (.036, .056), (.0, .056)],
           BLACK_POLYMER, (-.265, 0, tube_z - .004), X, 28)
    k.hoop('Castle nut', [(.0165, -.004), (.0205, -.004), (.0205, .004), (.0165, .004)], NITRIDE,
           (-.269, 0, tube_z), 16, rot=(0, HALF, 0))
    cylinder('Buffer tube', (-.273, 0, tube_z), (-.5, 0, tube_z), .0165, NITRIDE, 24)
    # Ghost-ring rear sight on the rail, and the Power Core window
    box('Rear sight base', (-.17, 0, .08), (.03, .02, .008), NITRIDE, .002)
    k.hoop('Ghost ring', [(.006, -.002), (.009, -.002), (.009, .002), (.006, .002)], NITRIDE, (-.17, 0, .094), 20,
           rot=(HALF, 0, 0))
    for y in (-.009, .009):
        box('Sight ear', (-.17, y, .09), (.012, .003, .02), NITRIDE, .001)
    core_chamber((-.13, -.028, .006), (-.04, -.028, .006), .0065)
    # Side saddle with the four normal shells
    slab('Side saddle', [(-.195, -.022), (-.135, -.022), (-.135, .03), (-.195, .03)], .006, NITRIDE, -.0285,
         edge=.002, round_corners=.006)
    for i in range(4):
        x = -.186 + i * .014
        cylinder('Shell', (x, -.037, -.018), (x, -.037, .024), .0062, OXBLOOD, 14)
        cylinder('Shell head', (x, -.037, -.024), (x, -.037, -.018), .0066, BRASS, 14)
    # Raked pistol grip with finger grooves, a round trigger guard and the trigger at x -0.152
    grip = slab('Pistol grip', [(-.18, -.036), (-.186, -.07), (-.2, -.13), (-.204, -.15), (-.215, -.158),
                                (-.248, -.156), (-.252, -.14), (-.236, -.07), (-.226, -.036)], .036, GRIP, edge=.011,
                seg=4, round_corners=.012)
    cut(grip, *[('cyl', (-.186 - i * .006, -.03, -.08 - i * .019), (-.186 - i * .006, .03, -.08 - i * .019), .0042, 12)
                for i in range(3)])
    sweep('Trigger guard', [(x + .002, 0, z - .036), (x + .01, 0, z - .05), (x + .04, 0, z - .052),
                            (x + .058, 0, z - .04), (x + .062, 0, z - .003)], rect_section(.008, .004, .0015), guard)


def foregrip(x, z, length=.085, mat=GRIP):
    """A vertical foregrip hanging from (x, z)."""
    box('Foregrip clamp', (x, 0, z - .006), (.04, .04, .014), PARKERIZED, .003)
    rings('Foregrip', [(.0, 0), (.016, 0), (.018, .01), (.017, length * .65), (.019, length * .88), (.016, length),
                       (.0, length + .002)], mat, (x, 0, z - .012 - length), 16)


def fins(p, axis, at, count, size, mat, offset=0.0):
    """Radial fins around a rocket or nozzle: `size` = (length, thickness, height)."""
    p, a = Vector(p), AXES[axis]
    length, thick, height = size
    for i in range(count):
        ang = math.tau * i / count + offset
        radial = Vector((1, 0, 0)) if axis == 'Z' else Vector((0, 0, 1))
        centre = p + a * at + spin(radial * height, ang, axis)
        if axis == 'Z':
            box('Fin', centre, (height, thick, length), mat, .0008, rot=(0, 0, ang))
        else:
            box('Fin', centre, (length, thick, height), mat, .0008, rot=(ang, 0, 0))


# ---------------------------------------------------------------- rockets (shared by launchers and ammo)

def hail_rocket(p, axis='Z', warhead_only=False):
    """Small rocket, about 30 cm: olive motor, orange warhead, four fins."""
    p, a = Vector(p), AXES[axis]
    if not warhead_only:
        turned('Rocket nozzle', [(.0, .004), (.009, .004), (.012, -.004), (.011, -.008), (.0, -.002)], BLUED, p,
               a, 16)
        turned('Rocket motor', [(.0, 0), (.012, 0), (.015, .008), (.016, .014), (.016, .2), (.0, .2)], OLIVE, p, a,
               20)
        fins(p, axis, .03, 4, (.045, .002, .02), PARKERIZED, math.pi / 4)
        k.hoop('Motor band', [(.0158, -.003), (.017, -.003), (.017, .003), (.0158, .003)], k.STENCIL_WHITE,
               p + a * .17, 20).rotation_euler = a.to_track_quat('Z', 'Y').to_euler()
    turned('Warhead', [(.0, 0), (.0165, 0), (.0165, .03), (.013, .056), (.007, .075), (.0, .08)], ORANGE,
           p + a * .2, a, 20)
    turned('Impact fuze', [(.0, 0), (.004, 0), (.004, .008), (.0, .01)], ALLOY, p + a * .278, a, 10)


def tank_rocket(p, axis='Z', warhead_only=False):
    """Big rocket, about 50 cm: an anti-armour warhead with a stand-off probe."""
    p, a = Vector(p), AXES[axis]
    if not warhead_only:
        turned('Rocket nozzle', [(.0, .006), (.018, .006), (.024, -.008), (.022, -.012), (.0, -.004)], BLUED, p,
               a, 20)
        turned('Rocket motor', [(.0, 0), (.024, 0), (.028, .012), (.03, .02), (.03, .2), (.0, .2)], IVORY, p, a,
               28)
        fins(p, axis, .05, 6, (.08, .002, .033), PARKERIZED)
        decal = k.decal_stripes('Rocket hazard stripes', 'c8a020', '141414', .008)
        turned('Hazard band', [(.0, 0), (.0305, 0), (.0305, .03), (.0, .03)], decal, p + a * .12, a, 28)
    turned('Warhead', [(.0, 0), (.03, 0), (.044, .025), (.046, .04), (.046, .1), (.036, .145), (.02, .175),
                       (.0, .18)], ORANGE, p + a * .2, a, 32)
    k.hoop('Warhead ring', [(.0455, -.004), (.048, -.004), (.048, .004), (.0455, .004)], ALLOY, p + a * .24, 32) \
        .rotation_euler = a.to_track_quat('Z', 'Y').to_euler()
    cylinder('Stand-off probe', p + a * .37, p + a * .47, .0065, STEEL, 12)
    turned('Probe tip', [(.0, 0), (.009, 0), (.009, .008), (.004, .016), (.0, .018)], COPPER, p + a * .47, a, 12)


# ---------------------------------------------------------------- pistols

def coil_pistol():
    """Stealth: coil-wound barrel seen through a slotted shroud, ending in a baffle can."""
    k.begin('gunHandgunT4CoilPistol', 'Coil Pistol', (.12, 0, -.02), .6, 'Weapons', side_view=True)
    frame = slab('Polymer frame', [(-.09, -.016), (.03, -.016), (.05, -.022), (.15, -.022), (.15, .004),
                                   (-.09, .004)], .028, GUNMETAL, edge=.004, round_corners=.004)
    cut(frame, ('box', (.1, -.014, -.009), (.08, .004, .0025)))
    pistol_grip(-.02, -.016, GRIP, .032)
    box('Magazine base', (-.05, 0, -.137), (.05, .034, .008), PARKERIZED, .003)
    slide = slab('Slide', [(-.095, .004), (.152, .004), (.158, .012), (.152, .042), (-.085, .044), (-.095, .036)],
                 .03, BLUED, edge=.005, seg=3, round_corners=.006)
    cut(slide, *[('box', (-.08 + i * .008, y, .024), (.003, .006, .03)) for i in range(5) for y in (-.015, .015)],
        ('box', (.06, -.015, .025), (.07, .008, .014)))
    for i in range(4):
        torus('Coil turn', (.032 + i * .019, 0, .025), X, .0105, .0035, COPPER, 20, 6)
    k.stencil('COIL-9', (-.02, -.0152, .026), .0105, k.STENCIL_WHITE)
    box('Rear sight', (-.075, 0, .048), (.012, .03, .01), PARKERIZED, .002)
    box('Front sight', (.145, 0, .047), (.008, .006, .008), PARKERIZED, .0015)
    turned('Capacitor cap', [(.0, 0), (.012, 0), (.013, .004), (.01, .01), (.0, .012)], ANODISED, (-.095, 0, .024),
           (-1, 0, 0), 16)
    lamps([(-.06, -.0155, .012), (-.048, -.0155, .012), (-.036, -.0155, .012)], 2, (0, -1, 0), .0032)
    # Slotted coil shroud and baffle can
    shroud = k.pipe('Coil shroud', (.15, 0, .024), (.27, 0, .024), .019, .015, GUNMETAL, 24)
    cut(shroud, *[s for i in range(3) for s in stadium(.165 + i * .035, .185 + i * .035, .024, .006, depth=.05)])
    cylinder('Inner barrel', (.14, 0, .024), (.28, 0, .024), .006, PARKERIZED, 12)
    for i in range(9):
        torus('Accelerator coil', (.16 + i * .012, 0, .024), X, .011, .0035, COPPER, 20, 6)
    can = turned('Baffle can', [(.0, 0), (.021, 0), (.023, .004), (.023, .084), (.019, .09), (.006, .09),
                                (.006, .086), (.0, .086)], ALLOY, (.27, 0, .024), X, 28)
    cut(can, *[('box', (.29 + i * .016, 0, .024), (.003, .06, .06)) for i in range(4)])
    cylinder('Capacitor', (.16, 0, -.008), (.26, 0, -.008), .009, TEAL, 16)
    for x in (.175, .245):
        box('Capacitor strap', (x, 0, .002), (.008, .022, .03), PARKERIZED, .002)


def flechette_smg():
    """Bleed damage: a dart magazine you can see into, perforated shroud, wire stock."""
    k.begin('gunHandgunT4FlechetteSMG', 'Flechette SMG', (.0, 0, -.01), .85, 'Weapons', side_view=True)
    receiver = slab('Receiver', [(-.14, -.012), (.22, -.012), (.24, .0), (.24, .05), (.2, .058), (-.1, .058),
                                 (-.14, .04)], .042, OLIVE, edge=.008, seg=3, round_corners=.01)
    cut(receiver, ('box', (.07, -.021, .036), (.07, .008, .016)),
        *stadium(-.11, -.03, .018, .007, -.021, .006), *stadium(-.11, -.03, .018, .007, .021, .006))
    box('Bolt face', (.07, -.014, .036), (.066, .006, .012), STEEL, .002)
    box('Charging handle', (.15, -.026, .04), (.02, .014, .01), PARKERIZED, .002)
    k.stencil('FLECHETTE', (.08, -.0212, .008), .011, k.STENCIL_WHITE)
    pistol_grip(-.02, -.012, GRIP, .036)
    # Magazine with a window onto the darts
    mag = slab('Dart magazine', [(.06, -.012), (.108, -.012), (.118, -.165), (.074, -.165)], .028, PARKERIZED,
               edge=.003, round_corners=.005)
    cut(mag, ('box', (.09, -.014, -.088), (.024, .006, .11), (0, -.07, 0)))
    for i in range(7):
        z = -.042 - i * .015
        x = .083 + (-z) * .07
        cylinder('Flechette', (x - .012, -.0115, z), (x + .014, -.0115, z), .0014, STEEL, 6)
        box('Flechette fins', (x - .01, -.0115, z), (.008, .001, .007), ORANGE, 0)
    box('Magazine base', (.096, 0, -.168), (.05, .034, .008), GUNMETAL, .003)
    # Barrel, perforated shroud and flash hider
    tube('Barrel', (.22, 0, .03), (.37, 0, .03), .009, .003, PARKERIZED, 16)
    shroud = k.pipe('Perforated shroud', (.235, 0, .03), (.33, 0, .03), .018, .0148, GUNMETAL, 24)
    cut(shroud, *[('cyl', (.25 + i * .014, -.03, .03 + dz), (.25 + i * .014, .03, .03 + dz), .004, 10)
                  for i in range(6) for dz in (-.008, .008)])
    hider = turned('Flash hider', [(.0, 0), (.012, 0), (.013, .004), (.013, .04), (.0, .04)], PARKERIZED,
                   (.33, 0, .03), X, 16)
    cut(hider, *[('box', (.36, 0, .03), (.03, .004, .04), (a, 0, 0)) for a in (0, HALF / 2, HALF, 3 * HALF / 2)])
    box('Hand stop', (.2, 0, -.02), (.025, .03, .022), GRIP, .005, rot=(0, -.3, 0))
    # Folding wire stock
    for y in (-.016, .016):
        sweep('Wire stock', [(-.13, y, .04), (-.3, y, .034), (-.335, y, .024), (-.34, y, -.04), (-.325, y, -.06),
                             (-.2, y, -.022), (-.135, y, -.004)], round_section(.0045, 10), BLUED)
    box('Stock hinge', (-.145, 0, .035), (.025, .046, .03), GUNMETAL, .004)
    slab('Butt plate', [(-.355, -.07), (-.34, -.07), (-.34, .03), (-.355, .03)], .045, RUBBER, edge=.004,
         round_corners=.006)
    tape('Stock tape', (-.3, -.016, .034), (-.23, -.016, .037), .005, BLACK_TAPE, turns=3, seed=71)
    # Rail and reflex sight
    rail(-.09, .2, .058)
    box('Sight base', (.02, 0, .078), (.05, .03, .01), PARKERIZED, .002)
    k.pipe('Reflex hood', (.0, 0, .097), (.045, 0, .097), .017, .014, GUNMETAL, 24)
    cylinder('Reflex glass', (.04, 0, .097), (.042, 0, .097), .0142, LENS_BLUE, 24, rim=0)
    k.label((-.075, -.0215, .04), .05, .014, 'BLEED')


# ---------------------------------------------------------------- machine guns

def spool_gun():
    """Horde defence: six-barrel spool, motor housing, a drum and an RPM gauge."""
    k.begin('gunMGT4SpoolGun', 'Spool Gun', (.18, 0, -.01), 1.4, 'Weapons', side_view=True)
    receiver = slab('Receiver', [(-.22, -.03), (.16, -.03), (.18, -.015), (.18, .07), (-.19, .07), (-.22, .05)],
                    .07, BLUE, edge=.01, seg=3, round_corners=.014)
    cut(receiver, ('box', (-.02, -.035, .045), (.3, .004, .0025)), ('box', (-.02, -.035, -.005), (.3, .004, .0025)),
        *[('box', (-.17 + i * .016, 0, .07), (.007, .05, .02)) for i in range(5)])
    for x in (-.2, .16):
        for z in (-.018, .058):
            bolt((x, -.036, z), (0, -1, 0), .0045)
    k.stencil('SPOOL GUN', (.0, -.0353, .02), .016, k.STENCIL_WHITE)
    dial((.11, -.036, .02), .016)
    lamps([(.06 + i * .013, -.036, .055) for i in range(5)], 3)
    pistol_grip(-.1, -.03, GRIP, .044)
    # Skeleton stock
    cylinder('Upper stock tube', (-.21, 0, .045), (-.45, 0, .035), .012, BLUED, 18)
    cylinder('Lower stock tube', (-.21, 0, -.02), (-.44, 0, -.06), .011, BLUED, 18)
    slab('Butt plate', [(-.47, -.09), (-.44, -.09), (-.44, .06), (-.47, .055)], .06, RUBBER, edge=.005,
         round_corners=.008)
    tape('Stock tape', (-.36, 0, .037), (-.27, 0, .041), .0122, DUCT_TAPE, turns=4, seed=81)
    # Drum magazine and feed neck
    drum = cylinder('Drum magazine', (.02, -.034, -.12), (.02, .034, -.12), .08, ORANGE, 40)
    k.bevel(drum, .006)
    for y in (-.035, .035):
        k.hoop('Drum rib', [(.05, y - .002), (.056, y - .002), (.056, y + .002), (.05, y + .002)], PARKERIZED,
               (.02, 0, -.12), 36, rot=(HALF, 0, 0))
    cylinder('Winding hub', (.02, -.034, -.12), (.02, -.044, -.12), .018, GUNMETAL, 20)
    slab('Winding key', [(.0, -.123), (.04, -.123), (.04, -.117), (.0, -.117)], .006, BRASS, -.047, edge=.001)
    box('Feed neck', (.02, 0, -.035), (.06, .05, .03), GUNMETAL, .004)
    k.label((.02, -.0345, -.075), .05, .014, '600 RND')
    # Motor housing, spindle, six barrels and two clamps
    housing = turned('Motor housing', [(.0, 0), (.05, 0), (.056, .01), (.056, .1), (.05, .11), (.0, .11)],
                     GUNMETAL, (.17, 0, .02), X, 32)
    cut(housing, *[('box', spin((.225, 0, .076), a, 'X', (0, 0, .02)), (.07, .012, .02), (a, 0, 0))
                   for a in [math.tau * (i + .5) / 8 for i in range(8)]])
    k.hoop('Housing band', [(.0555, -.006), (.059, -.006), (.059, .006), (.0555, .006)], YELLOW, (.2, 0, .02), 32,
           rot=(0, HALF, 0))
    cylinder('Spindle', (.28, 0, .02), (.8, 0, .02), .011, STEEL, 16)
    for i in range(6):
        a = math.tau * i / 6
        c = spin((0, 0, .025), a, 'X') + Vector((0, 0, .02))
        k.pipe('Barrel', c + Vector((.28, 0, 0)), c + Vector((.82, 0, 0)), .008, .004, PARKERIZED, 14)
    for x in (.45, .78):
        clamp = turned('Barrel clamp', [(.0, 0), (.038, 0), (.04, .004), (.04, .016), (.038, .02), (.0, .02)], STEEL,
                       (x, 0, .02), X, 32)
        cut(clamp, *[('cyl', spin((x - .01, 0, .03), a, 'X') + Vector((0, 0, .02)),
                      spin((x + .03, 0, .03), a, 'X') + Vector((0, 0, .02)), .005, 10)
                     for a in [math.tau * (i + .5) / 6 for i in range(6)]])
    # Carry handle, rear sight, forward grip and power lead
    for x in (-.12, .08):
        box('Handle post', (x, 0, .082), (.022, .026, .026), PARKERIZED, .003)
    sweep('Carry handle', [(-.12, 0, .09), (-.11, 0, .125), (-.07, 0, .135), (.04, 0, .135), (.07, 0, .125),
                           (.08, 0, .09)], rect_section(.016, .012, .004), PARKERIZED)
    tape('Handle tape', (-.06, 0, .135), (.03, 0, .135), .0095, CLOTH, turns=5, seed=82)
    foregrip(.24, -.036, .09, GRIP)
    cable('Motor lead', [(.17, .03, .06), (.2, .05, .085), (.24, .05, .08), (.27, .03, .07)], .005, HOSE)


def burst_carbine():
    """POIs: a compact carbine with a red dot, short magazine and a burst selector."""
    k.begin('gunMGT4BurstCarbine', 'Burst Carbine', (.08, 0, -.01), 1.05, 'Weapons', side_view=True)
    lower = slab('Lower receiver', [(-.14, -.03), (.08, -.03), (.1, -.015), (.1, .0), (-.14, .0)], .05, TEAL,
                 edge=.006, round_corners=.008)
    cut(lower, ('box', (-.02, -.025, -.016), (.07, .006, .016)))
    upper = slab('Upper receiver', [(-.15, .0), (.13, .0), (.13, .05), (-.13, .05), (-.15, .035)], .046,
                 PARKERIZED, edge=.005, round_corners=.006)
    cut(upper, ('box', (.04, -.023, .025), (.07, .008, .018)), ('box', (-.06, -.023, .012), (.12, .004, .0025)))
    box('Bolt carrier', (.04, -.017, .025), (.066, .006, .014), BRASS, .002)
    box('Charging handle', (-.155, 0, .042), (.02, .04, .01), PARKERIZED, .002)
    pistol_grip(-.07, -.03, GRIP, .036)
    # Burst selector
    cylinder('Selector', (-.09, -.025, -.012), (-.09, -.029, -.012), .006, STEEL, 12)
    box('Selector lever', (-.084, -.0295, -.006), (.012, .002, .004), ORANGE, 0, rot=(0, -.6, 0))
    k.stencil('S  1  3', (-.105, -.0255, -.023), .0075, k.STENCIL_WHITE)
    k.stencil('HT-B3', (.03, -.0255, -.016), .0105, k.STENCIL_WHITE)
    # Short curved magazine
    mag = sweep('Magazine', [(.035, 0, -.03), (.037, 0, -.07), (.046, 0, -.11), (.06, 0, -.145)],
                rect_section(.024, .038, .004), PARKERIZED)
    k.bevel(mag, .0015)
    box('Magazine base', (.062, 0, -.15), (.05, .03, .008), GUNMETAL, .003, rot=(0, -.35, 0))
    # Telescoping stock on a buffer tube
    cylinder('Buffer tube', (-.15, 0, .022), (-.33, 0, .022), .014, BLUED, 20)
    stock = slab('Stock', [(-.24, -.01), (-.36, -.075), (-.385, -.075), (-.385, .045), (-.36, .05), (-.24, .042)],
                 .044, HAZARD_BLACK, edge=.008, seg=3, round_corners=.01)
    cut(stock, ('cyl', (-.22, 0, .022), (-.4, 0, .022), .0145, 18), *stadium(-.36, -.3, -.03, .012))
    slab('Butt pad', [(-.4, -.077), (-.385, -.077), (-.385, .047), (-.398, .045)], .05, RUBBER, edge=.004,
         round_corners=.006)
    box('Stock lever', (-.27, 0, -.012), (.05, .012, .008), PARKERIZED, .002, rot=(0, .3, 0))
    # Handguard, barrel, muzzle device
    guard = sweep('Handguard', [(.125, 0, .025), (.42, 0, .025)], rect_section(.05, .05, .014), TEAL)
    k.bevel(guard, .003)
    cut(guard, *[s for i in range(4) for s in stadium(.16 + i * .065, .2 + i * .065, .02, .007, depth=.08)])
    rail(-.13, .42, .05)
    tube('Barrel', (.42, 0, .025), (.53, 0, .025), .009, .003, PARKERIZED, 16)
    brake = turned('Muzzle brake', [(.0, 0), (.014, 0), (.015, .004), (.015, .05), (.012, .055), (.0, .055)],
                   ALLOY, (.5, 0, .025), X, 20)
    cut(brake, *[('box', (.515 + i * .012, 0, .025 + dz), (.006, .05, .008)) for i in range(3) for dz in (-.008, .008)])
    box('Front sight', (.4, 0, .078), (.014, .012, .03), PARKERIZED, .002)
    # Red dot sight
    box('Sight mount', (-.01, 0, .066), (.05, .03, .012), PARKERIZED, .002)
    k.pipe('Red dot tube', (-.04, 0, .092), (.025, 0, .092), .018, .0155, GUNMETAL, 24)
    cylinder('Red dot lens', (.022, 0, .092), (.024, 0, .092), .0155, LENS_BLUE, 24, rim=0)
    cylinder('Red dot', (.015, 0, .092), (.016, 0, .092), .0015, LAMP_RED, 8, rim=0)
    rings('Brightness knob', [(.0, 0), (.007, 0), (.007, .008), (.0, .009)], PARKERIZED, (-.01, -.018, .092), 12) \
        .rotation_euler = (HALF, 0, 0)
    foregrip(.3, .0, .07, GRIP)
    k.label((.27, -.0255, .033), .07, .016, 'BURST')


# ---------------------------------------------------------------- shotguns

def scorcher():
    """Groups: a fuel tank under the barrel, heat shield and a pilot light at the muzzle."""
    k.begin('gunShotgunT4Scorcher', 'Scorcher', (.16, 0, -.02), 1.3, 'Weapons', side_view=True)
    stock = slab('Wooden stock', [(-.47, -.1), (-.45, -.106), (-.3, -.062), (-.2, -.048), (-.16, -.052),
                                  (-.13, -.135), (-.092, -.14), (-.082, -.042), (-.055, -.022), (-.055, .03),
                                  (-.2, .036), (-.31, .046), (-.46, .042)], .044, WOOD, edge=.01, seg=3,
                 round_corners=.012)
    cut(stock, *stadium(-.4, -.3, -.02, .006, -.022, .008))
    slab('Butt pad', [(-.49, -.104), (-.47, -.106), (-.46, .044), (-.48, .046)], .048, RUBBER, edge=.004,
         round_corners=.006)
    tape('Wrist wrap', (-.19, 0, -.02), (-.13, 0, -.04), .027, LEATHER, turns=4, seed=91)
    receiver = slab('Receiver', [(-.06, -.035), (.17, -.035), (.17, .04), (-.04, .046), (-.06, .03)], .052,
                    GUNMETAL, edge=.007, seg=3, round_corners=.01)
    cut(receiver, ('box', (.06, -.026, .015), (.07, .008, .024)))
    box('Bolt', (.06, -.019, .015), (.066, .006, .02), STEEL, .002)
    for x in (-.04, .15):
        screw((x, -.0265, .025), (0, -1, 0), .0032)
    sweep('Trigger guard', [(-.08, 0, -.035), (-.075, 0, -.065), (-.045, 0, -.07), (-.015, 0, -.062),
                            (-.005, 0, -.035)], rect_section(.008, .004, .0015), PARKERIZED)
    slab('Trigger', [(-.05, -.036), (-.043, -.036), (-.045, -.056), (-.053, -.062)], .006, STEEL, edge=.001)
    k.stencil('SCORCHER', (.1, -.0265, -.02), .011, k.STENCIL_WHITE)
    # Shell carrier on the side
    box('Shell carrier', (-.0, -.031, .0), (.06, .006, .05), PARKERIZED, .002)
    for i in range(4):
        x = -.021 + i * .014
        cylinder('Shell', (x, -.04, -.02), (x, -.04, .02), .0065, OXBLOOD, 14)
        cylinder('Shell head', (x, -.04, -.026), (x, -.04, -.02), .0068, BRASS, 14)
    # Barrel, heat shield and the flame nozzle
    tube('Barrel', (.17, 0, .02), (.78, 0, .02), .015, .01, BLUED, 20)
    shield = k.pipe('Heat shield', (.22, 0, .02), (.7, 0, .02), .023, .0195, PARKERIZED, 28)
    cut(shield, *[('cyl', (.24 + i * .03, -.04, .02 + dz), (.24 + i * .03, .04, .02 + dz), .0055, 10)
                  for i in range(15) for dz in ((-.008, .008) if i % 2 else (0,))])
    turned('Flame nozzle', [(.0, 0), (.019, 0), (.022, .02), (.03, .045), (.031, .05), (.026, .05), (.014, .036),
                            (.0, .03)], BLUED, (.76, 0, .02), X, 28)
    k.hoop('Heat-stained ring', [(.0222, -.004), (.024, -.004), (.024, .004), (.0222, .004)], k.RUST_STEEL,
           (.785, 0, .02), 28, rot=(0, HALF, 0))
    # Fuel tank under the barrel
    cylinder('Fuel tank', (.2, 0, -.045), (.6, 0, -.045), .026, OXBLOOD, 28)
    turned('Tank cap', [(.0, 0), (.02, 0), (.022, .006), (.014, .016), (.0, .018)], BRASS, (.6, 0, -.045), X, 16)
    k.label((.4, -.0265, -.045), .13, .018, 'FLAMMABLE', k.STENCIL_RED)
    for x in (.24, .56):
        hose_clamp((x, 0, -.045), X, .026, STEEL)
    cylinder('Gauge stem', (.27, 0, -.07), (.27, 0, -.085), .004, BRASS, 10)
    dial((.27, -.008, -.093), .012)
    box('Pump forend', (.4, 0, -.005), (.14, .052, .024), RUBBER, .006, seg=3)
    cable('Fuel line', [(.618, 0, -.045), (.66, -.005, -.04), (.72, -.01, -.022), (.755, -.008, -.012)], .004, HOSE)
    box('Igniter', (.765, 0, -.006), (.03, .02, .016), ALLOY, .003)
    turned('Pilot nozzle', [(.0, 0), (.004, 0), (.004, .012), (.0, .013)], BRASS, (.78, 0, -.006), X, 10)
    turned('Pilot flame', [(.0, 0), (.005, .002), (.004, .012), (.0, .022)], k.PILOT_FLAME, (.792, 0, -.006), X, 12)


def fbi_tactical_shotgun():
    """Emergencies: an all-black pump shotgun with a narrow top barrel and a wide grenade barrel under it.

    Built like a real tactical pump shotgun, from round parts: a receiver with a rounded top, round
    barrels held by a front clamp, a round neck into a buffer tube, and an M4-style skeleton stock.
    Laid out like the vanilla pump shotgun, whose origin sits ahead of the trigger: trigger at x -0.155,
    pump around the grenade barrel at x 0.13 to 0.3, top barrel muzzle at (0.445, 0.044), butt at x -0.6.
    """
    k.begin('gunShotgunT4FBITacticalShotgun', 'FBI Tactical Shotgun', (-.08, 0, -.02), 1.15, 'Weapons',
            side_view=True)
    # Screws use the shared random generator. Keep it where the old model left it, so the models built
    # after this one come out exactly as before.
    state = k.RNG.getstate()
    top, low, tube_z = .044, -.008, .026  # bore heights of the two barrels, and the buffer tube's axis
    # Receiver: flat sides and a fully rounded top, like a real pump shotgun's
    arc = [(.026 * math.cos(a), .038 + .026 * math.sin(a)) for a in [i * math.pi / 10 for i in range(11)]]
    section = k.fillet([(.026, -.038), (.026, .038)] + arc[1:-1] + [(-.026, .038), (-.026, -.038)], .008, 3)
    receiver = sweep('Receiver', [(-.215, 0, 0), (.035, 0, 0)], section, BLACK_POLYMER)
    k.bevel(receiver, .003)
    cut(receiver, *stadium(-.115, -.055, .036, .008, -.026, .006))
    box('Bolt face', (-.085, -.0235, .036), (.06, .004, .014), NITRIDE, .002)
    rail(-.205, .025, .062, mat=NITRIDE)
    for x in (-.2, .015):
        screw((x, -.0262, -.02), (0, -1, 0), .003)
    # Round neck from the back of the receiver into the buffer tube, with a castle nut
    turned('Receiver neck', [(.0, 0), (.019, 0), (.02, .012), (.025, .03), (.033, .046), (.036, .056), (.0, .056)],
           BLACK_POLYMER, (-.265, 0, tube_z - .004), X, 28)
    k.hoop('Castle nut', [(.0165, -.004), (.0205, -.004), (.0205, .004), (.0165, .004)], NITRIDE,
           (-.269, 0, tube_z), 16, rot=(0, HALF, 0))
    cylinder('Buffer tube', (-.273, 0, tube_z), (-.5, 0, tube_z), .0165, NITRIDE, 24)
    # Ghost-ring rear sight on the rail, and the Power Core window
    box('Rear sight base', (-.17, 0, .08), (.03, .02, .008), NITRIDE, .002)
    k.hoop('Ghost ring', [(.006, -.002), (.009, -.002), (.009, .002), (.006, .002)], NITRIDE, (-.17, 0, .094), 20,
           rot=(HALF, 0, 0))
    for y in (-.009, .009):
        box('Sight ear', (-.17, y, .09), (.012, .003, .02), NITRIDE, .001)
    core_chamber((-.13, -.028, .006), (-.04, -.028, .006), .0065)
    # Side saddle with the four normal shells
    slab('Side saddle', [(-.195, -.022), (-.135, -.022), (-.135, .03), (-.195, .03)], .006, NITRIDE, -.0285,
         edge=.002, round_corners=.006)
    for i in range(4):
        x = -.186 + i * .014
        cylinder('Shell', (x, -.037, -.018), (x, -.037, .024), .0062, OXBLOOD, 14)
        cylinder('Shell head', (x, -.037, -.024), (x, -.037, -.018), .0066, BRASS, 14)
    # Raked pistol grip with finger grooves, a round trigger guard and the trigger at x -0.152
    grip = slab('Pistol grip', [(-.175, -.036), (-.2, -.06), (-.232, -.15), (-.27, -.152), (-.268, -.13),
                                (-.235, -.036)], .036, GRIP, edge=.009, seg=3, round_corners=.01)
    cut(grip, *[('cyl', (-.209 - i * .007, -.03, -.08 - i * .022), (-.209 - i * .007, .03, -.08 - i * .022), .0035, 10)
                for i in range(3)])
    sweep('Trigger guard', [(-.19, 0, -.038), (-.188, 0, -.06), (-.165, 0, -.07), (-.135, 0, -.064),
                            (-.122, 0, -.038)], round_section(.003, 8), NITRIDE)
    slab('Trigger', [(-.156, -.038), (-.149, -.038), (-.148, -.05), (-.153, -.06), (-.158, -.058)], .006, NITRIDE,
         edge=.001, round_corners=.002)
    # M4-style skeleton stock: a sleeve on the buffer tube, a strut down to the toe and a rubber butt pad
    sleeve = sweep('Stock sleeve', [(-.4, 0, tube_z + .004), (-.585, 0, tube_z + .004)], rect_section(.044, .05, .016),
                   BLACK_POLYMER)
    k.bevel(sleeve, .003)
    cut(sleeve, *stadium(-.55, -.45, tube_z + .004, .006, -.022, .006))
    sweep('Stock strut', [(-.43, 0, tube_z - .016), (-.5, 0, -.045), (-.565, 0, -.1)], rect_section(.034, .016, .007),
          BLACK_POLYMER)
    slab('Stock toe', [(-.585, -.112), (-.55, -.112), (-.55, -.088), (-.585, .05)], .04, BLACK_POLYMER, edge=.006,
         round_corners=.008)
    slab('Butt pad', [(-.6, -.114), (-.584, -.114), (-.584, .056), (-.6, .056)], .046, RUBBER, edge=.005,
         round_corners=.008)
    box('Stock lever', (-.42, 0, tube_z - .028), (.04, .01, .008), NITRIDE, .002)
    k.torus('Sling loop', (-.57, -.022, -.06), (0, 1, 0), .008, .002, NITRIDE, 16, 6)
    grenade_shell((-.53, -.035, tube_z + .004), (-.47, -.035, tube_z + .004), .0115)
    k.stencil('FBI', (-.5, -.0225, tube_z - .02), .014, k.STENCIL_WHITE)
    # Narrow shotgun barrel on top, with a choke and a front sight
    tube('Shotgun barrel', (.03, 0, top), (.445, 0, top), .0115, .0075, NITRIDE, 24)
    turned('Choke', [(.0, 0), (.013, 0), (.013, .018), (.012, .022), (.0, .022)], NITRIDE, (.423, 0, top), X, 24)
    box('Front sight base', (.41, 0, top + .013), (.016, .01, .006), NITRIDE, .0015)
    box('Front sight post', (.412, 0, top + .022), (.005, .004, .016), NITRIDE, .001)
    cylinder('Sight dot', (.412, -.0024, top + .027), (.412, -.0018, top + .027), .0016, CORE_DIM, 8, rim=0)
    # Wide grenade barrel underneath, with a breech latch and a crowned muzzle
    k.pipe('Grenade barrel', (.035, 0, low), (.375, 0, low), .026, .021, NITRIDE, 32)
    k.hoop('Grenade muzzle crown', [(.021, -.008), (.0285, -.008), (.0295, -.004), (.0295, .006), (.0275, .008),
                                    (.021, .008)], BLACK_POLYMER, (.367, 0, low), 32, rot=(0, HALF, 0))
    k.hoop('Trinitite bore ring', [(.0195, -.003), (.021, -.003), (.021, .003), (.0195, .003)], CORE_DIM,
           (.357, 0, low), 32, rot=(0, HALF, 0))
    box('Breech latch', (.06, -.028, low - .006), (.03, .006, .01), NITRIDE, .002, rot=(0, .25, 0))
    cylinder('Latch pin', (.045, -.031, low - .004), (.045, -.025, low - .004), .004, HARDWARE, 10)
    k.label((.085, -.0265, low + .012), .045, .011, 'TRINITITE', k.STENCIL_BLACK)
    # Barrel clamps: a ring round each barrel joined by a slotted web, at the muzzle and behind the pump
    for x0, x1 in ((.31, .36), (.093, .107)):
        for z, inner, outer in ((low, .026, .031), (top, .0115, .0155)):
            k.pipe('Barrel clamp ring', (x0, 0, z), (x1, 0, z), outer, inner, NITRIDE, 28)
        web = slab('Barrel clamp web', [(x0, low + .02), (x1, low + .02), (x1, top - .008), (x0, top - .008)], .014,
                   NITRIDE, edge=.002, round_corners=.003)
        if x1 - x0 > .03:
            cut(web, *stadium(x0 + .012, x1 - .012, (low + top) / 2 + .002, .0035, depth=.04))
    k.torus('Sling loop', (.335, -.012, low - .036), (0, 1, 0), .007, .002, NITRIDE, 16, 6)
    # Pump forend around the grenade barrel: grooved polymer, where the left hand rests
    profile = [(.0, 0), (.029, 0), (.032, .006)]
    for i in range(7):
        z = .02 + i * .022
        profile += [(.032, z - .004), (.0295, z), (.032, z + .004)]
    profile += [(.032, .164), (.029, .17), (.0, .17)]
    turned('Pump forend', profile, BLACK_POLYMER, (.13, 0, low), X, 28)
    box('Action bar', (.08, -.012, .01), (.11, .004, .006), NITRIDE, .001)
    k.RNG.setstate(state)


def grenade_shell(back, front, radius):
    """A stubby Trinitite Grenade Shell lying from `back` (brass head) to `front` (green glass nose)."""
    back, front = Vector(back), Vector(front)
    axis = (front - back).normalized()
    length = (front - back).length
    cylinder('Grenade shell head', back, back + axis * length * .2, radius * 1.06, BRASS, 16)
    cylinder('Grenade shell case', back + axis * length * .2, back + axis * length * .72, radius, HAZARD_BLACK, 16)
    nose = rings('Grenade shell nose', [(radius * .98, 0), (radius * .95, length * .12), (radius * .7, length * .24),
                                        (.0, length * .28)], k.TRINITITE, (0, 0, 0), 16)
    nose.location = back + axis * length * .72
    nose.rotation_euler = axis.to_track_quat('Z', 'Y').to_euler()


# ---------------------------------------------------------------- launchers

def hailstorm():
    """Groups: a four-tube rocket pod with a grip, foregrip and a frame sight."""
    k.begin('gunExplosivesT4Hailstorm', 'Hailstorm', (.08, 0, .06), 1.35, 'Weapons', side_view=True)
    cz = .1
    centres = [Vector((0, y, cz + z)) for y in (-.034, .034) for z in (-.034, .034)]
    for c in centres:
        k.pipe('Launch tube', c + Vector((-.4, 0, 0)), c + Vector((.55, 0, 0)), .031, .026, OLIVE, 24)
    for c in centres:
        hail_rocket(c + Vector((.27, 0, 0)), 'X', warhead_only=True)
    for x, w in ((-.39, .03), (.1, .05), (.53, .03)):
        plate = box('Pod frame', (x, 0, cz), (w, .145, .145), GUNMETAL, .008, seg=3)
        cut(plate, *[('cyl', c + Vector((x - .05, 0, 0)), c + Vector((x + .05, 0, 0)), .03, 24) for c in centres])
        for y in (-.065, .065):
            for z in (-.065, .065):
                if y < 0:
                    bolt((x, -.0725, cz + z), (0, -1, 0), .004)
    for x in (-.17, .32):
        box('Pod strap', (x, 0, cz), (.024, .148, .148), BLACK_TAPE, .004)
        box('Strap buckle', (x, -.075, cz + .045), (.03, .006, .02), STEEL, .002)
    for c in centres:
        k.hoop('Warhead band', [(.0305, -.007), (.0328, -.007), (.0328, .007), (.0305, .007)], ORANGE,
               c + Vector((.45, 0, 0)), 24, rot=(0, HALF, 0))
        k.hoop('Tube seam', [(.0305, -.002), (.0322, -.002), (.0322, .002), (.0305, .002)], PARKERIZED,
               c + Vector((-.06, 0, 0)), 24, rot=(0, HALF, 0))
    cylinder('Cable conduit', (-.36, -.063, cz), (.5, -.063, cz), .0065, PARKERIZED, 10)
    for x in (-.28, -.06, .2, .44):
        box('Conduit clip', (x, -.063, cz), (.012, .016, .018), STEEL, .002)
    k.stencil('HAILSTORM', (.2, -.0655, cz + .04), .016, k.STENCIL_BLACK)
    k.stencil('4 x HR-T4', (.2, -.0655, cz - .042), .011, k.STENCIL_BLACK)
    k.label((-.25, -.0655, cz - .034), .1, .02, 'BACKBLAST', k.STENCIL_RED)
    for c in centres:
        k.hoop('Venturi', [(.026, 0), (.031, 0), (.036, .02), (.032, .02), (.026, .008)], BLUED,
               c + Vector((-.4, 0, 0)), 24, rot=(0, -HALF, 0))
    # Grip block, pistol grip, foregrip and shoulder pad
    box('Grip mount', (-.03, 0, .02), (.12, .05, .028), GUNMETAL, .005)
    pistol_grip(-.01, .006, GRIP, .04)
    foregrip(.27, .028, .085, GRIP)
    pad = slab('Shoulder pad', [(-.36, .03), (-.2, .03), (-.2, .05), (-.36, .05)], .06, RUBBER, edge=.008, seg=3)
    cut(pad, *[('box', (-.34 + i * .025, 0, .028), (.008, .08, .008)) for i in range(7)])
    cable('Firing lead', [(.0, .03, .03), (.04, .05, .045), (.09, .06, .06)], .004, HOSE)
    # Frame sight on top
    box('Sight base', (.0, 0, cz + .07), (.06, .03, .012), PARKERIZED, .002)
    sweep('Frame sight', [(-.015, 0, cz + .076), (-.015, 0, cz + .12), (.015, 0, cz + .12), (.015, 0, cz + .076)],
          rect_section(.004, .006, .001), PARKERIZED)
    line('Sight wire', [(-.015, 0, cz + .1), (.015, 0, cz + .1)], .001, HAZARD_BLACK)
    box('Front post', (.5, 0, cz + .08), (.01, .008, .02), PARKERIZED, .002)
    lamps([(-.06, -.026, .02), (-.045, -.026, .02), (-.03, -.026, .02), (-.015, -.026, .02)], 4, (0, -1, 0), .0035)


def tankbuster():
    """Elites: one big tube with an anti-armour rocket, a thermal sight and a blast cone."""
    k.begin('gunExplosivesT4Tankbuster', 'Tankbuster', (.12, 0, .06), 1.55, 'Weapons', side_view=True)
    cz = .09
    k.pipe('Launch tube', (-.45, 0, cz), (.55, 0, cz), .056, .05, HAZARD_BLACK, 36)
    stripes = k.decal_stripes('Tube hazard stripes', 'c8a020', '141414', .014)
    for x in (-.3, .45):
        k.hoop('Hazard band', [(.0555, -.03), (.0585, -.03), (.0585, .03), (.0555, .03)], stripes, (x, 0, cz), 36,
               rot=(0, HALF, 0))
    for x in (-.4, .52):
        k.hoop('Tube rim', [(.05, -.012), (.061, -.012), (.061, .012), (.05, .012)], GUNMETAL, (x, 0, cz), 36,
               rot=(0, HALF, 0))
    k.hoop('Blast cone', [(.05, 0), (.06, 0), (.075, .05), (.08, .07), (.074, .07), (.05, .02)], BLUED,
           (-.45, 0, cz), 36, rot=(0, -HALF, 0))
    tank_rocket((.35, 0, cz), 'X', warhead_only=True)
    k.stencil('TANKBUSTER', (.1, -.0565, cz + .006), .017, k.STENCIL_WHITE)
    k.label((-.18, -.057, cz), .12, .022, 'BACKBLAST AREA', k.STENCIL_RED)
    # Grip, foregrip, shoulder rest and carry handle
    box('Grip mount', (-.02, 0, cz - .062), (.13, .05, .02), GUNMETAL, .005)
    pistol_grip(.0, cz - .072, GRIP, .04)
    foregrip(.24, cz - .056, .09, GRIP)
    pad = slab('Shoulder rest', [(-.34, cz - .085), (-.18, cz - .085), (-.17, cz - .055), (-.35, cz - .055)], .07,
               RUBBER, edge=.01, seg=3, round_corners=.01)
    cut(pad, *[('box', (-.32 + i * .025, 0, cz - .088), (.008, .09, .008)) for i in range(6)])
    for x in (-.12, .14):
        box('Handle post', (x, 0, cz + .062), (.024, .03, .02), PARKERIZED, .003)
    sweep('Carry handle', [(-.12, 0, cz + .068), (-.1, 0, cz + .1), (.12, 0, cz + .1), (.14, 0, cz + .068)],
          rect_section(.018, .012, .004), PARKERIZED)
    # Boxy thermal sight on the left, with a hood and a cable
    box('Sight bracket', (.04, -.058, cz + .04), (.05, .02, .03), PARKERIZED, .003)
    sight = box('Thermal sight', (.04, -.085, cz + .06), (.13, .045, .06), GUNMETAL, .008, seg=3)
    cut(sight, *[('box', (.0 + i * .014, -.108, cz + .075), (.006, .006, .02)) for i in range(4)])
    k.pipe('Sight hood', (.105, -.085, cz + .06), (.135, -.085, cz + .06), .024, .02, RUBBER, 24)
    cylinder('Sight lens', (.106, -.085, cz + .06), (.108, -.085, cz + .06), .02, LENS_BLUE, 24, rim=0)
    k.pipe('Eyecup', (-.055, -.085, cz + .06), (-.025, -.085, cz + .06), .02, .014, RUBBER, 20)
    lamps([(.06, -.108, cz + .045), (.075, -.108, cz + .045)], 1, (0, -1, 0), .0035)
    cable('Sight lead', [(.0, -.06, cz + .03), (-.04, -.05, cz - .02), (-.04, -.03, cz - .06)], .004, HOSE)


# ---------------------------------------------------------------- bow

def torsion_bow():
    """Planned shots: a cut riser with torsion spring drums driving short alloy limbs."""
    k.begin('gunBowT4TorsionBow', 'Torsion Bow', (.2, 0, 0), 1.05, 'Weapons', side_view=True)
    riser = slab('Riser', [(-.02, -.31), (.025, -.31), (.06, -.2), (.065, -.09), (.03, -.055), (.03, .055),
                           (.065, .09), (.06, .2), (.025, .31), (-.02, .31), (-.012, .2), (-.012, -.2)], .032,
                 GUNMETAL, edge=.007, seg=3, round_corners=.014)
    cut(riser, *[('cyl', (x, -.03, z), (x, .03, z), r, 16) for x, z, r in
                 ((.026, .15, .019), (.026, -.15, .019), (.032, .235, .011), (.032, -.235, .011))])
    slab('Grip panel', [(-.018, -.06), (.034, -.06), (.034, .05), (-.018, .05)], .038, LEATHER, edge=.006, seg=3,
         round_corners=.01)
    box('Arrow shelf', (.035, -.024, .058), (.022, .018, .006), RUBBER, .002)
    k.stencil('80 LB', (.04, -.0162, .13), .012, k.STENCIL_WHITE, rot=(HALF, 0, HALF))
    # Torsion drums at each end of the riser
    for s in (-1, 1):
        z = s * .31
        for y in (-.04, .04):
            cylinder('Drum cap', (.0, y - .006, z), (.0, y + .006, z), .04, BRASS, 28)
        cylinder('Drum core', (.0, -.034, z), (.0, .034, z), .015, STEEL, 16)
        k.helix('Torsion spring', (.0, 0, z), .028, .066, 6, .0045, BLUED, axis=(0, 1, 0))
        for a in range(4):
            ang = math.tau * a / 4 + .4
            screw((math.cos(ang) * .028, -.0465, z + math.sin(ang) * .028), (0, -1, 0), .003)
        limb = sweep('Alloy limb', [(.0, 0, z), (-.04, 0, z + s * .06), (-.09, 0, z + s * .1),
                                    (-.12, 0, z + s * .12)], rect_section(.032, .012, .004), ALLOY)
        k.bevel(limb, .0015)
        cylinder('Limb tip', (-.12, -.012, z + s * .12), (-.12, .012, z + s * .12), .011, PARKERIZED, 14)
    line('Bowstring', [(-.122, 0, .43), (-.13, -.022, .062), (-.122, 0, -.43)], .0022, STRING)
    # Nocked arrow
    cylinder('Arrow shaft', (-.13, -.024, .065), (.56, -.024, .065), .0042, HAZARD_BLACK, 10)
    turned('Broadhead', [(.0042, 0), (.009, .01), (.011, .025), (.0, .05)], ALLOY, (.56, -.024, .065), X, 4)
    turned('Nock', [(.0, 0), (.005, 0), (.005, .012), (.0, .012)], ORANGE, (-.13, -.024, .065), X, 8)
    for f in range(3):
        fa = f * math.tau / 3 + .5
        off = Vector((0, math.cos(fa), math.sin(fa))) * .006
        vane = slab('Vane', [(-.11, 0), (-.06, 0), (-.065, .01), (-.09, .012)], .0012, ORANGE, off.y - .024, edge=0)
        vane.location.z += .065 + off.z
    # Stabiliser, sight and cable guard
    cylinder('Stabiliser', (.06, 0, -.08), (.3, 0, -.09), .008, BLUED, 12)
    turned('Stabiliser weight', [(.0, 0), (.016, 0), (.017, .005), (.017, .04), (.0, .042)], RUBBER, (.3, 0, -.09),
           X, 16)
    box('Sight bar', (.09, -.022, .12), (.07, .008, .01), PARKERIZED, .002)
    pins = box('Sight frame', (.13, -.03, .12), (.012, .012, .05), PARKERIZED, .002)
    for i in range(3):
        cylinder('Sight pin', (.13, -.024, .105 + i * .014), (.13, -.036, .105 + i * .014), .0018,
                 k.LAMP_AMBER if i == 1 else k.LAMP_RED, 6)
    cylinder('Cable guard', (-.012, -.0, -.12), (-.08, -.03, -.12), .004, CHROME, 8)


# ---------------------------------------------------------------- rockets as ammo

def hailstorm_rocket_ammo():
    k.begin('ammoRocketT4Hailstorm', 'Hailstorm Rocket', (0, 0, .14), .34, 'Ammo')
    hail_rocket((0, 0, .008))


def tankbuster_rocket_ammo():
    k.begin('ammoRocketT4Tankbuster', 'Tankbuster Rocket', (0, 0, .24), .56, 'Ammo')
    tank_rocket((0, 0, .012))


def build_all():
    torsion_bow()
    coil_pistol()
    flechette_smg()
    spool_gun()
    burst_carbine()
    scorcher()
    fbi_tactical_shotgun()
    hailstorm()
    tankbuster()
    hailstorm_rocket_ammo()
    tankbuster_rocket_ammo()
