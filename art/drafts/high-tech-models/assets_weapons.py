"""Phase 2 High Tech weapons, ammo and grenade.

Weapons lie along +X (muzzle or tip at +X), up is +Z, and the side that faces
the camera in side views is -Y. The origin is where the main hand grips.
Melee poles stand along +Z instead, with the origin at the lower hand.

Style target: the vanilla T3 weapons. Real mechanical anatomy (receivers,
rails, ports, screws, magazines), rounded edges, and salvage repairs.
"""

import math

from mathutils import Quaternion, Vector

import ht_kit as k
from ht_kit import (ALLOY, ANODISED, BLACK_GLASS, BLUED, BLACK_TAPE, BRASS, CERAMIC, CLOTH, COPPER, CORE_DIM, CORE_GLASS,
                    DUCT_TAPE, GRIP, GUNMETAL, HARDWARE, HAZARD_BLACK, IVORY, LEATHER, LENS_BLUE, OLIVE,
                    ORANGE, PARKERIZED, RUBBER, RUST_STEEL, STEEL, TERRACOTTA, TRINITITE, WOOD, YELLOW,
                    box, bolt, cable, cut, cylinder, fillet, hose_clamp, line, rail, rings, rivet, stadium,
                    round_section, rect_section, screw, slab, sweep, tape, tapered_slab, tube,
                    wire_wrap, zip_tie)

LASER = k.glowing('Laser blade core', 'ffe2b8', 'ffd2a0', 7, .2)
LASER_HALO = k.glowing('Laser blade edge', 'ff7a20', 'ff5a10', 3, .4)
OPTIC_GLASS = k.grimy_glass('Sight glass', '24506a', None, 0, .12)
CORE_TUBE = k.grimy_glass('Power Core chamber glass', '3f5a44', '7aff68', 1.2, .3)
HOSE = k.weathered('Braided black hose', ('0d0d0d', '1c1c1b', '3a3a36'), 120, .7, grain=(1, 1, 1),
                   fine=.6, edge_amount=.5, dust=.4)


def ribbed_grip(name, a, b, radius, mat=GRIP, ribs=8):
    a, b = Vector(a), Vector(b)
    length = (b - a).length
    profile = [(radius * .75, -length / 2)]
    for i in range(ribs * 2 + 1):
        z = -length / 2 + length * i / (ribs * 2)
        profile.append((radius * (1.0 if i % 2 == 0 else .9), z))
    profile.append((radius * .75, length / 2))
    obj = rings(name, profile, mat, (a + b) / 2, 16)
    return k.orient(obj, a, b)


def iron_sights(rear, front):
    """A rear ring and a front post. Each is (x, bottom z, aim line z): the post's tip and the middle of the ring
    both have to be on the gun's aim line."""
    x, bottom, z = rear
    k.torus('Rear sight ring', (x, 0, z), (1, 0, 0), .0085, .0016, PARKERIZED, 24, 8)
    if z - .009 > bottom:
        box('Rear sight stem', (x, 0, (bottom + z - .009) / 2), (.006, .006, z - .0085 - bottom), PARKERIZED, .001)
    box('Rear sight base', (x, 0, bottom), (.022, .022, .006), GUNMETAL, .0015)
    x, bottom, z = front
    slab('Front sight post', [(x - .012, bottom), (x + .012, bottom), (x + .003, z), (x - .003, z)], .0036, PARKERIZED,
         edge=.0006)
    cylinder('Front sight dot', (x - .0042, 0, z - .0024), (x - .003, 0, z - .0024), .0015, k.LAMP_RED, 10, rim=0)


def core_chamber(a, b, radius):
    """A sideways Power Core in a caged glass chamber: the High Tech tell."""
    a, b = Vector(a), Vector(b)
    axis = (b - a).normalized()
    cylinder('Chamber end cap', a - axis * .012, a + axis * .004, radius * 1.25, STEEL, 20)
    cylinder('Chamber end cap', b - axis * .004, b + axis * .012, radius * 1.25, STEEL, 20)
    cylinder('Chamber glass', a, b, radius, CORE_TUBE, 20, rim=0)
    cylinder('Power Core rod', a + axis * .006, b - axis * .006, radius * .4, CORE_GLASS, 12)
    side = axis.orthogonal().normalized()
    for i in range(4):
        off = (Vector(side).normalized() * radius * 1.12)
        off.rotate(Quaternion(axis, math.tau * (i + .5) / 4))
        cylinder('Chamber cage bar', a + off, b + off, radius * .1, PARKERIZED, 6)


# ---------------------------------------------------------------- Laser Sword

def laser_sword():
    k.begin('meleeWpnBladeT4LaserSword', 'Laser Sword', (.25, 0, .0), .86, 'Weapons', side_view=True)
    # Grip: ribbed polymer core, leather wrap, flared steel pommel with lanyard ring
    ribbed_grip('Grip core', (-.215, 0, 0), (-.03, 0, 0), .0185)
    tape('Leather grip wrap', (-.19, 0, 0), (-.06, 0, 0), .0194, LEATHER, turns=7, seed=3)
    rings('Pommel', [(.0, 0), (.013, 0), (.019, .004), (.022, .012), (.02, .019), (.014, .024), (.0, .026)],
          PARKERIZED, (-.212, 0, 0), 20, rot=(0, -math.pi / 2, 0))
    rings('Lanyard ring', [(.006, -.0025), (.011, -.0025), (.011, .0025), (.006, .0025)], STEEL,
          (-.246, 0, 0), 16, rot=(math.pi / 2, 0, 0))
    cable('Power lead', [(-.2, .0, -.02), (-.15, .01, -.04), (-.07, .0, -.042), (-.02, -.0, -.03)], .0035, HOSE)
    # Guard: cut steel plate with lightening holes
    guard = slab('Guard plate', [(-.042, -.072), (-.03, -.085), (-.016, -.074), (-.02, -.03), (-.016, .035),
                                 (-.012, .082), (-.024, .098), (-.04, .088), (-.036, .04), (-.04, -.03)],
                 .016, PARKERIZED, edge=.0025, round_corners=.006)
    cut(guard, ('cyl', (-.028, -.02, -.055), (-.028, .02, -.055), .0065, 14),
        ('cyl', (-.025, -.02, .062), (-.025, .02, .062), .0065, 14))
    for z in (-.022, .03):
        bolt((-.028, -.008, z), (0, -1, 0), .004)
    # Cutter housing: rounded body with recessed vents and a Power Core window
    housing = slab('Cutter housing', [(-.016, -.036), (.15, -.036), (.19, -.024), (.205, -.008), (.205, .04),
                                      (.172, .056), (-.016, .056)], .056, YELLOW, edge=.008, seg=3, round_corners=.012)
    shapes = []
    for side in (-1, 1):
        for i in range(5):
            shapes.append(('box', (.018 + i * .02, side * .03, .03), (.009, .014, .03)))
        shapes.append(('box', (.135, side * .03, -.01), (.052, .014, .03)))
        shapes.append(('box', (.07, side * .029, -.024), (.11, .006, .0025)))
    cut(housing, *shapes)
    for side in (-1, 1):
        box('Core window', (.135, side * .025, -.01), (.05, .006, .028), CORE_DIM, .002)
        for x in (.115, .155):
            line('Window guard bar', [(x, side * .03, -.026), (x, side * .03, .006)], .0015, PARKERIZED)
    for x, z in ((-.006, -.026), (-.006, .046), (.16, .046), (.18, -.024)):
        screw((x, -.0285, z), (0, -1, 0), .0035)
    # Heat-sink fins across the top
    for i in range(8):
        box('Heat-sink fin', (.01 + i * .016, 0, .066), (.0035, .05, .02), ALLOY, .001)
    box('Fin clamp bar', (.066, 0, .077), (.13, .012, .005), PARKERIZED, .0015)
    # Coolant hose looping over the top, with clamps
    cable('Coolant hose', [(-.006, .022, .056), (.02, .04, .095), (.12, .045, .1), (.18, .03, .06)], .0055, HOSE)
    hose_clamp((.008, .03, .066), (.5, .3, .8), .0055)
    # Ceramic emitter stack with copper contacts
    rings('Ceramic emitter', [(.0, 0), (.032, 0), (.032, .006), (.026, .009), (.03, .014), (.024, .018),
                              (.028, .023), (.022, .028), (.022, .036), (.0, .036)], CERAMIC,
          (.205, 0, .016), 24, rot=(0, math.pi / 2, 0))
    rings('Copper contact ring', [(.016, 0), (.024, 0), (.024, .004), (.016, .004)], COPPER,
          (.24, 0, .016), 24, rot=(0, math.pi / 2, 0))
    # Blade spine: a slotted steel guide rail along the top of the beam
    spine = slab('Blade guide spine', [(.236, .03), (.62, .036), (.64, .044), (.63, .05), (.236, .05)], .011,
                 PARKERIZED, edge=.002, round_corners=.004)
    cut(spine, *[s for i in range(4) for s in stadium(.29 + i * .085, .33 + i * .085, .041, .0035)])
    rings('Tip insulator', [(.0, 0), (.009, 0), (.009, .012), (.006, .016), (.0, .017)], CERAMIC,
          (.63, 0, .04), 12, rot=(0, math.pi / 2, 0))
    # The light itself: a pale flat ribbon with an orange edge, tapering to the tip. The game draws it
    # solid, so the core is thicker than the edge and stands proud of it on both sides.
    slab('Light blade', [(.244, -.014), (.58, -.011), (.635, .02), (.635, .03), (.244, .03)], .009, LASER, edge=.001)
    slab('Light blade halo', [(.244, -.022), (.59, -.018), (.65, .02), (.65, .034), (.244, .036)], .006,
         LASER_HALO, edge=.0015, round_corners=.006)
    # The machete's animations hold the weapon at its origin, so put the middle of the grip there.
    k.refit(.82, (.1, 0, 0))


# ---------------------------------------------------------------- Power Scythe

def power_scythe():
    k.begin('meleeWpnBladeT4PowerScythe', 'Power Scythe', (.34, 0, .35), 1.8, 'Weapons', side_view=True)
    tube('Steel pipe snath', (0, 0, -.08), (0, 0, 1.56), .016, .011, PARKERIZED, 18)
    rings('Rubber foot cap', [(.0, -.03), (.016, -.03), (.019, -.024), (.019, 0), (.017, .004), (.0, .004)],
          RUBBER, (0, 0, -.08), 16)
    tape('Cloth grip wrap', (0, 0, .34), (0, 0, .58), .0172, CLOTH, turns=9, seed=11)
    tape('Duct tape repair', (0, 0, .62), (0, 0, .74), .0172, DUCT_TAPE, turns=4, seed=5)
    for z, length in ((.28, .14), (.98, .13)):
        nib = sweep('Wooden handle', [(-.006, -.004, z), (-length * .5, -.012, z + .02), (-length, -.022, z + .045)],
                    round_section(.014, 12), WOOD)
        k.bevel(nib, .002)
        rings('Handle end cap', [(.0, 0), (.0145, 0), (.015, .006), (.0, .009)], STEEL,
              (-length, -.022, z + .045), 12, rot=(0, -math.pi / 2 + .3, 0))
        clamp = slab('Handle clamp', [(-.026, z - .026), (.026, z - .026), (.026, z + .026), (-.026, z + .026)],
                     .05, STEEL, edge=.004, round_corners=.008)
        cut(clamp, ('cyl', (0, 0, z - .05), (0, 0, z + .05), .0165, 18))
        for dz in (-.014, .014):
            bolt((.02, -.026, z + dz), (0, -1, 0), .0045)
    # Power pack strapped under the blade, with a cable down to the upper handle
    pack = slab('Power pack', [(.012, 1.2), (.07, 1.2), (.08, 1.22), (.08, 1.38), (.07, 1.4), (.012, 1.4)], .06,
                YELLOW, .0, edge=.004, round_corners=.008)
    cut(pack, *[('box', (.046, -.03, 1.24 + i * .016), (.044, .012, .007)) for i in range(5)],
        ('box', (.046, -.03, 1.35), (.04, .012, .03)))
    box('Pack core window', (.046, -.025, 1.35), (.038, .006, .028), CORE_DIM, .002)
    for z in (1.215, 1.385):
        for x in (.022, .07):
            screw((x, -.0305, z), (0, -1, 0), .003)
    for z in (1.23, 1.37):
        hose_clamp((0, 0, z), (0, 0, 1), .017)
    cable('Power cable', [(.05, .028, 1.21), (.03, .03, 1.1), (.0, .022, 1.02), (-.02, .0, .99)], .004, HOSE)
    for z in (1.12, 1.06):
        zip_tie((0, 0, z), (0, 0, 1), .019)
    box('Thumb switch', (-.024, -.01, 1.01), (.014, .016, .02), ORANGE, .003)
    # Blade mount: collar and a bolted tang plate
    tube('Blade collar', (0, 0, 1.5), (0, 0, 1.6), .022, .016, GUNMETAL, 18)
    tang = slab('Blade tang plate', [(-.01, 1.52), (.11, 1.56), (.12, 1.62), (-.01, 1.62)], .012, PARKERIZED,
                edge=.0025, round_corners=.008)
    for x, z in ((.04, 1.575), (.085, 1.59)):
        bolt((x, -.006, z), (0, -1, 0), .0055)
    # Broad crescent blade with a sharpened lower edge and a riveted alloy spine
    spine, edge = [], []
    steps = 18
    for i in range(steps + 1):
        t = i / steps
        x = .03 + t * .92
        spine.append((x, 1.61 + .07 * math.sin(math.pi * t * .85) - .2 * t ** 3))
        width = .13 * (1 - t ** 1.6) + .006
        edge.append((x - .015 * t, spine[-1][1] - width))
    outline = spine + list(reversed(edge))
    blade = tapered_slab('Crescent blade', outline, .009, .0012, STEEL)
    cut(blade, ('cyl', (.2, -.02, 1.59), (.2, .02, 1.59), .009, 16), ('cyl', (.3, -.02, 1.6), (.3, .02, 1.6), .007, 16))
    back = [(x, z + .0015) for x, z in spine[:14]]  # just proud of the blade, or the two back edges flicker
    back = back + [(x, z - .024) for x, z in reversed(back)]
    slab('Alloy spine', back, .014, ALLOY, edge=.002)
    for x, z in back[1:13:2]:
        rivet((x, -.007, z - .012), (0, -1, 0), .0035)
    # Energised channel near the spine (a glow strip that the effect will brighten)
    glow = [(x, z - .03) for x, z in spine[2:12]]
    glow = glow + [(x, z - .004) for x, z in reversed(glow)]
    slab('Energised channel', glow, .0105, CORE_DIM, edge=.0008)
    # Held one-handed like the machete, so put the middle of the cloth grip at the origin.
    k.refit(.9, (0, 0, -.46 * .9))


# ---------------------------------------------------------------- Farsight

def farsight():
    k.begin('gunRifleT4Farsight', 'Farsight', (.18, 0, .02), 1.35, 'Weapons', side_view=True)
    stock = slab('Olive stock', [(-.48, -.1), (-.46, -.106), (-.3, -.062), (-.2, -.048), (-.165, -.052),
                                 (-.135, -.135), (-.098, -.142), (-.088, -.042), (-.06, -.022), (-.06, .028),
                                 (-.2, .034), (-.31, .05), (-.47, .046)], .042, OLIVE, edge=.01, seg=3, round_corners=.012)
    cut(stock, *stadium(-.41, -.3, -.025, .016), *stadium(-.12, -.112, -.085, .004, depth=.3))
    # Cheek riser held on with straps
    slab('Cheek riser', [(-.42, .045), (-.28, .05), (-.27, .07), (-.41, .072)], .036, RUBBER, edge=.004,
         round_corners=.008)
    for x in (-.4, -.3):
        box('Riser strap', (x, 0, .03), (.012, .046, .09), BLACK_TAPE, .002)
    butt = slab('Butt pad', [(-.5, -.104), (-.48, -.106), (-.47, .048), (-.49, .05)], .046, RUBBER, edge=.004,
                round_corners=.006)
    cut(butt, *[('box', (-.5, 0, -.09 + i * .02), (.012, .06, .006)) for i in range(7)])
    # Round receiver with an ejection port, bolt and a top rail
    receiver = cylinder('Receiver', (-.08, 0, .02), (.2, 0, .02), .024, GUNMETAL, 24)
    k.bevel(receiver, .002)
    cut(receiver, ('box', (.06, -.02, .026), (.07, .02, .018)))
    box('Bolt body', (.06, -.006, .026), (.06, .01, .014), STEEL, .002)
    cylinder('Bolt handle', (.025, -.01, .03), (.025, -.06, .012), .0045, STEEL, 10)
    rings('Bolt knob', [(.0, -.012), (.009, -.01), (.012, -.002), (.011, .007), (.0, .011)], STEEL,
          (.025, -.066, .01), 14, rot=(math.pi / 2, 0, 0))
    rail(-.07, .19, .042)
    for x in (-.065, .19):
        screw((x, -.025, .02), (0, -1, 0), .0032)
    # Trigger group and magazine
    slab('Trigger housing', [(-.075, -.004), (.0, -.004), (.0, -.028), (-.075, -.028)], .03, PARKERIZED,
         edge=.003, round_corners=.004)
    slab('Trigger', [(-.05, -.03), (-.044, -.03), (-.046, -.052), (-.054, -.058)], .006, STEEL, edge=.001,
         round_corners=.002)
    sweep('Trigger guard', [(-.085, 0, -.03), (-.08, 0, -.06), (-.06, 0, -.07), (-.025, 0, -.062), (-.012, 0, -.03)],
          rect_section(.008, .004, .0015), PARKERIZED)
    mag = slab('Box magazine', [(.025, -.004), (.085, -.004), (.08, -.09), (.03, -.09)], .03, PARKERIZED,
               edge=.002, round_corners=.004)
    cut(mag, *[('box', (.055, -.016, -.025 - i * .016), (.04, .004, .006)) for i in range(4)])
    box('Magazine base plate', (.055, 0, -.093), (.06, .036, .008), GUNMETAL, .003)
    # Forend with cooling slots, cloth wrap at the front
    forend = slab('Olive forend', [(.2, -.034), (.5, -.024), (.52, -.01), (.52, .016), (.2, .022)], .048, OLIVE,
                  edge=.004, round_corners=.01)
    cut(forend, *[s for i in range(4) for s in stadium(.25 + i * .06, .28 + i * .06, -.008, .006)])
    tape('Red cloth wrap', (.43, 0, -.004), (.5, 0, -.002), .03, TERRACOTTA, turns=4, seed=7)
    # Barrel with a finned Trinitite alloy heat sleeve and ported muzzle brake
    tube('Barrel', (.2, 0, .026), (.86, 0, .026), .011, .004, PARKERIZED, 18)
    for i in range(10):
        x = .54 + i * .018
        rings('Alloy cooling fin', [(.011, -.002), (.021, -.0015), (.0215, .0015), (.011, .002)], ALLOY,
              (x, 0, .026), 20, rot=(0, math.pi / 2, 0))
    brake = cylinder('Muzzle brake', (.84, 0, .026), (.9, 0, .026), .017, ALLOY, 16)
    cut(brake, *[('box', (.852 + i * .016, 0, .026), (.007, .06, .016)) for i in range(3)],
        ('cyl', (.83, 0, .026), (.91, 0, .026), .006, 12))
    # Folded bipod under the forend
    for side in (-1, 1):
        cylinder('Bipod leg', (.47, side * .014, -.032), (.3, side * .016, -.04), .005, PARKERIZED, 10)
        rings('Bipod foot', [(.0, 0), (.008, 0), (.008, .006), (.0, .008)], RUBBER, (.3, side * .016, -.04), 10,
              rot=(0, -math.pi / 2, 0))
    box('Bipod hinge', (.48, 0, -.03), (.02, .04, .014), GUNMETAL, .003)
    # Salvaged surveying optic in scope rings. It's hollow, so you can see through it, and wide, so you can see enough.
    # The sniper rifle's aim line drops 35 mm per metre towards the muzzle, so the scope tilts with it.
    tilt = .035

    def at(x, y=0.0, up=0.0):
        return (x, y, .1162 - tilt * (x + .231) + up)

    for x in (-.02, .14):
        z = at(x)[2]
        ring = slab('Scope ring', [(x - .012, .04), (x + .012, .04), (x + .012, z + .004), (x - .012, z + .004)], .062,
                    PARKERIZED, edge=.003, round_corners=.004)
        cut(ring, ('cyl', at(x - .03), at(x + .03), .0262, 32))
        bolt((x, -.032, .056), (0, -1, 0), .0045)
    k.pipe('Survey optic tube', at(-.07), at(.17), .0265, .0235, OLIVE, 32)
    k.hoop('Objective bell', [(.0235, 0), (.0265, 0), (.039, .045), (.042, .06), (.042, .085), (.0385, .085), (.0385, .06),
                              (.0235, .004)], OLIVE, at(.17), 32, rot=(0, math.pi / 2 + tilt, 0))
    k.pipe('Sunshade', at(.25), at(.275), .043, .039, PARKERIZED, 32)
    # Wider inside than the tube: at the same width the two inner walls flicker where they overlap
    k.pipe('Eyepiece', at(-.1), at(-.065), .03, .0247, RUBBER, 32)
    cylinder('Lens glass', at(.235), at(.236), .0385, OPTIC_GLASS, 32, rim=0)
    k.socket('Lens', at(.235))
    for x in (-.055, .055, .21):
        r = .0268 if x < .2 else .0385
        k.hoop('Brass band', [(r - .001, -.004), (r + .002, -.003), (r + .002, .003), (r - .001, .004)], BRASS, at(x), 32,
               rot=(0, math.pi / 2 + tilt, 0))
    turret = [(.0, 0), (.012, 0), (.012, .004)]
    for i in range(5):
        turret += [(.0135, .005 + i * .003), (.012, .0065 + i * .003)]
    turret += [(.012, .022), (.0, .023)]
    rings('Elevation turret', turret, BRASS, at(.06, up=.025), 16)
    rings('Windage turret', turret, BRASS, at(.06, -.025), 16, rot=(math.pi / 2, 0, 0))
    # Flip-up lens caps, hanging open
    rings('Flip cap', [(.0, 0), (.038, 0), (.038, .006), (.0, .006)], RUBBER, at(.302, up=.047), 24,
          rot=(0, math.radians(-12), 0))
    box('Flip cap hinge', at(.277, up=.045), (.012, .014, .008), RUBBER, .002)
    cylinder('Level vial', at(-.005, -.02, .0235), at(.035, -.02, .0235), .005,
             k.grimy_glass('Level vial glass', '3a5a30', '9fd99a', .4, .55), 10)
    for x in (-.4, .45):
        rings('Sling swivel', [(.006, -.0015), (.01, -.0015), (.01, .0015), (.006, .0015)], STEEL,
              (x, .0, -.1 if x < 0 else -.04), 12, rot=(math.pi / 2, 0, 0))


# ---------------------------------------------------------------- Judgement

def judgement():
    k.begin('gunRifleT4Judgement', 'Judgement', (.13, 0, .02), 1.15, 'Weapons', side_view=True)
    # Skeleton stock: two blued tubes from a mounting block to an ivory butt block
    mount = slab('Stock mount', [(-.2, -.05), (-.155, -.05), (-.155, .07), (-.2, .07)], .07, GUNMETAL, edge=.006,
                 seg=3, round_corners=.012)
    cut(mount, ('box', (-.178, -.035, .01), (.03, .006, .08)))
    for z in (-.03, .05):
        screw((-.188, -.0355, z), (0, -1, 0), .0035)
    cylinder('Upper stock tube', (-.19, 0, .045), (-.415, 0, .04), .012, BLUED, 18)
    cylinder('Lower stock tube', (-.19, 0, -.025), (-.41, 0, -.07), .011, BLUED, 18)
    sweep('Stock brace', [(-.3, 0, .038), (-.3, 0, -.05)], rect_section(.012, .006, .002), PARKERIZED)
    for z in (.038, -.05):
        bolt((-.3, -.008, z), (0, -1, 0), .004)
    hose_clamp((-.37, 0, .041), (1, 0, 0), .012)
    tape('Tube tape', (-.36, 0, -.064), (-.25, 0, -.042), .0112, DUCT_TAPE, turns=5, seed=4)
    butt_block = slab('Ivory butt block', [(-.44, -.095), (-.4, -.09), (-.395, .062), (-.44, .062)], .052, IVORY,
                      edge=.008, seg=3, round_corners=.012)
    cut(butt_block, ('box', (-.418, -.03, -.015), (.03, .012, .05)))
    k.stencil('47', (-.418, -.0275, -.015), .02, k.STENCIL_RED)
    butt = slab('Butt pad', [(-.46, -.1), (-.44, -.1), (-.44, .066), (-.455, .066)], .058, RUBBER, edge=.004,
                round_corners=.006)
    cut(butt, *[('box', (-.462, 0, -.085 + i * .018), (.012, .07, .006)) for i in range(9)])
    rings('Sling loop', [(.006, -.002), (.011, -.002), (.011, .002), (.006, .002)], STEEL, (-.42, 0, -.105), 12,
          rot=(math.pi / 2, 0, 0))
    cheek = box('Cheek pad', (-.31, 0, .062), (.15, .036, .028), LEATHER, .01, seg=3)
    cut(cheek, *[('box', (-.31 + dx, 0, .077), (.003, .05, .006)) for dx in (-.04, 0, .04)])
    for x in (-.37, -.25):
        box('Cheek strap', (x, 0, .052), (.012, .04, .05), BLACK_TAPE, .003)
    # Finger-grooved pistol grip
    slab('Pistol grip', [(-.165, -.04), (-.15, -.075), (-.142, -.09), (-.146, -.105), (-.138, -.12),
                         (-.142, -.135), (-.13, -.158), (-.095, -.16), (-.088, -.14), (-.1, -.06),
                         (-.11, -.04)], .042, GRIP, edge=.004, round_corners=.007)
    for z in (-.08, -.125):
        screw((-.12, -.0215, z), (0, -1, 0), .003)
    sweep('Trigger guard', [(-.1, 0, -.058), (-.095, 0, -.09), (-.06, 0, -.095), (-.035, 0, -.085), (-.03, 0, -.055)],
          rect_section(.009, .005, .002), PARKERIZED)
    slab('Trigger', [(-.07, -.055), (-.062, -.055), (-.064, -.078), (-.074, -.084)], .007, STEEL, edge=.001,
         round_corners=.002)
    # Big rounded breech with a caged Power Core chamber set into its side
    breech = slab('Breech block', [(-.16, -.058), (.17, -.058), (.17, .095), (-.12, .095), (-.16, .06)], .1,
                  GUNMETAL, edge=.008, seg=3, round_corners=.018)
    cut(breech, ('box', (.03, -.05, .02), (.2, .04, .06)),
        ('box', (-.07, -.05, -.04), (.13, .004, .003)), ('box', (.12, -.05, -.04), (.07, .004, .003)),
        *[('box', (-.12 + i * .016, 0, .095), (.007, .07, .02)) for i in range(4)])
    core_chamber((-.06, -.036, .02), (.12, -.036, .02), .02)
    for x, z in ((-.14, .07), (.15, .075), (-.14, -.04), (.15, -.04)):
        bolt((x, -.051, z), (0, -1, 0), .0065)
    slab('Ivory side panel', [(-.155, -.056), (.165, -.056), (.165, -.03), (-.155, -.03)], .004, IVORY, -.0515,
         edge=.0012, round_corners=.004)
    # Breech lever with a rubber knob
    sweep('Breech lever', [(-.02, -.06, .06), (-.08, -.068, .075), (-.13, -.072, .1)], rect_section(.012, .007, .002),
          STEEL)
    rings('Lever knob', [(.0, -.012), (.011, -.01), (.014, -.002), (.013, .008), (.0, .012)], RUBBER,
          (-.135, -.078, .102), 14, rot=(math.pi / 2, 0, 0))
    # Carry handle on two blocks, folded down to the side so it's out of the way when aiming
    for x in (-.07, .1):
        box('Handle block', (x, -.034, .101), (.026, .022, .016), PARKERIZED, .003)
        screw((x, -.0455, .102), (0, -1, 0), .003)
    sweep('Carry handle', [(-.07, -.038, .105), (-.06, -.07, .107), (-.02, -.08, .108), (.06, -.08, .108),
                           (.09, -.07, .107), (.1, -.038, .105)], rect_section(.016, .012, .004), PARKERIZED)
    tape('Handle tape', (-.025, -.08, .108), (.055, -.08, .108), .0095, BLACK_TAPE, turns=5, seed=9)
    # The sniper rifle's aim line drops 35 mm per metre towards the muzzle
    iron_sights((-.03, .096, .1088), (.46, .077, .0917))
    # Vented barrel shroud over a heavy barrel
    # Chamfered ivory shroud between gunmetal collars, with a vented top rib
    shroud = sweep('Barrel shroud', [(.18, 0, .035), (.455, 0, .035)], rect_section(.084, .08, .014), IVORY)
    k.bevel(shroud, .004)
    cut(shroud, *[s for i in range(3) for s in stadium(.215 + i * .08, .255 + i * .08, .028, .009)],
        ('box', (.317, -.043, .058), (.24, .006, .0018)), ('box', (.317, .043, .058), (.24, .006, .0018)))
    for x0, x1 in ((.165, .19), (.445, .475)):
        collar = sweep('Shroud collar', [(x0, 0, .035), (x1, 0, .035)], rect_section(.092, .088, .018), GUNMETAL)
        k.bevel(collar, .003)
        cut(collar, ('cyl', (x0 - .01, 0, .035), (x1 + .01, 0, .035), .028, 20))
        for z in (.008, .062):
            screw(((x0 + x1) / 2, -.0465, z), (0, -1, 0), .003)
    rib = box('Vent rib', (.317, 0, .078), (.27, .026, .008), PARKERIZED, .002)
    cut(rib, *[('cyl', (.2 + i * .026, 0, .07), (.2 + i * .026, 0, .09), .005, 10) for i in range(10)])
    heat_shield = box('Heat shield strip', (.317, -.0425, .002), (.25, .004, .016), ANODISED, .0015)
    cut(heat_shield, *[('box', (.21 + i * .03, -.045, .002), (.012, .006, .006)) for i in range(8)])
    for x in (.2, .43):
        rivet((x, -.0447, .002), (0, -1, 0), .0025)
    k.stencil('JUDGEMENT', (.317, -.0422, .0485), .016)
    k.stencil('HT-J4  No.0047', (.317, -.0422, .0135), .0085)
    k.label((.088, -.0506, .072), .085, .024, 'DANGER HV', k.STENCIL_RED)
    k.stencil('POWER CORE - DO NOT OPEN', (.005, -.0537, -.0435), .0115, k.STENCIL_BLACK)
    for i, angle in enumerate((.5, -.4)):
        box('Tape repair', (.43 + i * .012, -.02, .078 + i * .0005), (.012, .06, .0015), DUCT_TAPE, 0, rot=(0, 0, angle))
    tube('Heavy barrel', (.17, 0, .035), (.63, 0, .035), .026, .011, BLUED, 24)
    for i in range(6):
        rings('Barrel heat ring', [(.026, -.003), (.034, -.002), (.034, .002), (.026, .003)], ALLOY,
              (.21 + i * .045, 0, .035), 24, rot=(0, math.pi / 2, 0))
    # Ported compensator: a stepped alloy can with side ports and a flash cone
    muzzle = rings('Compensator', [(.0115, -.004), (.034, -.004), (.038, .0), (.04, .006), (.04, .07), (.036, .076),
                                   (.03, .078), (.026, .086), (.0115, .086)], ALLOY, (.62, 0, .035), 24,
                   rot=(0, math.pi / 2, 0))
    k.bevel(muzzle, .0015)
    cut(muzzle, *[('box', (.64 + i * .017, 0, .035 + dz), (.008, .12, .014)) for i in range(3) for dz in (-.012, .012)],
        *[('box', (.64 + i * .017, 0, .06), (.008, .02, .03)) for i in range(3)], split=True)
    for x in (.628, .684):
        rings('Compensator clamp', [(.0405, -.003), (.043, -.002), (.043, .002), (.0405, .003)], PARKERIZED,
              (x, 0, .035), 24, rot=(0, math.pi / 2, 0))
    # Underslung foregrip and a cable feeding the barrel
    box('Foregrip clamp', (.34, 0, -.014), (.04, .05, .016), PARKERIZED, .003)
    rings('Foregrip', [(.0, 0), (.016, 0), (.018, .01), (.017, .06), (.019, .08), (.016, .09), (.0, .092)], GRIP,
          (.34, 0, -.112), 16)
    cable('Feed cable', [(.17, -.02, .085), (.22, -.05, .1), (.3, -.048, .085), (.36, -.044, .077)], .005, HOSE)
    hose_clamp((.36, -.044, .077), (1, 0, 0), .005)
    judgement_top()


def judgement_top():
    """What the player sees when holding the Judgement. The strip between the sights stays low and clear."""
    from assets_melee import dial  # here, because assets_melee imports this file

    # Rear slope: an enamel plate with a charge gauge and two windows onto the core, facing the player
    normal = Vector((-.035, 0, .04)).normalized()
    up = Vector((.04, 0, .035)).normalized()
    tilt = (0, -math.atan2(.035, .04), 0)
    centre = Vector((-.14, 0, .0775))

    def on_slope(y, along, out):
        return centre + Vector((0, y, 0)) + up * along + normal * out

    box('Slope plate', on_slope(0, 0, .0005), (.037, .08, .005), IVORY, .0012, rot=tilt)
    for y in (-.0355, .0355):
        for along in (-.0135, .0135):
            bolt(on_slope(y, along, .003), normal, .0026, BRASS)
    dial(on_slope(.0165, 0, .005), .0118, normal, glass=False)
    box('Core window frame', on_slope(-.0145, 0, .0035), (.028, .027, .005), PARKERIZED, .0012, rot=tilt)
    for y in (-.0205, -.0085):
        box('Core window', on_slope(y, 0, .0058), (.02, .0075, .0012), CORE_DIM, .0003, rot=tilt)
    # Core light under the cooling slots
    box('Slot glow', (-.096, 0, .0895), (.054, .066, .002), CORE_DIM, 0)
    # A low steel channel leading the eye from the rear sight to the front one
    for y in (-.0122, .0122):
        box('Sight channel', (.074, y, .0962), (.176, .0018, .0044), STEEL, .0005)
    # Bolted enamel armour on the left, and copper cooling fins between the handle blocks
    armour = slab('Top armour', [(-.054, .094), (.158, .094), (.158, .0982), (.154, .0995), (-.05, .0995),
                                 (-.054, .0982)], .0265, IVORY, .0285, edge=.0008)
    cut(armour, *[('box', (.012 + i * .012, .0285, .098), (.005, .015, .0045)) for i in range(6)])
    for x in (-.045, .148):
        for y in (.0195, .0375):
            bolt((x, y, .0994), (0, 0, 1), .0026, BRASS)
    for x in (-.03, -.02):
        box('Red stripe', (x, .0285, .0995), (.005, .0262, .0008), k.STENCIL_RED, .0002)
    k.label((.112, .0285, .0997), .034, .017, rot=(math.pi / 2, 0, 0))
    for i in range(11):
        box('Cooling fin', (-.043 + i * .0115, -.0315, .0975), (.0035, .026, .0105), COPPER, .0008)
    for y in (-.041, -.022):
        cylinder('Fin rod', (-.05, y, .0985), (.08, y, .0985), .0016, STEEL, 8)
    # Core lead from the armour to the barrel shroud
    cable('Core lead', [(.15, .029, .0965), (.185, .031, .0965), (.235, .03, .0865), (.29, .0285, .079)], .0042, HOSE)
    hose_clamp((.215, .0305, .0905), (.96, 0, -.28), .0042)
    box('Lead socket', (.292, .0285, .077), (.026, .014, .01), BRASS, .002)
    # Hazard band round the stock mount
    band = k.decal_stripes('Mount hazard stripes', 'c8a020', '141414', .007)
    slab('Mount band', [(-.192, -.0506), (-.166, -.0506), (-.166, .0708), (-.192, .0708)], .0716, band, edge=.005,
         seg=3)
    # Left side, which faces the player: matching enamel panel and a rack of four spare slugs
    slab('Left ivory panel', [(-.155, -.056), (.165, -.056), (.165, -.03), (-.155, -.03)], .004, IVORY, .0515,
         edge=.0012, round_corners=.004)
    for x, z in ((-.14, .045), (.15, .075), (-.14, -.018), (.15, -.018)):
        bolt((x, .051, z), (0, 1, 0), .0065)
    box('Slug rack', (.035, .0525, .038), (.142, .007, .07), PARKERIZED, .002)
    for x in (-.0285, .0985):
        for z in (.011, .065):
            screw((x, .0558, z), (0, 1, 0), .003)
    box('Rack shelf', (.035, .0665, .006), (.112, .028, .005), STEEL, .0012)
    for i in range(4):
        spare_slug((-.004 + i * .026, .0672, .0087))
    strap = sweep('Rack strap', [(-.021, .0555, .047), (-.018, .0795, .047), (.088, .0795, .047), (.091, .0555, .047)],
                  rect_section(.0022, .013, .0005), LEATHER)
    k.bevel(strap, .0004)
    for x in (-.0105, .035, .0805):
        rivet((x, .0806, .047), (0, 1, 0), .0024, BRASS)


def spare_slug(p):
    """A simpler Trinitite Slug standing at `p`, for the Judgement's rack."""
    rings('Spare case', [(.0, 0), (.0112, 0), (.0114, .003), (.0096, .0045), (.0106, .007), (.0108, .046),
                         (.0104, .058), (.0, .058)], BRASS, p, 18)
    rings('Spare band', [(.0, 0), (.0099, 0), (.0099, .006), (.0, .006)], ALLOY, (p[0], p[1], p[2] + .0575), 18)
    rings('Spare tip', [(.0, 0), (.0093, 0), (.0091, .01), (.0066, .021), (.0033, .027), (.0, .0285)], TRINITITE,
          (p[0], p[1], p[2] + .0632), 18)


# ---------------------------------------------------------------- Volley Crossbow

def volley_crossbow():
    k.begin('gunBowT4VolleyCrossbow', 'Volley Crossbow', (.02, 0, .0), 1.0, 'Weapons', side_view=True)
    # Lower receiver, finger-grooved grip, blued buffer tube and an olive stock
    lower = box('Lower receiver', (-.06, 0, -.004), (.13, .056, .054), OLIVE, .01, seg=3)
    cut(lower, ('box', (-.06, -.03, -.004), (.09, .008, .03)))
    for x in (-.11, -.01):
        screw((x, -.0285, .012), (0, -1, 0), .003)
    slab('Pistol grip', [(-.165, -.03), (-.15, -.065), (-.142, -.08), (-.146, -.095), (-.138, -.11),
                         (-.142, -.125), (-.13, -.148), (-.095, -.15), (-.088, -.13), (-.1, -.05),
                         (-.11, -.03)], .04, GRIP, edge=.004, round_corners=.007)
    cylinder('Buffer tube', (-.12, 0, .006), (-.38, 0, .006), .016, BLUED, 20)
    for i in range(6):
        rings('Buffer tube notch', [(.0162, -.002), (.0172, -.0015), (.0172, .0015), (.0162, .002)], PARKERIZED,
              (-.27 - i * .015, 0, .006), 20, rot=(0, math.pi / 2, 0))
    rings('Castle nut', [(.016, -.005), (.021, -.004), (.021, .004), (.016, .005)], PARKERIZED, (-.128, 0, .006), 10,
          rot=(0, math.pi / 2, 0))
    tape('Buffer tape', (-.25, 0, .006), (-.16, 0, .006), .0163, BLACK_TAPE, turns=4, seed=12)
    # Sculpted stock: the underside sweeps down into a rest, the comb rises to the butt,
    # with a lightening hole, a recessed side panel and heavily rounded edges.
    stock = slab('Olive stock', [(-.25, -.018), (-.3, -.03), (-.36, -.05), (-.41, -.075), (-.455, -.082),
                                 (-.455, .042), (-.41, .046), (-.33, .036), (-.27, .03), (-.25, .024)],
                 .05, OLIVE, edge=.012, seg=4, round_corners=.014)
    cut(stock, ('cyl', (-.24, 0, .006), (-.34, 0, .006), .017, 18),
        *stadium(-.415, -.365, -.033, .011),
        *stadium(-.445, -.437, -.064, .0045),
        *[('box', (-.365, y, z), (.11, .006, .0022)) for y in (-.025, .025) for z in (.004, .032)],
        *[('box', (-.31, y, -.03 - i * .007), (.03, .006, .0022), (0, .35, 0)) for y in (-.025, .025)
          for i in range(3)])
    box('Stock release lever', (-.29, 0, -.031), (.04, .012, .008), PARKERIZED, .002, rot=(0, .15, 0))
    box('Cheek riser', (-.37, 0, .048), (.12, .034, .014), RUBBER, .006, seg=3, rot=(0, .124, 0))
    slab('Butt pad', [(-.472, -.084), (-.455, -.082), (-.455, .042), (-.47, .04)], .054, RUBBER, edge=.004,
         round_corners=.006)
    k.stencil('V-3', (-.365, -.0251, .018), .017, k.STENCIL_WHITE)
    # Flight deck: an anodised rail with lightening pockets, three bolt grooves and a hopper
    deck = box('Flight deck', (.15, 0, .01), (.36, .1, .04), k.ANODISED, .005, seg=3)
    cut(deck, *[('cyl', (-.04, y, .032), (.34, y, .032), .0065, 12) for y in (-.03, 0, .03)],
        *[s for i in range(2) for s in stadium(.02 + i * .075, .06 + i * .075, .006, .009, -.05, .012)],
        *[s for i in range(2) for s in stadium(.02 + i * .075, .06 + i * .075, .006, .009, .05, .012)])
    for i in range(5):
        screw((-.002 + i * .075, -.0502, .022), (0, -1, 0), .0028)
    rail(-.01, .14, .03, 0, .02)
    k.stencil('HT-VOLLEY 3-SHOT', (.197, -.0502, .005), .0098, k.STENCIL_WHITE)
    hopper = slab('Bolt hopper', [(.0, .031), (.13, .031), (.13, .085), (.01, .085)], .1, YELLOW, edge=.006, seg=3,
                  round_corners=.008)
    cut(hopper, *[('box', (.065, -.05, .057), (.1, .012, .006))])
    for x in (.015, .115):
        screw((x, -.0505, .075), (0, -1, 0), .003)
    k.label((.065, -.0506, .043), .105, .019, 'LOAD 3 BOLTS')
    for i in range(4):
        box('Hazard chevron', (.025 + i * .012, -.0505, .078), (.005, .0012, .01), HAZARD_BLACK, 0, rot=(0, .6, 0))
    # Trigger, guard and foregrip
    slab('Trigger', [(-.07, -.03), (-.062, -.03), (-.064, -.055), (-.074, -.06)], .007, STEEL, edge=.001,
         round_corners=.002)
    sweep('Trigger guard', [(-.09, 0, -.032), (-.085, 0, -.065), (-.055, 0, -.07), (-.03, 0, -.032)],
          rect_section(.008, .004, .0015), PARKERIZED)
    rings('Foregrip', [(.0, 0), (.015, 0), (.017, .01), (.016, .055), (.018, .07), (.0, .074)], GRIP,
          (.2, 0, -.084), 16)
    # Riser across the front, with split compound limbs and cams
    riser = slab('Riser', [(.31, -.03), (.37, -.03), (.37, .04), (.31, .04)], .22, GUNMETAL, edge=.006,
                 round_corners=.012)
    cut(riser, ('box', (.34, 0, .005), (.08, .07, .04)),
        *[('cyl', (.34, y, -.05), (.34, y, .06), .011, 14) for y in (-.085, .085)],
        *[('box', (.34, y, .005), (.035, .02, .085)) for y in (-.0606, .0606)], split=True)
    k.stencil('90', (.34, -.111, .024), .013, k.STENCIL_WHITE, rot=(math.pi / 2, 0, 0))
    for side in (-1, 1):
        for dz in (-.014, .014):
            path = [(.35, side * .1, .005 + dz), (.36, side * .2, .005 + dz * 1.1), (.34, side * .3, .005 + dz * 1.3),
                    (.3, side * .37, .005 + dz * 1.5)]
            limb = sweep('Prod limb', path, rect_section(.016, .009, .003), ALLOY)
            k.bevel(limb, .0015)
        for dz in (-.022, .028):
            box('Limb pocket', (.35, side * .11, .005 + dz), (.04, .04, .012), PARKERIZED, .003)
        cam = rings('Limb cam', [(.0, -.009), (.026, -.009), (.028, -.006), (.028, .006), (.026, .009), (.0, .009)],
                    STEEL, (.3, side * .375, .005), 20)
        cut(cam, *[('cyl', (.3 + math.cos(a) * .014, side * .375 + math.sin(a) * .014, -.02),
                    (.3 + math.cos(a) * .014, side * .375 + math.sin(a) * .014, .03), .005, 10)
                   for a in (0, 2.1, 4.2)])
        cylinder('Cam axle', (.3, side * .375, -.022), (.3, side * .375, .032), .004, HARDWARE, 8)
        line('Buss cable', [(.3, side * .35, .005), (.35, side * .12, -.012), (.36, -side * .05, -.012)], .0016,
             HAZARD_BLACK)
    string = k.weathered('Waxed string', ('2a251d', '4a4232', '6a604a'), 80, .8, edge_amount=0)
    line('Bowstring', [(.3, -.4, .012), (.02, -.06, .036), (.02, .06, .036), (.3, .4, .012)], .0022, string)
    # Three loaded bolts with alloy broadheads and orange vanes
    for y in (-.03, 0, .03):
        cylinder('Bolt shaft', (.02, y, .034), (.42, y, .034), .0045, HAZARD_BLACK, 10)
        rings('Alloy broadhead', [(.0045, 0), (.009, .008), (.011, .02), (.0, .042)], ALLOY, (.42, y, .034), 4,
              rot=(0, math.pi / 2, 0))
        for f in range(3):
            fa = f * math.tau / 3 + .5
            off = Vector((0, math.cos(fa), math.sin(fa))) * .007
            slab('Vane', [(.03, 0), (.075, 0), (.07, .009), (.045, .011)], .0015, ORANGE, y + off.y, edge=0) \
                .location.z += .034 + off.z
    # Stirrup and side cocking crank
    sweep('Foot stirrup', [(.37, -.05, -.005), (.43, -.065, -.02), (.46, 0, -.025), (.43, .065, -.02),
                           (.37, .05, -.005)], rect_section(.012, .008, .003), PARKERIZED)
    cylinder('Crank hub', (-.06, -.025, .0), (-.06, -.05, .0), .022, GUNMETAL, 20)
    # The crank arm folds back along the receiver, clear of the hopper
    sweep('Crank arm', [(-.06, -.052, .0), (-.085, -.054, .018), (-.112, -.054, .03)], rect_section(.01, .006, .002),
          STEEL)
    rings('Crank knob', [(.0, -.014), (.008, -.012), (.009, .0), (.0, .002)], WOOD, (-.112, -.06, .03), 12,
          rot=(math.pi / 2, 0, 0))


# ---------------------------------------------------------------- Siren Grenade and Trinitite Slug

def siren_grenade():
    k.begin('thrownGrenadeT4Siren', 'Siren Grenade', (0, 0, .05), .19, 'Explosives')
    rings('Orange body', [(.0, 0), (.03, .002), (.044, .012), (.048, .03), (.048, .062), (.044, .078),
                          (.03, .088), (.0, .09)], ORANGE, (0, 0, 0), 36)
    rings('Body seam band', [(.0485, -.004), (.05, -.003), (.05, .003), (.0485, .004)], PARKERIZED,
          (0, 0, .046), 36)
    rings('Rubber bumper', [(.0, -.002), (.032, -.002), (.04, .006), (.036, .012), (.0, .012)], RUBBER, (0, 0, 0), 28)
    # Speaker: bezel, perforated grille over a dark cone
    bezel = cylinder('Speaker bezel', (0, -.035, .046), (0, -.052, .046), .036, PARKERIZED, 32)
    cut(bezel, ('cyl', (0, -.06, .046), (0, -.045, .046), .029, 28))
    cylinder('Speaker cone', (0, -.04, .046), (0, -.046, .046), .03, BLACK_GLASS, 28)
    grille = cylinder('Grille plate', (0, -.046, .046), (0, -.048, .046), .0295, STEEL, 28, rim=.0003)
    pts = [(0, 0)] + [(math.cos(a) * r, math.sin(a) * r) for r, n in ((.009, 6), (.018, 12), (.025, 16))
                      for a in [math.tau * i / n for i in range(n)]]
    cut(grille, *[('cyl', (x, -.05, .046 + z), (x, -.044, .046 + z), .0025, 8) for x, z in pts])
    for a in range(3):
        ang = math.tau * a / 3 + .3
        screw((math.cos(ang) * .032, -.053, .046 + math.sin(ang) * .032), (0, -1, 0), .0025)
    # Fuse: brass wind-up key, steel spoon and pull ring
    rings('Fuse housing', [(.0, 0), (.013, 0), (.013, .012), (.01, .016), (.0, .016)], PARKERIZED, (0, 0, .088), 16)
    cylinder('Key stem', (0, 0, .1), (0, 0, .112), .004, BRASS, 10)
    key = slab('Wind-up key', [(-.026, .112), (-.006, .114), (.006, .114), (.026, .112), (.03, .13), (.016, .136),
                               (.0, .124), (-.016, .136), (-.03, .13)], .004, BRASS, edge=.0012, round_corners=.004)
    cut(key, ('cyl', (-.018, -.01, .126), (-.018, .01, .126), .004, 10),
        ('cyl', (.018, -.01, .126), (.018, .01, .126), .004, 10))
    sweep('Safety spoon', [(.008, .0, .1), (.03, .0, .098), (.046, .0, .08), (.052, .0, .05), (.05, .0, .03)],
          rect_section(.003, .012, .001), STEEL)
    rings('Pull ring', [(.01, -.0016), (.013, -.0016), (.013, .0016), (.01, .0016)], STEEL,
          (.022, .018, .104), 20, rot=(0, math.pi / 2, .4))
    box('Warning label', (0, .045, .058), (.05, .006, .018), k.DIAL_FACE, .002)


def trinitite_slug():
    k.begin('ammoTrinititeSlug', 'Trinitite Slug', (0, 0, .055), .14, 'Ammo')
    rings('Brass case', [(.0, 0), (.0138, 0), (.014, .001), (.014, .004), (.0115, .0055), (.0115, .007),
                         (.0128, .0085), (.013, .055), (.0125, .058), (.0128, .062), (.0128, .068),
                         (.0118, .07), (.0, .07)], BRASS, (0, 0, 0), 28)
    rings('Primer', [(.0, -.0004), (.0042, -.0004), (.0042, .0004), (.0, .0006)], COPPER, (0, 0, .0), 14)
    rings('Headstamp ring', [(.007, -.0002), (.0095, -.0002), (.0095, .0003), (.007, .0003)], HAZARD_BLACK,
          (0, 0, -.0002), 24)
    rings('Alloy driving band', [(.0, 0), (.0119, 0), (.012, .002), (.0116, .004), (.012, .006), (.0119, .008),
                                 (.0, .008)], ALLOY, (0, 0, .068), 24)
    rings('Trinitite slug', [(.0, 0), (.0112, 0), (.011, .012), (.008, .025), (.004, .032), (.0, .034)],
          TRINITITE, (0, 0, .076), 24)


def build_all():
    laser_sword()
    power_scythe()
    farsight()
    judgement()
    volley_crossbow()
    siren_grenade()
    trinitite_slug()
