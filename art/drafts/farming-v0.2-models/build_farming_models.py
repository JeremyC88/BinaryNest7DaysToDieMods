"""Build the v0.2 farming model drafts and render their growth lineups."""

import json
import math
import random
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector


HERE = Path(__file__).resolve().parent
OUTPUT = Path(sys.argv[sys.argv.index('--') + 1]).resolve() if '--' in sys.argv else HERE
OUTPUT.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version = 0
UP = Vector((0, 0, 1))
TAU = math.tau


def rgb(value):
    channels = (int(value[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return tuple(c / 12.92 if c < .04045 else ((c + .055) / 1.055) ** 2.4 for c in channels) + (1,)


def surface(name, palette, scale, rough=.7, grain=(1, 1, 1), relief=.003):
    material = bpy.data.materials.new(name)
    material.diffuse_color = rgb(palette[1])
    material.use_nodes = True
    nodes = material.node_tree.nodes
    link = material.node_tree.links.new
    shader = nodes.get('Principled BSDF')
    shader.inputs['Roughness'].default_value = rough
    coords = nodes.new('ShaderNodeTexCoord')
    stretch = nodes.new('ShaderNodeVectorMath')
    stretch.operation = 'MULTIPLY'
    stretch.inputs[1].default_value = grain
    link(coords.outputs['Object'], stretch.inputs[0])
    texture = nodes.new('ShaderNodeTexNoise')
    texture.inputs['Scale'].default_value = scale
    texture.inputs['Detail'].default_value = 4
    link(stretch.outputs['Vector'], texture.inputs['Vector'])
    colors = nodes.new('ShaderNodeValToRGB')
    for (stop, shade) in zip((colors.color_ramp.elements[0], colors.color_ramp.elements.new(.51),
                              colors.color_ramp.elements[-1]), palette):
        stop.color = rgb(shade)
    colors.color_ramp.elements[0].position = .22
    colors.color_ramp.elements[-1].position = .76
    link(texture.outputs['Fac'], colors.inputs['Fac'])
    link(colors.outputs['Color'], shader.inputs['Base Color'])
    if relief:
        detail = nodes.new('ShaderNodeTexNoise')
        detail.inputs['Scale'].default_value = scale * 5
        detail.inputs['Detail'].default_value = 3
        link(stretch.outputs['Vector'], detail.inputs['Vector'])
        bump = nodes.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value = .27
        bump.inputs['Distance'].default_value = relief
        link(detail.outputs['Fac'], bump.inputs['Height'])
        link(bump.outputs['Normal'], shader.inputs['Normal'])
    return material


def leaf_texture(name, base, shade, profile, serration=0, compound=False):
    """Paint an RGBA silhouette and veins for a bent leaf card."""
    size = 256
    u, v = np.meshgrid(np.linspace(0, 1, size), np.linspace(-1, 1, size))
    t = np.clip((u - .025) / .95, 0, 1)
    midrib = np.abs(v - .020 * np.sin(t * math.pi))
    if compound:
        mask = -np.ones_like(u)
        for side in (-1, 1):
            for start, length, breadth in [(.15,.75,.080),(.31,.91,.095),(.49,.81,.088),(.65,.61,.062)]:
                delta_u, delta_v = u-start, v*side
                along = (delta_u*.236 + delta_v*.972)/length
                across = delta_u*.972 - delta_v*.236
                taper = np.sin(np.clip(along,0,1)*math.pi)**.78
                edge = (breadth*taper*(1+.14*np.sin(along*62))-np.abs(across))*85
                edge = np.where((along>-.011)&(along<1), edge, -1)
                mask = np.maximum(mask, edge)
        terminal = (1-((u-.844)/.13)**2-(v/.31)**2 + .09*np.sin(v*35))*7
        mask = np.maximum(mask, terminal)
        alpha = np.clip(np.maximum(mask, (.017-midrib)*110) + .4, 0, 1)
        alpha *= (u > .025) & (u < .984)
    else:
        width = np.sin(math.pi*t)**profile * (1.04 - .32*t)
        width *= 1 + serration*(.55*np.sin(t*88) + .45*np.sin(t*163))
        width += .011*np.sin(t*12)
        alpha = np.clip((width-midrib)*92 + .45, 0, 1) * (u > .026) * (u < .974)
    veins = np.exp(-midrib*67)
    side_veins = np.exp(-np.abs(np.sin((t - midrib*.17 + .012*np.sin(v*8))*math.pi*10))*19)
    side_veins *= .23*np.clip(1-midrib, 0, 1)
    mottling = .12*np.sin(u*77+v*9)*np.sin(v*39-u*23) + .07*np.sin(u*241+v*47)*np.cos(v*64)
    value = np.clip(.52 + mottling - .16*midrib + .43*veins + side_veins + .12*t, 0, 1)
    dark, light = np.array(rgb(shade)[:3]), np.array(rgb(base)[:3])
    linear = dark + (light-dark)*value[:, :, None]
    # Blender's generated-image pixel buffer takes scene-linear values.
    return cutout_material(name, base, np.dstack((np.clip(linear*1.40,0,1), alpha)))


def cutout_material(name, base, rgba):
    data = rgba.astype(np.float32)
    size = data.shape[0]
    image = bpy.data.images.new(name+' foliage', width=size, height=size, alpha=True)
    image.pixels.foreach_set(data.ravel())
    image.pack()
    material = bpy.data.materials.new(name+' cutout')
    material.diffuse_color = rgb(base)
    material.use_nodes = True
    tree = material.node_tree
    shader = tree.nodes.get('Principled BSDF')
    shader.inputs['Roughness'].default_value = .69
    shader.inputs['Specular IOR Level'].default_value = .26
    shader.inputs['Subsurface Weight'].default_value = .04
    texture = tree.nodes.new('ShaderNodeTexImage')
    texture.image = image
    texture.extension = 'CLIP'
    tree.links.new(texture.outputs['Color'], shader.inputs['Base Color'])
    tree.links.new(texture.outputs['Alpha'], shader.inputs['Alpha'])
    return material


def spray_texture(name, base, shade, seed, leaf_length, leaf_ratio, tip=None):
    """Paint a whole leafy twig, so one card carries dozens of leaves."""
    size = 512
    rng = random.Random(seed)
    x, v = np.meshgrid(np.linspace(0, 1, size), np.linspace(-1, 1, size))
    y = v*.40   # Cards are 0.8 times as wide as they are long.
    color, alpha = np.zeros((size, size, 3)), np.zeros((size, size))
    color[:] = rgb(shade)[:3]
    axes = [(.02,0,0,.88), (.20,0,.72,.36), (.30,0,-.70,.38), (.46,0,.66,.34), (.56,0,-.62,.32)]
    leaves = []
    for ax, ay, angle, length in axes:
        dx, dy = x-ax, y-ay
        forward = dx*math.cos(angle)+dy*math.sin(angle)
        across = np.abs(-dx*math.sin(angle)+dy*math.cos(angle))
        twig = (across < .006*(1-.5*forward/length)) & (forward > 0) & (forward < length)
        color[twig] = rgb('4a3d2c')[:3]
        alpha[twig] = 1
        count = max(5, round(length/leaf_length*3.2))
        for i in range(count):
            t = length*(.20+.80*i/(count-1))
            turn = 0 if i == count-1 else (-1)**i*rng.uniform(.55,1.15)
            leaves.append((ax+t*math.cos(angle), ay+t*math.sin(angle), angle+turn))
    rng.shuffle(leaves)
    for lx, ly, angle in leaves:
        length = leaf_length*rng.uniform(.78,1.12)
        dx, dy = x-lx, y-ly
        t = (dx*math.cos(angle)+dy*math.sin(angle))/length
        across = (-dx*math.sin(angle)+dy*math.cos(angle))/(length*leaf_ratio*.5)
        width = np.sin(math.pi*np.clip(t,0,1))**.68*(1.06-.28*np.clip(t,0,1))
        inside = (np.abs(across) < width) & (t > 0) & (t < 1)
        light = tip if tip and rng.random() < .28 else base
        value = rng.uniform(.18,.80)+.22*np.exp(-np.abs(across)*14)
        value = value+.10*np.cos((t-np.abs(across)*.15)*50)-.18*(across > 0)-.25*(np.abs(across) > width-.10)
        value = np.clip(value,0,1)[:, :, None]
        leaf = np.array(rgb(shade)[:3])*(1-value)+np.array(rgb(light)[:3])*value
        color[inside] = leaf[inside]
        alpha[inside] = 1
    alpha[[0,-1], :] = 0
    alpha[:, [0,-1]] = 0
    return cutout_material(name, base, np.dstack((np.clip(color*1.25,0,1), alpha)))


def frond_texture(name, base, shade, leaflets=30):
    """Paint a whole palm frond: a central rib with narrow leaflets."""
    size = 512
    u, v = np.meshgrid(np.linspace(0, 1, size), np.linspace(-1, 1, size))
    side = np.abs(v)
    position = (u-.11*side)*leaflets+.5*(v > 0)
    index = np.floor(position)
    vary = np.sin(index*12.9+7*(v > 0))
    reach = np.sin(math.pi*np.clip(.10+.86*u,0,1))**.55*(.90+.09*vary)
    blade = np.abs(position-index-.5) < .40*np.clip(1-side/np.maximum(reach,.01),0,1)**.45
    blade &= (side < reach) & (u > .09+.11*side) & (u < .985)
    rib = (side < .030*(1-.7*u)) & (u < .96)
    value = np.clip(.45+.22*vary+.20*side-.5*np.abs(position-index-.5),0,1)
    value = np.where(rib,1,value)[:, :, None]
    color = np.array(rgb(shade)[:3])*(1-value)+np.array(rgb(base)[:3])*value
    return cutout_material(name, base, np.dstack((np.clip(color*1.3,0,1), (blade | rib).astype(float))))


TOMATO_LEAF = leaf_texture('Tomato compound leaf', '889251', '344522', .7, compound=True)
COTYLEDON = leaf_texture('Cotyledon', 'a4a967', '40582b', .58)
APPLE_LEAF = leaf_texture('Apple leaf', '849357', '304624', .65, .085)
APPLE_SPRAY = spray_texture('Apple leaf spray', '93a45c', '3b5230', 41, .150, .62)
APPLE_SPRAY_SHADE = spray_texture('Apple shaded leaf spray', '7d8e50', '31482a', 58, .145, .60)
COCOA_SPRAY = spray_texture('Cocoa leaf spray', '76954f', '33502f', 73, .240, .42)
COCOA_SPRAY_BRONZE = spray_texture('Cocoa bronze leaf spray', '6d8a4a', '304a2c', 91, .230, .42, '95694a')
PALM_FROND = frond_texture('Coconut palm frond', '7c8b4e', '33472a')
COCOA_LEAF = leaf_texture('Cocoa long glossy leaf', '65834a', '263c28', .77)
BRONZE_LEAF = leaf_texture('Cocoa bronze flush', 'af7854', '51412a', .82)
PALM_LEAF = leaf_texture('Coconut palm blade', '829154', '364a29', 1.1)
SUN_LEAF = leaf_texture('Sunflower rough leaf', '8b9a55', '384a28', .54, .095)
FLAX_LEAF = leaf_texture('Flax narrow leaf', '77956f', '2b4b36', 1.0)
SESAME_LEAF = leaf_texture('Sesame leaf', '87965b', '354b2a', .70, .04)
GREEN_STEM = surface('Green stems', ('405133','657348','84915e'), 36, .68, (2,2,.55), .0009)
BARK = surface('Fissured orchard bark', ('352c24','62533f','8a7862'), 19, .90, (4,4,.38), .007)
COCOA_BARK = surface('Fine grey cacao bark', ('3b352c','665c4c','8f826d'), 23, .86, (3,3,.6), .006)
PALM_TRUNK = surface('Weathered palm trunk', ('3a3328','62574a','8a7e69'), 27, .90, (2,2,2), .006)
HUSK = surface('Fibrous brown coconut husk', ('674d31','936d44','b59365'), 36, .78, (3,3,.7), .004)
GREEN_HUSK = surface('Green coconut husk', ('5d5c35','82864a','a29c62'), 29, .65, (3,3,.65), .002)
TOMATO_RED = surface('Mottled ripe tomato', ('812e23','a93b29','cb5340'), 22, .44, relief=.0008)
TOMATO_TURN = surface('Turning tomato', ('7f492c','a87446','c4985a'), 21, .52, relief=.0007)
TOMATO_GREEN = surface('Green tomato', ('5f6630','818343','a2a160'), 22, .49, relief=.0006)
APPLE_RED = surface('Ripe striped apple', ('702e29','9b4336','bb7250'), 39, .44, (2,2,.55), relief=.00075)
APPLE_BLUSH = surface('Russet blush apple', ('794a2d','aa864e','c1a467'), 35, .5, (2,2,.66), relief=.0009)
POD_OCHRE = surface('Ribbed golden cocoa pod', ('86512e','b47738','cb9b55'), 22, .6, (2,2,.6), .002)
POD_RED = surface('Ribbed russet cocoa pod', ('6f3a32','9b4a36','bd7044'), 22, .57, (2,2,.6), .002)
SEED_POD = surface('Green sesame capsule', ('666e41','879050','a4ab6b'), 40, .66, (2,2,.6), .001)
DRY_POD = surface('Dry seed capsule', ('635438','8c7651','ad9160'), 38, .79, relief=.001)
PETAL_YELLOW = surface('Weathered yellow petals', ('b77522','d9a02d','eab946'), 52, .75, relief=.0005)
PETAL_BLUE = surface('Muted flax petals', ('47578e','727fb3','a2abcf'), 67, .72, relief=.0004)
PETAL_PALE = surface('Pale sesame tube', ('a99a9b','c9b8b7','e3d6cb'), 70, .74, relief=.0005)
FLOWER_CENTER = surface('Mature sunflower seed disc', ('392a1e','634831','896643'), 64, .85, relief=.002)
POLLEN = surface('Pollen and anthers', ('937237','b98f3e','d4b156'), 64, .76, relief=.001)


def radial(angle, radius=1, z=0):
    return Vector((radius*math.cos(angle), radius*math.sin(angle), z))


def frame(vector):
    along = Vector(vector).normalized()
    side = along.cross(UP)
    if side.length < .02:
        side = along.cross(Vector((0, 1, 0)))
    side.normalize()
    return along, side, side.cross(along).normalized()


class Plant:
    def __init__(self, lod):
        self.lod = lod
        self.verts, self.faces, self.face_material, self.uvs, self.smooth = [], [], [], [], []
        self.materials = []
        self.card_index = 0

    def add(self, verts, faces, material, uvs=None, smooth=False):
        start = len(self.verts)
        self.verts.extend(verts)
        self.faces.extend(tuple(start+i for i in face) for face in faces)
        if material not in self.materials:
            self.materials.append(material)
        self.face_material.extend([self.materials.index(material)]*len(faces))
        self.smooth.extend([smooth]*len(faces))
        self.uvs.extend([uvs[i] if uvs else (.5,.5) for face in faces for i in face])

    def tube(self, points, radii, material, sides=7, rough=0):
        points = [Vector(point) for point in points]
        sides = max(3, sides - self.lod*2)
        verts = []
        right = None
        for j, (point, radius) in enumerate(zip(points, radii)):
            tangent = (points[min(j+1, len(points)-1)]-points[max(j-1, 0)]).normalized()
            # Carry each ring's direction up from the one below. Working it out
            # separately per ring spins near-vertical tubes and pinches them.
            right = frame(tangent)[1] if right is None else (right-tangent*right.dot(tangent)).normalized()
            back = right.cross(tangent)
            for i in range(sides):
                a = TAU*i/sides+.19
                r = radius*(1+rough*(math.sin(a*3+j*.5)+.6*math.sin(a*5-j*.8)))
                verts.append(point+r*(math.cos(a)*right+math.sin(a)*back))
        faces = []
        for row in range(len(points)-1):
            for i in range(sides):
                a, b = row*sides+i, row*sides+(i+1)%sides
                faces.append((a,a+sides,b+sides,b))
        faces.extend([tuple(range(sides)), tuple(reversed(range(len(verts)-sides,len(verts))))])
        self.add(verts, faces, material, smooth=True)

    def leaf(self, at, heading, length, width, material, arch=0, droop=0, roll=0, key=False):
        self.card_index += 1
        if not key and (self.card_index*47 % 101) > (100, 67, 35)[self.lod]:
            return
        direction, side, normal = frame(heading)
        side = side*math.cos(roll)+normal*math.sin(roll)
        normal = side.cross(direction).normalized()
        rows = (3,2,1)[self.lod]
        columns = (-1,0,1) if self.lod == 0 else (-1,1)
        verts, uvs = [], []
        for row in range(rows+1):
            t = row/rows
            middle = Vector(at)+direction*length*t+UP*(arch*math.sin(math.pi*t)-droop*t*t)
            for column in columns:
                verts.append(middle + side*(width*column/2) - normal*(abs(column)*math.sin(math.pi*t)*width*.09))
                uvs.append((t,(column+1)/2))
        faces = []
        for row in range(rows):
            n = len(columns)
            for col in range(n-1):
                a = row*n+col
                faces.append((a,a+1,a+n+1,a+n))
        self.add(verts, faces, material, uvs, smooth=True)

    def spray(self, at, heading, length, material, roll=0):
        """Crossed cards of a leafy twig. Lower LODs use fewer, larger cards."""
        cards, rows, scale = ((3,2,1), (2,1,1.12), (1,1,1.40))[self.lod]
        direction, side, normal = frame(heading)
        length *= scale
        for card in range(cards):
            a = roll+card*math.pi/cards
            across = side*math.cos(a)+normal*math.sin(a)
            verts, uvs = [], []
            for row in range(rows+1):
                t = row/rows
                middle = Vector(at)+direction*length*t-UP*length*.16*t*t
                for column in (-1,1):
                    verts.append(middle+across*(length*.40*column))
                    uvs.append((t,(column+1)/2))
            self.add(verts,[(r*2,r*2+1,r*2+3,r*2+2) for r in range(rows)],material,uvs,smooth=True)

    def frond(self, path, width, material):
        """A palm frond along a curve, folded down either side of its rib."""
        verts, uvs = [], []
        for row, point in enumerate(path):
            tangent = path[min(row+1,len(path)-1)]-path[max(row-1,0)]
            _, side, normal = frame(tangent)
            for column in (-1,0,1):
                verts.append(point+side*(width*.5*column)-normal*(width*.22*abs(column)))
                uvs.append((row/(len(path)-1),(column+1)/2))
        faces = [(r*3+c,r*3+c+1,r*3+c+4,r*3+c+3) for r in range(len(path)-1) for c in (0,1)]
        self.add(verts,faces,material,uvs,smooth=True)

    def fruit(self, center, axis, width, height, material, shape='round', lobes=0, rotation=0):
        direction, right, back = frame(axis)
        sides = (12,8,6)[self.lod] if not lobes else (20,12,8)[self.lod]
        size = max(width, height)
        if size < .040:
            sides = (6,5,4)[self.lod]
        elif size < .085:
            sides = min(sides, (10,7,5)[self.lod])
        if shape == 'pod':
            profile = [(-.5,.10),(-.41,.55),(-.22,.92),(.02,1),(.25,.85),(.41,.52),(.5,.10)]
        elif shape == 'apple':
            profile = [(-.5,.13),(-.45,.55),(-.25,.87),(.01,1),(.28,.94),(.47,.61),(.44,.14)]
        elif shape == 'capsule':
            profile = [(-.5,.21),(-.40,.70),(-.21,.94),(.13,1),(.36,.67),(.5,.10)]
        else:
            profile = [(-.5,.10),(-.42,.49),(-.26,.83),(0,1),(.27,.84),(.45,.49),(.5,.10)]
        if self.lod == 2 or size < .040:
            profile = [profile[index] for index in (0, 2, 3, len(profile)-1)]
        elif size < .085:
            profile = [profile[index] for index in (0, 1, 3, len(profile)-2, len(profile)-1)]
        verts = []
        for z, radius in profile:
            for i in range(sides):
                a = TAU*i/sides+rotation
                r = width*.5*radius*(1 + (.10 if shape=='pod' else .045)*math.cos(a*lobes) if lobes else 1)
                verts.append(Vector(center)+direction*(z*height)+r*(math.cos(a)*right+math.sin(a)*back))
        faces = []
        for row in range(len(profile)-1):
            for i in range(sides):
                a, b = row*sides+i, row*sides+(i+1)%sides
                faces.append((a,a+sides,b+sides,b))
        faces.extend([tuple(range(sides)), tuple(reversed(range(len(verts)-sides,len(verts))))])
        self.add(verts, faces, material, smooth=True)

    def flower(self, at, facing, radius, petals, material, center, ray_width=.28, tube=False):
        direction, right, back = frame(facing)
        if self.lod == 2:
            petals = min(petals, 9)
        center_size = .42 if petals >= 12 else .23
        self.fruit(at, direction, radius*2*center_size, radius*.38, center)
        for i in range(petals):
            a = TAU*i/petals+.18
            length = radius*(.93 + .10*math.sin(a*7+.4))
            outward = right*math.cos(a)+back*math.sin(a)
            across = direction.cross(outward)
            at0 = Vector(at)+outward*(radius*center_size*.52)
            lifted = direction*(radius*.40 if tube else radius*.10)
            tip = at0+outward*length*(1-center_size*.30)+lifted
            wide = radius*ray_width
            verts = [at0,at0+outward*length*.47-across*wide*.86+lifted*.6,
                     tip-across*wide*.54,tip+outward*radius*.035,tip+across*wide*.54,
                     at0+outward*length*.47+across*wide*.86+lifted*.6,
                     at0+outward*length*.53+lifted*.20]
            self.add(verts,[(j,(j+1)%6,6) for j in range(6)],material,smooth=True)

    def object(self, name, collection):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(self.verts, [], self.faces)
        mesh.update()
        for material in self.materials:
            mesh.materials.append(material)
        for polygon, material, smooth in zip(mesh.polygons,self.face_material,self.smooth):
            polygon.material_index = material
            polygon.use_smooth = smooth
        uv_map = mesh.uv_layers.new(name='UVMap')
        uv_map.data.foreach_set('uv', np.array(self.uvs,dtype=np.float32).ravel())
        obj = bpy.data.objects.new(name, mesh)
        collection.objects.link(obj)
        mesh.calc_loop_triangles()
        obj['Triangles'] = len(mesh.loop_triangles)
        return obj


def tomato(plant, stage):
    rng = random.Random(67)
    height = (.157,.410,.716)[stage]
    nodes = [Vector((.012*math.sin(j),.010*math.sin(j*2),height*j/5)) for j in range(6)]
    plant.tube(nodes, [(.0033+stage*.003)*(1-j*.133) for j in range(6)], GREEN_STEM)
    if stage == 0:
        for a in (.28,3.32):
            plant.leaf(nodes[2],radial(a,1,.18),.077,.029,COTYLEDON,.005,.003,key=True)
        for a in (1.63,4.37):
            plant.leaf(nodes[4],radial(a,1,.32),.091,.059,TOMATO_LEAF,.014,.006,key=True)
        return
    for i in range(11 if stage==1 else 17):
        a = i*2.396+rng.uniform(-.36,.34)
        k = i%5+1
        origin = nodes[k]
        size = rng.uniform(.156,.237) if stage==1 else rng.uniform(.202,.313)
        fall = .04 if k < 4 else .008
        leaf_dir = radial(a,1,rng.uniform(-.30,.29)+(.08 if k==5 else 0))
        plant.leaf(origin,leaf_dir,size,size*rng.uniform(.54,.69),TOMATO_LEAF,.04,fall,rng.uniform(-.44,.33),i<5)
        if stage==2 and i%4==0 and k>1:
            branch = origin+radial(a,.14,.025)
            plant.tube([origin,branch],[.005,.0018],GREEN_STEM,5)
            plant.leaf(branch,radial(a+.70,1,.29),.143,.086,TOMATO_LEAF,.026,.011)
    for j in range(3 if stage==1 else 7):
        a=j*2.38+.73
        origin=nodes[2+j%3]
        reach=rng.uniform(.095,.137) if stage==1 else rng.uniform(.138,.210)
        tip=origin+radial(a,reach,rng.uniform(.040,.095))
        elbow=origin.lerp(tip,.58)-UP*.023
        plant.tube([origin,elbow,tip],[.0048,.0036,.0014],GREEN_STEM,6)
        for slot in range(3 if stage==1 else 5):
            q=elbow.lerp(tip,slot/4)
            size=(.136 if stage==1 else .184)*rng.uniform(.82,1.10)
            direction=radial(a+(-1)**slot*(.43+slot*.21),1,rng.uniform(-.16,.29))
            plant.leaf(q,direction,size,size*.68,TOMATO_LEAF,.027,.020,rng.uniform(-.31,.32),key=slot==1)
    for angle,z in [(-1.46,.83),(.71,.72),(-2.57,.69)]:
        origin = Vector((0,0,height*z))
        tip = origin+radial(angle,.13 if stage==1 else .19,-.038)
        plant.tube([origin,(origin+tip)*.5+UP*.02,tip],[.0035,.0025,.0013],GREEN_STEM,5)
        for i in range(2 if stage==1 else 1):
            plant.flower(tip+radial(angle+i*1.5,.027,.008),radial(angle+i,.7,.55),.013,5,PETAL_YELLOW,POLLEN)
    if stage == 2:
        for angle,z,reach,n in [(-1.23,.61,.263,3),(-2.74,.48,.248,2),(.36,.67,.22,2),(2.07,.39,.23,2)]:
            origin = Vector((0,0,height*z))
            hub = origin+radial(angle,reach,.020)
            plant.tube([origin,hub],[.004,.0028],GREEN_STEM,5)
            for i in range(n):
                center = hub + radial(angle+(i-1)*1.55, .050 if i else .028,-.060-.012*i)
                plant.tube([hub,center+UP*.031],[.0023,.0013],GREEN_STEM,4)
                size = rng.uniform(.071,.096)
                material = TOMATO_RED if angle < 1 and i != 2 else (TOMATO_TURN if i%2==0 else TOMATO_GREEN)
                plant.fruit(center,UP,size,size*.75,material,lobes=5)
                for s in range(4):
                    plant.leaf(center+UP*(size*.33),radial(s*TAU/4,.99,-.06),.021,.009,COTYLEDON,key=s==0)


def curve(points, steps):
    """Smooth a short list of points into a Catmull-Rom curve."""
    points = [Vector(p) for p in points]
    padded = [points[0]*2-points[1], *points, points[-1]*2-points[-2]]
    result = []
    for a, b, c, d in zip(padded, padded[1:], padded[2:], padded[3:]):
        for step in range(steps):
            t = step/steps
            result.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t*t*t))
    return result+[points[-1]]


def along(path, t):
    position = min(max(t, 0), .9999)*(len(path)-1)
    index = int(position)
    return path[index].lerp(path[index+1], position-index)


def at_height(path, z):
    """The point where an upright path reaches height z."""
    for low, high in zip(path, path[1:]):
        if low.z <= z <= high.z:
            return low.lerp(high, (z-low.z)/max(high.z-low.z, 1e-6))
    return path[-1].copy()


def orchard_sapling(plant, species):
    apple = species == 'apple'
    rng = random.Random(334 if apple else 987)
    height = 1.02 if apple else .94
    stem = curve([(0,0,-.06),(.012,.006,height*.3),(-.012,.018,height*.65),(.015,.012,height)], 3)
    plant.tube(stem,[.018*(1-.8*i/(len(stem)-1)) for i in range(len(stem))],BARK if apple else COCOA_BARK,7)
    count = 17 if apple else 13
    for i in range(count):
        t = .34+.64*i/(count-1)
        a = i*2.4+rng.uniform(-.25,.25)
        at = along(stem,t)
        end = at+radial(a,rng.uniform(.05,.14)*(1.25-t),rng.uniform(.03,.07))
        plant.tube([at,end],[.005,.002],GREEN_STEM,4)
        length = (.15 if apple else .25)*rng.uniform(.8,1.15)
        material = APPLE_LEAF if apple else (BRONZE_LEAF if t > .85 else COCOA_LEAF)
        plant.leaf(end,radial(a,1,.25),length,length*(.6 if apple else .42),material,.02,
                   .02 if apple else .10,rng.uniform(-.3,.3),key=True)


def orchard(plant, stage, species):
    apple = species == 'apple'
    if stage == 0:
        orchard_sapling(plant,species)
        return
    rng = random.Random((334 if apple else 987)+stage*17)
    grown = stage == 2
    wood = BARK if apple else COCOA_BARK
    # The crown tips reach about 5 m (young) and 6 m (fruiting) for both trees.
    height = ((4.50,5.35) if apple else (4.30,5.10))[stage-1]
    reach = ((1.75,2.20) if apple else (1.50,1.85))[stage-1]
    radius = ((.145,.190) if apple else (.115,.150))[stage-1]
    size = ((.90,.98) if apple else (.94,1.02))[stage-1]
    sprays = (APPLE_SPRAY, APPLE_SPRAY_SHADE) if apple else (COCOA_SPRAY, COCOA_SPRAY_BRONZE)

    lean = radius*.8
    trunk = curve([(0,0,-.18),(0,0,.04),(lean,-lean*.6,height*.22),(-lean*.4,lean*.5,height*.45),
                   (lean*.9,lean*.7,height*.68),(0,lean,height*.9)], 3)

    def trunk_radius(z):
        z = max(z, 0)
        return radius*(1+.65*math.exp(-z/(radius*1.6)))*max(.12, 1-1.02*(z/height)**1.15)

    plant.tube(trunk,[trunk_radius(p.z) for p in trunk],wood,12,rough=.09)
    roots = 4 if grown else 3
    for i in range(roots):
        a = i*TAU/roots+rng.uniform(-.4,.4)
        plant.tube([(0,0,radius*1.1),radial(a,radius*1.7,radius*.25),radial(a,radius*3.1,-radius*.7)],
                   [radius*.62,radius*.42,radius*.12],wood,7)

    tips = []
    limbs = ((11,13) if apple else (10,12))[stage-1]
    twigs = 5 if grown else 4
    for i in range(limbs):
        a = i*2.4+rng.uniform(-.25,.25)
        level = (.30 if apple else .38)+(.50 if apple else .44)*i/(limbs-1)
        base = at_height(trunk,level*height)
        spread = reach*rng.uniform(.88,1.05)*(1.1-.80*(level-.3))
        rise = height*rng.uniform(.15,.23)
        limb = curve([base,base+radial(a,spread*.38,rise*.30),
                      base+radial(a+rng.uniform(-.2,.2),spread*.75,rise*.75),
                      base+radial(a+rng.uniform(-.25,.25),spread,rise)], 2)
        thick = trunk_radius(base.z)*.62
        plant.tube(limb,[thick*(1-.84*j/(len(limb)-1)) for j in range(len(limb))],wood,8)
        for j in range(twigs):
            start = along(limb,.34+.60*j/(twigs-1))
            turn = a+(-1)**(i+j)*rng.uniform(.5,1.1)
            twig = reach*rng.uniform(.22,.36)
            tip = start+radial(turn,twig,twig*rng.uniform(.15,.75))
            plant.tube([start,start.lerp(tip,.5)+UP*twig*.08,tip],[thick*.30,thick*.18,.004],wood,5)
            plant.spray(start.lerp(tip,.35),radial(turn,1,rng.uniform(-.1,.5)),size*rng.uniform(.85,1.15),
                        sprays[(i+j)%2],rng.uniform(-.6,.6))
            plant.spray(tip-radial(turn,twig*.25),radial(turn+rng.uniform(-.7,.7),1,rng.uniform(-.35,.45)),
                        size*rng.uniform(.8,1.1),sprays[j%2],rng.uniform(-.6,.6))
            tips.append((tip,turn))
        # Fill the inside of the crown so the branches don't end in separate clumps.
        for j,t in enumerate((.36,.52,.68,.84)):
            plant.spray(along(limb,t),radial(a+(-1)**j*.9,1,.35+.25*(j%2)),size*rng.uniform(.9,1.1),
                        sprays[j%2],rng.uniform(-.5,.5))
    for i in range(7 if grown else 5):
        plant.spray(along(trunk,.88+.02*(i%5)),radial(i*2.4,1,.55+.3*(i%3)),size*rng.uniform(.8,1),
                    sprays[i%2],rng.uniform(-.5,.5))
    if not grown:
        return
    if apple:
        for i,(tip,a) in enumerate(tips):
            if i%2:
                continue
            width = rng.uniform(.120,.145)
            center = tip+radial(a+rng.uniform(-.4,.4),.32,-rng.uniform(.28,.48))
            plant.tube([tip-radial(a,.03),center+UP*width*.41],[.007,.004],BARK,4)
            plant.fruit(center,UP,width,width*.92,APPLE_BLUSH if i%6==0 else APPLE_RED,'apple',0,.31*i)
    else:
        # Cocoa pods grow straight from the trunk.
        for i in range(11):
            z = .60+i*.21
            a = i*2.4+.3
            base = at_height(trunk,z)+radial(a,trunk_radius(z)*.85)
            direction = radial(a,.55,-.85).normalized()
            length, width = rng.uniform(.21,.26), rng.uniform(.10,.125)
            center = base+direction*(length*.5+.035)
            plant.tube([base-direction*.02,center-direction*length*.44],[.012,.007],COCOA_BARK,5)
            plant.fruit(center,direction,width,length,POD_OCHRE if i%3==1 else POD_RED,'pod',5,.18*i)


def coconut(plant, stage):
    rng = random.Random(190+stage)
    if stage == 0:
        plant.fruit((0,0,.07),(.67,.27,.56),.20,.24,HUSK,'pod',3)
        plant.tube([(.015,0,.10),(.03,.01,.22),(.03,.02,.36)],[.028,.022,.010],GREEN_STEM)
        for a,tilt,length in [(-1.23,1.5,.80),(2.63,1.2,.72),(.63,2.4,.85),(4.22,1.0,.62),(1.7,1.0,.58)]:
            plant.leaf((.03,.015,.30),radial(a,1,tilt),length,length*.24,PALM_LEAF,.05,.14,.2,key=True)
        return

    grown = stage == 2
    # The crown adds the rest, for about 7.5 m (young) and 9 m (fruiting) overall.
    top = 7.75 if grown else 6.40
    bend = .85 if grown else .60
    radius = .165 if grown else .145
    count = ((56,28,12) if grown else (46,24,10))[plant.lod]
    stem, radii = [], []
    for i in range(count+1):
        t = i/count
        z = -.18+(top+.18)*t
        stem.append(Vector((bend*t*t,.12*bend*math.sin(t*3),z)))
        ring = 1.05 if i%2 and plant.lod < 2 else 1
        radii.append(radius*ring*(1-.38*t+.75*math.exp(-max(z,0)/.30)))
    plant.tube(stem,radii,PALM_TRUNK,12,rough=.03)
    crown = stem[-1]
    plant.tube([crown-UP*.30,crown,crown+UP*.28],[radius*.66,radius*.95,.05],GREEN_STEM,9)
    fronds = 27 if grown else 21
    segments = (8,6,4)[plant.lod]
    for i in range(fronds):
        a = i*2.4+rng.uniform(-.15,.15)
        age = i/(fronds-1)
        length = (rng.uniform(2.3,2.8) if grown else rng.uniform(2.0,2.4))*(.80+.20*math.sin(math.pi*age))
        # Young fronds stand up in the middle, and old ones hang down around them.
        angle = 1.12-1.30*age
        path = [crown+UP*(.12-.22*age)]
        for _ in range(segments):
            path.append(path[-1]+radial(a,math.cos(angle),math.sin(angle))*(length/segments))
            angle = max(angle-(1.15+.35*age)/segments,-1.45)
        plant.frond(path,length*.38,PALM_FROND)
        plant.tube(path[:-1],[(.028 if grown else .020)*(1-.8*j/(segments-1)) for j in range(segments)],GREEN_STEM,5)
    if grown:
        for i in range(9):
            a = i*2.4
            center = crown+radial(a,.27+.05*(i%2),-.26-.10*(i%3))
            plant.tube([crown-UP*.05,center+UP*.11],[.018,.008],GREEN_STEM,5)
            plant.fruit(center,radial(a,.35,-1),.20,.25,HUSK if i%3==0 else GREEN_HUSK,'pod',3)


def sunflower(plant):
    head = Vector((.092,-.031,1.033))
    joints = [Vector(p) for p in [(0,0,0),(-.025,.011,.25),(.017,.018,.52),(.022,-.012,.76),head]]
    plant.tube(joints,[.021,.019,.016,.012,.007],GREEN_STEM,8)
    for i in range(9):
        origin=joints[min(3,1+i//3)].lerp(joints[min(4,2+i//3)],(i%3)*.32)
        a=i*2.39+.21
        end=origin+radial(a,.09,.025)
        plant.tube([origin,end],[.007,.003],GREEN_STEM,5)
        plant.leaf(end,radial(a,1,.12),.29-i*.014,.24-i*.013,SUN_LEAF,.045,.062,.23*math.sin(a),key=i<4)
    plant.flower(head,(.09,-.98,.41),.134,23,PETAL_YELLOW,FLOWER_CENTER,.128)
    offshoot=Vector((-.232,.075,.826))
    plant.tube([joints[2],(-.136,.027,.684),offshoot],[.012,.007,.004],GREEN_STEM,6)
    plant.flower(offshoot,(-.53,-.65,.48),.077,17,PETAL_YELLOW,FLOWER_CENTER,.15)
    if plant.lod==0:
        toward, right, back=frame((.09,-.98,.41))
        for ring,n in [(0.019,6),(.034,10),(.049,14)]:
            for i in range(n):
                a=i*TAU/n+ring*38
                spot=head+toward*.027+ring*(right*math.cos(a)+back*math.sin(a))
                plant.fruit(spot, toward, .008,.004,POLLEN if i%4==0 else FLOWER_CENTER)


def flax(plant):
    for stem_i in range(8):
        if plant.lod==2 and stem_i in (1,3,6):
            continue
        rng=random.Random(170+31*stem_i)
        a=stem_i*2.396
        height=rng.uniform(.44,.69)
        root=radial(a,rng.uniform(.025,.075),0)
        mid=root+radial(a,.057,height*.53)
        tip=mid+radial(a,.077,height*.47)
        plant.tube([root,mid,tip],[.0049,.0031,.0015],GREEN_STEM,6)
        for j in range(8):
            node=root.lerp(mid,j/5) if j<5 else mid.lerp(tip,(j-5)/4)
            plant.leaf(node,radial(a+j*2.312,1,.64),.068-j*.003,.016,FLAX_LEAF,.010,.008,key=j==6)
        for j in range(2):
            b=a+j*1.72
            base=mid.lerp(tip,.47+j*.15)
            end=base+radial(b,rng.uniform(.052,.085),rng.uniform(.065,.126))
            plant.tube([base,end],[.0024,.0012],GREEN_STEM,5)
            if (stem_i+j)%3==1:
                plant.fruit(end,UP,.027,.029,DRY_POD,'capsule',5)
            else:
                plant.flower(end,radial(b,.39,1),.022,5,PETAL_BLUE,POLLEN,.35)
        plant.flower(tip,radial(a,.47,1),.025,5,PETAL_BLUE,POLLEN,.36)


def sesame(plant):
    rng=random.Random(28)
    for k,(base_x,base_y,h) in enumerate([(-.018,.011,.84),(.180,.067,.67),(-.153,.086,.56)]):
        root=Vector((base_x*.45,base_y*.50,0))
        tip=Vector((base_x,base_y,h))
        middle=root.lerp(tip,.53)+radial(.5+k*2.3,.017)
        plant.tube([root,middle,tip],[.012 if k==0 else .009,.006,.0016],GREEN_STEM,7)
        for j in range(2,8):
            t=j/8
            origin=root.lerp(middle,t/.53) if t<.53 else middle.lerp(tip,(t-.53)/.47)
            a=j*2.47+k*1.56
            for side in (0,math.pi):
                d=a+side
                branch=origin+radial(d,.041,.012)
                plant.tube([origin,branch],[.0034,.0017],GREEN_STEM,4)
                length=(.218-j*.015)*(1-k*.11)*rng.uniform(.84,1.09)
                plant.leaf(branch,radial(d,1,.12),length,length*(.58 if j<5 else .39),
                           SESAME_LEAF,.025,.035,.36*math.sin(d),key=j==3)
                if 4<=j<=7 and (plant.lod!=2 or (k+j+(side>0))%3==0):
                    pod = origin+radial(d,.029,.034)
                    plant.tube([origin,pod-UP*.021],[.0031,.0013],GREEN_STEM,4)
                    plant.fruit(pod,radial(d,.39,1),.019,.073,DRY_POD if j==4 else SEED_POD,'capsule',4)
                if j in (6,7) and (j+k+(side>0))%2 and (plant.lod!=2 or k==0):
                    flower=origin+radial(d,.053,.006)
                    plant.fruit(flower,radial(d,.86,-.40),.018,.047,PETAL_PALE,'capsule')
                    plant.flower(flower+radial(d,.017,-.009),radial(d,1,-.25),.015,5,PETAL_PALE,POLLEN,.38,True)


SPECIES = {
    'Tomato': (tomato, ('Seedling','Growth','Harvest')),
    'Apple': (lambda plant,stage: orchard(plant,stage,'apple'), ('Sapling','Young','Fruiting')),
    'Coconut': (coconut, ('Sapling','Young','Fruiting')),
    'Cocoa': (lambda plant,stage: orchard(plant,stage,'cocoa'), ('Sapling','Young','Fruiting')),
    'Sunflower': (lambda plant,_stage: sunflower(plant), ('Wild',)),
    'Flax': (lambda plant,_stage: flax(plant), ('Wild',)),
    'Sesame': (lambda plant,_stage: sesame(plant), ('Wild',)),
}


def aim(obj, location, target):
    obj.location = location
    obj.rotation_euler = (Vector(target)-Vector(location)).to_track_quat('-Z','Y').to_euler()


def light(scene,name,location,target,power,width,color):
    data = bpy.data.lights.new(name,'AREA')
    data.energy, data.size, data.color = power, width, color
    obj = bpy.data.objects.new(name,data)
    aim(obj,location,target)
    scene.collection.objects.link(obj)


def camera(scene, location, target, size):
    data = bpy.data.cameras.new(scene.name)
    data.type, data.ortho_scale = 'ORTHO', size
    obj = bpy.data.objects.new('Preview camera',data)
    aim(obj,location,target)
    scene.collection.objects.link(obj)
    scene.camera = obj


def environment(scene, size, distance, target, location):
    scene.unit_settings.system = 'METRIC'
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 36
    scene.cycles.use_denoising = True
    scene.cycles.transparent_max_bounces = 20
    scene.render.resolution_x,scene.render.resolution_y = 1500,500
    scene.render.image_settings.file_format = 'PNG'
    scene.view_settings.exposure = -.22
    world = bpy.data.worlds.new(scene.name+' ambient')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (.63,.72,.81,1)
    world.node_tree.nodes['Background'].inputs[1].default_value = .34
    scene.world = world
    camera(scene,location,target,size)
    light(scene,'Warm side daylight',(-distance,-1.4*distance,2.3*distance),(0,0,.2),85*distance**2,1.1*distance,(1,.94,.83))
    light(scene,'Cool shade fill',(distance,-distance,1.3*distance),(0,0,.2),29*distance**2,1.3*distance,(.81,.91,1))
    light(scene,'Leaf separation',(.5*distance,1.25*distance,2.0*distance),(0,0,.4),60*distance**2,1.1*distance,(1,.96,.85))


models = {}
review_bounds = {}
for species, (build, stages) in SPECIES.items():
    for stage, label in enumerate(stages):
        name = species+label
        collection = bpy.data.collections.new(name)
        collection.asset_mark()
        collection['Origin'] = 'Ground-centred, metres'
        scene = bpy.data.scenes.new('Model · '+species+' '+label)
        scene.collection.children.link(collection)
        for lod in range(3):
            plant = Plant(lod)
            build(plant,stage)
            obj = plant.object(name+f'_LOD{lod}',collection)
            obj.hide_render = lod != 0
            obj.hide_viewport = lod != 0
            if lod == 0:
                low = [min(point[i] for point in plant.verts) for i in range(3)]
                high = [max(point[i] for point in plant.verts) for i in range(3)]
                max_z = high[2]
                span = max(max(b-a for a,b in zip(low,high)), .20)
                review_bounds[name] = (low,high)
                environment(scene,span*1.28,span,(0,0,max_z*.46),(span*.55,-span*2.6,span*1.65))
            top = max(point.z for point in plant.verts)
            print(f'{obj.name}: {obj["Triangles"]} triangles, {top:.2f} m tall',flush=True)
        models[name] = collection


SOIL = surface('Leaf-mixed forest soil',('292623','514638','695c48'),32,.93,(1,1,.8),.022)
DESERT = surface('Desert dust and grit',('514333','78624b','a18565'),27,.92,(1,1,.8),.020)
FLOOR = surface('Neutral review background',('383c39','505751','676e61'),3,.91,relief=.001)
DRY_GRASS = surface('Dry grass blades',('6e623d','948760','aca171'),32,.82,relief=.001)
PLAYER = surface('Player height reference',('b5622f','c8743c','d88a52'),3,.9,relief=0)
LITTER = surface('Leaf litter',('3c2e22','64503a','8b7657'),38,.92,relief=.002)


def instance(scene,name,x):
    object = bpy.data.objects.new(name,None)
    object.instance_type='COLLECTION'
    object.instance_collection=models[name]
    object.location.x=x
    scene.collection.objects.link(object)


def plot(scene,x,span,material,seed,grass):
    rng = random.Random(seed)
    ground = Plant(0)
    sides = 30
    rings = []
    for z,scale in [(-.073,.92),(-.009,1),(.001,.87),(.004,.48)]:
        rings.extend((x+math.cos(i*TAU/sides)*span*(scale+rng.uniform(-.015,.019)),
                      math.sin(i*TAU/sides)*span*(scale+rng.uniform(-.015,.019))*.81,z+rng.uniform(-.006,.002))
                     for i in range(sides))
    faces=[tuple(reversed(range(sides)))]
    for layer in range(3):
        for i in range(sides):
            a,b=layer*sides+i,layer*sides+(i+1)%sides
            faces.append((a,b,b+sides,a+sides))
    faces.append(tuple(range(len(rings)-sides,len(rings))))
    ground.add(rings,faces,material)
    for i in range(19 if grass else 12):
        angle = rng.uniform(0, TAU)
        radius = span*rng.uniform(.27,.83)
        at = Vector((x,0,.004))+radial(angle,radius)
        if grass and i%3==0:
            for blade in range(4):
                a=angle+blade*2.46
                tip=at+radial(a,rng.uniform(.021,.062),rng.uniform(.047,.104))
                side=radial(a+math.pi/2,.004)
                ground.add([at,at+side,tip],[(0,1,2)],DRY_GRASS)
        else:
            width=rng.uniform(.017,.055)
            ground.fruit(at,UP,width,width*rng.uniform(.18,.37),LITTER,rotation=angle)
    ground.object('Ground and litter · review only',scene.collection)


PLAYER_HEIGHT = 1.8


def player_reference(scene, x, y):
    """A plain, player-sized figure with a height label. Only in the review scenes."""
    figure = Plant(0)
    at = Vector((x,y,0))
    for side in (-1,1):
        figure.tube([at+Vector((side*.11,0,0)),at+Vector((side*.10,0,.48)),at+Vector((side*.09,0,.92))],
                    [.055,.065,.085],PLAYER,10)
        figure.tube([at+Vector((side*.20,0,1.44)),at+Vector((side*.27,0,1.12)),at+Vector((side*.28,-.04,.82))],
                    [.052,.045,.035],PLAYER,10)
    figure.tube([at+UP*z for z in (.86,1.00,1.25,1.45,1.52,1.60)],[.15,.16,.18,.20,.07,.06],PLAYER,12)
    figure.fruit(at+UP*(PLAYER_HEIGHT-.13),UP,.20,.26,PLAYER)
    figure.object('Player height · review only',scene.collection)
    data = bpy.data.curves.new('Player height label','FONT')
    data.body = f'Player {PLAYER_HEIGHT} m'
    data.align_x = 'CENTER'
    data.size = scene.camera.data.ortho_scale*.016
    data.materials.append(PLAYER)
    label = bpy.data.objects.new('Player height label',data)
    label.location = at+UP*(PLAYER_HEIGHT+.12)
    label.rotation_euler = scene.camera.rotation_euler
    scene.collection.objects.link(label)


def lineup(title,names,spacing,span,view_height,desert=False,player=False):
    scene = bpy.data.scenes.new(title)
    distance = spacing
    environment(scene,spacing*3.08,distance,(0,0,view_height),(0,-distance*5.5,view_height+distance*1.42))
    scene.render.resolution_y = 550
    ground = Plant(0)
    ground.add([(-100,-80,-.082),(100,-80,-.082),(100,80,-.082),(-100,80,-.082)],[(0,1,2,3)],FLOOR)
    ground.object('Review backdrop',scene.collection)
    for i,name in enumerate(names):
        x = (i-1)*spacing
        instance(scene,name,x)
        plot(scene,x,span,DESERT if desert else SOIL,863+i,i!=0 and not desert)
    # Frame all three stages at one scale, with clean margins around the tallest crown.
    up = scene.camera.rotation_euler.to_quaternion() @ Vector((0,1,0))
    projected = [Vector((0,-span*.81,-.077)).dot(up)]
    for name in names:
        low, high = review_bounds[name]
        projected.extend(Vector((0,y,z)).dot(up) for y in (low[1],high[1]) for z in (low[2],high[2]))
    mid = (min(projected)+max(projected))*.5
    scene.camera.location += up*(mid-scene.camera.location.dot(up))
    vertical = (max(projected)-min(projected))*1.115
    aspect = scene.render.resolution_x/scene.render.resolution_y
    scene.camera.data.ortho_scale = max(scene.camera.data.ortho_scale, vertical*aspect)
    if player:
        for i in range(len(names)):
            player_reference(scene,(i-1)*spacing-span*1.2,-span*.9)
    scene['Review spacing'] = spacing
    return scene


reviews = {
    'tomato-stages': lineup('Review · Tomato', ['TomatoSeedling','TomatoGrowth','TomatoHarvest'], .98,.475,.29),
    'apple-stages': lineup('Review · Apple', ['AppleSapling','AppleYoung','AppleFruiting'], 7.0,2.2,3.0,player=True),
    'coconut-stages': lineup('Review · Coconut', ['CoconutSapling','CoconutYoung','CoconutFruiting'], 5.6,1.9,4.5,True,player=True),
    'cocoa-stages': lineup('Review · Cocoa', ['CocoaSapling','CocoaYoung','CocoaFruiting'], 7.0,2.2,3.0,True,player=True),
    'forest-forage': lineup('Review · Forest forage', ['SunflowerWild','FlaxWild','SesameWild'], 1.35,.58,.51),
}

bpy.context.window.scene=reviews['apple-stages']
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.region_3d.view_perspective='CAMERA'
bpy.ops.wm.save_as_mainfile(filepath=str(HERE/'farming-v0.2-models.blend'))
positions = {name+'.png': [0.5+i*scene['Review spacing']/scene.camera.data.ortho_scale for i in (-1,0,1)]
             for name,scene in reviews.items()}
(OUTPUT/'preview-layout.json').write_text(json.dumps(positions),encoding='utf-8')
for name,scene in reviews.items():
    bpy.context.window.scene=scene
    scene.render.filepath=str(OUTPUT/(name+'.png'))
    bpy.ops.render.render(write_still=True)
