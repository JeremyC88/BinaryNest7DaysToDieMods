"""Original Trinitite plates, in metres. +Y is the wearer's back."""
import math
import random
import bpy
from mathutils import Vector
from pathlib import Path


def minerals(material):
    palette = [
        ('Bottle green',(.083,.138,.049)), ('Moss',(.156,.18,.065)),
        ('Smoke',(.056,.097,.076)), ('Lichen',(.193,.209,.103)),
        ('Fracture',(.44,.49,.286)), ('Obsidian',(.026,.043,.027)),
        ('Fresh break',(.65,.68,.46))]
    result = []
    for name,color in palette:
        m,bs = material('Trinitite / '+name,color)
        bs.inputs['Coat Weight'].default_value = .23
        if name not in ('Fresh break','Fracture'):
            bs.inputs['Metallic'].default_value = .32
            bs.inputs['Transmission Weight'].default_value = .19
        bs.inputs['Coat Roughness'].default_value = .13
        bs.inputs['IOR'].default_value = 1.56
        nodes,link = m.node_tree.nodes,m.node_tree.links.new
        noise = nodes.new('ShaderNodeTexNoise')
        noise.location = (-880,120)
        noise.inputs['Scale'].default_value = 68
        noise.inputs['Detail'].default_value = 6
        noise.inputs['Roughness'].default_value = .72
        coords = nodes.new('ShaderNodeTexCoord')
        coords.location = (-1110,120)
        link(coords.outputs['Object'],noise.inputs[0])
        ramp = nodes.new('ShaderNodeValToRGB')
        ramp.location = (-615,260)
        levels = [.23,1.35] if name in ('Fresh break','Fracture') else [.065,.68]
        for elem,factor,pos in zip(ramp.color_ramp.elements,levels,[.31,.69]):
            elem.color = (*[v*factor for v in color],1)
            elem.position = pos
        link(noise.outputs[0],ramp.inputs[0])
        link(ramp.outputs[0],bs.inputs['Base Color'])
        bump = nodes.new('ShaderNodeBump')
        bump.location = (-355,-120)
        bump.inputs['Strength'].default_value = .22
        bump.inputs['Distance'].default_value = .0018
        link(noise.outputs[0],bump.inputs['Height'])
        link(bump.outputs[0],bs.inputs['Normal'])
        rough = nodes.new('ShaderNodeMath')
        rough.operation = 'MULTIPLY'
        rough.inputs[1].default_value = .63
        rough.location = (-600,-65)
        link(noise.outputs[0],rough.inputs[0])
        link(rough.outputs[0],bs.inputs['Roughness'])
        result.append(m)
    return result


def plate(group, obj, mats, rng, name, origin, width, length, tilt, rake, shade, axes=None):
    # A broken, off-centre hexagonal slab with a polished ridge and chipped rim.
    side = Vector((1, -origin.x*2.35, tilt)).normalized()
    down = Vector((rake,.44+rng.uniform(-.12,.14),-1)).normalized()
    if axes:
        side, down = axes
    normal = side.cross(down).normalized()
    def point(u,v,h):
        if axes:
            h *= min(.78, width*4)
            if v < .22:
                u *= .63
        return origin + side*(u*width) + down*(v*length) + normal*h
    outline = [(-.45,.17),(-.21,0),(.29,.04),(.52,.28),(.39,.66),
               (rng.uniform(-.24,.3),1),(-.36,.79),(-.53,.48)]
    outline = [(u+rng.uniform(-.08,.08),v+rng.uniform(-.07,.07)) for u,v in outline]
    if axes:
        outline[1], outline[2] = (-.19,-.04),(.16,.01)
    peak = point(rng.uniform(-.17,.17),rng.uniform(.34,.62),.031)
    verts = [peak]
    faces, indices = [], []
    def face(ids, index):
        faces.append(ids)
        indices.append(index)
    for scale,depth in [(.94,.014),(1,.006),(.97,-.005)]:
        for u,v in outline:
            verts.append(point(u*scale,.5+(v-.5)*scale,depth+rng.uniform(-.004,.004)))
    for i in range(8):
        a,b = i+1,(i+1)%8+1
        face((0,a,b),shade if rng.random() < (.93 if axes else .77) else rng.choice([0,1,2,3]))
        face((a,a+8,b+8,b),rng.choice([4,4,shade,3,5]))
        face((a+8,a+16,b+16,b+8),5)
    face(tuple(range(24,16,-1)),5)
    # Thin branching seams run across selected facets from the impact point.
    if rng.random()<(.18 if axes else .43) or shade==3:
        for i in rng.sample(range(8),rng.randint(3,6)):
            a,b = verts[i+1],verts[(i+1)%8+1]
            lift = normal*.0006
            path = [peak+lift]
            t = rng.uniform(.25,.75)
            for s in [.29,.52,.62,.94]:
                path.append(peak.lerp(a.lerp(b,t+rng.uniform(-.13,.13)),s)+lift)
            for j,p in enumerate(path):
                d = (b-a).normalized()*(.0011-.00021*j)
                k = len(verts)
                verts.extend([p-d,p+d])
                if j:
                    face((k-2,k,k+1,k-1),6)
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    assert not mesh.validate(), name
    for m in mats:
        mesh.materials.append(m)
    for polygon,index in zip(mesh.polygons,indices):
        polygon.material_index = index
    piece = obj(group,name,mesh)
    piece.location = origin
    for vertex in mesh.vertices:
        vertex.co -= origin
    return sum(len(f)-2 for f in faces)


def build(character,caption,camera,material,obj):
    rng = random.Random(731)
    scene = bpy.context.scene
    worker = character('Worker',0)
    shell = bpy.data.collections.new('Glassback | original armour')
    mats = minerals(material)
    total = 0
    # Lower rows lie under the broad shoulder mantle. Stagger the plate roots.
    rows = [(1.135,3,.12,.145,.154),(1.235,4,.183,.172,.181),
            (1.335,5,.218,.173,.206),(1.435,4,.235,.213,.222),
            (1.525,5,.272,.192,.213),(1.605,4,.218,.186,.166)]
    for row,(z,count,extent,width,y) in enumerate(rows):
        for i in range(count):
            x = extent*(2*i/(count-1)-1)+rng.uniform(-.018,.018)
            root = Vector((x,y-1.42*x*x+rng.uniform(-.009,.009),z-.55*x*x+rng.uniform(-.016,.016)))
            shade = rng.choice([0,0,1,2,2,3])
            total += plate(shell,obj,mats,rng,f'Row {row+1} / {i+1}',root,
                           width*rng.uniform(.91,1.16),rng.uniform(.18,.257),
                           -x*1.3+rng.uniform(-.16,.16),x*.99+rng.uniform(-.21,.21),shade)
    for sign in (-1,1):
        for i in range(3):
            x = sign*(.144+.058*i)
            root = Vector((x,.065-.027*i,1.6-.032*i))
            total += plate(shell,obj,mats,rng,f'Shoulder {sign:+} / {i+1}',root,
                           .125,.16,-x*1.8,sign*.55,rng.choice([0,1,2]))
    shell['Triangles'] = total
    shell['Design'] = 'Glassback 01 / attached at character origin'
    print('Armour triangles',total,flush=True)
    # Only the original collection and its dependencies go into this library.
    path = Path(__file__).resolve().parent/'local'/'Armour.blend'
    bpy.data.libraries.write(str(path),{shell},fake_user=True)
    scene.collection.children.link(shell)
    for piece in shell.objects:
        piece.parent = worker
    views = [('Rear quarter',139,1.367,1.99,2.4),('Rear',180,1.37,2.03,1.6),
             ('Profile',90,1.37,2.03,1.25),('Front',0,.93,3.8,1),
             ('Full rear',180,.93,3.8,1)]
    scene.frame_end = len(views)
    for frame,(title,angle,height,span,elevation) in enumerate(views,1):
        worker.rotation_euler.z = math.radians(angle)
        worker.keyframe_insert('rotation_euler',frame=frame)
        cam = camera(title,(0,0,height),span,elevation)
        scene.timeline_markers.new(title,frame=frame).camera = cam
        if frame == 1:
            scene.camera = cam
    scene.frame_set(1)
