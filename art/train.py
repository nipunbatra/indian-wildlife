"""Train in local Z. Each feather has a pivot at the rump.
The ocellus pigmentation is shared but its contour and barbs vary per feather.
"""
group('02   /   Peacock • train')
random.seed(101)
bronze=palette('Rachis','9e8759 c0ae79 c7b179',.32,.43,.035)
jade=palette('Filaments • shade','172918 27381f 163521 293921 213424 143a2b 244335',.28,.52,.018)
vane=palette('Vanes • green','174b2d 295735 4e7042 496124 616c2d 116341 1b6852 3a6d41 456638 5c6830',.43,.46,.014,0,361)
tips=palette('Filaments • light','81984b 70a34e 4d8b43 52936c 6d9540 067b64 b6aa65 6e8a36',.43,.48,.009,0,319)
hair=palette('Awns','775e31 94723a 508145 6e6c2f 6e843e 877a3e',.35,.48,.02)
def eye_pigment():
    # The fibre coordinates come from the same curve that lays down the mesh.
    # Store linear pigment values in the packed texture. Each feather samples
    # this field in its own local coordinate system, including during a shake.
    n=1536
    y,x=np.mgrid[-1.48:1.48:complex(n),-1.48:1.48:complex(n)].astype(np.float32)
    u=np.abs(x)
    seed=np.random.default_rng(183)
    intercept=y-.39*u-.45*u*u
    r=intercept*159+np.sin(19*intercept+u*.84)*1.1+.49*np.sin(4*x+34*y)
    lines=.5*np.sin(r)+.27*np.sin(2*r)+.23*np.cos(.49*r+5*y)
    silk=seed.standard_normal(x.shape).astype(np.float32)
    fibre=lines*.034+silk*.004
    dist=np.hypot(x/(1+.275*y),y-.06)+fibre
    color=np.empty((n,n,4),np.float32)
    color[:]=rgb('374c24')
    def band(d,r,c,w=.04):
        f=np.clip(.5+(r-d)/w,0,1)[:,:,None]
        color[:,:,:3]+=f*(np.array(rgb(c)[:3])-color[:,:,:3])
    for radius,col,edge in [(1.22,'5e7533',.25),(1.11,'96a849',.17),(1.02,'0e775a',.085),
                           (.966,'273f26',.044),(.924,'999333',.06),(.847,'b47a37',.18),
                           (.743,'875627',.16),(.685,'56361f',.051),(.648,'1c2e14',.029)]:
        band(dist,radius,col,edge)
    # Deep indigo centres have a cleft rising from the base. Blue throat
    # widens above them, while the copper band widens towards the crown.
    blue=np.hypot(x*.91,(y+.047)*1.08)+fibre*.65
    for radius,col,edge in [(.585,'009355',.06),(.537,'029985',.066),(.492,'008bcd',.051),(.425,'004ec5',.072)]:
        band(blue,radius,col,edge)
    notch=np.clip((-y-.08)*7,0,1)*.091*np.exp(-(u/.088)**4)
    inner=np.hypot(x*.9,(y+.103)-notch*1.18)+fibre*.37
    band(inner,.365,'0d2067',.029)
    band(inner,.32,'05081b',.056)
    band(inner,.255,'080c1e',.115)
    color[:,:,:3]*=np.clip(.94+.51*lines+.099*silk+.17*np.sin(6*x+2*y),.25,1.61)[:,:,None]
    img=bpy.data.images.new('Ocellus • pigment field',width=n,height=n,float_buffer=False,alpha=False)
    img.colorspace_settings.name='Non-Color'
    img.pixels.foreach_set(color.ravel());img.update();img.pack()
    m=mat('Ocellus • interference','225f39',.32,.445,.007,0,0)
    nt=m.node_tree; shader=nt.nodes.get('Principled BSDF')
    shader.inputs['Specular IOR Level'].default_value=.18
    shader.inputs['Anisotropic'].default_value=.64
    image=nt.nodes.new('ShaderNodeTexImage');image.image=img;image.extension='EXTEND';image.location=(-1010,200)
    fres=nt.nodes.new('ShaderNodeLayerWeight');fres.location=(-1130,-100)
    fres.inputs['Blend'].default_value=.41
    offset=nt.nodes.new('ShaderNodeMath');offset.operation='MULTIPLY_ADD';offset.location=(-825,-95)
    nt.links.new(fres.outputs['Facing'],offset.inputs[0]);offset.inputs[1].default_value=.072;offset.inputs[2].default_value=.513
    hue=nt.nodes.new('ShaderNodeHueSaturation');hue.location=(-545,219)
    nt.links.new(offset.outputs[0],hue.inputs['Hue'])
    nt.links.new(image.outputs[0],hue.inputs['Color'])
    for ch in ('Base Color','Emission Color'):nt.links.new(hue.outputs[0],shader.inputs[ch])
    return m

spot=eye_pigment()
base=V((0,.356,1.11))
fan=rig('Train • lift from rump',base)
for sec,val in [(0,-1.735),(15.96,-1.735),(16.83,-1.594),(18.52,-.736),(19.86,-.269),(21.38,-.066),(23.45,-.026),(24.5,.018),(24.91,-.012),(25.86,0),(28,.016),(30,-.022),(32,0)]:
    key(fan,'rotation_euler',sec,(val,.008*sin(4*val),.008*cos(sec)))
def feather(theta,L,level,k):
    twine=R(-pi,pi)
    W=R(.079,.110)*(1-.047*level)
    H=W*R(1.17,1.41)
    length=L+H*.45
    bend=R(-.091,.092)
    curve=R(-.06,.045)-.264*sin(theta)**2
    side=1 if theta>0 else -1
    def at(s):
        f=s/length
        return V((bend*f*f,curve*f*f+.096*sin(f*pi),s))
    # Fine, discontinuous vanes. A little under-down only near the root.
    for h in [-1,1]:
        rows=[]
        for j in range(20):
            f=j/19
            wd=(.015+.046*sin(pi*f)**.57)*(1-.04*level)
            o=at(f*L*.84)
            rows.append([o+V((h*v*wd,.026*v*v,.152*v)) for v in (0,.54,1)])
        rings(rows,pick(jade),False,False)
        count=int(L*90)
        for j in range(count):
            f=(j+rand()*.33)/count
            s=f*(length-H*1.66)
            wd=R(.121,.231)*(1-.055*level)*(.49+.59*sin(f*2.53))
            height=R(.169,.365)*(1-.048*level)
            shade=pick(jade+vane if rand()<.56 else vane+tips)
            wobble=R(-.038,.036)
            radius=R(.0012,.0039)*(.75+.27*sin(pi*f))
            ts=(0,.27,.52,.77,1)
            pts=[at(s+height*t)+V((h*wd*(1-(1-t)**1.72),.031*t*t+wobble*t,.037*t*t)) for t in ts]
            ribbon(pts,[(Z*(.9-.86*t)-X*h*(.52+t*.5))*(radius*(1-.78*t**3)) for t in ts],shade)
        for j in range(44):
            f=j/44
            s=length-H*R(1.69,2.39)
            rise=H*R(2.67,4.3)
            w=W*(1.35+f*.69)
            ts=(0,.23,.48,.69,.85,1)
            pts=[at(s+rise*t)+V((h*w*(.16+sin(2.66*t)),.04*t*t-.012,0)) for t in ts]
            ribbon(pts,[X*(.0016*(1-.92*t*t)) for t in ts],pick(hair+tips))
    shaft=[at((length-H*.72)*j/18)-Y*.008 for j in range(19)]
    tube(shaft,[.0086-.007*j/18 for j in range(19)],pick(bronze),6)
    center=at(length)-Y*.022
    for j in range(36):
        a=j*2*pi/36
        start=V((W*cos(a),0,H*sin(a)))
        end=start*R(1.06,1.27)+Z*H*R(.08,.34)
        ribbon([center+start*.94,center+end],[X*.0015,X*.00006],pick(hair+tips))
    # Paired barbs instead of a disc. Break up their outside edges and let
    # light through narrow gaps at the tips. The central webs overlap.
    if not (abs(theta)<.157 and 1.08<L<1.91):
        for h in (-1,1):
            count=88
            pace=2.65/count
            drift=R(-.048,.045)
            for j in range(count):
                start=-1.58+j*pace
                # Estimate the intersection of a curving barb with the eye rim.
                limit=1.19+.19*sin(8*start+twine)+R(-.13,.14)
                for l in range(1,18):
                    u=l*.077
                    y=start+.39*u+.45*u*u
                    if math.hypot(u/(1+.27*y),y-.06)>1.19 and y>.06:
                        limit=u+R(-.063,.21)
                        break
                limit*=min(1,sqrt(max(.018,(1.16-start)*2.87)))
                piers=[];widths=[]
                taper=max(.05,min(1,(start+1.58)*2+R(-.15,.16)))
                shift=R(-.0017,.0017)
                for t in (0,.13,.27,.43,.58,.72,.85,.94,1):
                    u=t*limit
                    y=start+(.39+drift)*u+.45*u*u+.017*sin(4*u+start*3)-.005
                    d=.014*u*u+.008*y*y-.006*u+shift+u*y*.008
                    piers.append(center+V((h*W*u,d,H*y)))
                    widths.append(Z*(H*taper*pace*((.506+R(-.033,.031))-.45*t**6)))
                ribbon(piers,widths,spot)

    o=finish('Train %02d · quill %02d'%(level+1,k+1),fan)
    o.location=(sin(theta)*.059,.122-level*.033+R(-.004,.004),-.022)
    # Pigment field is attached to each vane's local coordinates.
    mesh=o.data
    xyz=np.empty(len(mesh.vertices)*3,np.float32);mesh.vertices.foreach_get('co',xyz)
    local=xyz.reshape(-1,3)[:,[0,2]]
    uv=(local-np.array([center.x,center.z]))/np.array([2.96*W,2.96*H])+.5
    indices=np.empty(len(mesh.loops),np.int32);mesh.loops.foreach_get('vertex_index',indices)
    mesh.uv_layers.new(name='Pigment').data.foreach_set('uv',uv[indices].astype(np.float32).ravel())
    delay=.107*level+R(-.19,.19)+.143*side
    twist=R(-.134,.134)
    for t,f in [(0,.045),(16,.045),(17.51,.098),(18.6,.227),(19.95,.419),(21.32,.696),(22.74,.923),(23.68,1.009),(24.14,.994),(24.67,1),(26,1),(29,1),(32,1)]:
        t0=t+delay if 16.4<t<25 else t
        wobble=.004*sin(k*2+t*6) if t>=23.68 else 0
        key(o,'rotation_euler',t0,(.018*sin(k+.9*t)*(1-f),theta*f+wobble,twist*(1-.7*f)))
    # The train rattles in short pulses. A travelling phase delay keeps
    # the outer quills from moving like a single panel.
    for frame in range(612,725,2):
        t=(frame-1)/24
        energy=exp(-((t-26.38)/.45)**2)+.64*exp(-((t-27.29)/.245)**2)+.73*exp(-((t-29.24)/.347)**2)
        phase=t*2*pi*4.4+theta*2.21-level*.74+twine*.28
        a=energy*(1+level*.09)
        key(o,'rotation_euler',t,(a*.024*sin(phase),theta+a*.0063*cos(phase)+.0018*sin(k*4+t*3),twist*.3+.087*a*cos(phase)))
    return o
# Staggered rows and a scalloped perimeter
for level,(number,length,spread) in enumerate([(31,3.11,95),(28,2.75,96),(25,2.4,97),(21,2.029,98),(18,1.691,98),(15,1.36,99),(11,1.042,101),(8,.76,100)]):
    for k in range(number):
        theta=radians(spread*((k+.32*(level%2))/(number-1+.64*(level%2))*2-1)+R(-1.18,1.18))
        L=length*(1-.117*sin(theta)**2)+R(-.112,.112)+.035*sin(k*1.3)
        feather(theta,L,level,k)
