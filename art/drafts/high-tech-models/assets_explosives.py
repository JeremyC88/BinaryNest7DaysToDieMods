"""High Tech grenades, mines and charges (the Siren Grenade is in assets_weapons.py).

These stand upright with the origin at the bottom centre, like the other items.
Each one's job should read at a glance: frost windows for Stasis, a glowing
Trinitite band for Nova, an arc post for the Arc Mine, a ram for the Punch Mine,
a copper cutting strip for the Breaching Charge, and a fluid tank for Caustic.
"""

import math

from mathutils import Vector

import ht_kit as k
from ht_kit import (ALLOY, ARC, BLACK_TAPE, BLUE, BRASS, CAUSTIC_FLUID, CERAMIC, CHROME, COPPER, CORE_DIM, GRIP,
                    GUNMETAL, HAZARD_BLACK, IVORY, LAMP_RED, OLIVE, ORANGE, PARKERIZED, RUBBER, STASIS,
                    STASIS_GLASS, STEEL, TRINITITE, YELLOW, bolt, box, cable, cut, cylinder, line, rect_section, rings,
                    screw, slab, spin, sweep, torus)
from assets_melee import dial, lamps
from assets_weapons import HOSE

HALF = math.pi / 2


def spoon_fuse(top, ring_side=1):
    """Fuse housing, safety spoon down the side and a pull ring."""
    rings('Fuse housing', [(.0, 0), (.012, 0), (.012, .012), (.009, .016), (.0, .016)], PARKERIZED, (0, 0, top), 16)
    sweep('Safety spoon', [(.008, 0, top + .012), (.028, 0, top + .01), (.038, 0, top - .008),
                           (.041, 0, top - .035), (.04, 0, top - .05)], rect_section(.003, .012, .001), STEEL)
    rings('Pull ring', [(.01, -.0016), (.013, -.0016), (.013, .0016), (.01, .0016)], STEEL,
          (-.005, ring_side * .018, top + .012), 20, rot=(0, HALF, .4))


def hazard_band(z, radius, height, name='Hazard band'):
    stripes = k.decal_stripes(name, 'c8a020', '141414', .01)
    return k.hoop(name, [(radius - .001, -height / 2), (radius + .0015, -height / 2), (radius + .0015, height / 2),
                         (radius - .001, height / 2)], stripes, (0, 0, z), 40)


# ---------------------------------------------------------------- grenades

def stasis_grenade():
    k.begin('thrownGrenadeT4Stasis', 'Stasis Grenade', (0, 0, .05), .19, 'Explosives')
    rings('Rubber foot', [(.0, 0), (.026, 0), (.032, .004), (.032, .012), (.0, .012)], RUBBER, (0, 0, 0), 28)
    rings('Lower shell', [(.0, .01), (.032, .01), (.034, .016), (.034, .032), (.0, .032)], IVORY, (0, 0, 0), 32)
    cylinder('Coolant window', (0, 0, .032), (0, 0, .07), .031, STASIS_GLASS, 32, rim=0)
    cylinder('Cryo core', (0, 0, .03), (0, 0, .072), .012, STASIS, 16)
    for i in range(6):
        a = math.tau * i / 6
        cylinder('Cage bar', (math.cos(a) * .033, math.sin(a) * .033, .03), (math.cos(a) * .033,
                                                                             math.sin(a) * .033, .072), .0032,
                 PARKERIZED, 8)
    top = rings('Upper shell', [(.0, .07), (.034, .07), (.034, .082), (.03, .09), (.0, .092)], IVORY, (0, 0, 0), 32)
    cut(top, *[('box', spin((.032, 0, .081), a, 'Z'), (.012, .008, .004), (0, 0, a))
               for a in [math.tau * i / 10 for i in range(10)]])
    for z in (.024, .078):
        k.hoop('Blue band', [(.0335, -.003), (.0355, -.003), (.0355, .003), (.0335, .003)], BLUE, (0, 0, z), 32)
    spoon_fuse(.09)
    k.stencil('STASIS', (0, -.0345, .02), .009, k.STENCIL_BLACK)


def nova_grenade():
    k.begin('thrownGrenadeT4Nova', 'Nova Grenade', (0, 0, .05), .19, 'Explosives')
    shell = [(.0, 0)] + [(.038 * math.sin(math.pi * t / 12), .04 - .04 * math.cos(math.pi * t / 12) + .002)
                         for t in range(1, 12)] + [(.0, .084)]
    rings('Black shell', shell, HAZARD_BLACK, (0, 0, 0), 36)
    # Raised fragmentation ridges: rings round the shell and ribs over the top
    for z in (.016, .026, .058, .068):
        torus('Shell ridge', (0, 0, z), (0, 0, 1), math.sqrt(.038 ** 2 - (z - .042) ** 2), .0016, PARKERIZED, 36, 6)
    for i in range(8):
        a = math.tau * i / 8
        pts = [spin((.038 * math.sin(math.pi * t / 12), 0, .042 - .04 * math.cos(math.pi * t / 12)), a, 'Z')
               for t in range(8, 12)]
        line('Shell rib', [tuple(p) for p in pts], .0016, PARKERIZED)
    k.hoop('Trinitite band', [(.034, -.007), (.0395, -.007), (.0395, .007), (.034, .007)], TRINITITE, (0, 0, .042),
           36)
    for z in (.033, .051):
        k.hoop('Band retainer', [(.035, -.0015), (.0405, -.0015), (.0405, .0015), (.035, .0015)], ALLOY, (0, 0, z), 36)
    hazard_band(.012, .025, .008)
    rings('Impact fuze', [(.0, .08), (.014, .08), (.014, .09), (.011, .096), (.011, .102), (.008, .108),
                          (.0, .11)], BRASS, (0, 0, 0), 20)
    rings('Fuze cap', [(.0, .107), (.007, .107), (.007, .111), (.0, .112)], k.LAMP_RED, (0, 0, 0), 12)
    cylinder('Safety pin', (-.02, 0, .095), (.02, 0, .095), .0016, STEEL, 6)
    rings('Pin ring', [(.008, -.0014), (.011, -.0014), (.011, .0014), (.008, .0014)], STEEL, (.03, 0, .095), 16,
          rot=(HALF, 0, 0))


# ---------------------------------------------------------------- mines

def arc_mine():
    k.begin('mineT4Arc', 'Arc Mine', (0, 0, .06), .3, 'Explosives')
    base = rings('Mine body', [(.0, 0), (.095, 0), (.1, .006), (.1, .024), (.092, .032), (.0, .034)], GUNMETAL,
                 (0, 0, 0), 48)
    cut(base, *[('box', spin((.1, 0, .016), a, 'Z'), (.012, .012, .014), (0, 0, a))
                for a in [math.tau * (i + .5) / 12 for i in range(12)]])
    hazard_band(.008, .1, .008)
    rings('Top plate', [(.0, .034), (.07, .034), (.072, .038), (.0, .04)], PARKERIZED, (0, 0, 0), 40)
    for i in range(6):
        a = math.tau * i / 6 + .26
        screw(spin((.062, 0, .04), a, 'Z'), (0, 0, 1), .0035)
    # Central arc post: insulator stack and a copper ball
    for i in range(5):
        r = .022 - i * .002
        rings('Insulator', [(.0, 0), (r, 0), (r + .002, .004), (r - .004, .009), (.0, .009)], CERAMIC,
              (0, 0, .04 + i * .009), 24)
    cylinder('Post rod', (0, 0, .08), (0, 0, .1), .005, BRASS, 12)
    ball = [(.0, 0)] + [(.016 * math.sin(math.pi * t / 8), .016 - .016 * math.cos(math.pi * t / 8))
                        for t in range(1, 8)] + [(.0, .032)]
    rings('Discharge ball', ball, COPPER, (0, 0, .096), 24)
    # Four angled electrodes with arcs to the ball
    for i in range(4):
        a = math.tau * i / 4 + math.pi / 4
        foot = spin((.075, 0, .036), a, 'Z')
        tip = spin((.06, 0, .095), a, 'Z')
        box('Electrode mount', foot, (.018, .018, .01), PARKERIZED, .002, rot=(0, 0, a))
        cylinder('Electrode', foot, tip, .0035, STEEL, 8)
        rings('Electrode tip', [(.0, 0), (.006, 0), (.006, .004), (.0, .007)], COPPER, tip, 10)
        mid = (Vector(tip) + Vector((0, 0, .112))) / 2
        line('Arc', [tip + Vector((0, 0, .006)), mid + Vector((.004, -.004, .006)), Vector((0, 0, .112)) +
                     spin((.014, 0, 0), a, 'Z')], .0011, ARC)
    lamps([(.0, -.093, .02)], 1, (0, -1, 0), .004)


def punch_mine():
    k.begin('mineT4Punch', 'Punch Mine', (0, 0, .05), .27, 'Explosives')
    rings('Mine body', [(.0, 0), (.088, 0), (.094, .006), (.094, .04), (.086, .048), (.0, .05)], OLIVE, (0, 0, 0), 48)
    hazard_band(.034, .0935, .01)
    for i in range(8):
        a = math.tau * i / 8
        bolt(spin((.074, 0, .049), a, 'Z'), (0, 0, 1), .0045)
    # Pressure ring and the ram that punches up through it
    ring = rings('Pressure ring', [(.0, .048), (.06, .048), (.062, .056), (.056, .062), (.0, .062)], RUBBER, (0, 0, 0),
                 40)
    cut(ring, *[('box', (0, 0, .062), (.14, .004, .006), (0, 0, a))
                               for a in (0, math.pi / 4, HALF, 3 * math.pi / 4)])
    rings('Ram housing', [(.0, .06), (.03, .06), (.032, .064), (.032, .078), (.028, .082), (.0, .082)], STEEL,
          (0, 0, 0), 32)
    rings('Ram', [(.0, .08), (.02, .08), (.02, .1), (.017, .106), (.0, .108)], CHROME, (0, 0, 0), 24)
    rings('Strike cap', [(.0, .106), (.014, .106), (.012, .112), (.0, .114)], ALLOY, (0, 0, 0), 20)
    # Carry handle and a red arming switch
    for s in (-1, 1):
        box('Handle lug', (s * .085, 0, .05), (.012, .02, .014), PARKERIZED, .002)
    sweep('Carry handle', [(-.085, 0, .056), (-.08, 0, .075), (-.05, 0, .085), (.05, 0, .085), (.08, 0, .075),
                           (.085, 0, .056)], rect_section(.008, .006, .002), STEEL)
    box('Arming switch', (.0, -.085, .042), (.02, .014, .012), k.ORANGE, .002)
    k.stencil('PUNCH', (.0, -.0945, .012), .012, k.STENCIL_BLACK)


# ---------------------------------------------------------------- charges

def breaching_charge():
    k.begin('thrownChargeT4Breaching', 'Breaching Charge', (0, 0, .05), .26, 'Explosives')
    # Charge block on an alloy frame: the copper cutting strip is underneath, facing the wall
    box('Adhesive pad', (0, 0, .003), (.17, .07, .006), RUBBER, .002)
    box('Copper cutting liner', (0, 0, .008), (.16, .02, .006), COPPER, .001)
    stripes = k.decal_stripes('Charge hazard stripes', 'c8a020', '141414', .012)
    block = box('Charge block', (0, 0, .032), (.16, .066, .044), YELLOW, .006, seg=3)
    k.faces_to(block, stripes, lambda c, n: abs(n.x) > .9)
    for x in (-.05, .05):
        box('Strap', (x, 0, .032), (.014, .07, .048), BLACK_TAPE, .003)
    frame = box('Alloy frame', (0, 0, .057), (.17, .07, .006), ALLOY, .002)
    cut(frame, *[('box', (x, 0, .057), (.03, .04, .02)) for x in (-.06, .06)])
    k.label((.0, -.0335, .032), .06, .018, 'BREACH')
    # Detonator: keypad, display, lamps and an antenna
    det = box('Detonator', (.0, 0, .075), (.08, .05, .03), GUNMETAL, .005, seg=3)
    cut(det, ('box', (-.012, -.026, .08), (.04, .006, .012)))
    box('Display', (-.012, -.0235, .08), (.038, .003, .011), CORE_DIM, .001)
    for r in range(2):
        for c in range(3):
            box('Key', (-.018 + c * .012, -.008 + r * .012, .0905), (.009, .009, .003), GRIP, .001)
    lamps([(.03, -.0255, .082), (.03, -.0255, .07)], 1, (0, -1, 0), .0035)
    cylinder('Antenna', (.03, .015, .09), (.04, .02, .16), .0018, STEEL, 6)
    rings('Antenna tip', [(.0, 0), (.004, 0), (.004, .004), (.0, .005)], k.LAMP_RED, (.04, .02, .16), 8)
    for i, color in enumerate((k.LAMP_RED, BLUE, HAZARD_BLACK)):
        cable('Det wire', [(-.04, -.01 + i * .01, .07), (-.06, -.015 + i * .01, .065), (-.075, -.02 + i * .01, .05),
                           (-.07, -.012 + i * .01, .04)], .0016, color)


def caustic_charge():
    k.begin('thrownChargeT4Caustic', 'Caustic Charge', (0, 0, .07), .24, 'Explosives')
    # Suction foot, fluid tank in a cage, and a spray head with a timer
    rings('Suction foot', [(.0, 0), (.042, 0), (.046, .003), (.04, .008), (.02, .014), (.0, .015)], RUBBER, (0, 0, 0),
          32)
    rings('Base cap', [(.0, .012), (.032, .012), (.034, .018), (.034, .03), (.0, .03)], GUNMETAL, (0, 0, 0), 32)
    cylinder('Fluid tank', (0, 0, .03), (0, 0, .1), .029, CAUSTIC_FLUID, 32, rim=0)
    cylinder('Fluid core', (0, 0, .03), (0, 0, .095), .02, k.glowing('Caustic fluid', '6a7a10', 'b8ff30', .8, .3), 24)
    for i in range(4):
        a = math.tau * i / 4 + math.pi / 4
        p0, p1 = spin((.032, 0, .03), a, 'Z'), spin((.032, 0, .1), a, 'Z')
        box('Cage bar', (p0 + p1) / 2, (.006, .006, .07), PARKERIZED, .0015, rot=(0, 0, a))
    rings('Top cap', [(.0, .1), (.034, .1), (.034, .112), (.03, .118), (.0, .12)], GUNMETAL, (0, 0, 0), 32)
    for z in (.03, .1):
        torus('Tank seal', (0, 0, z), (0, 0, 1), .03, .0025, RUBBER, 32, 6)
    dial((.0, -.026, .127), .012, (0, -.5, 1))
    rings('Valve body', [(.0, .118), (.01, .118), (.01, .14), (.0, .14)], BRASS, (0, 0, 0), 14)
    nozzle = rings('Spray head', [(.0, .14), (.016, .14), (.018, .146), (.018, .158), (.012, .164), (.0, .165)], ALLOY,
                   (0, 0, 0), 20)
    cut(nozzle, *[('cyl', spin((.0, 0, .152), a, 'Z'), spin((.03, 0, .152), a, 'Z'), .003, 8)
                  for a in [math.tau * i / 6 for i in range(6)]])
    box('Arming tab', (.02, 0, .108), (.016, .01, .01), ORANGE, .002)
    k.label((.0, -.0345, .022), .045, .011, 'CAUSTIC', k.STENCIL_RED)


def build_all():
    stasis_grenade()
    nova_grenade()
    arc_mine()
    punch_mine()
    breaching_charge()
    caustic_charge()
