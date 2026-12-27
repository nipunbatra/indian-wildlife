"""Sacred lotus. Curved petals and receptacles, spreading leaves, nectar and dew."""
group('08c   /   Lotus beds')
random.seed(781)
stem=mat('Lotus • stem','53602c',0,.56,.008,81)
ochre=mat('Pollen • gold','fbb52c',0,.62,.065,172)
pollen_tip=palette('Anther','ffdb6e f7c134 fff1b5 f1a828',0,.52,.095)
disk=mat('Receptacle • new','e9bb35',0,.52,.073,115)
stigma=mat('Stigma • pits','89602a',0,.54,0,201)
dew=mat('Dew • clear','e9f3e9',0,.068)
lens=dew.node_tree.nodes['Principled BSDF']
lens.inputs['Transmission Weight'].default_value=.962
lens.inputs['IOR'].default_value=1.333
petal=mat('Lotus • blush','e98ba1',0,.486)
node=petal.node_tree.nodes
connect=petal.node_tree.links.new
petal_bsdf=node['Principled BSDF']
petal_bsdf.inputs['Specular IOR Level'].default_value=.25
petal_bsdf.inputs['Sheen Weight'].default_value=.107
colour=node.new('ShaderNodeVertexColor')
colour.layer_name='Blush';colour.location=(-691,526)
connect(colour.outputs[0],petal_bsdf.inputs[0])
thin=node.new('ShaderNodeBsdfTranslucent');thin.location=(0,-285)
connect(colour.outputs[0],thin.inputs[0])
blend=node.new('ShaderNodeMixShader');blend.location=(287,48)
blend.inputs[0].default_value=.346
connect(petal_bsdf.outputs[0],blend.inputs[1])
connect(thin.outputs[0],blend.inputs[2])
connect(blend.outputs[0],node['Material Output'].inputs[0])

# Veins converge with the narrowing petal. They change transmission and
# relief together, so the sun can reveal them through either surface.
coords=node.new('ShaderNodeTexCoord');coords.location=(-1460,-32)
freq=node.new('ShaderNodeVectorMath');freq.operation='MULTIPLY';freq.location=(-1230,-14)
freq.inputs[1].default_value=(54,2.87,1)
connect(coords.outputs['UV'],freq.inputs[0])
veins=node.new('ShaderNodeTexNoise');veins.location=(-1008,32)
veins.inputs['Scale'].default_value=1.
veins.inputs['Detail'].default_value=3.7
veins.inputs['Distortion'].default_value=.186
connect(freq.outputs[0],veins.inputs[0])
ridge=node.new('ShaderNodeBump');ridge.location=(-502,-100)
ridge.inputs['Distance'].default_value=.00078
ridge.inputs['Strength'].default_value=.243
connect(veins.outputs[0],ridge.inputs['Height'])
connect(ridge.outputs[0],petal_bsdf.inputs['Normal'])
wash=node.new('ShaderNodeMixRGB');wash.blend_type='MULTIPLY';wash.location=(-269,349)
wash.inputs[0].default_value=.63
intensity=node.new('ShaderNodeMapRange');intensity.location=(-760,274)
intensity.inputs[3].default_value=.53;intensity.inputs[4].default_value=1.41
connect(veins.outputs[0],intensity.inputs[0])
connect(colour.outputs[0],wash.inputs[1]);connect(intensity.outputs[0],wash.inputs[2])
connect(wash.outputs[0],petal_bsdf.inputs[0]);connect(wash.outputs[0],thin.inputs[0])

def nod(flower,phase,amp):
    for i in range(130):
        t=i/4
        pulse=.81+.18*sin(.81*t+phase)
        key(flower,'rotation_euler',t,(amp*pulse*sin(2.18*t+phase),
            amp*(.71*cos(1.91*t+phase)+.21*sin(t*4.38)),.3*amp*cos(1.7*t+phase)))

def bloom(x,y,size,opened,tilt,hero):
    # Use the hollow stem as the pivot. All the floral parts stay together.
    foot=V((x,y,0))
    origin=foot+Z*size*.618
    frame=Euler(tilt).to_matrix()
    up=frame@Z
    root=rig('Lotus • nod',foot)
    tube([foot-Z*.089,foot+Z*size*.36-X*size*.036,origin+up*.039],
         [size*.016,size*.021,size*.032],stem,11,5)
    for ring in range(5):
        a=ring*2.399
        d=frame@V((cos(a),sin(a),0))
        leaf(origin-up*size*.025,d*size*.47+up*size*.086,up.cross(d),
             size*.14,-up*size*.046,stem,detail=15,flute=.26,power=.79)
    finish('Sepals and stem',root,origin=foot)
    dyes=[];uvs=[]
    for layer,count in enumerate([10,9,8,6] if opened>.63 else [8,7,5]):
        for i in range(count):
            a=2*pi*(i+.342*layer+R(-.123,.123))/count
            ray=frame@V((cos(a),sin(a),0))
            across=up.cross(ray)
            spread=opened*R(.882,1.046)*(.914-layer*.119)
            lift=(1.03-opened*.774+.129*layer)*R(.865,1.08)
            curve=R(-.034,.096)
            bend=R(-.066,.068)
            wave=R(0,2*pi)
            pink=R(.76,1.04)
            width=R(.213,.269)*(1-layer*.065)
            def point(t,v):
                # A rounded spoon, with recurved tips on the outer whorl.
                w=width*(.74+.42*t)*max(.00013,sin(pi*t))**.713
                cup=.39*w*v*v+(.012*sin(10*t+wave)+bend*t)*v*sin(pi*t)
                veins=.0016*sin(42*v+2*t+wave)*sin(pi*t)
                rad=.079+spread*(1-(1-t)**1.21)+.033*sin(pi*t)
                z=lift*t**1.54+.026*layer+cup+veins+.078*sin(pi*t)*t-curve*t**7
                return origin+size*(ray*(rad-.61*cup)+up*z+across*(w*v+bend*t*t))
            rows=[]
            n,m=(32,27) if hero else (18,13)
            for j in range(n+1):
                t=j/n
                rows.append([])
                for k in range(m):
                    v=k*2/(m-1)-1
                    rows[-1].append(point(t,v))
                    uvs.append((.5+.43*v+.00185*sin(wave*2+9*t),t+.14*sin(a)))
                    ridge=max(0,cos(42*v+2*t+wave))**6
                    pigment=min(1,pink*(.065+.72*t**2.74+.13*abs(v)**4
                                  +.088*ridge*sin(t*pi)+.076*sin(3*t+wave)+.115*(3-layer)))
                    a0=np.array([.983,.865,.754]) if t>.22 else np.array([.983,.828,.62+.134*t/.22])
                    a1=np.array([.831,.046,.168])
                    dyes.append((*(a0*(1-pigment)+a1*pigment),1))
            rings(rows,petal,False,False)
            if hero and layer<3:
                for _ in range(5 if rand()<.31 else 1):
                    t=R(.48,.839);v=R(-.689,.69)
                    nrm=(point(t+.003,v)-point(t,v)).cross(point(t,v+.003)-point(t,v)).normalized()
                    size_bead=size*R(.0026,.0135)
                    # Place beads on the surface normal even on curled petals.
                    ball(point(t,v)+nrm*(size_bead*.68),size_bead,dew,12)
                    uvs.extend([(0.,0.)]*(len(vs)-len(uvs)))
                    dyes.extend([(1,1,1,1)]*(len(vs)-len(dyes)))
    flower=finish('Blush • curved petals',root,origin=foot)
    mesh=flower.data
    idx=np.empty(len(mesh.loops),np.int32)
    mesh.loops.foreach_get('vertex_index',idx)
    mesh.uv_layers.new(name='Veins').data.foreach_set('uv',np.asarray(uvs,dtype=np.float32)[idx].ravel())
    att=flower.data.color_attributes.new(name='Blush',type='FLOAT_COLOR',domain='POINT')
    att.data.foreach_set('color',np.asarray(dyes,dtype=np.float32).ravel())
    center=origin+up*size*.448
    if root.name=='Lotus • nod':
        global landing_parent,landing_point,landing_orientation
        landing_parent=root
        landing_point=center-foot+up*.0017
        landing_orientation=tilt
    tube([origin,origin+up*size*.24,center-up*size*.026,center],
         [size*.076,size*.087,size*.147,size*.143],disk,46,5)
    tangent=frame@X;normal=frame@Y
    for j in range(21):
        a=j*2.39996
        q=center+(tangent*cos(a)+normal*sin(a))*sqrt(j)*size*.0271
        ball(q+up*.002*size,size*.0142,ochre,16)
        ball(q+up*.0149*size,(size*.0076,size*.0081,size*.0026),stigma,14,tilt)
        if hero:
            for l in range(8):
                alpha=l*pi*.25
                ball(q+up*size*.0149+(tangent*cos(alpha)+normal*sin(alpha))*size*.0069,
                     size*.00243,ochre,6)
    for i in range(148 if hero else 68):
        a=i*2.39996
        d=frame@V((cos(a),sin(a),0))
        pos=origin+d*size*.119+up*size*.121
        end=origin+size*(d*R(.173,.309)+up*R(.335,.47))
        tube([pos,pos.lerp(end,.65)-up*.023*size,end],[size*.007,size*.005,size*.003],ochre,5,3)
        tube([end,end+size*(up*.032+d*R(.018,.042)),end+size*(up*.053+d*.033)],
             [size*.006,size*.012,size*.004],pick(pollen_tip),7,2)
        if hero:
            # Fine grains sit on the anther and spill onto the seed cup.
            rng=random.Random(5789+i)
            for j in range(22):
                a=rng.uniform(0,2*pi)
                o=tangent*cos(a)+normal*sin(a)
                if j<15:
                    f=rng.uniform(.13,.89)
                    spot=end+size*(up*(.027+.026*f)+d*(.011+.019*f)+o*.0105)
                else:
                    spot=center+o*size*rng.uniform(.008,.14)+up*.0003
                ball(spot,size*rng.uniform(.0008,.00249),rng.choice(pollen_tip),5)
    finish('Yellow filaments • seed cup',root,origin=foot)
    nod(root,R(0,6.28),.054 if hero else .079)


# Each peltate leaf has a shallow saucer, a fluted margin and branching veins.
greens=palette('Lotus • leaf','344a30 45572b 435932 4b622d 365039 435527 5d5e2d',0,.692,.003,34)
vein=mat('Leaf • midrib','768040',0,.616,0,42)
rust=mat('Leaf • freckle','664023',0,.652,0,69)
occupied=[]
def pad(x,y,r):
    if any(math.hypot(x-u,y-v)<.885*(r+w) for u,v,w in occupied):return
    occupied.append((x,y,r))
    col=pick(greens)
    col.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.27
    phase=R(0,6.28)
    height=R(.016,.138)
    a=R(0,6.28)
    def at(t,b):
        roll=.025*sin(4*b+a)+.013*cos(12*b)+.006*sin(24*b+phase)
        radius=1+.069*sin(b*4+phase)+roll
        z=.003+height*t*t+.65*roll*t**4+.036*t*cos(b+phase)
        return V((t*radius*cos(b),.943*t*radius*sin(b),z))*r
    rows=[]
    for i in range(12):
        rows.append([at(.001+.999*i/11,j*pi/56) for j in range(112)])
    rings(rows,col,True,False)
    for i in range(17):
        b=phase+i*2*pi/17
        curve=R(-.071,.074)
        path=[at(t,b+curve*t) for t in np.linspace(.012,.897,10)]
        tube(path,[r*(.0067-.000714*k) for k in range(10)],vein,4)
        for side in (-1,1):
            split=R(.49,.721)
            tube([at(split+t*(.946-split),b+curve*split+side*.132*t*t) for t in (0,.35,.71,1)],
                 [r*.0029,r*.0021,r*.001,r*.0001],vein,4)
    for j in range(11):
        b=R(0,2*pi)
        spot=at(R(.33,.94),b)
        if rand()<.47:
            rad=r*R(.006,.028)
            ball(spot,(rad,rad,rad*.168),rust,8)
        else:
            rad=r*R(.004,.018)
            ball(spot+Z*rad*.68,rad,dew,10)
    obj=finish('Lotus • shield leaf')
    for i in range(161):
        t=i/5
        key(obj,'location',t,(x+.009*sin(1.6*t+phase),y+.005*cos(2.21*t+a),
                              .0081+.0035*sin(4.72*t+a)+.002*sin(6*t+phase)))
        key(obj,'rotation_euler',t,(.016*cos(3.93*t+phase),.023*sin(4.31*t+a),a+.025*cos(t+phase)))

clumps=[(-2.18,-1.16,.401),(2.54,-1.093,.444),(1.93,-1.58,.228),(3.27,-.06,.253),
        (-3.63,.28,.237),(-1.41,-1.66,.16),(3.81,2.67,.16),(-3.74,3.55,.19),
        (-4.33,2.87,.116),(5.02,3.52,.16),(2.79,3.29,.178),(-2.84,2.16,.124)]
for i,(x,y,r) in enumerate(clumps):
    if i!=2:
        angle=(.268,-.131,-.081) if not i else (R(-.24,.33),R(-.23,.26),R(0,6.28))
        openness=1 if i==0 else (.43 if i in [3,8] else R(.718,.981))
        bloom(x,y,r*.84,openness,angle,i in (0,1,7))
    for j in range(17):
        pad(x+R(-.88,.89),y+R(-.513,.61),R(.091,.295))
for pos in [(-2.645,-1.003,.128),(-3.49,3.671,.107),(2.961,-.803,.121)]:
    bloom(*pos,.32,(.11,.213,.22),False)
