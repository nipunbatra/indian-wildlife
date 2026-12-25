"""Directional wrinkles, folds and wet areas on the two elephants."""

def mirror(t):
    return np.abs(np.mod(t,2)-1)

def tone(obj,m,colors):
    # Store pigment separately from the UVs. It follows shape-key deformation.
    layer=obj.data.color_attributes.new(name='Wash',type='FLOAT_COLOR',domain='POINT')
    layer.data.foreach_set('color',np.asarray(colors,dtype=np.float32).ravel())
    nt=m.node_tree
    p=nt.nodes['Principled BSDF']
    shade=nt.nodes.new('ShaderNodeVertexColor')
    shade.layer_name='Wash';shade.location=(-550,506)
    mix=nt.nodes.new('ShaderNodeMixRGB')
    mix.location=(-242,304);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1
    nt.links.new(p.inputs['Base Color'].links[0].from_socket,mix.inputs[1])
    nt.links.new(shade.outputs[0],mix.inputs[2])
    nt.links.new(mix.outputs[0],p.inputs['Base Color'])

def stained_skin(body,baby):
    m=pigmented('Calf • fine grain' if baby else 'Mother • dust in furrows',
                'hide.png',.78,.97,.004 if baby else .009,0,.65)
    body.data.materials[0]=m
    x,y,z=vertex_array(body).T
    # Change orientation at the knees and shoulders. The folds run across
    # the limbs but down the flanks. Avoid a discontinuity at the transition.
    limb=ease((1.14-z)/.54)
    u=.94*x-.148*z+.31*y+.036*np.sin(z*6+x*4)+.014*np.cos(y*11+z*3)
    v=.866*z+.112*np.sin(x*6+y*2)-.16*x
    u+=limb*(.76*z-.51*x);v+=limb*(.73*x-.54*z)
    u+=.012*np.sin(z*17+x*4)+.006*np.sin(28*y+31*z)
    v+=.009*np.cos(x*27-z*6)
    attach_uv(body,np.stack([16+601*mirror(u),802+442*mirror(v)],axis=1))
    # A second, specific swatch for the cheek, brow, and twin domes.
    # Orthographic chart in the cheek plane. Project the receding
    # surface across the bridge so it cannot stretch into vertical bands.
    mask=ease((x-.953)/.307)*ease((z-1.438)/.161)*ease((2.423-z)/.219)
    mask*=np.maximum(ease((np.abs(y)-.06)/.194),ease((x-1.452)/.132))
    dx=x-1.447
    dy=np.abs(y)-.378
    brow=398-763*(z-1.901)
    forward=.914*dx-.407*dy
    forehead=ease((z-1.864)/.382)
    width=487-182*forehead+177*ease((1.89-z)/.235)+198*ease((.263-forward)/.224)
    cheek=853+forward*width
    # Angle the folds up around the brow. Retain local scale at the silhouette.
    brow+=forward*101-37*dy
    hand=np.stack([np.maximum(cheek,476),np.clip(brow,42,755)],axis=1)
    mesh=body.data
    order=np.empty(len(mesh.loops),np.int32)
    mesh.loops.foreach_get('vertex_index',order)
    coords=hand[order]/1254.
    coords[:,1]=1-coords[:,1]
    mesh.uv_layers.new(name='Orbital').data.foreach_set('uv',coords.astype(np.float32).ravel())
    mesh.uv_layers[0].active_render=True
    field=mesh.color_attributes.new(name='Facial',type='FLOAT_COLOR',domain='POINT')
    field.data.foreach_set('color',np.repeat(mask.astype(np.float32),4))
    nt=m.node_tree
    uv=nt.nodes.new('ShaderNodeUVMap');uv.uv_map='Orbital';uv.location=(-1200,620)
    vis=nt.nodes.new('ShaderNodeVertexColor');vis.layer_name='Facial';vis.location=(-1270,382)
    face=nt.nodes.new('ShaderNodeTexImage');face.image=atlas('hide.png');face.location=(-975,615)
    mix=nt.nodes.new('ShaderNodeMixRGB');mix.location=(-690,445)
    base=nt.nodes['Image Texture']
    for socket in list(base.outputs[0].links):
        nt.links.new(mix.outputs[0],socket.to_socket)
    nt.links.new(uv.outputs[0],face.inputs[0])
    nt.links.new(vis.outputs[0],mix.inputs[0])
    nt.links.new(base.outputs[0],mix.inputs[1]);nt.links.new(face.outputs[0],mix.inputs[2])
    # Break up the tone and orientation of the small skin patches.
    grain=nt.nodes.new('ShaderNodeTexNoise');grain.location=(-1220,-296)
    grain.inputs['Scale'].default_value=10.3
    grain.inputs['Detail'].default_value=7.1
    grain.inputs['Roughness'].default_value=.69
    dapple=nt.nodes.new('ShaderNodeMixRGB');dapple.location=(-460,660)
    dapple.blend_type='MULTIPLY';dapple.inputs[0].default_value=.67
    nt.links.new(mix.outputs[0],dapple.inputs[1]);nt.links.new(grain.outputs[0],dapple.inputs[2])
    faded=nt.nodes.new('ShaderNodeMixRGB');faded.location=(-460,912)
    faded.inputs[0].default_value=.24 if not baby else .48
    faded.inputs[2].default_value=rgb('534f4a')
    nt.links.new(dapple.outputs[0],faded.inputs[1])
    nt.links.new(faded.outputs[0],next(n for n in nt.nodes if n.bl_idname=='ShaderNodeHueSaturation').inputs['Color'])
    dust=(.83+.205*ease((z-.17)/1.15)+.14*np.sin(11*x+3*z+np.cos(8*y))*
          np.cos(5*z+5*x)+.12*np.cos(9*z+4*x+3*y))
    tone(body,m,np.stack([dust,dust*1.034,dust*1.064,np.ones_like(x)],axis=1))

def ear_pigment(pinna,edge_count,small):
    m=pigmented('Pinna • blush','hide.png',.74,.85,.006,0,.67 if small else .84)
    pinna.data.materials[0]=m
    xyz=vertex_array(pinna)
    # Associate the landmarks around the scalloped rim with the skin folds.
    marks=[(471,81),(312,59),(160,98),(57,170),(34,286),(29,347),(30,426),
           (90,477),(228,617),(382,738),(451,719),(514,527),(498,311),(457,177)]
    boundary=np.array(smooth(marks[-1:]+marks+marks[:2],5)[5:-6])
    assert len(boundary)==edge_count
    centre=np.array([286,357])
    uv=np.array([centre+(boundary-centre)*(1-k/12.01) for k in range(13)]).reshape(-1,2)
    pad=np.full((len(xyz)-len(uv),2),320)
    attach_uv(pinna,np.vstack([uv,pad]))

def nose_pigment(obj,points,baby):
    m=pigmented('Trunk • compression folds','hide.png',.62,.47,.009 if baby else .014,0,.66)
    obj.data.materials[0]=m
    xyz=vertex_array(obj)
    x,y,z=xyz.T
    row=np.minimum(np.arange(len(x))//44,len(points)-1)
    along=np.array([q.z for q in points])[row]
    radius=np.array([q.w for q in points])[row]
    arc=(x-np.array([q.x for q in points])[row])/radius
    height=mirror((1.81-along)*2.73+.021*np.sin(x*18+y*5))
    u=1022+82*height+73*arc
    v=495+256*height-22*arc+8*np.sin(32*x+11*y)
    transition=ease((along-1.166)/.328)
    u=u*(1-transition)+(1088+95*arc-192*np.abs(y))*transition
    v=v*(1-transition)+np.clip(432-668*(z-1.892),215,763)*transition
    attach_uv(obj,np.stack([u,v],axis=1))
    wet=(.38+.62*ease((z-.09+.015*np.sin(x*91))/.37))*(1-.27*ease((z-1.24)/.43))
    tone(obj,m,np.stack([wet,wet*1.034,wet*1.051,np.ones_like(x)],axis=1))
    nt=m.node_tree
    matte=nt.nodes.new('ShaderNodeMapRange')
    matte.inputs['From Min'].default_value=.38
    matte.inputs['To Min'].default_value=.238
    matte.inputs['To Max'].default_value=.73
    matte.location=(-180,-630)
    nt.links.new(nt.nodes['Color Attribute'].outputs[0],matte.inputs[0])
    nt.links.new(matte.outputs[0],nt.nodes['Principled BSDF'].inputs['Roughness'])
