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
    # Cream markings are pigment on the remeshed surface, so they wrap around
    # the ribs and stay flush at grazing angles.
    mesh=obj.data
    ab=np.empty(len(mesh.vertices)*3,np.float32)
    mesh.vertices.foreach_get('co',ab)
    x,y,z=ab.reshape(-1,3).T
    y=np.abs(y)
    rng=np.random.default_rng(178)
    def soft(v):return np.clip(.5+v,0,1)
    c=np.ones((len(x),4),np.float32)
    def tint(hexcode,a):
        c[:,:3]+=(np.array(rgb(hexcode)[:3])-c[:,:3])*a[:,None]
    tint('ac683e',np.ones_like(x))
    tint('60361f',.86*soft((z-1.2)*4))
    tint('452716',soft((z-1.302)*15)*soft((.047-y)*45)*soft((x+.55)*12))
    tint('733a20',soft((-.33-x)*6)*.68)
    tan=soft((.93-z+np.sin(x*4)*.023)*18)
    tint('e5c596',tan*soft((.293-np.abs(x))*37))
    tint('e1bf96',soft((.128-y)*21)*soft((z-1.13)*6)*soft((-.642-x)*21))
    tint('77523a',.7*soft((.69-z)*3))
    tint('38281b',soft((.206-z)*11))
    tint('f1d7af',.87*soft((z-.133)*13)*soft((.239-z)*15))
    spots=np.zeros_like(x)
    for j in range(7):
        for p in np.arange(-.57,.615,.092+j*.006):
            a=p+R(-.02,.023)+.022*(j%2)
            b=.945+j*.064+.039*sin(4*a+.8)+.054*abs(a)+R(-.012,.012)
            if j==6:b-=.023
            if rng.random()<.085:continue
            xwidth=R(.009,.027);zwidth=R(.009,.02)
            if j==5 or j==6:xwidth*=.73;zwidth*=.8
            mask=(abs(x-a)<xwidth*1.3)&(abs(z-b)<zwidth*1.4)&(y>.084)
            r=((x[mask]-a)/xwidth)**2+((z[mask]-b)/zwidth)**2
            spots[mask]=np.maximum(spots[mask],soft((1-r)*1.65))
    tint('e7ce9f',spots)
    c[:,:3]*=rng.uniform(.84,1.16,size=(len(x),1))
    att=mesh.color_attributes.new(name='Pelage',type='FLOAT_COLOR',domain='POINT')
    att.data.foreach_set('color',c.ravel())
    nt=mesh.materials[0].node_tree
    p=nt.nodes.get('Principled BSDF')
    p.inputs['Sheen Weight'].default_value=.14
    vc=nt.nodes.new('ShaderNodeVertexColor');vc.layer_name='Pelage';vc.location=(-720,350)
    mix=nt.nodes.get('Mix');mix=mix or next(n for n in nt.nodes if n.bl_idname=='ShaderNodeMixRGB')
    mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.68
    nt.links.new(vc.outputs[0],mix.inputs[1])
    nt.links.new(nt.nodes.get('Noise Texture').outputs[0],mix.inputs[2])
    # Directional guard hairs
    nc=np.empty(len(x)*3,np.float32);mesh.vertices.foreach_get('normal',nc)
    for k in rng.choice(len(x),size=min(55000,len(x)),replace=False):
        n=V(nc[k*3:k*3+3]);o=V(ab[k*3:k*3+3])
        if n.y>.42 or o.z<.17:continue
        tangent=V((.78,0,-.57)) if o.z>.88 else -Z
        u=tangent.cross(n).normalized()
        d=(tangent-n*tangent.dot(n))*R(.012,.033)
        col=milk if spots[k]>.5 or c[k,0]>.6 else (pick(fur_dark) if c[k,0]<.21 else pick(fur_tan))
        ribbon([o-n*.001,o+.65*d+n*.003,o+d+n*R(.002,.0065)],[u*.0009,u*.0007,u*.00002],col)
    finish('Directional guard hairs',obj.parent).location=obj.location.copy()
