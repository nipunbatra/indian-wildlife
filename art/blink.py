"""A two-stage slide over the adult elephant's eye for the opening shot.

The outer arcs meet at a crease below the pupil. A second shape carries
the lid over the highest point of the cornea on the way to that crease.
"""
import bpy
from math import cos, sin, sqrt, pi

def opening_blink():
    scene=bpy.context.scene
    for index in range(4):
        name='Elephant • sliding lid'+(f'.{index:03d}' if index else '')
        obj=scene.objects[name]
        h=-1 if index<2 else 1
        upper=index%2==1
        edge=1 if upper else -1
        mesh=obj.data
        # Leave the other blinks on the standard rig.
        blink=mesh.shape_keys.key_blocks['Blink']
        for frame in range(27,36):
            blink.value=0
            blink.keyframe_insert(data_path='value',frame=frame)
        mid=obj.shape_key_add(name='Over the cornea',from_mix=False)
        lid=obj.shape_key_add(name='Under the fold',from_mix=False)
        for frame,half,shut in [(27,0,0),(28,.21,0),(29,.91,.06),(30,.11,.875),
                                (31,0,1),(32,.053,.929),(33,.863,.134),
                                (34,.316,0),(35,0,0)]:
            for key,val in [(mid,half),(lid,shut)]:
                key.value=val
                key.keyframe_insert(data_path='value',frame=frame)
        def surface(u,f,amount):
            arc=sqrt(max(0,1-u*u))
            # Upper lid travels further. A thin crease turns away from the light.
            meeting=-.28+.145*u*u-.049*sin(u*4.2)
            height=edge*(1-f*amount)+meeting*f*amount
            ridge=.0038*cos(f*19+1.3*sin(2*u))*(1-f)
            y=.0013+.01132*(1-height*height)+ridge
            return (1.447+.038*u,h*(.378-.014*u+arc*y),1.901-.003*u+.0215*height*arc)
        for i in range(516):
            u=i%43/21-1;f=(i//43)/11
            mid.data[i].co=surface(u,f,.54)
            lid.data[i].co=surface(u,f,1.)
        # The folded lid borrows the fine grain directly above the orbit.
        layer=mesh.uv_layers.new(name='Upper lid')
        for loop in mesh.loops:
            i=loop.vertex_index;u=i%43/21-1;f=(i//43)/11
            layer.data[loop.index].uv=((826+u*52)/1254,1-(327+40*f+13*u*u)/1254)
        dye=mesh.color_attributes.new(name='Lash shadow',type='FLOAT_COLOR',domain='POINT')
        for i in range(516):
            f=(i//43)/11
            c=(.46 if upper else .38)*(1-.64*f**3-.32*f**15)
            dye.data[i].color=(c,c*.939,c*.89,1)
        m=mesh.materials[0].copy();mesh.materials[0]=m
        m.name='Elephant • palpebral fold'
        nt=m.node_tree;nodes=nt.nodes;link=nt.links.new
        image=nodes.new('ShaderNodeTexImage');image.image=bpy.data.images['hide.png'];image.location=(-1260,730)
        att=nodes.new('ShaderNodeVertexColor');att.layer_name=dye.name;att.location=(-1260,417)
        pigment=nodes.new('ShaderNodeMixRGB');pigment.blend_type='MULTIPLY';pigment.location=(-871,600)
        pigment.inputs[0].default_value=1
        link(att.outputs[0],pigment.inputs[1]);link(image.outputs[0],pigment.inputs[2])
        coverage=nodes.new('ShaderNodeMixRGB');coverage.location=(-281,569)
        shader=nodes['Principled BSDF']
        link(shader.inputs[0].links[0].from_socket,coverage.inputs[1])
        link(pigment.outputs[0],coverage.inputs[2]);link(coverage.outputs[0],shader.inputs[0])
        for frame,value in [(27,0),(28,1),(34,1),(35,0)]:
            coverage.inputs[0].default_value=value
            coverage.inputs[0].keyframe_insert(data_path='default_value',frame=frame)

opening_blink()
