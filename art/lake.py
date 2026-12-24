# Dawn over a forest lake
random.seed(266)
group('06   /   First light • distant ridges')
def glow(name,c,e):
    m=mat(name,c)
    n=m.node_tree.nodes
    em=n.new("ShaderNodeEmission");em.location=(60,160)
    em.inputs[0].default_value=rgb(c);em.inputs[1].default_value=e
    m.node_tree.links.new(em.outputs[0],n.get('Material Output').inputs[0])
    m.cycles.emission_sampling='NONE'
    return m
sky=glow('Saffron sky','ffdd85',1.82)
sunxy=(-11.75,3.38)
cols=[]
rows=[]
for z in np.linspace(-6,19,64):
    row=[]
    for x in np.linspace(-128,128,401):
        row.append((x,47,z))
        rr=math.hypot(x-sunxy[0],z-sunxy[1])
        t=min(1,max(0,(z-.3)/12))
        color=np.array([1.54,.673,.18])*(1-t)+np.array([.059,.22,.34])*t
        color+=np.array([1,.61,.22])*6.8*exp(-rr*.53)
        cols.append((*color,1))
    rows.append(row)
rings(rows,sky,False,False)
skyobj=finish('Painted light')
skyobj.visible_shadow=False
att=skyobj.data.color_attributes.new(name='Dawn',type='FLOAT_COLOR',domain='POINT')
att.data.foreach_set('color',np.array(cols,dtype=np.float32).ravel())
node=sky.node_tree.nodes.new('ShaderNodeVertexColor');node.layer_name='Dawn';node.location=(-200,200)
sky.node_tree.links.new(node.outputs[0],sky.node_tree.nodes.get('Emission').inputs[0])
sunmat=glow('Solar disc','fff1af',28)
ball((-11.61,46,3.38),(.874,.03,.874),sunmat,96)
finish('Sun').visible_shadow=False
source('woodland')
random.seed(94)
# Distant egrets
birdmat=glow('Distant wings','573b2d',.8)
flock=rig('Passing egrets',(0,0,0))
for i in range(9):
    o=V((R(5.45,9.83),14,R(2.86,4.08)))
    for h in [-1,1]:
        d=R(.104,.195)
        tube([o,o+V((h*d*.44,0,.067)),o+V((d*h,0,R(.008,.136)))],[.012,.019,.0001],birdmat,6,4)
    wing=finish('Glide • %02d'%i,flock)
    wing.data.transform(Matrix.Translation(-o))
    wing.location=o
    wing.scale=(.87,1,.76)
    for beat in range(110):
        key(wing,'scale',beat*.3,(.87+.087*sin(i*1.6+beat*2.7),1,.45+.81*sin(beat*2.7+i*1.6)))
for t,x in [(0,0),(32,-4.4)]:key(flock,'location',t,(x,0,.08*x))
group('07   /   Water • brass & slate')
water=mat('Rippled jade','16433e',.46,.18,0,0,0,.37)
p=water.node_tree.nodes.get('Principled BSDF')
p.inputs['IOR'].default_value=1.334
nodes=water.node_tree.nodes
link=water.node_tree.links.new
aco=nodes.new('ShaderNodeTexCoord');aco.location=(-1010,150)
multi=nodes.new('ShaderNodeVectorMath');multi.operation='MULTIPLY';multi.inputs[1].default_value=(2.1,10.6,1);multi.location=(-800,140)
link(aco.outputs['Object'],multi.inputs[0])
tex=nodes.new('ShaderNodeTexNoise');tex.location=(-580,140)
tex.noise_dimensions='4D';tex.inputs['Scale'].default_value=1
tex.inputs['Detail'].default_value=3.7
for fr,v in [(1,0),(769,3.5)]:
    tex.inputs['W'].default_value=v;tex.inputs['W'].keyframe_insert(data_path='default_value',frame=fr)
link(multi.outputs[0],tex.inputs[0])
bump=nodes.new('ShaderNodeBump');bump.location=(-300,110)
bump.inputs['Strength'].default_value=.34;bump.inputs['Distance'].default_value=.042
link(tex.outputs[0],bump.inputs['Height']);link(bump.outputs[0],p.inputs['Normal'])
rings([[(-56,-20,0),(56,-20,0)],[(-56,48,0),(56,48,0)]],water,False,False)
finish('Lake • moving surface')
rocks=palette('Shale','263233 283338 473931 494341 544336 393634',.17,.63,.015,13)
moss=palette('Moss','436123 526b27 2d532b 667628 82822a',.06,.67,0,37)
def rock(x,y,z,w,d,hei,m=None):
    m=m or pick(rocks)
    n=18
    ang=R(-.3,.27)
    r=[R(.88,1.18) for i in range(n)]
    rows=[]
    for k,(s,h) in enumerate([(.87,0),(1,.31),(.988,.71),(.826,.92),(.66,.987),(.35,1)]):
        row=[]
        for j in range(n):
            a=2*pi*j/n
            f=r[j]*s*R(.974,1.026)
            row.append((x+w*f*cos(a)+ang*d*f*sin(a),y+d*f*sin(a),z+hei*(h+R(-.047,.027)*(k<5))))
        rows.append(row)
    rings(rows,m)

rock(0,-.35,-.04,1.21,.85,.5)
for i in range(74):
    x,y=R(-1.62,1.62),R(-1.28,.45)
    if abs(x)<.55 and y>-.89:continue
    size=R(.053,.39)
    rock(x,y,-.023,size,size*.85,R(.07,.22) if abs(x)>1 else R(.123,.33))
for x,y,w,r in [(6,6.6,2.98,1.98),(-7.8,7.9,2.87,2.49),(0,10,16,1.23)]:
    rock(x,y,-.35,w,r,.435,moss[2])
    for i in range(140):
        a=R(0,pi);f=R(.75,1.08)
        xx,yy=x+w*cos(a)*f,y-r*sin(a)*f
        d=R(.048,.277)
        rock(xx,yy,-.025,d*1.33,d,R(.047,.164),pick(rocks+moss))
islands=finish('Shale • outcrops',smooth=True)
roughness=bpy.data.textures.new('Broken sandstone',type='CLOUDS')
roughness.noise_scale=.165;roughness.noise_depth=3
sub=islands.modifiers.new('Water-worn edges','SUBSURF')
sub.levels=1;sub.render_levels=1
displace=islands.modifiers.new('Grain • outcrops','DISPLACE')
displace.texture=roughness;displace.strength=.043
# concentric ripples
shimmer=palette('Ripple edges','fcd784 a0c3a6 367971',.57,.27,.19)
for x,y in [(-5.13,6.13),(-6.33,6.74),(1,.1),(-2.8,-.25),(2.47,-1.15),(0,-.56)]:
    for i in range(4):
        rad=.34+i*.125+R(0,.045)
        for j in range(4):
            a=R(0,6.28)
            tube([(x+rad*cos(t),y+rad*sin(t),.004) for t in np.linspace(a,a+R(.56,1.55),25)],[.006*sin(pi*k/24)+.0001 for k in range(25)],pick(shimmer),4)
finish('Ripples • rings')
group('08   /   Banks • grasses, lotus & reeds')
greys=palette('Foliage','183e29 24583a 506e21 83942f 0d4a3d 1d422e 7a8a33 365331 16453b',.13,.49,.026)
cane=mat('Reed','acca58',.2,.49,.04)
lotus=palette('Lotus','c41a4a de4967 ea7b97 f5bcbc fcebdc',.13,.395,.13,0,220)
lily=palette('Lily pads','317342 478632 578737 295b32 387653',.25,.4,.03,14)
def tuft(o,h,count):
    for j in range(count):
        a=R(0,6.28)
        u=V((cos(a),sin(a),0))
        d=(Z*R(.35,1.3)+u*R(.06,1.03))*h
        leaf(o+u*h*R(0,.19),d,u.cross(Z),R(.005,.022)*sqrt(h),Z*h*R(.024,.19),pick(greys),detail=5,flute=.42)
for q in range(735):
    x=R(-14,14);y=R(8.25,10.14)
    tuft(V((x,y,.034)),R(.17,.68),13)
for q in range(305):
    h=pick([-1,1])
    x=R(3.48,8.3)*h
    y=R(4.85,5.85) if h==1 else R(7.63,8.53)
    if x<0:y+=1.03
    tuft(V((x,y,.025)),R(.08,.28) if abs(x)<6 else R(.29,.89),10)
for q in range(105):
    x=pick([-1,1])*R(.65,1.32)
    tuft(V((x,R(-.87,.17),.14)),R(.123,.42),9)
for i in range(380):
    x=R(-8.2,8.2)
    y=R(6.93,8.62)
    if x>4 and y<7.43:y+=1.36
    if x<0:y+=1.43
    h=R(.22,.83)
    q=V((x,y,0));d=V((R(-.262,.256),.092,h))
    tube([q,q+.43*d+Z*.069,q+d],[.004,.0028,.0012],pick(greys),4,2)
    for j in range(11):
        t=j*.008
        leaf(q+d+Z*t,d*.038+X*R(-.027,.027),X,.004,-Y*.012,pick([cane,bronze[1]]),detail=3)
finish('Reeds • light and shade')
def blossom(o,size):
    tube([o-Z*size*.84,o],[size*.021,size*.016],greys[1],7)
    for l,n in enumerate((11,9,7,5)):
        for i in range(n):
            a=(i+R(-.1,.1)+l*.42)*2*pi/n
            v=V((sin(a),cos(a),0));u=v.cross(Z)
            p=o+v*.035*size
            d=size*(v*(.79-.177*l)+Z*(.33+.162*l))*R(.91,1.08)
            leaf(p,d,u,size*(.216-l*.018),size*(-.095*Z+.053*v),lambda k,j: lotus[min(l+int(k>6),4)],detail=10,flute=.47,power=.69)
            # Hairline fluting inside each petal
            for j in [-.64,-.3,0,.3,.64]:
                line=[]
                for t in np.linspace(.09,.95,12):
                    w=size*(.216-l*.018)*sin(pi*t)**.69
                    pos=p+d*t+size*(-.095*Z+.053*v)*4*t*(1-t)
                    line.append(pos+u*w*j+d.cross(u).normalized()*(.47*abs(j)*w+.00034*size))
                tube(line,[size*.00255*sin(pi*k/11) for k in range(12)],lotus[min(4,l+1)],4)
    ball(o+Z*size*.412,(.165*size,.165*size,.1*size),gold,16)
    for i in range(24):
        a=i*pi/12
        ball(o+V((.18*cos(a),.18*sin(a),R(.45,.57)))*size,.025*size,bright,6)
def lily_pad(x,y,r):
    n=42;a0=R(0,pi*2)
    m=pick(lily)
    rows=[]
    for i in range(n+1):
        a=a0+i/n*(2*pi-.24)
        d=V((cos(a),sin(a),0))
        row=[V((x,y,.015))+d*f*r+Z*r*((.068+.031*sin(a*7)+.018*sin(a*13))*f**3) for f in (.01,.4,.8,1)]
        rows.append(row)
        if not i%4:tube(row,[r*.009,r*.007,r*.004,.0001],cane,4)
    rings(rows,m,False,False)
for x,y,r in [(-2.18,-1.16,.401),(-2.87,-.93,.235),(2.54,-1.093,.444),(1.93,-1.58,.228),(3.27,-.06,.253),(-3.63,.28,.237),(-1.41,-1.66,.16),(3.81,2.67,.16),(-3.74,3.55,.19),(-4.33,2.87,.116),(5.02,3.52,.16),(2.79,3.29,.178),(-2.84,2.16,.124)]:
    for i in range(12):
        lily_pad(x+R(-.86,.86),y+R(-.48,.48),R(.089,.347))
    blossom(V((x,y,r*R(.54,.71))),r)
finish('Lotus • pink and pearl')
for h in [-1,1]:
    for j in range(80):
        x=R(3.21,4.68)*h
        y=R(-3.77,-1.43)
        tuft(V((x,y,-.047)),R(.2,.52)*(abs(x)-1.83),8)
    for j in range(72):
        x=R(1.75,4.6)*h
        y=R(-3.34,-2.43)
        o=V((x,y,-.082))
        d=V((R(-.71,.71),R(-.42,.42),R(.14,.467)*max(.31,abs(x)-2)))
        leaf(o,d,V((1,0,-.36)),R(.081,.224),Z*R(.025,.22),pick(greys[:5]),cane,9,.35)
finish('Near bank • leaves')
source('forest')
