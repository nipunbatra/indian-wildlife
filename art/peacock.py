source('train')
group('03   /   Peacock • mantle & crown')
random.seed(189)
scale=palette('Scutes','514638 716354 615749 51483c',0,.69,0,93)
for h in (-1,1):
    x=h*.128
    y=-.43+h*.061
    tube([(x,y,.476),(x*.96,y+.128,.782),(x*.94,y+.076,.846),(x*.94,y,.99)],[.024,.019,.032,.067],scale[1],12,4)
    for j in range(18):
        ball((x,y+.0069*j-.009,.499+.0159*j),(.018,.013,.0075),pick(scale),12,(-.355,0,0))
    for a in (-.75,0,.76,3.14):
        d=V((sin(a+h*.18),-cos(a+h*.18),0))*(.235 if not a else .149)
        o=V((x,y,.482))
        tube([o,o+d*.4+Z*.003,o+d*.84-Z*.013,o+d-Z*.021],[.018,.014,.009,.006],scale[1],9,4)
        tube([o+d*.94-Z*.017,o+d*1.06-Z*.018,o+d*1.145-Z*.03],[.009,.006,.0001],scale[0],7,4)
        for j in range(8):
            t=j*.103+.103
            ball(o+d*t+Z*(.006-.015*t*t),(.013-t*.005,.01,.008),pick(scale),8)
    q=V((x,y+.039,.571))
    tube([q,q+Y*.039,q+Y*.065+Z*.026],[.012,.009,.0002],scale[0],9,4)
finish('Tarsi • claws & spurs')

# The outer contour is sampled again at each row of pennaceous feathers.
indigo=palette('Throat','011334 051b39 082154 031a36 061f39 09274b',.14,.52,.022,150)
breast=palette('Iridescent breast','022c67 002965 02488c 003c82 023679 033985 004997 044782',.28,.46,.018,160,297)
flank=palette('Neck • edge','004670 00557b 003a81 007992 006494',.3,.43,.06,130,380)
coverts=palette('Mantle','123b32 067161 155c46 274931 218464 1e653d 7b8639',.25,.43,.04,100)
barring=palette('Barred scapulars','262526 3a2e24 66492a 85673d b8a071 d0b288',.05,.62,.01,92)
contour=[(0,-.17,.771,.01,.01),(0,-.18,.823,.188,.244),(0,-.21,1.017,.328,.424),(-.02,-.237,1.229,.343,.426),(-.04,-.307,1.422,.246,.307),(-.054,-.404,1.602,.16,.199),(-.04,-.468,1.804,.116,.141),(.013,-.508,2.024,.091,.105),(.068,-.535,2.2,.08,.092),(.087,-.542,2.322,.086,.091),(.12,-.55,2.367,.068,.079),(.148,-.55,2.4,.01,.01)]
profile(contour,indigo[0],64,6)
samples=smooth(contour,10)
def neck(z):
    for a,b in zip(samples,samples[1:]):
        if a[2]<=z<=b[2]:return a+(b-a)*((z-a[2])/(b[2]-a[2]))
    return samples[-1]
for i in range(74):
    z=.806+i*.0207
    x,y,_,r,d=neck(z)
    num=int(23+r*66)
    for j in range(num):
        a=2*pi*(j+.5*(i%2)+R(-.22,.22))/num
        if sin(a)>.71:continue
        n=V((cos(a),sin(a),0))
        u=V((-sin(a),cos(a),0))
        color=indigo if z<R(.995,1.205) else (flank if abs(cos(a))>R(.77,1) and z>1.37 else breast)
        col=pick(color); width=pi*(r+.011)/num*R(1.12,1.58)
        rows=[];rise=R(.039,.07);zz0=z+R(-.008,.008)
        for t,f in [(0,.19),(.15,.831),(.36,1),(.68,.91),(1,.55)]:
            tx,ty,zz,rx,ry=neck(zz0+rise*t)
            o=V((tx+rx*cos(a),ty+ry*sin(a),zz))+n*(.003+.015*(1-t))
            rows.append([o+u*(v*f*width)+n*(.0035*(1-v*v)*f)+Z*(.005*v*v) for v in (-1,-.5,0,.5,1)])
        rings(rows,col,False,False)
        for k in range(14):
            v=(k+.5)*4/14
            c=pick(color)
            tip=rows[1][int(v)].lerp(rows[1][int(v)+1],v%1)-Z*R(.004,.021)+n*.004
            ribbon([rows[3][2]+n*.002,rows[2][2].lerp(tip,.55)+n*.002,tip],[u*.00036,u*.00063,u*.00001],c)
throat=finish('Breast • overlapping vanes and down')
# Follow the down along the curved neck, keeping the UVs fixed as it bends.
blue=pigmented('Neck • lapis down','profiles.png',.52,.91,.0016,.23)
tx,ty,tz=vertex_array(throat).T
# Give each vane its own patch and align the grain with the downward sweep.
start=len(tx)-((len(tx)-len(smooth(contour,6))*64)//109)*109
swatches=np.zeros((len(tx),2),np.float32)
patch_rng=np.random.default_rng(1919)
for at in range(start,len(tx),109):
    span=slice(at,at+109)
    y=(tz[span]-tz[span].mean())
    radial=tx[span]+.38*ty[span]
    swatches[span,0]=np.clip(patch_rng.uniform(76,121)+2110*y,11,194)
    swatches[span,1]=np.clip(patch_rng.uniform(383,501)-1800*(radial-radial.mean())-1150*y,299,562)
attach_uv(throat,swatches)
# Modulate the thin-film colour across the breast. A change of angle
# brings out teal at the edges and deeper blue at the throat.
nt=blue.node_tree
p=nt.nodes['Principled BSDF']
p.inputs['Sheen Weight'].default_value=.018
p.inputs['Thin Film Thickness'].default_value=286
p.inputs['Thin Film IOR'].default_value=1.498
layer=nt.nodes.new('ShaderNodeLayerWeight');layer.location=(-1014,611)
layer.inputs['Blend'].default_value=.35
scale_hue=nt.nodes.new('ShaderNodeMapRange');scale_hue.location=(-602,600)
scale_hue.inputs['To Min'].default_value=.504
scale_hue.inputs['To Max'].default_value=.431
tint=next(q for q in nt.nodes if q.bl_idname=='ShaderNodeHueSaturation')
nt.links.new(layer.outputs['Facing'],scale_hue.inputs[0])
nt.links.new(scale_hue.outputs[0],tint.inputs['Hue'])
tint.inputs['Value'].default_value=.656
tint.inputs['Saturation'].default_value=1.024
# Graduate the lapis feathers into the black lower breast.
colour=throat.data.color_attributes.new(name='Bib',type='FLOAT_COLOR',domain='POINT')
v=.134+.866*ease((tz-.969)/.464)
colour.data.foreach_set('color',np.stack([v,v,v,np.ones_like(v)],axis=1).astype(np.float32).ravel())
wash=nt.nodes.new('ShaderNodeVertexColor');wash.layer_name='Bib';wash.location=(-549,831)
blend=nt.nodes.new('ShaderNodeMixRGB');blend.location=(-218,453);blend.blend_type='MULTIPLY'
blend.inputs[0].default_value=1.
nt.links.new(wash.outputs[0],blend.inputs[1]);nt.links.new(tint.outputs[0],blend.inputs[2])
nt.links.new(blend.outputs[0],p.inputs['Base Color'])
for i,m in enumerate(throat.data.materials):
    if m in breast+flank:throat.data.materials[i]=blue
for h in (-1,1):
    ball((h*.253,.006,1.157),(.132,.436,.319),barring[0],36,(.19,h*.08,h*.18))
    for i in range(19):
        for j in range(16):
            a=-1.61+.194*(j+.5*(i%2))
            z=.893+i*.033+R(-.011,.011)
            f=sqrt(max(.015,1-((z-1.196)/.33)**2))
            o=V((h*(.249+.149*cos(a)*f),.017+sin(a)*.426*f+.13*(z-1.23),z))
            side=V((-sin(a)*h,cos(a)*1.4,0)).normalized()
            norm=V((h*cos(a),sin(a),0))
            color=pick(coverts) if i>=12 else pick(barring[:2])
            leaf(o+Z*.045,-Z*.104+norm*.018,side,.049,norm*.016,
                 lambda k,j:pick(barring[3:]) if i<12 and k in (3,6) and rand()>.12 else color,None,8,.23,.51)
# Interleaved green coverts cover the junction between the wing and train.
for i in range(17):
    for j in range(15):
        a=pi*(j/14-.5)
        p=V((.289*sin(a),-.06+i*.039,.968+.482*cos(a)-i*.014))
        n=V((sin(a),0,cos(a)))
        side=V((cos(a),0,-sin(a)))
        leaf(p,Y*.177-Z*.051,side,.046,n*.038,pick(coverts),detail=8,flute=.25,power=.56)
finish('Shoulders • barred scapulars')
pivot=V((.095,-.54,2.316))
head=rig('Head • gaze',pivot)
# The bird holds a gaze, rapidly reorients, then compensates with its neck.
search=[(0,-.22,.02,0,0),(3,.03,.05,.36,.24),(7,-.32,.07,.58,.17),
        (12.8,-.36,.111,-.3,.09),(13.38,-.37,.11,-.27,.12),(13.62,.024,-.065,.08,-.08),
        (13.87,-.02,-.023,.43,-.18),(14.56,-.014,-.035,.54,-.23),
        (14.83,-.19,.085,.76,.19),(15.13,-.216,.046,.42,.29),
        (15.73,-.242,.024,.21,.22),(16.21,-.26,.02,.14,.13),
        (16.48,-.586,-.03,-.35,.04),(17.58,-.602,-.02,-.5,-.19),
        (17.96,-.327,.044,-.28,.38),(18.12,-.298,-.025,.14,.07),
        (19.43,-.314,-.013,.24,-.18),(20.46,-.414,.04,.33,.07),
        (20.82,-.12,.02,.65,.28),(21.16,-.156,-.029,.33,-.11),
        (22.7,-.164,-.034,.31,-.15),(23.09,.067,.054,-.14,.09),
        (23.61,.03,.016,-.39,.35),(24.09,-.18,-.11,-.65,-.26),
        (25.11,-.192,-.097,-.45,-.42),(25.8,-.29,.034,-.25,.33),
        (26.34,-.31,.048,.12,.01),(27.64,-.353,.089,.04,.16),
        (28,-.091,-.062,.59,-.12),(28.45,-.103,-.049,.28,-.32),
        (29.65,-.17,-.016,.18,-.19),(30.14,-.426,.01,-.76,.23),
        (31.2,-.38,-.045,-.4,.01),(32,-.23,.015,0,0)]
lean=V((.101,-.083,.006))
nod=V((.021,-.056,-.097))
for t,az,tilt,shift,dip in search:
    key(head,'location',t,pivot+lean*shift+nod*dip)
    key(head,'rotation_euler',t,(.038*sin(t*1.76),tilt,az))
for direction,index,label in [(lean,3,'Look across'),(nod,4,'Lower head')]:
    flex(throat,label,lambda x,y,z:tuple(ease((z-1.41)/.843)*v for v in direction),
         [(row[0],row[index]) for row in search])
flex(throat,'Breathing',lambda x,y,z:(.02*x*np.exp(-12*(z-1.26)**2),-.012*ease((-y-.37)/.19)*np.exp(-12*(z-1.26)**2),0),
     [(i*.42,sin(1.37*i+.3*sin(i))) for i in range(78)])
def headpart(name):finish(name,head,origin=pivot)
mask=mat('Lores','0a1c23',0,.78,grain=224)
soft=mat('Lid • feather edge','453e30',0,.71,grain=296)
plume=pigmented('Peafowl • contour plumage','profiles.png',.48,.68,.0022,.135,.946)
bill=pigmented('Culmen • keratin','profiles.png',.53,.74,.00086,0,.84)
# Tapered skull with a deeper cheek and a flatter crown.
cheek=V((pivot.x,-.55,pivot.z))
cranium=[(-.04,2.362,2.37,.002,118,322,352),
         (-.014,2.301,2.445,.062,126,142,489),
         (.046,2.261,2.484,.094,161,95,573),
         (.097,2.266,2.496,.11,304,38,581),
         (.135,2.271,2.496,.114,427,13,570),
         (.172,2.283,2.493,.113,532,15,536),
         (.217,2.314,2.478,.097,653,31,491),
         (.258,2.338,2.44,.072,767,132,434),
         (.285,2.345,2.413,.056,821,200,406),
         (.312,2.366,2.382,.004,834,303,351)]
def bird_skin(name,table,m,num=0):
    o=contour_skin(name,table,cheek,head,m,num)
    o.location=-pivot
    return o
bird_skin('Face • folded blue and bare cheek',cranium,plume,29500)
# Short nape feathers overlap the longer vanes on the moving throat.
tufts=random.Random(310)
for _ in range(3950):
    az=tufts.uniform(-3.324,-.95)
    frac=tufts.uniform(.08,.82)
    side=V((-sin(az),cos(az),0))
    axis=V((cos(az),sin(az),0))
    root=V((.081,-.55,2.357))+axis*tufts.uniform(.075,.088)
    root.z+=tufts.uniform(-.035,.014)
    length=tufts.uniform(.021,.083)
    tip=V((.079,-.539,root.z-length))+axis*(.091+.007*frac+tufts.uniform(-.006,.007))
    tip+=side*tufts.uniform(-.003,.024)
    centre=root.lerp(tip,.55)+axis*tufts.uniform(.008,.019)
    width=tufts.uniform(.00019,.00062)
    tint=tufts.choice(indigo+breast+flank[:2])
    ribbon([root,centre,tip],[side*width*.42,side*width,side*width*.031],tint)
headpart('Nape • trailing down')
# Rounded tips along the back of the skull. Keep the white mask clear.
sections=smooth(cranium,12)
for _ in range(3550):
    j=tufts.randint(6,53)
    x,b,t,r,*_=sections[j]
    a=tufts.uniform(1.374,4.222)
    if j>29 and 2.23<a<4.143:continue
    n=V((-.43*max(0,1-j/37),cos(a),sin(a))).normalized()
    p=V((x,-.55+r*cos(a),.5*(t+b+(t-b)*sin(a))))
    p+=n*tufts.uniform(-.0007,.0012)
    tangent=V((-.93,tufts.uniform(-.12,.09),-.31-.017*(43-j)))
    tangent=(tangent-n*n.dot(tangent)).normalized()
    d=tangent*tufts.uniform(.005,.021)
    tip=p+d+n*tufts.uniform(.0011,.005)
    u=n.cross(tangent)*tufts.uniform(.00023,.00086)
    curve=p.lerp(tip,.63)+n*.002
    ribbon([p,curve,tip],[u*.42,u,u*.033],tufts.choice(breast+flank[:3]+indigo[:3]))
headpart('Hindcrown • blue fringe')
bird_skin('Culmen • nostrils and hook',[
    (.24,2.35,2.386,.058,784,280,368),(.281,2.353,2.405,.053,854,223,355),
    (.321,2.356,2.391,.054,945,254,352),(.367,2.351,2.376,.037,1051,303,369),
    (.401,2.339,2.361,.024,1131,338,393),(.425,2.322,2.341,.013,1190,399,439),
    (.444,2.307,2.309,.0008,1231,479,484)],bill)
jaw=bird_skin('Bill • mandible',[
    (.244,2.328,2.352,.053,807,375,411),(.297,2.331,2.355,.051,891,365,415),
    (.35,2.332,2.355,.039,1030,367,415),(.404,2.325,2.342,.019,1135,399,438),
    (.432,2.32,2.321,.001,1180,441,443)],bill)
hinge=V((.24,-.55,2.343))
jaw.data.transform(Matrix.Translation(-hinge));jaw.location=hinge-pivot
for t,d in [(0,0),(13,.007),(13.61,0),(14.12,.031),(14.44,.008),(15.2,0),
            (16.19,.024),(17,0),(22,.014),(29,0),(32,.005)]:
    key(jaw,'rotation_euler',t,(0,d,0))
for h in (-1,1):
    c=V((.171,-.55+h*.112,2.401))
    r=(.0264,.0097,.0207)
    globe('Peafowl',head,pivot,c,r,h,-.0043,-.0021)
    orbit('Peafowl',head,pivot,c,h,r,-.0043,soft,orbital,
          [2.4,9.68,13.546,15.565,17.87,21.08,24.31,30.05],-.0021)
    q=V((.319,-.55+h*.047,2.374))
    ball(q,(.013,.0021,.0036),mask,24,(0,.26,0))
    tube([(.266,-.55+h*.058,2.352),(.305,-.55+h*.054,2.358),
          (.365,-.55+h*.035,2.355),(.424,-.55+h*.012,2.325)],
         [.002,.0017,.00135,.0004],orbital,8,5)
    headpart('Bill • gape and nares')

for i in range(25):
    a=-1.052+.936*i/24
    v=V((sin(a),R(-.24,.24),cos(a)))
    side=V((cos(a),0,-sin(a)))
    b=V((R(.034,.1),-.55+R(-.029,.029),2.468))
    p=b+v*R(.206,.239)
    tube([b,b+v*.124+X*.011,p],[.00181,.00096,.0012],mask,6,5)
    for k in range(24):
        w=(k-12)/12
        end=p+v*(.068-.022*w*w+R(-.004,.009))+side*(w*.029)
        ribbon([p-v*.023,p.lerp(end,.43),end],[side*.0007,side*.0015,side*.00065],
               lambda k,j:pick(indigo if k==1 else flank+breast))
spray=anchored('Crest • spring',head,(.065,-.55,2.47),pivot)
for i,(t,az,tilt,shift,dip) in enumerate(search):
    delta=az-search[max(i-1,0)][1]
    for dt,k in [(0,-.36),(.125,.19),(.245,-.07)]:
        key(spray,'rotation_euler',t+dt,(delta*k,tilt*k+.031*sin(5*t),-delta*k*.25))

# Allow the crest tips to trail a quick turn and sway after the shaft stops.
def bow(x,y,z):
    w=ease(z/.246)
    return -.025*w,.039*w-.097*x*w,.017*w
wind=[]
for j in range(384):
    t=j/12
    flutter=.116*sin(9.1*t)+.078*sin(4.83*t+.35)
    for b in (13.54,14.78,16.31,17.92,20.71,22.88,24.04,30.04):
        if t>b: flutter+=.86*exp(-6*(t-b))*sin(25*(t-b))
    wind.append((t,flutter))
flex(spray,'Crest tips',bow,wind)
