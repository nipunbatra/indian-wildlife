"""Train in local Z. Each feather has a pivot at the rump.
The ocellus pigmentation is shared but its contour and barbs vary per feather.
"""
group('02   /   Peacock • train')
random.seed(101)
bronze=palette('Rachis','9e8759 c0ae79 c7b179',.32,.43,.035)
jade=palette('Filaments • shade','172918 27381f 163521 293921 213424 143a2b 244335',.28,.52,.018)
vane=palette('Vanes • green','1c502d 30683c 47834e 416e33 4f773c 086144 167247 39874e 267844 345e32',.35,.41,.055,0,315)
tips=palette('Filaments • light','81984b 70a34e 4d8b43 52936c 6d9540 067b64 b6aa65 6e8a36',.4,.44,.025,0,350)
hair=palette('Awns','775e31 94723a 508145 6e6c2f 6e843e 877a3e',.35,.48,.02)
def eye_pigment():
    # Smooth bands at sub-barb scale. Vertical compression and the central notch
    # affect just the inner blue patch. The lateral rays follow the shaft.
    n=1024
    y,x=np.mgrid[-1:1:complex(n),-1:1:complex(n)]
    u=np.abs(x)
    seed=np.random.default_rng(35)
    strokes=(y-1.03*u-.56*u*u)*173+2.3*np.sin(17*u+4*y)
    fibers=np.sin(strokes)+.34*np.cos(strokes*2.1)+.22*np.sin(strokes*3.7)
    dist=np.hypot(x/(1+.24*y),y)+fibers*.009+.006*seed.standard_normal(x.shape)
    color=np.zeros((n,n,4),np.float32)
    color[:,:,:]=rgb('405028')
    def band(d,r,c,w=.04):
        f=np.clip(.5+(r-d)/w,0,1)[:,:,None]
        color[:,:,:3]+=f*(np.array(rgb(c)[:3])-color[:,:,:3])
    for r,c in [(.98,'226e50'),(.905,'6a902b'),(.82,'a18435'),(.747,'cb913c'),(.675,'925422'),(.602,'31642e'),(.56,'01a881'),(.48,'008cc3'),(.43,'007dc1')]:
        band(dist,r,c,.063)
    notch=np.maximum(0,-y)*np.exp(-x*x*62)
    inner=np.hypot(x,(y+.096)-notch*.87)+fibers*.003
    band(inner,.376,'023880',.043)
    band(inner,.319,'050d2d',.031)
    color[:,:,:3]*=np.clip(.94+.28*fibers+.105*seed.standard_normal(x.shape),.42,1.35)[:,:,None]
    img=bpy.data.images.new('Ocellus • pigment field',width=n,height=n,float_buffer=False,alpha=False)
    img.colorspace_settings.name='Non-Color'
    img.pixels.foreach_set(color.ravel());img.update();img.pack()
    m=mat('Ocellus • barb pigmentation','416737',.24,.465,.052,0,310)
    nt=m.node_tree; shader=nt.nodes.get('Principled BSDF')
    shader.inputs['Specular IOR Level'].default_value=.29
    image=nt.nodes.new('ShaderNodeTexImage');image.image=img;image.extension='EXTEND';image.location=(-580,140)
    for ch in ('Base Color','Emission Color'):nt.links.new(image.outputs[0],shader.inputs[ch])
    bump=nt.nodes.new('ShaderNodeBump');bump.location=(-230,-170)
    bump.inputs['Distance'].default_value=.00065;bump.inputs['Strength'].default_value=.4
    nt.links.new(image.outputs[0],bump.inputs['Height']);nt.links.new(bump.outputs['Normal'],shader.inputs['Normal'])
    return m
spot=eye_pigment()
base=V((0,.356,1.11))
fan=rig('Train • lift from rump',base)
for sec,val in [(0,-1.735),(15.96,-1.735),(16.83,-1.594),(18.52,-.736),(19.86,-.269),(21.38,-.066),(23.45,-.026),(24.5,.018),(24.91,-.012),(25.86,0),(28,.016),(30,-.022),(32,0)]:
    key(fan,'rotation_euler',sec,(val,.008*sin(4*val),.008*cos(sec)))
def feather(theta,L,level,k):
    W=R(.094,.118)*(1-.047*level)
    H=W*R(1.33,1.54)
    length=L+H*.45
    bend=R(-.066,.066)
    curve=R(-.06,.045)-.225*sin(theta)**2
    side=1 if theta>0 else -1
    def at(s):
        f=s/length
        return V((bend*f*f,curve*f*f+.064*sin(f*pi),s))
    # Fine, discontinuous vanes. A little under-down only near the root.
    for h in [-1,1]:
        rows=[]
        for j in range(20):
            f=j/19
            wd=(.023+.088*sin(pi*f)**.57)*(1-.04*level)
            o=at(f*L*.84)
            rows.append([o+V((h*v*wd,.026*v*v,.152*v)) for v in (0,.54,1)])
        rings(rows,pick(jade),False,False)
        count=int(L*97)
        for j in range(count):
            f=(j+rand()*.33)/count
            s=f*(length-H*.68)
            wd=R(.139,.241)*(1-.055*level)*(.49+.59*sin(f*2.53))
            height=R(.179,.338)*(1-.048*level)
            shade=pick(jade+vane if rand()<.56 else vane+tips)
            wobble=R(-.023,.024)
            radius=R(.0012,.0046)*(.75+.27*sin(pi*f))
            ts=(0,.27,.52,.77,1)
            pts=[at(s+height*t)+V((h*wd*(1-(1-t)**1.72),.031*t*t+wobble*t,.037*t*t)) for t in ts]
            ribbon(pts,[(Z*(.9-.86*t)-X*h*(.52+t*.5))*(radius*(1-.78*t**3)) for t in ts],shade)
        for j in range(28):
            f=j/28
            s=length-H*R(1.36,2.02)
            rise=H*R(2.19,3.66)
            w=W*(1+f*.66)
            ts=(0,.23,.48,.69,.85,1)
            pts=[at(s+rise*t)+V((h*w*(.16+sin(2.66*t)),.04*t*t-.012,0)) for t in ts]
            ribbon(pts,[X*(.0016*(1-.92*t*t)) for t in ts],pick(hair+tips))
    shaft=[at(length*j/18)-Y*.008 for j in range(19)]
    tube(shaft,[.0086-.007*j/18 for j in range(19)],pick(bronze),6)
    center=at(length)-Y*.022
    for j in range(36):
        a=j*2*pi/36
        start=V((W*cos(a),0,H*sin(a)))
        end=start*R(1.06,1.27)+Z*H*R(.08,.34)
        ribbon([center+start*.94,center+end],[X*.0015,X*.00006],pick(hair+tips))
    if not (abs(theta)<.157 and 1.08<L<1.91):
        patches=[]
        for j in range(31):
            y=-.997+1.994*j/30
            z=H*y
            patches.append([center+V((W*x*(1+.24*y)*sqrt(1-y*y),.011*(x*x*(1-y*y)+.44*y*y),z)) for x in np.linspace(-1,1,9)])
        rings(patches,spot,False,False)
    o=finish('Train %02d · quill %02d'%(level+1,k+1),fan)
    o.location=(sin(theta)*.059,.122-level*.033+R(-.004,.004),-.022)
    # Pigment field is attached to each vane's local coordinates.
    mesh=o.data
    xyz=np.empty(len(mesh.vertices)*3,np.float32);mesh.vertices.foreach_get('co',xyz)
    local=xyz.reshape(-1,3)[:,[0,2]]
    uv=(local-np.array([center.x,center.z]))/np.array([2*W,2*H])+.5
    indices=np.empty(len(mesh.loops),np.int32);mesh.loops.foreach_get('vertex_index',indices)
    mesh.uv_layers.new(name='Pigment').data.foreach_set('uv',uv[indices].astype(np.float32).ravel())
    delay=.107*level+R(-.19,.19)+.143*side
    twist=R(-.134,.134)
    for t,f in [(0,.045),(16,.045),(17.51,.098),(18.6,.227),(19.95,.419),(21.32,.696),(22.74,.923),(23.68,1.009),(24.14,.994),(24.67,1),(26,1),(29,1),(32,1)]:
        t0=t+delay if 16.4<t<25 else t
        wobble=.004*sin(k*2+t*6) if t>=23.68 else 0
        key(o,'rotation_euler',t0,(.018*sin(k+.9*t)*(1-f),theta*f+wobble,twist*(1-.7*f)))
    return o
# Staggered rows and a scalloped perimeter
for level,(number,length,spread) in enumerate([(31,3.11,95),(28,2.75,96),(25,2.4,97),(21,2.029,98),(18,1.691,98),(15,1.36,99),(11,1.042,101),(8,.76,100)]):
    for k in range(number):
        theta=radians(spread*((k+.32*(level%2))/(number-1+.64*(level%2))*2-1)+R(-1.18,1.18))
        L=length*(1-.128*sin(theta)**2)+R(-.091,.091)
        feather(theta,L,level,k)
