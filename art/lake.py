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
        color=np.array([1.42,.693,.249])*(1-t)+np.array([.059,.22,.34])*t
        # Stretched cloud streaks in the higher, cooler sky.
        mist=noise.fractal(V((x*.094,z*1.45,.732)),1.1,2.07,4)
        haze=max(0.,min(1.,.41+mist))*.146*min(1.,max(0.,(z-1)/7))
        color=color*(1-haze)+haze*np.array([1.7,1.09,.61])
        color+=np.array([1,.61,.22])*5.3*exp(-rr*.44)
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
ball((-11.61,46,3.38),(.697,.03,.697),sunmat,96)
finish('Sun').visible_shadow=False
source('woodland')
source('water')
rocks=palette('Shale','282824 4c4135 453627 37352f 51412e 352e29',.17,.63,.015,13)
moss=palette('Moss','48391e 534b33 514534 4d5327 495233',.06,.67,0,37)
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
roughness.noise_scale=.093;roughness.noise_depth=5
sub=islands.modifiers.new('Water-worn edges','SUBSURF')
sub.levels=1;sub.render_levels=1
displace=islands.modifiers.new('Grain • outcrops','DISPLACE')
displace.texture=roughness;displace.strength=.078
# Directional bedding on wet rocks breaks the otherwise even highlights.
for m in rocks+moss:
    nt=m.node_tree
    g=nt.nodes['Noise Texture']
    g.inputs['Scale'].default_value=25
    g.inputs['Detail'].default_value=7
    g.inputs['Roughness'].default_value=.693
    g.inputs['Distortion'].default_value=.321
    axis=nt.nodes.new('ShaderNodeVectorMath');axis.operation='MULTIPLY'
    axis.inputs[1].default_value=(.97,1.14,3.32)
    axis.location=(-865,-239)
    nt.links.new(nt.nodes['Texture Coordinate'].outputs['Object'],axis.inputs[0])
    nt.links.new(axis.outputs['Vector'],g.inputs['Vector'])
    nt.nodes['Bump'].inputs['Strength'].default_value=.644
    nt.nodes['Bump'].inputs['Distance'].default_value=.024
    nt.nodes['Principled BSDF'].inputs['Metallic'].default_value=.019
group('08   /   Banks • grasses, lotus & reeds')
greys=palette('Foliage','2b361c 414620 554f21 888346 293c24 454321 847644 4b5a2d 38442c',.13,.49,.026)
cane=mat('Reed','acca58',.2,.49,.04)
def tuft(o,h,count):
    for j in range(count):
        a=R(0,6.28)
        u=V((cos(a),sin(a),0))
        d=(Z*R(.35,1.3)+u*R(.06,1.03))*h
        leaf(o+u*h*R(0,.19),d,u.cross(Z),R(.003,.016)*sqrt(h),Z*h*R(.024,.19),pick(greys),detail=5,flute=.42)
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
source('lotus')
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
foreground=finish('Near bank • leaves')
# Keep small out-of-focus stems at the lower edges of both telephoto shots.
for pt in foreground.data.vertices:
    pt.co.z*=.382 if pt.co.x<0 else .463
source('forest')
source('shore')
source('rushes')
