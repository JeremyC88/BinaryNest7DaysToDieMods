"""High Tech melee weapons: clubs, sledgehammers, spears, knuckles and batons.

Like the Laser Sword, these lie along +X with the striking end at +X, up is +Z,
and the side view looks at the -Y side. The origin is where the main hand grips.
(The Power Scythe stands along +Z instead; these read better lying down.)

Each pair shares a weapon type but should look clearly different: the job the
weapon does is shown by its working end (see docs/mods/high-tech-weapons/idea.md).
"""

import math

from mathutils import Vector

import ht_kit as k
from ht_kit import (ALLOY, ANODISED, ARC, BLACK_GLASS, BLACK_TAPE, BLUE, BLUED, BRASS, CERAMIC, CHROME, CLOTH,
                    COPPER, CORE_DIM, CORE_GLASS, DUCT_TAPE, GRIP, GUNMETAL, HARDWARE, HAZARD_BLACK, IVORY,
                    LAMP_AMBER, LAMP_OFF, LAMP_RED, LEATHER, OLIVE, ORANGE, OXBLOOD, PARKERIZED, RUBBER, STASIS,
                    STASIS_GLASS, STEEL, TEAL, TERRACOTTA, WOOD, YELLOW, bolt, box, cable, cut, cylinder,
                    hose_clamp, line, rail, rect_section, rings, rivet, screw, slab, spin, stadium, sweep, tape,
                    tapered_slab, torus, tube, turned, wire_wrap, zip_tie)
from assets_weapons import HOSE, core_chamber, ribbed_grip

X = (1, 0, 0)
Z = (0, 0, 1)
HALF = math.pi / 2


def pommel(x, radius, mat=GUNMETAL):
    """A flared end knob on a handle that ends at `x`, facing -X."""
    turned('Pommel', [(.0, 0), (radius * .8, 0), (radius, radius * .35), (radius * .95, radius * .8),
                      (radius * .65, radius * 1.05), (.0, radius * 1.15)], mat, (x, 0, 0), (-1, 0, 0), 20)


def dial(p, radius, normal=(0, -1, 0), face=k.DIAL_FACE):
    """A small round gauge with a bezel, glass and needle, facing `normal`."""
    p, n = Vector(p), Vector(normal).normalized()
    cylinder('Gauge bezel', p - n * .006, p + n * .002, radius * 1.18, PARKERIZED, 20)
    cylinder('Gauge face', p + n * .002, p + n * .0026, radius, face, 20, rim=0)
    needle = box('Gauge needle', p + n * .003, (radius * .9, .0008, .0012), LAMP_RED, 0)
    needle.rotation_euler = n.to_track_quat('Y', 'Z').to_euler()
    needle.rotation_euler.rotate_axis('Y', .7)
    cylinder('Gauge glass', p + n * .0028, p + n * .0042, radius * 1.02, k.grimy_glass('Gauge glass'), 20, rim=0)


def lamps(points, lit, normal=(0, -1, 0), radius=.0045):
    """A row of indicator lamps in bezels: the first `lit` are on."""
    n = Vector(normal).normalized()
    for i, p in enumerate(points):
        p = Vector(p)
        cylinder('Lamp bezel', p - n * .002, p + n * .002, radius * 1.4, PARKERIZED, 14, rim=.0006)
        rings('Lamp lens', [(radius, 0), (radius * .9, radius * .35), (.0, radius * .55)],
              LAMP_AMBER if i < lit else LAMP_OFF, p + n * .002, 12).rotation_euler = \
            n.to_track_quat('Z', 'Y').to_euler()


# ---------------------------------------------------------------- clubs

def skullbreaker():
    """Headshots: a captive-bolt striker in a flanged mace head, fed by a gas bottle."""
    k.begin('meleeWpnClubT4Skullbreaker', 'Skullbreaker', (.22, 0, 0), .95, 'Weapons', side_view=True)
    tube('Steel pipe handle', (-.2, 0, 0), (.46, 0, 0), .016, .011, PARKERIZED, 18)
    ribbed_grip('Rubber grip', (-.19, 0, 0), (.06, 0, 0), .0185, RUBBER, ribs=10)
    pommel(-.2, .026)
    cable('Wrist strap', [(-.215, .0, -.012), (-.25, .0, -.05), (-.22, .0, -.095), (-.18, .0, -.07),
                          (-.2, .0, -.016)], .004, LEATHER)
    # Gas bottle strapped along the handle, with a hose up to the head
    cylinder('Gas bottle', (.11, -.034, -.006), (.3, -.034, -.006), .017, TEAL, 20)
    turned('Bottle valve', [(.0, 0), (.009, 0), (.009, .012), (.006, .016), (.0, .018)], BRASS, (.3, -.034, -.006),
           X, 12)
    for x in (.14, .27):
        hose_clamp((x, -.017, -.003), X, .03, STEEL)
    k.label((.205, -.0515, -.006), .07, .016, 'CO2 HP')
    cable('Gas hose', [(.318, -.034, -.006), (.35, -.04, .01), (.38, -.035, .03), (.41, -.02, .04)], .004, HOSE)
    # Thumb trigger under the head
    box('Trigger block', (.08, 0, .021), (.03, .026, .012), GUNMETAL, .003)
    slab('Thumb lever', [(.07, .026), (.1, .03), (.115, .04), (.107, .044), (.07, .032)], .01, ORANGE,
         edge=.0015, round_corners=.003)
    # Head: oxblood core with six steel flanges and a striker nose
    turned('Head collar', [(.0, 0), (.022, 0), (.026, .006), (.026, .03), (.034, .04), (.0, .04)], GUNMETAL,
           (.4, 0, 0), X, 20)
    core = turned('Head core', [(.0, 0), (.038, 0), (.046, .01), (.046, .15), (.04, .17), (.03, .178), (.0, .178)],
                  OXBLOOD, (.44, 0, 0), X, 24)
    k.bevel(core, .003)
    for i in range(6):
        a = math.tau * i / 6
        flange = slab('Steel flange', [(.45, .03), (.49, .074), (.585, .08), (.615, .05), (.62, .03)], .012, STEEL,
                      edge=.0025, round_corners=.006)
        flange.rotation_euler.x = a
        hole = spin((.545, 0, .06), a)
        cut(flange, ('cyl', hole + Vector(spin((0, -.02, 0), a)), hole + Vector(spin((0, .02, 0), a)), .009, 12))
        rivet(spin((.47, -.0062, .045), a), spin((0, -1, 0), a), .0028)
    turned('Striker sleeve', [(.0, 0), (.026, 0), (.028, .004), (.028, .026), (.022, .03), (.0, .03)], CHROME,
           (.615, 0, 0), X, 20)
    turned('Captive bolt', [(.0, 0), (.011, 0), (.011, .028), (.009, .032), (.0, .033)], STEEL, (.64, 0, 0), X, 16)
    k.hoop('Red warning band', [(.0112, -.003), (.0122, -.003), (.0122, .003), (.0112, .003)], k.STENCIL_RED,
           (.655, 0, 0), 16, rot=(0, HALF, 0))
    for i in range(6):
        a = math.tau * (i + .5) / 6
        screw(spin((.6, 0, .046), a), spin((0, 0, 1), a), .003)
    k.stencil('KO', (.53, -.0465, .0), .02, k.STENCIL_WHITE)
    # The steel club's animations hold it at the origin, so put the middle of the handle there.
    k.refit(1, (.075, 0, 0))


def gyro_bat():
    """Long fights: an alloy bat with a spinning flywheel cage and a spool-up gauge."""
    k.begin('meleeWpnClubT4GyroBat', 'Gyro Bat', (.3, 0, 0), 1.12, 'Weapons', side_view=True)
    profile = [(.0, -.006), (.023, -.004), (.027, .004), (.023, .013), (.0145, .022), (.0145, .3), (.02, .38),
               (.03, .5), (.034, .58), (.0345, .9), (.031, .935), (.02, .95), (.0, .955)]
    bat = turned('Alloy bat', profile, ANODISED, (-.17, 0, 0), X, 24)
    k.faces_to(bat, TEAL, lambda c, n: c.z > .58 and c.z < .9)
    tape('Grip tape', (-.15, 0, 0), (.1, 0, 0), .0145, BLACK_TAPE, turns=8, seed=21)
    k.stencil('GYRO', (.58, -.0345, .0), .018, k.STENCIL_WHITE)
    # Flywheel: a drilled brass disc spinning on the bat, inside a guard cage
    x0 = .2
    for dx in (-.026, .026):
        turned('Bearing collar', [(.0, -.008), (.02, -.008), (.022, -.004), (.022, .004), (.02, .008), (.0, .008)],
               GUNMETAL, (x0 + dx, 0, 0), X, 20)
    wheel = turned('Flywheel', [(.0, -.006), (.056, -.006), (.06, -.003), (.06, .003), (.056, .006), (.0, .006)],
                   BRASS, (x0, 0, 0), X, 36)
    cut(wheel, *[('cyl', spin((x0 - .02, 0, .036), a), spin((x0 + .02, 0, .036), a), .011, 12)
                 for a in [math.tau * i / 6 for i in range(6)]])
    k.hoop('Flywheel rim', [(.058, -.01), (.068, -.01), (.068, .01), (.058, .01)], STEEL, (x0, 0, 0), 40,
           rot=(0, HALF, 0))
    for dx in (-.03, .03):
        torus('Guard hoop', (x0 + dx, 0, 0), X, .077, .0035, PARKERIZED, 36)
    for i in range(5):
        a = math.tau * i / 5 + .3
        cylinder('Guard bar', spin((x0 - .032, 0, .077), a), spin((x0 + .032, 0, .077), a), .0032, PARKERIZED, 8)
        cylinder('Guard spoke', spin((x0 + .03, 0, .022), a), spin((x0 + .03, 0, .075), a), .0028, PARKERIZED, 8)
    # Motor pack, spool-up gauge and lamps on the handle
    pack = box('Motor pack', (.115, 0, -.03), (.08, .03, .032), YELLOW, .005, seg=3)
    cut(pack, *[('box', (.09 + i * .014, 0, -.046), (.006, .04, .006)) for i in range(4)])
    dial((.135, -.0155, -.03), .0095)
    lamps([(.093, -.016, -.022), (.093, -.016, -.038), (.108, -.016, -.022)], 2)
    cable('Motor lead', [(.155, .01, -.03), (.175, .016, -.022), (.18, .014, -.01)], .0025, HOSE)
    for x in (.07, .16):
        zip_tie((x, 0, 0), X, .0147)


# ---------------------------------------------------------------- sledgehammers

def seismic_hammer():
    """Crowds: a compactor foot on a piston, with a shockwave coil and emitter studs."""
    k.begin('meleeWpnSledgeT4SeismicHammer', 'Seismic Hammer', (.33, 0, 0), 1.25, 'Weapons', side_view=True)
    tube('Fibreglass handle', (-.26, 0, 0), (.76, 0, 0), .017, .012, YELLOW, 20)
    ribbed_grip('Lower grip', (-.25, 0, 0), (-.06, 0, 0), .0195, GRIP, ribs=8)
    tape('Upper grip', (.3, 0, 0), (.46, 0, 0), .0175, CLOTH, turns=6, seed=31)
    pommel(-.26, .026, RUBBER)
    for x in (.12, .2):
        zip_tie((x, 0, 0), X, .017)
    cable('Power cable', [(.1, .02, 0), (.3, .028, .0), (.55, .024, .0), (.74, .03, .03), (.79, .045, .06)], .0045,
          HOSE)
    # Head socket and body
    hx = .82
    socket = box('Handle socket', (hx - .085, 0, -.01), (.07, .05, .06), GUNMETAL, .006, seg=3)
    cut(socket, ('cyl', (hx - .13, 0, 0), (hx - .05, 0, 0), .0175, 18))
    for z in (-.028, .008):
        bolt((hx - .085, -.026, z), (0, -1, 0), .0045)
    body = rings('Thumper body', [(.0, -.06), (.058, -.06), (.066, -.052), (.066, .062), (.058, .072), (.0, .072)],
                 YELLOW, (hx, 0, 0), 32)
    k.bevel(body, .004)
    cut(body, *[('box', k.spin((hx + .066, 0, .005), a, 'Z', (hx, 0, 0)), (.014, .012, .07), (0, 0, a))
                for a in [math.tau * (i + .5) / 10 for i in range(10)]])
    k.label((hx, -.0665, .042), .06, .016, 'SEISMIC')
    for i in range(4):
        box('Hazard chevron', (hx - .02 + i * .013, -.066, -.042), (.006, .0012, .014), HAZARD_BLACK, 0,
            rot=(0, .6, 0))
    # Shockwave coil round the body and emitter studs on the top
    k.helix('Shockwave coil', (hx, 0, -.03), .0685, .04, 6, .0028, COPPER)
    rings('Top cap', [(.0, .072), (.05, .072), (.052, .08), (.04, .088), (.0, .09)], GUNMETAL, (hx, 0, 0), 28)
    for i in range(6):
        a = math.tau * i / 6
        p = k.spin((hx + .036, 0, .086), a, 'Z', (hx, 0, 0))
        rings('Emitter stud', [(.0, 0), (.007, 0), (.008, .006), (.006, .012), (.0, .013)], COPPER, p, 12)
    rings('Indicator dome', [(.0, 0), (.014, 0), (.012, .008), (.0, .012)], CORE_GLASS, (hx, 0, .088), 16)
    # Piston, bellows and the ribbed foot
    cylinder('Piston rod', (hx, 0, -.06), (hx, 0, -.1), .022, CHROME, 20)
    bellows = [(.026, -.098 + i * .0045) for i in range(9)]
    rings('Rubber bellows', [(r if i % 2 == 0 else r + .006, z) for i, (r, z) in enumerate(bellows)], RUBBER,
          (hx, 0, 0), 24)
    foot = rings('Compactor foot', [(.0, -.135), (.096, -.135), (.102, -.129), (.102, -.115), (.09, -.106),
                                    (.0, -.104)], STEEL, (hx, 0, 0), 40)
    k.bevel(foot, .002)
    for i in range(8):
        a = math.tau * i / 8
        box('Foot rib', k.spin((hx + .062, 0, -.1), a, 'Z', (hx, 0, 0)), (.07, .008, .012), STEEL, .002,
            rot=(0, 0, a))
        bolt(k.spin((hx + .085, 0, -.105), a + .39, 'Z', (hx, 0, 0)), (0, 0, 1), .004)


def rocket_hammer():
    """Tough enemies: a heavy striking face driven by a rocket nozzle on the back."""
    k.begin('meleeWpnSledgeT4RocketHammer', 'Rocket Hammer', (.33, 0, 0), 1.25, 'Weapons', side_view=True)
    tube('Steel handle', (-.26, 0, 0), (.78, 0, 0), .018, .012, GUNMETAL, 20)
    tape('Cloth grip', (-.25, 0, 0), (-.05, 0, 0), .0185, TERRACOTTA, turns=8, seed=41)
    tape('Upper grip', (.32, 0, 0), (.46, 0, 0), .0185, DUCT_TAPE, turns=5, seed=42)
    pommel(-.26, .027)
    # Fuel canister along the handle
    cylinder('Fuel canister', (.5, -.04, 0), (.7, -.04, 0), .022, ORANGE, 22)
    turned('Canister cap', [(.0, 0), (.016, 0), (.016, .01), (.01, .016), (.0, .017)], BRASS, (.5, -.04, 0),
           (-1, 0, 0), 14)
    for x in (.53, .67):
        hose_clamp((x, -.02, 0), X, .041, STEEL)
    k.stencil('FUEL', (.6, -.062, .0), .016, k.STENCIL_BLACK)
    cable('Fuel line', [(.71, -.04, 0), (.75, -.045, -.02), (.79, -.035, -.04), (.82, -.02, -.05)], .0045, HOSE)
    # Head block: the striking face at +Z, the rocket nozzle at -Z
    hx = .84
    block = k.slab('Head block', [(hx - .065, -.045), (hx + .065, -.045), (hx + .065, .07), (hx - .065, .07)], .09,
                   STEEL, edge=.01, seg=3, round_corners=.014)
    cut(block, ('cyl', (hx - .1, 0, 0), (hx - .03, 0, 0), .0185, 18),
        *stadium(hx - .03, hx + .03, .03, .009, -.045, .01), *stadium(hx - .03, hx + .03, .03, .009, .045, .01),
        *[('box', (hx, -.045, -.03 + i * .012), (.1, .006, .004)) for i in range(2)])
    for x in (hx - .05, hx + .05):
        for z in (-.032, .056):
            bolt((x, -.046, z), (0, -1, 0), .0045)
    face = rings('Striking face', [(.0, .07), (.058, .07), (.062, .076), (.06, .09), (.054, .096), (.0, .098)],
                 ALLOY, (hx, 0, 0), 32)
    cut(face, *[('box', (hx, 0, .098), (.15, .004, .006), (0, 0, a)) for a in (.785, -.785, 0, HALF)])
    k.stencil('IMPACT ->', (hx, -.0465, .016), .0105, k.STENCIL_WHITE)
    decal = k.decal_stripes('Head hazard stripes', 'c8a020', '141414', .012)
    box('Hazard band', (hx, 0, -.043), (.132, .093, .012), decal, .003)
    # Rocket motor: a heat-blued bell with fins
    rings('Motor collar', [(.0, -.045), (.04, -.045), (.04, -.06), (.034, -.066), (.0, -.066)], GUNMETAL, (hx, 0, 0),
          28)
    rings('Rocket nozzle', [(.024, -.066), (.026, -.075), (.02, -.09), (.03, -.115), (.044, -.135), (.046, -.14),
                            (.04, -.14), (.028, -.12), (.0, -.105)], BLUED, (hx, 0, 0), 28)
    for i in range(4):
        a = math.tau * i / 4 + math.pi / 4
        box('Nozzle fin', k.spin((hx + .044, 0, -.09), a, 'Z', (hx, 0, 0)), (.026, .004, .05), PARKERIZED, .0012,
            rot=(0, 0, a))
    lamps([(hx - .045, -.0462, .046), (hx - .03, -.0462, .046)], 1)


# ---------------------------------------------------------------- spears

def rail_lance():
    """Corridors: a dart between two coil-wrapped rails, fed by a capacitor bank."""
    k.begin('meleeWpnSpearT4RailLance', 'Rail Lance', (.32, 0, 0), 1.9, 'Weapons', side_view=True)
    tube('Alloy shaft', (-.62, 0, 0), (.9, 0, 0), .015, .011, ANODISED, 20)
    ribbed_grip('Rear grip', (-.12, 0, 0), (.1, 0, 0), .018, GRIP, ribs=9)
    tape('Front grip', (.42, 0, 0), (.56, 0, 0), .0155, BLACK_TAPE, turns=6, seed=51)
    turned('Butt spike', [(.0, 0), (.017, 0), (.019, .012), (.012, .04), (.004, .07), (.0, .074)], STEEL,
           (-.62, 0, 0), (-1, 0, 0), 12)
    for x in (-.4, .25, .72):
        hose_clamp((x, 0, 0), X, .015, STEEL)
    # Capacitor bank under the front grip
    for i, z in enumerate((-.028, -.052)):
        cylinder('Capacitor', (.6, 0, z), (.82, 0, z), .012, ORANGE if i == 0 else BLUE, 18)
        turned('Capacitor terminal', [(.0, 0), (.006, 0), (.006, .008), (.0, .009)], BRASS, (.82, 0, z), X, 10)
    k.slab('Capacitor bracket', [(.64, .0), (.66, .0), (.66, -.066), (.64, -.066)], .032, PARKERIZED, edge=.002)
    k.slab('Capacitor bracket', [(.78, .0), (.8, .0), (.8, -.066), (.78, -.066)], .032, PARKERIZED, edge=.002)
    k.stencil('HV 900', (.71, -.0122, -.028), .011, k.STENCIL_BLACK)
    cable('Feed cable', [(.83, 0, -.028), (.86, -.01, -.035), (.89, -.012, -.022)], .0035, HOSE)
    # Rail mount and the rails
    mount = box('Rail mount', (.9, 0, 0), (.06, .046, .07), GUNMETAL, .007, seg=3)
    for z in (-.022, .022):
        bolt((.9, -.024, z), (0, -1, 0), .0045)
    for z in (-.021, .021):
        rail_bar = k.slab('Accelerator rail', [(.92, z - .007), (1.25, z - .007), (1.25, z + .007), (.92, z + .007)],
                          .016, BLUED, edge=.002)
        cut(rail_bar, *[s for i in range(4) for s in stadium(.96 + i * .07, .99 + i * .07, z, .003, depth=.05)])
    for z in (-.021, .021):
        box('Rail tip cap', (1.255, 0, z), (.022, .02, .018), ALLOY, .003)
    for i in range(9):
        torus('Coil turn', (.94 + i * .028, 0, 0), X, .034, .0045, COPPER, 28, 6)
    for x in (.935, 1.17):
        k.hoop('Coil retainer', [(.03, -.003), (.042, -.003), (.042, .003), (.03, .003)], CERAMIC, (x, 0, 0), 28,
               rot=(0, HALF, 0))
    turned('Penetrator dart', [(.0, 0), (.007, 0), (.009, .02), (.009, .28), (.005, .36), (.0, .4)], ALLOY,
           (.93, 0, 0), X, 12)
    line('Charge glow', [(.95, -.0, .0), (1.2, 0, .0)], .0025, CORE_GLASS)


def stasis_pike():
    """Kiting: a long pike with a stasis ring around the blade and a coolant flask."""
    k.begin('meleeWpnSpearT4StasisPike', 'Stasis Pike', (.4, 0, 0), 2.1, 'Weapons', side_view=True)
    tube('Steel shaft', (-.7, 0, 0), (1.02, 0, 0), .0155, .011, PARKERIZED, 20)
    for x0, x1 in ((-.62, -.3), (.36, .62)):
        cylinder('Ivory sleeve', (x0, 0, 0), (x1, 0, 0), .0175, IVORY, 20)
    ribbed_grip('Main grip', (-.12, 0, 0), (.1, 0, 0), .0185, GRIP, ribs=9)
    turned('Butt cap', [(.0, 0), (.018, 0), (.02, .015), (.016, .03), (.0, .034)], GUNMETAL, (-.7, 0, 0),
           (-1, 0, 0), 16)
    tape('Repair tape', (.2, 0, 0), (.26, 0, 0), .016, DUCT_TAPE, turns=3, seed=61)
    # Coolant flask and lines
    cylinder('Coolant flask', (.66, -.036, -.012), (.86, -.036, -.012), .02, IVORY, 22)
    cylinder('Flask window', (.72, -.036, -.012), (.8, -.036, -.012), .0205, STASIS_GLASS, 22, rim=0)
    for x in (.7, .82):
        k.hoop('Flask band', [(.0205, -.004), (.0225, -.004), (.0225, .004), (.0205, .004)], BLUE,
               (x, -.036, -.012), 22, rot=(0, HALF, 0))
    turned('Flask valve', [(.0, 0), (.008, 0), (.008, .01), (.012, .012), (.012, .016), (.0, .018)], BRASS,
           (.86, -.036, -.012), X, 12)
    k.stencil('-196 C', (.76, -.0565, -.012), .011, k.STENCIL_BLACK)
    cable('Coolant line', [(.88, -.036, -.012), (.92, -.04, -.0), (.96, -.03, .02), (1.0, -.02, .035)], .004, HOSE)
    # Socket, side lugs and the leaf blade
    turned('Blade socket', [(.0, 0), (.02, 0), (.024, .03), (.02, .09), (.014, .1), (.0, .1)], GUNMETAL,
           (.96, 0, 0), X, 20)
    for z in (-1, 1):
        k.slab('Side lug', [(1.0, z * .018), (1.04, z * .06), (1.055, z * .056), (1.03, z * .018)], .008, STEEL,
               edge=.0015)
    blade = slab('Leaf blade', [(1.04, -.014), (1.1, -.032), (1.25, -.02), (1.38, .0), (1.25, .02), (1.1, .032),
                                (1.04, .014)], .007, STEEL, edge=.002)
    cut(blade, *stadium(1.1, 1.24, .0, .0035, depth=.006, y=-.0045),
        *stadium(1.1, 1.24, .0, .0035, depth=.006, y=.0045))
    # The stasis ring, held out round the blade on two prongs
    for side in (-1, 1):
        sweep('Ring prong', [(1.06, 0, side * .02), (1.1, 0, side * .05), (1.15, 0, side * .058)],
              rect_section(.008, .006, .002), PARKERIZED)
    torus('Stasis ring housing', (1.16, 0, 0), X, .058, .008, GUNMETAL, 40, 8)
    torus('Stasis emitter', (1.16, 0, 0), X, .058, .0048, STASIS, 40, 8).location.x += .007
    for i in range(6):
        a = math.tau * i / 6
        box('Emitter node', spin((1.16, 0, .058), a), (.014, .012, .012), CERAMIC, .002, rot=(a, 0, 0))


# ---------------------------------------------------------------- knuckles

def gauntlet_shell(shell_mat, plate_mat, cuff_mat):
    """The shared gauntlet: an armoured shell over the whole fist, a striking plate and a
    short flared cuff. The fist punches along +X, with the back of the hand at +Z and the
    index finger at +Y. The origin is the middle of the knuckles; the wrist is at x -0.092.

    The cuff is short and wide because the hand bends up to 25 degrees at the wrist."""
    shell = slab('Fist shell', [(-.1, .05), (-.015, .05), (.034, .032), (.034, -.07), (.012, -.084), (-.1, -.084)],
                 .126, shell_mat, 0, edge=.006, seg=3, round_corners=.014)
    cut(shell, ('box', (-.046, 0, -.018), (.14, .108, .112)),
        ('box', (-.036, 0, -.08), (.088, .084, .04)),
        *[('box', (-.035 - i * .02, side * .063, -.02), (.009, .03, .05)) for i in range(3) for side in (-1, 1)])
    # The palm is open, because that's the side the wearer sees in first person. Two straps cross it.
    for x in (-.062, -.02):
        box('Palm strap', (x, 0, -.089), (.02, .1, .004), LEATHER, .0015)
        for side in (-1, 1):
            rivet((x, side * .046, -.091), (0, 0, -1), .004)
    box('Palm buckle', (-.02, -.018, -.092), (.026, .02, .004), STEEL, .0015)
    # Overlapping finger plates down the front of the shell, under the striking plate
    for z in (-.047, -.018, .011):
        box('Finger plate', (.038, 0, z), (.012, .118, .026), shell_mat, .003)
    plate = box('Striking plate', (.053, 0, -.018), (.022, .106, .074), plate_mat, .006, seg=3)
    cut(plate, *[('box', (.064, 0, z), (.008, .12, .005)) for z in (-.037, .001)])
    for y in (-.046, .046):
        for z in (-.047, .011):
            screw((.0642, y, z), (1, 0, 0), .003)
    # Knuckle guard: a raised ridge across the back of the hand
    slab('Knuckle guard', [(-.03, .046), (-.02, .06), (.0, .057), (.028, .038), (.024, .03), (-.03, .042)], .112,
         PARKERIZED, 0, edge=.003)
    # Flared cuff
    cuff = k.hoop('Wrist cuff', [(.053, .0), (.066, -.1), (.072, -.1), (.072, -.094), (.059, .0)], cuff_mat,
                  (-.088, 0, -.016), 36, rot=(0, HALF, 0))
    k.bevel(cuff, .001)
    for x, radius in ((-.094, .062), (-.186, .0725)):
        torus('Cuff rim', (x, 0, -.016), X, radius, .0045, PARKERIZED, 36)
    k.hoop('Cuff strap', [(.0655, -.011), (.0705, -.011), (.073, .011), (.068, .011)], LEATHER, (-.142, 0, -.016), 36,
           rot=(0, -HALF, 0))
    box('Strap buckle', (-.142, -.073, -.016), (.03, .006, .03), STEEL, .002)


def hydraulic_gauntlets():
    """One-on-one: hydraulic rams behind four steel striking studs, and a pump."""
    k.begin('meleeWpnKnucklesT4HydraulicGauntlets', 'Hydraulic Gauntlets', (-.06, 0, -.01), .4, 'Weapons',
            side_view=True)
    gauntlet_shell(YELLOW, GUNMETAL, GUNMETAL)
    for y in (-.036, -.012, .012, .036):
        turned('Striking stud', [(.0, 0), (.0105, 0), (.0115, .008), (.0095, .018), (.0, .02)], STEEL, (.063, y, -.018),
               X, 16)
    # A ram along each side, from the cuff to the striking plate
    for side in (-1, 1):
        y = side * .074
        cylinder('Ram cylinder', (-.15, y, .012), (-.04, y, .012), .011, BLUED, 16)
        cylinder('Ram rod', (-.04, y, .012), (.046, y, .012), .0055, CHROME, 12)
        cylinder('Ram gland', (-.046, y, .012), (-.034, y, .012), .0125, STEEL, 16)
        box('Ram clevis', (.05, side * .064, .012), (.016, .032, .016), STEEL, .002)
        box('Ram bracket', (-.11, side * .066, .012), (.02, .016, .03), PARKERIZED, .002)
    # Pump and pressure gauge on the back of the hand, with hoses to the rams
    pump = box('Pump block', (-.066, 0, .062), (.058, .06, .026), GUNMETAL, .005, seg=3)
    cut(pump, *[('box', (-.085 + i * .012, 0, .075), (.005, .04, .006)) for i in range(2)])
    dial((-.05, 0, .077), .012, (0, 0, 1))
    for side in (-1, 1):
        cable('Hydraulic hose', [(-.07, side * .028, .064), (-.085, side * .055, .066), (-.1, side * .074, .045),
                                 (-.1, side * .074, .02)], .0042, HOSE)
    k.refit(.92, (0, 0, 0))


def reactive_gauntlets():
    """Being surrounded: capacitor stack, charge meter, copper contacts and a ground strap."""
    k.begin('meleeWpnKnucklesT4ReactiveGauntlets', 'Reactive Gauntlets', (-.06, 0, -.02), .42, 'Weapons',
            side_view=True)
    gauntlet_shell(HAZARD_BLACK, COPPER, HAZARD_BLACK)
    for y in (-.034, 0, .034):
        turned('Contact dome', [(.0, 0), (.0145, 0), (.0145, .004), (.01, .012), (.0, .014)], COPPER, (.063, y, -.018),
               X, 16)
    # Pickup coil round the cuff
    for i in range(5):
        torus('Pickup coil', (-.101 - i * .0065, 0, -.016), X, .0635 + i * .0009, .003, COPPER, 36, 6)
    # Capacitor stack across the back of the hand
    for i in range(4):
        y = -.036 + i * .024
        cylinder('Capacitor disc', (-.075, y - .007, .066), (-.075, y + .007, .066), .016,
                 CERAMIC if i % 2 else BLUE, 20)
    cylinder('Stack rod', (-.075, -.052, .066), (-.075, .052, .066), .005, BRASS, 10)
    for side in (-1, 1):
        box('Stack mount', (-.075, side * .05, .057), (.016, .006, .03), PARKERIZED, .0015)
    # Charge meter: five glowing cells where the wearer can see them
    box('Meter housing', (-.04, 0, .058), (.024, .098, .012), GUNMETAL, .002)
    for i in range(5):
        box('Charge cell', (-.04, -.036 + i * .018, .0645), (.014, .012, .003), k.ARC if i < 3 else LAMP_OFF, .001)
    # Grounding strap: braided copper hanging from the cuff
    cable('Ground strap', [(-.178, -.03, -.08), (-.19, -.03, -.105), (-.17, -.02, -.125), (-.14, -.01, -.115)], .0035,
          COPPER)
    box('Ground clip', (-.136, -.01, -.114), (.016, .01, .008), BRASS, .002)
    k.refit(.92, (0, 0, 0))


# ---------------------------------------------------------------- batons

def arc_baton():
    """Crowd control: a battery body, ceramic insulator stack and a forked arc head."""
    k.begin('meleeWpnBatonT4ArcBaton', 'Arc Baton', (.17, 0, 0), .8, 'Weapons', side_view=True)
    ribbed_grip('Grip', (-.17, 0, 0), (.07, 0, 0), .0175, GRIP, ribs=10)
    pommel(-.17, .022, RUBBER)
    rings('Lanyard loop', [(.005, -.002), (.009, -.002), (.009, .002), (.005, .002)], STEEL, (-.205, 0, 0), 12,
          rot=(HALF, 0, 0))
    turned('Hand guard', [(.0, 0), (.03, 0), (.032, .004), (.03, .008), (.0, .008)], RUBBER, (.07, 0, 0), X, 24)
    body = turned('Battery body', [(.0, 0), (.022, 0), (.026, .01), (.026, .2), (.022, .23), (.0, .23)], ORANGE,
                  (.078, 0, 0), X, 24)
    cut(body, ('box', (.17, -.026, 0), (.1, .012, .026)))
    box('Cell window', (.17, -.0205, 0), (.096, .004, .022), CORE_DIM, .002)
    for x in (.124, .216):
        screw((x, -.0255, 0), (0, -1, 0), .0026)
    for x in (.1, .27):
        k.hoop('Body band', [(.0255, -.004), (.0275, -.004), (.0275, .004), (.0255, .004)], PARKERIZED, (x, 0, 0), 24,
               rot=(0, HALF, 0))
    box('Charge button', (.06, 0, .021), (.02, .014, .008), LAMP_RED, .002)
    k.stencil('ARC', (.245, -.0262, .0), .014, k.STENCIL_BLACK)
    # Insulator stack and forked electrodes
    for i in range(4):
        turned('Insulator disc', [(.0, 0), (.02 - i * .0015, 0), (.021 - i * .0015, .004), (.016, .008), (.0, .008)],
               CERAMIC, (.308 + i * .009, 0, 0), X, 20)
    turned('Electrode base', [(.0, 0), (.014, 0), (.014, .02), (.0, .02)], BRASS, (.344, 0, 0), X, 16)
    for z in (-1, 1):
        sweep('Electrode prong', [(.36, 0, z * .006), (.39, 0, z * .022), (.46, 0, z * .024), (.48, 0, z * .016)],
              rect_section(.008, .005, .0018), STEEL)
        turned('Prong tip', [(.0, 0), (.005, 0), (.004, .006), (.0, .008)], COPPER, (.48, 0, z * .016), X, 10)
    k.helix('Centre coil', (.42, 0, 0), .007, .07, 9, .0012, COPPER, axis=X)
    line('Arc', [(.484, 0, .014), (.488, -.002, .006), (.483, .001, .001), (.49, -.001, -.006), (.484, 0, -.014)],
         .0012, ARC)
    # The stun baton's animations hold it at the origin, so put the middle of the grip there.
    k.refit(1, (.065, 0, 0))


def overload_rod():
    """Elites: five capacitor rings with hit lamps, and a weighted strike head."""
    k.begin('meleeWpnBatonT4OverloadRod', 'Overload Rod', (.18, 0, 0), .8, 'Weapons', side_view=True)
    ribbed_grip('Grip', (-.17, 0, 0), (.06, 0, 0), .0175, LEATHER, ribs=10)
    pommel(-.17, .022)
    turned('Grip ferrule', [(.0, 0), (.022, 0), (.024, .006), (.024, .02), (.0, .02)], BRASS, (.06, 0, 0), X, 20)
    cylinder('Rod core', (.08, 0, 0), (.48, 0, 0), .016, OXBLOOD, 20)
    # Five capacitor rings, three lit
    for i in range(5):
        x = .11 + i * .068
        turned('Capacitor ring', [(.0, 0), (.026, 0), (.028, .004), (.028, .03), (.026, .034), (.0, .034)],
               IVORY, (x, 0, 0), X, 24)
        k.hoop('Ring contact', [(.0265, -.002), (.0285, -.002), (.0285, .002), (.0265, .002)], COPPER,
               (x + .017, 0, 0), 24, rot=(0, HALF, 0))
        lamps([(x + .017, -.028, .0)], 1 if i < 3 else 0, (0, -1, 0), .005)
        lamps([(x + .017, .0, .028)], 1 if i < 3 else 0, (0, 0, 1), .005)
    for i in range(1, 6):
        k.stencil(str(i), (.11 + (i - 1) * .068 + .006, -.0285, .0), .009, k.STENCIL_BLACK)
    line('Bus bar', [(.1, .02, -.012), (.46, .02, -.012)], .0025, BRASS)
    # Weighted head with a copper strike cap
    head = turned('Head', [(.0, 0), (.022, 0), (.032, .015), (.036, .05), (.034, .065), (.026, .072), (.0, .074)],
                  STEEL, (.46, 0, 0), X, 24)
    cut(head, *[('box', spin((.5, 0, .036), a), (.03, .008, .012), (a, 0, 0)) for a in [math.tau * i / 6 for i in range(6)]])
    turned('Strike cap', [(.0, 0), (.02, 0), (.022, .004), (.016, .012), (.0, .014)], COPPER, (.534, 0, 0), X, 20)
    cable('Feed lead', [(.07, .0, -.022), (.05, .0, -.035), (.0, .0, -.032), (-.04, .0, -.021)], .003, HOSE)
    # The stun baton's animations hold it at the origin, so put the middle of the grip there.
    k.refit(1, (.065, 0, 0))


def build_all():
    skullbreaker()
    gyro_bat()
    seismic_hammer()
    rocket_hammer()
    rail_lance()
    stasis_pike()
    hydraulic_gauntlets()
    reactive_gauntlets()
    arc_baton()
    overload_rod()
