"""Second Glassback study, built on a skinned Mechanic pose."""
from pathlib import Path
import math
import random
import sys

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from shell import minerals, plate
from workwear import coveralls, canvas, sleeve

OUT = Path(__file__).resolve().parent/'local'
X,Y,Z = Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))


def surface(ob):
    return BVHTree.FromPolygons([v.co for v in ob.data.vertices],
                                [p.vertices[:] for p in ob.data.polygons])


def rupture(group, obj, mats, rng, name, tree, seed, normal, width, reach):
    """Project a ragged cloth lip onto the actual garment and split it with splinters."""
    u = normal.cross(Z if abs(normal.z)<.85 else Y).normalized()
    v = normal.cross(u)
    verts,faces,indices = [],[],[]
    def face(ids, index):
        faces.append(ids)
        indices.append(index)
    n = 21
    for i in range(n):
        angle = math.tau*i/n
        tangent = (math.cos(angle)*u+math.sin(angle)*v*.61)*width
        torn = rng.uniform(.72,1.17)
        for radius,height in [(1.33,-.001),(1.05,.003),(.78,.005),(.58,.011),(.45,.003)]:
            p = seed+tangent*radius*torn
            hit = tree.ray_cast(p+normal*.045,-normal,.085)[0]
            if hit is None:
                hit = p
            if height>.009:
                height += rng.uniform(-.005,.014)
            verts.append(hit+normal*height)
    center = len(verts)
    verts.append(seed+normal*.009)
    for i in range(n):
        a,b = i*5,((i+1)%n)*5
        for j,mat in enumerate([0,1,2,3]):
            face((a+j,b+j,b+j+1,a+j+1),mat)
        face((a+4,b+4,center),3)
        if i%3==0:
            k = len(verts)
            tip = verts[a+3]+normal*rng.uniform(.012,.036)-Z*rng.uniform(.014,.045)
            verts.extend([tip,tip+u*.002])
            face((a+3,b+3,k+1,k),rng.choice([0,2]))
    for i in range(5):
        a = i*math.tau/5+rng.uniform(-.24,.24)
        radial = math.cos(a)*u+math.sin(a)*v
        base = seed + radial*width*rng.uniform(.07,.55) - normal*.004
        tip = base + (normal+radial*.5-Z*.37+Y*.53)*rng.uniform(.29,.83)*reach
        size = width*rng.uniform(.18,.37)
        k = len(verts)
        for j in range(5):
            phi = j*math.tau/5
            verts.append(base+(u*math.cos(phi)+v*math.sin(phi))*size)
        verts.append(tip)
        for j in range(5):
            face((k+j,k+(j+1)%5,k+5),rng.choice([4,4,5,6]))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    assert not mesh.validate()
    for m in mats:
        mesh.materials.append(m)
    for poly,idx in zip(mesh.polygons,indices):
        poly.material_index = idx
    return obj(group,name,mesh)


def grow(body, sleeves, fabric, material, obj):
    rng = random.Random(901)
    shell = bpy.data.collections.new('02 / Trinitite growth')
    glass = minerals(material)
    for mineral in glass:
        bs = mineral.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Coat Weight'].default_value = .105
        bs.inputs['Coat Roughness'].default_value = .25
        bs.inputs['Roughness'].links[0].from_node.inputs[1].default_value = .86
    dark = canvas(material,'Burned cotton',(.098,.034,.014))
    tissue = canvas(material,'Exposed tissue',(.112,.013,.008))
    lips = [fabric[0],dark,canvas(material,'Frayed hem',(.59,.34,.098)),tissue,
            glass[0],glass[2],glass[4]]
    tree = surface(body)
    # Posed roots are found by shooting into the back, then the plates emerge
    # from beneath the cloth. The upper course fans out over the lower ones.
    rows = [(1.12,3,.105,.127,.21,.53), (1.222,4,.146,.145,.224,.56),
            (1.318,5,.175,.149,.246,.61), (1.415,4,.179,.167,.259,.72),
            (1.494,5,.175,.154,.264,.81), (1.556,4,.138,.152,.246,.92)]
    for j,(height,count,extent,width,length,sweep) in enumerate(rows):
        for i in range(count):
            x = extent*(2*i/(count-1)-1)+rng.uniform(-.012,.012)
            z = height-.68*x*x+rng.uniform(-.013,.013)
            ray = Vector((x,.45,z))
            hit = tree.ray_cast(ray,-Y)[0]
            if hit is None:
                raise ValueError(f'No cloth at {ray}')
            side = Vector((1,-x*2.35-.08,-x*1.5+rng.uniform(-.18,.18))).normalized()
            direction = Vector((x*1.24+rng.uniform(-.19,.19),sweep+rng.uniform(-.055,.055),
                                -math.sqrt(1-sweep*sweep))).normalized()
            normal = side.cross(direction).normalized()
            root = hit - normal*.016
            shade = rng.choice([0,0,1,2,2])
            if (j,i) in [(4,1),(2,3),(4,3)]:
                shade = 3
            plate(shell,obj,glass,rng,f'Vertebral plate {j+1}.{i+1}',root,
                  width*rng.uniform(.9,1.17),length*rng.uniform(.91,1.14),
                  0,0,shade,(side,direction))
            if i in (0,count-1) or j==5:
                rupture(shell,obj,lips,rng,f'Split {j+1}.{i+1}',tree,hit,normal,.045,.075)
    for sign,arm in zip([-1,1],sleeves):
        for i,(x,y) in enumerate([(.133,-.093),(.193,-.094),(.222,-.04)]):
            hit = tree.ray_cast(Vector((sign*x,y,1.9)),-Z)[0]
            if hit is None:
                continue
            normal = Vector((sign*.55,0,1)).normalized()
            rupture(shell,obj,lips,rng,f'Collar {sign} / {i}',tree,hit,normal,.048,.077)
            side = Vector((1,-sign*.38,-sign*.29)).normalized()
            direction = Vector((sign*.36,1,-.28-i*.09)).normalized()
            plate(shell,obj,glass,rng,f'Scapula {sign} / {i}',hit-normal*.013,
                  .12,.184,0,0,rng.choice([0,1,2]),(side,direction))
        # Smaller outcrops puncture the outer sleeves and interrupt the tape.
        sleeve_tree = surface(arm)
        for i,z in enumerate([1.345,1.265]):
            normal = Vector((sign,.42,.18)).normalized()
            start = Vector((.21*sign,-.092 if sign<0 else -.13,z))
            hit = sleeve_tree.ray_cast(start+normal*.26,-normal)[0]
            if hit is not None:
                rupture(shell,obj,lips,rng,f'Sleeve tear {sign} / {i}',sleeve_tree,
                        hit,normal,.041 if not i else .027,.081 if not i else .047)
    # A single weathered, star-fractured plate stands out over his right scapula.
    hit = tree.ray_cast(Vector((-.148,.44,1.525)),-Y)[0]
    side = Vector((1,.53,.27)).normalized()
    direction = Vector((-.41,1,-.38)).normalized()
    normal = side.cross(direction).normalized()
    plate(shell,obj,glass,random.Random(29),'Impact rosette',hit-normal*.007,
          .172,.244,0,0,3,(side,direction))
    impact = shell.objects['Impact rosette'].data
    impact.materials.append(canvas(material,'Clouded impact glass',(.335,.322,.215)))
    for polygon in impact.polygons[:24][::3]:
        polygon.material_index = 7
    for polygon in impact.polygons[25:]:
        polygon.material_index = 5
    shell['Triangles'] = sum(len(p.vertices)-2 for ob in shell.objects for p in ob.data.polygons)
    print('Growth triangles',shell['Triangles'],flush=True)
    return shell


def build(character,camera,material,obj):
    scene = bpy.context.scene
    scene.render.resolution_x, scene.render.resolution_y = 1320,1800
    bpy.data.objects['Edge'].visible_glossy = False
    bpy.data.objects['Edge'].location.y = 3.5
    bpy.data.objects['Edge'].location.z = 2.45
    root = character('Mechanic',0)
    group = root.users_collection[0]
    group.name = '01 / Glassback in workwear'
    root.name = 'Glassback'
    body = group.objects['Mechanic Body']
    rest = np.load(OUT/'Mechanic.npz')['Body']
    pose = np.load(OUT/'Hunched.npz')
    coveralls(body,rest)
    cloth = [canvas(material,'Yellow drill',(.39,.187,.028)),
             canvas(material,'Reflective tape',(.46,.456,.36)),
             canvas(material,'Cuff seams',(.14,.059,.011))]
    arms = [sleeve(group,obj,root,pose,label,cloth) for label in ('Right','Left')]
    growth = grow(body,arms,cloth,material,obj)
    if '--proof' not in sys.argv:
        bpy.data.libraries.write(str(OUT/'Growth-v2.blend'),{growth},fake_user=True)
    scene.collection.children.link(growth)
    for piece in growth.objects:
        piece.parent = root
    views = [('Over shoulder',129,.875,1.975,1.2),('Shoulder detail',122,1.332,1.14,2.1),
             ('Profile',90,.875,1.975,.85),('Front',-12,.875,1.975,1.1),
             ('Back',180,.875,1.975,1.25)]
    scene.frame_end = len(views)
    for frame,(title,angle,height,span,elevation) in enumerate(views,1):
        root.rotation_euler.z = math.radians(angle)
        root.keyframe_insert('rotation_euler',frame=frame)
        cam = camera(title,(0,0,height),span,elevation)
        scene.timeline_markers.new(title,frame=frame).camera = cam
        if frame==1:
            scene.camera = cam
    scene.frame_set(1)
