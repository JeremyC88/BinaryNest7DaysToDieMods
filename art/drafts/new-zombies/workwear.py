"""Glassback's stained canvas suit, inset bands, sleeves and cuffs."""
import math
from mathutils import Vector
import numpy as np


def canvas(material, name, color):
    m, bs = material(name,color)
    nodes, link = m.node_tree.nodes, m.node_tree.links.new
    bs.inputs['Roughness'].default_value = .79
    pos = nodes.new('ShaderNodeTexCoord')
    pos.location = (-1110,50)
    noise = nodes.new('ShaderNodeTexNoise')
    noise.location = (-860,80)
    noise.inputs['Scale'].default_value = 41
    noise.inputs['Detail'].default_value = 6
    noise.inputs['Roughness'].default_value = .75
    link(pos.outputs['Object'],noise.inputs[0])
    ramp = nodes.new('ShaderNodeValToRGB')
    ramp.location = (-600,280)
    for end,scale,x in zip(ramp.color_ramp.elements,[.085,1.25],[.3,.68]):
        end.position = x
        end.color = (*[v*scale for v in color],1)
    link(noise.outputs[0],ramp.inputs[0])
    link(ramp.outputs[0],bs.inputs['Base Color'])
    bump = nodes.new('ShaderNodeBump')
    bump.location = (-390,-150)
    bump.inputs['Strength'].default_value = .4
    bump.inputs['Distance'].default_value = .002
    link(noise.outputs[0],bump.inputs['Height'])
    link(bump.outputs[0],bs.inputs['Normal'])
    return m


def coveralls(body, rest):
    # Find disconnected cloth islands in the original bind pose. Keep skin,
    # boots and eyes on the vanilla shader. Retain the normal and AO maps.
    mesh = body.data
    parent = list(range(len(rest)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for edge in mesh.edges:
        a,b = edge.vertices
        parent[find(a)] = find(b)
    labels = np.array([find(i) for i in range(len(rest))])
    cloth = set()
    for part in set(labels):
        points = rest[labels==part]
        if np.ptp(points[:,2]) > .64:
            cloth.add(part)
    assert len(cloth)==3
    m = mesh.materials[0].copy()
    mesh.materials.append(m)
    for face in mesh.polygons:
        face.material_index = int(labels[face.vertices[0]] in cloth)
    m.name = 'Ochre canvas / stained and worn'
    nodes, link = m.node_tree.nodes, m.node_tree.links.new
    bs = nodes.get('Principled BSDF')
    raw = bs.inputs['Base Color'].links[0].from_socket
    sep = nodes.new('ShaderNodeSeparateColor')
    sep.location = (-50,620)
    link(raw,sep.inputs[0])
    blue,red = sep.outputs[2],sep.outputs[0]
    def math_node(op,a,b,x,y):
        node = nodes.new('ShaderNodeMath')
        node.operation = op
        node.location = (x,y)
        link(a,node.inputs[0])
        if isinstance(b,float):
            node.inputs[1].default_value = b
        else:
            link(b,node.inputs[1])
        return node.outputs[0]
    # The original suit's blue channel carries the stitching and folds.
    # Preserve rust and blood wherever red dominates the fabric.
    delta = math_node('SUBTRACT',blue,red,140,485)
    mask = math_node('MULTIPLY_ADD',delta,39.,340,485)
    mask.node.inputs[2].default_value = .80
    mask.node.use_clamp = True
    shade = nodes.new('ShaderNodeMixRGB')
    shade.location = (170,800)
    shade.blend_type = 'MULTIPLY'
    shade.inputs[0].default_value = 1
    shade.inputs[2].default_value = (4.25,2.1,.38,1)
    link(blue,shade.inputs[1])
    dye = nodes.new('ShaderNodeMixRGB')
    dye.location = (590,520)
    link(mask,dye.inputs[0])
    link(raw,dye.inputs[1])
    link(shade.outputs[0],dye.inputs[2])
    height = mesh.attributes.new('Cut height','FLOAT','POINT')
    height.data.foreach_set('value',np.ascontiguousarray(rest[:,2],dtype='f'))
    attr = nodes.new('ShaderNodeAttribute')
    attr.attribute_name = height.name
    attr.location = (-50,1100)
    offset = math_node('SUBTRACT',attr.outputs['Fac'],.324,150,1100)
    dist = math_node('ABSOLUTE',offset,0.,340,1100)
    band = math_node('LESS_THAN',dist,.031,530,1100)
    band = math_node('MULTIPLY',band,mask,730,1100)
    tape = nodes.new('ShaderNodeMixRGB')
    tape.location = (810,680)
    tape.blend_type = 'MULTIPLY'
    tape.inputs[2].default_value = (.78,1.46,7.8,1)
    link(band,tape.inputs[0])
    link(dye.outputs[0],tape.inputs[1])
    link(tape.outputs[0],bs.inputs['Base Color'])
    bs.location = (1050,520)
    nodes.get('Material Output').location = (1400,520)


def sleeve(group, obj, root, joints, label, materials):
    import bpy
    shoulder, elbow, hand = [Vector(joints['joint_'+label+joint]) for joint in ('Arm','ForeArm','Hand')]
    upper = (elbow-shoulder).normalized()
    lower = (hand-elbow).normalized()
    # Along-arm distance from the elbow, radius, material around the next panel.
    rings = [(-.185,.063,0),(-.155,.083,0),(-.146,.092,0),(-.119,.092,2),
             (-.115,.092,1),(-.067,.089,2),(-.063,.089,0),(-.05,.091,0),
             (-.017,.081,0),(-.008,.09,0),(.016,.09,0),(.03,.078,0),
             (.041,.084,0),(.053,.081,0),(.067,.071,0),(.087,.077,0),
             (.129,.074,0),(.168,.063,0),(.19,.07,0),(.204,.064,0),
             (.209,.055,2),(.215,.054,0),(.242,.053,2),(.246,.05,2),(.244,.032,2)]
    verts,faces,indices = [],[],[]
    n = 20
    for j,(s,r,mat) in enumerate(rings):
        t = min(1,max(0,(s+.07)/.14))
        axis = upper.lerp(lower,t).normalized()
        center = elbow + (upper if s<0 else lower)*s
        u = Vector((0,1,0)).cross(axis).normalized()
        v = axis.cross(u)
        for i in range(n):
            angle = 2*math.pi*i/n
            rumple = math.sin(angle*3+j*.43)*.0028 + math.sin(7*angle-j*.45)*.0019
            ripple = .006*math.cos(2*angle+j*.25) if -.12<s<.21 else .002*math.cos(2*angle)
            verts.append(center + axis*ripple + (u*math.cos(angle)+v*math.sin(angle))*(r+rumple))
            if j:
                a,b = (j-1)*n+i, (j-1)*n+(i+1)%n
                faces.append((a,b,b+n,a+n))
                indices.append(rings[j-1][2])
    mesh = bpy.data.meshes.new(label+' / gathered sleeve')
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    for m in materials:
        mesh.materials.append(m)
    for face,idx in zip(mesh.polygons,indices):
        face.material_index = idx
        face.use_smooth = True
    return obj(group,mesh.name,mesh,root)
