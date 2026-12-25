"""Animal skin and fur. All patterns are bound to object space."""
def weathered(m):
    nt=m.node_tree
    p=nt.nodes.get('Principled BSDF')
    def node(typ,pos):
        obj=nt.nodes.new(typ);obj.location=pos
        return obj
    connect=nt.links.new
    pos=nt.nodes.get('Texture Coordinate').outputs['Object']
    grain=nt.nodes.get('Noise Texture')
    grain.inputs['Detail'].default_value=7
    grain.inputs['Roughness'].default_value=.69
    warp=node('ShaderNodeTexNoise',(-1380,-550))
    warp.inputs['Scale'].default_value=8.5
    connect(pos,warp.inputs[0])
    amount=node('ShaderNodeVectorMath',(-1100,-520))
    amount.operation='MULTIPLY_ADD'
    amount.inputs[1].default_value=(.066,.066,.066)
    connect(warp.outputs[1],amount.inputs[0]);connect(pos,amount.inputs[2])
    mapping=node('ShaderNodeVectorMath',(-850,-550))
    mapping.operation='MULTIPLY';mapping.inputs[1].default_value=(.81,1.1,1.66)
    connect(amount.outputs[0],mapping.inputs[0])
    v=node('ShaderNodeTexVoronoi',(-590,-540));v.feature='DISTANCE_TO_EDGE'
    v.inputs['Scale'].default_value=16
    connect(mapping.outputs[0],v.inputs[0])
    b=node('ShaderNodeBump',(-240,-500))
    b.inputs['Strength'].default_value=.29;b.inputs["Distance"].default_value=.016
    connect(v.outputs[0],b.inputs['Height'])
    connect(nt.nodes.get('Bump').outputs[0],b.inputs['Normal'])
    connect(b.outputs[0],p.inputs['Normal'])
    p.inputs['Sheen Weight'].default_value=.039
    # Large patches of dry mud interrupt the fine cellular pattern.
    tint=node('ShaderNodeMixRGB',(-160,355))
    tint.blend_type='MULTIPLY'
    tint.inputs[0].default_value=.68
    ramp=node('ShaderNodeValToRGB',(-610,538))
    ramp.color_ramp.elements[0].position=.31
    ramp.color_ramp.elements[0].color=(.21,.235,.261,1)
    ramp.color_ramp.elements[1].position=.69
    ramp.color_ramp.elements[1].color=(1.71,1.39,1.12,1)
    spot=node('ShaderNodeTexNoise',(-990,482))
    spot.inputs['Scale'].default_value=3.5
    spot.inputs['Detail'].default_value=6.5
    spot.inputs['Roughness'].default_value=.648
    connect(pos,spot.inputs[0])
    connect(spot.outputs[0],ramp.inputs[0])
    connect(p.inputs[0].links[0].from_socket,tint.inputs[1])
    connect(ramp.outputs[0],tint.inputs[2])
    connect(tint.outputs[0],p.inputs[0])


def deer_coat(obj):
    # A separate UV channel places the spots across the flanks. A wash
    # blends the two channels below the belly, along the spine and at the legs.
    xyz=vertex_array(obj)
    x,y,z=xyz.T
    m=pigmented('Chital • undercoat','profiles.png',.795,.867,.00023,0,.853)
    obj.data.materials[0]=m
    # Map along the neck in its rest pose. Vary the two sample directions
    # independently to avoid an engraved herringbone on the extending throat.
    u=11.97*x+6.83*z-1.182*y+.042*np.sin(27*x-16*z+31*y)
    v=7.34*x-14.17*z+7.08*y+.033*np.sin(39*z+27*x)
    attach_uv(obj,np.stack([393+151*mirror(u),890+121*mirror(v)],axis=1))
    mesh=obj.data
    nt=m.node_tree
    nt.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.081
    back=ease((z-1.17)/.26)
    rump=np.clip((x-.41)*6,0,1)
    cream=ease((.981-z+.018*np.sin(13*x))/.091)*ease((.41-np.abs(x))/.125)
    mane=ease((-x-.51)/.344)
    cream=np.maximum(cream,mane*ease((1.204-.17*(x+.87)-z)/.126)*ease((.144-np.abs(y))/.116))
    back=back*(1-mane)+mane*.56*ease((z-1.261)/.151)
    u=mirror((x-.367)*1.604+.044*np.cos(13*z+4*x)+y*.237+.022*np.sin(19*x+15*z))
    v=mirror((z-.91)*1.972-.054*np.sin(x*6)-.121*y+.031*np.cos(17*x+.9))
    hand=np.stack([633+615*u,805+442*v],axis=1)
    order=np.empty(len(mesh.loops),np.int32);mesh.loops.foreach_get('vertex_index',order)
    coords=hand[order]/1254.
    coords[:,1]=1-coords[:,1]
    mesh.uv_layers.new(name='Dapple').data.foreach_set('uv',coords.astype(np.float32).ravel())
    mesh.uv_layers[0].active_render=True
    mask=ease((z-.929-.027*np.sin(x*11))/.093)*ease((x+.732)/.13)*ease((.663-x)/.076)
    edge=mesh.color_attributes.new(name='Belly',type='FLOAT_COLOR',domain='POINT')
    edge.data.foreach_set('color',np.repeat(mask.astype(np.float32),4))
    uv=nt.nodes.new('ShaderNodeUVMap');uv.uv_map='Dapple';uv.location=(-1260,725)
    col=nt.nodes.new('ShaderNodeVertexColor');col.layer_name='Belly';col.location=(-1280,423)
    dapples=nt.nodes.new('ShaderNodeTexImage');dapples.image=atlas('hide.png');dapples.location=(-964,682)
    mix=nt.nodes.new('ShaderNodeMixRGB');mix.location=(-716,505)
    base=nt.nodes['Image Texture']
    for link in list(base.outputs[0].links):
        nt.links.new(mix.outputs[0],link.to_socket)
    nt.links.new(uv.outputs[0],dapples.inputs[0]);nt.links.new(col.outputs[0],mix.inputs[0])
    under=nt.nodes.new('ShaderNodeMixRGB')
    under.location=(-939,308)
    under.inputs[0].default_value=.652
    under.inputs[2].default_value=rgb('815036')
    nt.links.new(base.outputs[0],under.inputs[1])
    nt.links.new(under.outputs[0],mix.inputs[1]);nt.links.new(dapples.outputs[0],mix.inputs[2])
    cream=np.maximum(cream,.77*rump*ease((.163-np.abs(y))/.087))
    tonelevel=(.79-.61*back-.25*ease((.69-z)/.61))*(1-.4*ease((.22-z)/.126))
    wash=np.stack([tonelevel+cream*1.02,tonelevel+cream*2.16,tonelevel+cream*3.45,
                   np.ones_like(x)],axis=1)
    tone(obj,m,wash)
    # Lay a separate coat of real strands along the contour. Thin these
    # over the flanks so the short spotted undercoat remains visible.
    nc=np.empty_like(xyz);mesh.vertices.foreach_get('normal',nc.ravel())
    rng=np.random.default_rng(178)
    for k in rng.choice(len(x),size=min(69000,len(x)),replace=False):
        n=V(nc[k]);o=V(xyz[k])
        if n.y>.42 or o.z<.17 or (abs(n.y)>.68 and rng.random()<(.27 if o.x<-.73 else .83)):continue
        tangent=V((.78,0,-.51)) if o.z>.88 else -Z
        u=tangent.cross(n).normalized()
        d=(tangent-n*tangent.dot(n))*R(.01,.027)
        if o.x<-.588 and o.z>.94:
            d=V((.009,-.001,.003))*R(.45,1.11)
            d-=n*d.dot(n)
            u=d.cross(n).normalized()
        col=milk if cream[k]>.6 else (pick(fur_dark) if tonelevel[k]<.48 else pick(fur_tan))
        ribbon([o-n*.001,o+.65*d+n*.003,o+d+n*R(.002,.0065)],
               [u*.000248,u*.000191,u*.00002],col)
    hairs=finish('Directional guard hairs',obj.parent)
    hairs.location=obj.location.copy()
    return hairs
