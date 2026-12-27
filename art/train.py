"""Train in local Z. Each feather has a pivot at the rump.
The ocellus pigmentation is shared but its contour and barbs vary per feather.
"""
group('02   /   Peacock • train')
random.seed(101)
bronze=palette('Rachis','8e805c a79d70 b4a475',.214,.397,.024)
jade=palette('Filaments • shade','172918 27381f 163521 293921 213424 143a2b 244335',.28,.52,.018)
vane=palette('Vanes • green','174b2d 295735 4e7042 496124 616c2d 116341 1b6852 3a6d41 456638 5c6830',.302,.523,.014,0,298)
tips=palette('Filaments • light','758c5b 648d56 387e53 427968 617741 277c71 a99763 638049',.236,.55,.006,0,244)
hair=palette('Awns','775e31 94723a 508145 6e6c2f 6e843e 877a3e',.35,.48,.02)
def eye_pigment():
    img=atlas('ocellus.png')
    img.name='Ocellus • pigment field'
    m=mat('Ocellus • interference','225f39',.22,.463,.017,0,0)
    nt=m.node_tree; shader=nt.nodes.get('Principled BSDF')
    shader.inputs['Specular IOR Level'].default_value=.114
    shader.inputs['Anisotropic'].default_value=.55
    shader.inputs['Roughness'].default_value=.451
    shader.inputs['Thin Film Thickness'].default_value=354
    shader.inputs['Thin Film IOR'].default_value=1.16
    image=nt.nodes.new('ShaderNodeTexImage');image.image=img;image.extension='EXTEND';image.location=(-1010,200)
    fres=nt.nodes.new('ShaderNodeLayerWeight');fres.location=(-1130,-100)
    fres.inputs['Blend'].default_value=.41
    offset=nt.nodes.new('ShaderNodeMath');offset.operation='MULTIPLY_ADD';offset.location=(-825,-95)
    nt.links.new(fres.outputs['Facing'],offset.inputs[0]);offset.inputs[1].default_value=.078
    # Each ocellus has a slightly different shift. An inclined part of
    # the web presents a different interference colour to the same lens.
    dye=nt.nodes.new('ShaderNodeAttribute');dye.attribute_name='Web hue'
    dye.location=(-1170,-426)
    nt.links.new(dye.outputs['Fac'],offset.inputs[2])
    hue=nt.nodes.new('ShaderNodeHueSaturation');hue.location=(-545,219)
    nt.links.new(offset.outputs[0],hue.inputs['Hue'])
    nt.links.new(image.outputs[0],hue.inputs['Color'])
    hue.inputs['Saturation'].default_value=1.018
    groove=nt.nodes.new('ShaderNodeBump');groove.location=(-347,-150)
    groove.inputs['Strength'].default_value=.128
    groove.inputs['Distance'].default_value=.00061
    nt.links.new(image.outputs['Color'],groove.inputs['Height'])
    nt.links.new(groove.outputs['Normal'],shader.inputs['Normal'])
    # Fade to the natural shaft colour before the atlas runs out. At the
    # very bottom of the vane a clamped texture would stretch into stripes.
    mask=nt.nodes.new('ShaderNodeAttribute')
    mask.attribute_name='Bronze edge'
    mask.location=(-564,548)
    tint=nt.nodes.new('ShaderNodeMixRGB')
    tint.location=(-271,426)
    tint.inputs[1].default_value=rgb('475a2f')
    nt.links.new(mask.outputs['Fac'],tint.inputs[0])
    nt.links.new(hue.outputs[0],tint.inputs[2])
    for ch in ('Base Color','Emission Color'):nt.links.new(tint.outputs[0],shader.inputs[ch])
    return m

spot=eye_pigment()
base=V((0,.356,1.11))
fan=rig('Train • lift from rump',base)
for sec,val in [(0,-1.735),(15.96,-1.735),(16.83,-1.594),(18.52,-.736),(19.86,-.269),(21.38,-.066),(23.45,-.026),(24.5,.018),(24.91,-.012),(25.86,0),(28,.016),(30,-.022),(32,0)]:
    key(fan,'rotation_euler',sec,(val,.008*sin(4*val),.008*cos(sec)))
def feather(theta,L,level,k):
    twine=R(-pi,pi)
    W=R(.078,.114)*(1-.047*level)
    H=W*R(1.09,1.49)
    length=L+H*.45
    bend=R(-.091,.092)
    curve=R(-.06,.045)-.264*sin(theta)**2
    side=1 if theta>0 else -1
    def at(s):
        f=s/length
        return V((bend*f*f,curve*f*f+.096*sin(f*pi),s))
    # Give each vane a coherent sweep, preserving its own colour and tone.
    groom=random.Random(4717+293*level+k)
    micro=random.Random(66719+1147*level+117*k)
    near=abs(theta)<.482 and level<=3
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
            radius=R(.00092,.00201)*(.75+.27*sin(pi*f))
            ts=(0,.13,.25,.367,.49,.63,.775,.9,1)
            curl=.017*sin(f*12+twine)+.008*sin(41*f)+groom.uniform(-.004,.004)
            pts=[at(s+height*t)+V((h*(wd*(1-(1-t)**1.72)+curl*t*t),
                 .031*t*t+wobble*t,.037*t*t+curl*sin(t*pi))) for t in ts]
            across=[(Z*(.9-.86*t)-X*h*(.52+t*.5))*(radius*(1-.842*t**3)) for t in ts]
            ribbon(pts,across,shade)
            if near and pts[-1].z>1.73:
                # The paired fringe is only resolvable in the macro shot.
                # Grow uneven, overlapping hooks from the two vane edges.
                for r in range(21):
                    q=micro.uniform(.12,7.85)
                    l=int(q); u=q-l
                    p=pts[l].lerp(pts[l+1],u)
                    tangent=(pts[l+1]-pts[l]).normalized()
                    edge=across[l].lerp(across[l+1],u)*(-1 if r%2 else 1)
                    p+=edge*.6
                    width=tangent*micro.uniform(.00012,.00037)
                    fin=edge*micro.uniform(1.84,4.35)
                    end=p+tangent*micro.uniform(.004,.013)+fin
                    ribbon([p,p.lerp(end,.42)+fin*.25,end],
                           [width,width*.69,width*.022],micro.choice((shade,shade,micro.choice(tips))))
        for j in range(44):
            f=j/44
            s=length-H*R(1.69,2.39)
            rise=H*R(2.67,4.3)
            w=W*(1.35+f*.69)
            shade=pick(hair+tips)
            ts=[v/15 for v in range(16)]
            # These outer fibres flank the iridescent centre, with tapered
            # split ends. The tip curls back above the pigment field.
            arch=2.74+.39*sin(twine+f*3.66)+groom.uniform(-.108,.108)
            for strand in range(3):
                lean=groom.uniform(-.019,.019)
                wave=groom.uniform(-.023,.023)
                width=groom.uniform(.00041,.00095)
                pts=[];widths=[]
                for t in ts:
                    lateral=w*(.095+sin(t*arch))+.0076*sin(t*8+f*7+twine)
                    lateral+=lean*t+wave*t*t*t+.0011*strand
                    pts.append(at(s+rise*t)+V((h*lateral,.026*t*t+.018+wave*t,lean*t)))
                    widths.append((X-Z*(h*.67*cos(t*arch)))*width*(1-.78*t**3))
                ribbon(pts,widths,shade if strand==0 else groom.choice(vane+hair+tips))
    shaft=[at((length-H*.72)*j/18)-Y*.008 for j in range(19)]
    tube(shaft,[.00586-.00484*j/18 for j in range(19)],pick(bronze),6)
    center=at(length)-Y*.022
    for j in range(36):
        a=j*2*pi/36
        start=V((W*cos(a),0,H*sin(a)))
        end=start*R(1.06,1.27)+Z*H*R(.08,.34)
        ribbon([center+start*.94,center+end],[X*.00076,X*.000026],pick(hair+tips))
    # Paired barbs instead of a disc. Break up their outside edges and let
    # light through narrow gaps at the tips. The central webs overlap.
    if not (abs(theta)<.157 and 1.08<L<1.91):
        for h in (-1,1):
            count=112
            pace=2.65/count
            drift=R(-.048,.045)
            web=[]
            # A continuous row of overlapping barbules carries the central
            # pigment. Separate fibres begin only in the outer fringe.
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
                spine=[]
                open_base=j<26
                taper=max(.05,min(1,(start+1.58)*2+R(-.15,.16)))
                shift=R(-.00074,.00074)
                # Only the fringe varies in length. Use a shared contour for
                # adjacent web edges to avoid gaps as the train tilts.
                root=min(.865,max(.061,.952*sqrt(max(0,1-((start+.179)/1.33)**2))))
                root=min(root,max(.077,1.14-.9*max(0,start+.134)))
                for t in (0,.13,.27,.43,.58,.72,.85,.94,1):
                    u=t*root
                    y=start+(.39+drift)*u+.45*u*u+.017*sin(4*u+start*3)-.005
                    d=.011*u*u+.009*y*y-.006*u+u*y*.011+.0019*sin(y*5+twine)
                    spine.append(center+V((h*W*u,d,H*y)))
                    # Start slightly below the web so the vane merges into it.
                    start_u=0 if open_base else root*.935
                    u=start_u+t*(max(root+.028,limit)-start_u)
                    y=start+(.39+drift)*u+.45*u*u+.017*sin(4*u+start*3)-.005
                    d=.011*u*u+.009*y*y-.006*u+u*y*.011+.0019*sin(y*5+twine)
                    piers.append(center+V((h*W*u,d+shift+.00096*(1-t),H*y)))
                    w=(.547+R(-.045,.036))-.442*t**3
                    if open_base:w*=.29+.61*(j/26)**2
                    widths.append(Z*(H*taper*pace*w))
                if not open_base:web.append(spine)
                fringe=(vane+hair)[(11*j+k)%len(vane+hair)]
                ribbon(piers,widths,fringe if j<15 else spot)
            rings(web if h>0 else web[::-1],spot,False,False)

    o=finish('Train %02d · quill %02d'%(level+1,k+1),fan)
    o.location=(sin(theta)*.059,.122-level*.033+R(-.004,.004),-.022)
    # Pigment field is attached to each vane's local coordinates.
    mesh=o.data
    xyz=np.empty(len(mesh.vertices)*3,np.float32);mesh.vertices.foreach_get('co',xyz)
    local=xyz.reshape(-1,3)[:,[0,2]]
    uv=(local-np.array([center.x,center.z]))/np.array([2.53*W,2.32*H])+.5
    # A slow skew and an irregular notch in the blue centre distinguish
    # individual ocelli. Keep pigment continuous across the two halves.
    u,v=uv[:,0]-.5,uv[:,1]-.5
    uv[:,0]+=.019*np.sin(twine+8*v)+.052*v*sin(2.73*twine)
    uv[:,1]+=.028*np.sin(7*u+twine)+.022*np.cos(twine+13*v)*np.exp(-64*u*u)
    hue=mesh.attributes.new('Web hue','FLOAT','POINT')
    shade=.492+.016*sin(twine*1.6)+.013*np.sin(7.8*u+4*v+twine)
    hue.data.foreach_set('value',shade.astype(np.float32))
    uv[:,1]+=.058*cos(twine)*uv[:,0]-.027
    density=ease((uv[:,1]+.029)/.092)*ease((1.063-uv[:,1])/.159)
    density*=ease((.555-np.abs(uv[:,0]-.5))/.126)
    band=mesh.attributes.new('Bronze edge','FLOAT','POINT')
    band.data.foreach_set('value',density.astype(np.float32))
    indices=np.empty(len(mesh.loops),np.int32);mesh.loops.foreach_get('vertex_index',indices)
    mesh.uv_layers.new(name='Pigment').data.foreach_set('uv',uv[indices].astype(np.float32).ravel())
    delay=.107*level+R(-.19,.19)+.143*side
    twist=R(-.134,.134)
    for t,f in [(0,.045),(16,.045),(17.51,.098),(18.6,.227),(19.95,.419),(21.32,.696),(22.74,.923),(23.68,1.009),(24.14,.994),(24.67,1),(26,1),(29,1),(32,1)]:
        t0=t+delay if 16.4<t<25 else t
        wobble=.004*sin(k*2+t*6) if t>=23.68 else 0
        key(o,'rotation_euler',t0,(.018*sin(k+.9*t)*(1-f),theta*f+wobble,twist*(1-.7*f)))
    # Drive the rump in short bursts. Adjacent shafts share the excitation.
    # Add local bending and torsion with a length-dependent phase lag.
    def shake(t):
        return (exp(-((t-26.23)/.292)**2)+.52*exp(-((t-26.77)/.154)**2)
                +.69*exp(-((t-27.54)/.252)**2)+.49*exp(-((t-29.359)/.338)**2))
    # The vane has the larger response. Keep the heavy eye close to its
    # node as the lighter outer barbules catch the change of direction.
    def rattle(t):
        return 2*pi*(t-25.51)*4.08+theta*1.412-level*.259
    for frame in range(607,730):
        t=(frame-1)/24
        phase=rattle(t)
        energy=shake(t)
        rock=.00136*sin(theta*5+3.5*t)+.00066*sin(k*4+t*2.87)
        key(o,'rotation_euler',t,(.0027*energy*sin(phase),theta+rock+.00082*energy*cos(phase),
                                  twist*.3+.017*energy*cos(phase)))
    # Integrate a damped oscillator in eight substeps per frame. A long
    # shaft takes more time to follow the root. Save the result as keys.
    speed=2*pi*(1.605+1.13/max(.7,L)+.081*cos(twine))
    drag=.341+.049*sin(twine)
    d=velocity=0.
    flutter=[];twirl=[]
    for frame in range(377,770):
        t=(frame-1)/24
        for j in range(8):
            sec=t+(j-7)/192
            u=sec-delay
            load=(-.56*exp(-((u-17.98)/.45)**2)
                  +.413*exp(-((u-18.87)/.336)**2)
                  -.35*exp(-((u-20.51)/.557)**2)
                  +.71*exp(-((u-23.547)/.181)**2)
                  -.442*exp(-((u-24.05)/.144)**2))
            force=load*math.sin(theta)+.034*sin(2.16*sec+theta*1.92+level*.234)
            velocity+=((force-d)*speed**2-2*speed*drag*velocity)/192
            d+=velocity/192
        if frame%3 and not 607<=frame<=730:continue
        lag=.054+.038*L+.0035*cos(twine)
        angle=rattle(t-lag)+twine*.078
        pulse=shake(t-lag)
        flutter.append((t,d+pulse*.072*sin(angle)))
        twirl.append((t,.65*d+.861*pulse*cos(angle-.72)))
    def return_spring(x,y,z):
        s=np.clip(z/L,0,1)
        node=s*s*(3-s)*.5
        return L*.021*node,-L*.018*node,0
    def vane_torsion(x,y,z):
        s=np.clip(z/L,0,1.13)
        cross=x-bend*(z/length)**2
        # Keep the heavy eyespot steadier than the loose lateral filaments.
        rim=ease((np.abs(cross)-.49*W)/(.94*W))
        amp=.143*(.42+.58*s)*(.21+.79*rim)
        local=.45+.55*np.cos(22*s+twine+16*cross)
        return (cross*.013*s*local,amp*cross+.0044*L*s*s*np.sin(3.54*s)
                +.0041*s*rim*local, cross*.017*s*rim)
    flex(o,'Elastic return',return_spring,flutter)
    flex(o,'Vane flutter',vane_torsion,twirl)
    # Shafts sag as the bird raises the train. Inertia carries the tips
    # beyond the rest pose before the damped oscillation dies away.
    direction=math.copysign(1,theta)
    def spring(x,y,z):
        v=np.clip(z/L,0,1)
        return direction*v**2*L*.048,-.084*v**2*L,-.019*v**3*L
    flex(o,'Shaft flex',spring,[(t+delay*.29,b) for t,b in
         [(0,.55),(16.3,.55),(17.28,.76),(18.8,-.19),(19.54,.11),(20.6,-.064),
          (21.84,-.147),(23.42,-.032),(23.86,.114),(24.18,-.052),(24.58,.026),(25,0)]])
    return o
# Staggered rows and a scalloped perimeter
for level,(number,length,spread) in enumerate([(31,3.11,95),(28,2.75,96),(25,2.4,97),(21,2.029,98),(18,1.691,98),(15,1.36,99),(11,1.042,101),(8,.76,100)]):
    for k in range(number):
        theta=radians(spread*((k+.32*(level%2))/(number-1+.64*(level%2))*2-1)+R(-1.18,1.18))
        L=length*(1-.117*sin(theta)**2)+R(-.112,.112)+.035*sin(k*1.3)
        feather(theta,L,level,k)
