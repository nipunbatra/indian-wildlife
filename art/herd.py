# Smooth union of hand-shaped anatomical sections
def sculpt(name,parent,res):
    obj=finish(name,parent)
    bpy.context.view_layer.objects.active=obj
    obj.data.remesh_voxel_size=res
    bpy.ops.object.voxel_remesh()
    sm=obj.modifiers.new('Soften seams','SMOOTH');sm.iterations=7;sm.factor=.8
    bpy.ops.object.modifier_apply(modifier=sm.name)
    obj.data.polygons.foreach_set('use_smooth',np.ones(len(obj.data.polygons),dtype=bool))
    return obj
source('surfaces')
random.seed(374)
group('04   /   Elephants • western shallows')
hide=mat('Warm slate','54514e',0,.72,0,78)
bead=mat('Water on trunk','c6cfcd',.22,.13,.11,0,0,.43)
earmat=mat('Folded ears','59504a',0,.7,0,49)
fold=mat('Wrinkles','473638',0,.74)
nail=mat('Toenails','aa8261',.08,.46)
weathered(hide);weathered(earmat)
mottle=palette('Mottling','ad8571 856452 947561 755850',0,.77)
def elephant(loc,size,ang,baby=False):
    root=rig('Calf' if baby else 'Mother',loc)
    root.scale=(size,)*3
    root.rotation_euler.z=ang
    profile([(-1.32,0,1.39,.01,.04),(-1.23,0,1.5,.39,.53),(-.9,0,1.55,.55,.71),(-.45,0,1.55,.644,.802),(.1,0,1.54,.649,.745),(.5,0,1.58,.58,.644),(.8,0,1.6,.466,.57),(.94,0,1.62,.15,.23)],hide,32,5,'x')
    for h in (-1,1):
        for end in (-1,1):
            x=.81*end-.07
            y=h*.32
            dx=h*(.10 if end==1 else -.056)
            profile([(x+dx,y,-.08,.175,.16),(x+dx,y,.04,.199,.184),(x+dx,y,.21,.172,.164),(x+dx*.9-.052,y,.49,.161,.155),(x+dx*.6-.075*end,y,.75,.193,.173),(x-.055*end,y,1.16,.26,.245),(x-.14*end,y*.85,1.48,.311,.31),(x-.2*end,y*.82,1.8,.169,.17)],hide,24)
            for a in [-1.4,-.83,-.25,.33,.91]:
                ball((x+dx+.177*cos(a),y+.169*sin(a),.055),(.046,.042,.059),hide,10)
    ball((.995,0,1.865),(.543,.462,.513),hide,32)
    ball((1.27,0,1.865),(.367,.379,.438),hide,32)
    for h in [-1,1]:
        ball((1.099,.138*h,2.204),(.287,.195,.258),hide,24)
        ball((1.4,.289*h,1.974),(.147,.103,.066),hide,20)
        ball((1.385,.203*h,1.65),(.235,.16,.191),hide,24)
    skin=sculpt('Hide • calf' if baby else 'Hide • cow',root,.0115)
    # Creases along the limbs, shoulder, throat and haunch
    norms=[v.normal.copy() for v in skin.data.vertices]
    for v,norm in zip(skin.data.vertices,norms):
        x,y,z=v.co
        if z<.908:
            depth=(.0039+.0026*cos(13*z))*(.5+.5*sin(117*z+2.8*cos(7*x)+1.7*sin(12*y)))**3
        else:
            a=sin(68*x+9*cos(3*z)+6*sin(y*3)+1.1*sin(z*22))
            b=cos(48*z+6*sin(x*3.1)+1.4*cos(12*y))
            depth=.006*(.5+.5*a)**4*(.27+.66*abs(x))+.0016*b
        v.co+=norm*(-depth*(.51 if baby else 1))
    skin.data.update()
    # Ribcage motion diminishes before it reaches either foot.
    def inhale(x,y,z):
        chest=np.exp(-3.7*(x+.21)**2-2.6*(z-1.42)**2)
        return .008*chest,.052*chest*y,.027*chest*(z-1.9)
    flex(skin,'Ribcage',inhale,[(i*.55,math.sin(i*(1.32 if baby else .86)+size)) for i in range(60)])
    def load(x,y,z):
        a=ease((z-.14)/.97)*ease((.93-x)/.78)
        return -.038*a,.045*a,-.023*a
    flex(skin,'Shift weight',load,[(0,0),(4,-.41),(5,.62),(7.5,-.74),(9.35,.6),(16,0),(21,-.48),(26,.7),(32,.15)])
    # Sparse tapered bristles across the calf’s head, back and shoulders.
    rng=np.random.default_rng(401)
    for i in rng.choice(len(skin.data.vertices),size=10400 if baby else 5900,replace=False):
        v=skin.data.vertices[i];n=v.normal;pt0=v.co
        if pt0.z<1.61 or n.z<.26:continue
        d=(n*.63-X*.93)*R(.012,.047 if baby else .034)
        ribbon([pt0-n*.002,pt0+d*.61+n*.006,pt0+d],[Y*.0011,Y*.0009,Y*.00007],pick([fold,hide,black]))
    finish('Sparse dorsal bristles',root)
    for h in [-1,1]:
        ball((1.433,h*.38,1.895),(.055,.026,.034),fold,18)
        ball((1.447,h*.4,1.901),(.027,.015,.021),ink,16)
        ball((1.459,h*.415,1.91),.0038,catch,10)
        for end in (-1,1):
            for a in [-1.31,-.65,.01,.65,1.31]:
                x=.81*end-.07+h*(.10 if end==1 else -.056)
                ball((x+.192*cos(a),h*.32+.176*sin(a),.054),(.025,.044,.048),nail,12,(0,0,a))
        for k in range(4):
            tube([(1.356,h*.39,1.925-.012*k),(1.406,h*.397,1.942-.015*k),(1.46,h*.395,1.944-.017*k),(1.49,h*.361,1.925-.014*k)],[.0003,.0032,.0025,.0001],hide if k==0 else fold,6,4)
        finish('Feet and brow',root)
        ball((1.447,h*.404,1.901),(.031,.016,.023),hide,18)
        blinks(anchored('Elephant • blink',root,(1.447,h*.404,1.901)),
               [3.26,4.78,7.85,14.67,18.6,23.68,29.82] if baby else [1.23,5.51,8.41,15.33,21.55,28.08])
        # lobed, furled ear
        rows=[]
        pts=[(1.255,.314,2.197),(1.07,.447,2.324),(.78,.602,2.285),(.545,.676,2.125),(.584,.716,1.992),(.634,.731,1.95),(.608,.723,1.904),(.684,.705,1.802),(.744,.69,1.614),(.837,.684,1.438),(.952,.55,1.411),(1.078,.548,1.675),(1.205,.486,1.83),(1.254,.426,2.022)]
        outline=smooth(pts[-1:]+pts+pts[:2],5)[5:-6]
        for i in range(13):
            f=1-i/12.01
            row=[]
            for j,p in enumerate(outline):
                v=V((1,.53,1.92)).lerp(p,f)
                v.y=h*(v.y+.066*sin(pi*f)+.021*f*sin(11*pi*j/len(outline)+1.4*f)+.007*f*sin(27*pi*j/len(outline)+4*f))
                row.append(v)
            rows.append(row)
        rings(rows,earmat,True,False)
        tube(rows[0]+rows[0][:1],.009,hide,6)
        for j in range(240 if not baby else 45):
            q=pick(rows[random.randrange(4)])+V((R(-.012,.012),h*.005,R(-.02,.02)))
            r=R(.001,.0055)
            ball(q,(r,r*.45,r*R(.73,1.21)),pick(mottle),6)
        for i in range(8):
            line=[rows[k][8+i*5]-Y*h*.002 for k in range(1,10)]
            tube(line,[.001,.003,.004,.004,.004,.003,.002,.001,.0001],fold,4)
        pinna=finish('Ear • folding rim',root)
        pulses=[1.61,4.83,5.54,8.55,13.65,16.36,20.31,24.6,28.14,31.23] if baby else [2.22,5.95,7.18,12.1,15.66,18.74,22.46,27.04,27.81,30.33]
        curve=[(0,0)]
        for i,t in enumerate(pulses):
            strength=.59+.36*cos(i*4.81+h)
            curve.extend((t+.05*h+dt,val*strength) for dt,val in [(-.27,.01),(-.073,.84),(.023,1),(.273,-.12),(.39,0)])
        def wave(x,y,z):
            w=ease((1.238-x)/.75)
            return .252*w,.383*w*h,.06*w*(z-1.36)
        flex(pinna,'Flare',wave,curve)
        flex(pinna,'Trailing lobe',lambda x,y,z:(.129*ease((1.977-z)/.61),.098*h*ease((1.915-z)/.52),.075*ease((1.944-z)/.43)),
             [(t+.097,v) for t,v in curve])
    for k in range(36):
        q=V((-1.478,-.214,.476))
        tube([q,q+V((R(-.067,.01),R(-.02,.02),-.134)),q+V((R(-.14,.052),R(-.077,.047),R(-.28,-.14)))],[.004,.002,.0001],black,4,2)
    tube([(-1.15,0,1.823),(-1.326,-.025,1.287),(-1.374,-.108,.783),(-1.49,-.22,.486)],[.04,.024,.021,.011],hide,9,6)
    tube([(-1.42,-.177,.656),(-1.49,-.22,.486),(-1.53,-.232,.316)],[.008,.045,.005],black,9,5)
    tail=anchored('Tail • swish',root,(-1.15,0,1.823))
    for i in range(54):
        key(tail,'rotation_euler',i*.618,(.22*sin(i*1.46+size*8),.051+.081*sin(i*1.28),0))
    pt=V((1.46,0,1.71))
    trunk=rig('Trunk',pt,root)
    path=[(1.344,0,1.96,.241),(1.525,0,1.78,.202),(1.634,-.019,1.485,.149),
          (1.674,-.054,1.14,.127),(1.699,-.085,.777,.105),(1.744,-.098,.447,.091),
          (1.805,-.15,.189,.077),(1.847,-.162,.041,.068),(1.849,-.168,-.022,.056)]
    if baby:path=path[:4]+[(1.71,-.126,.784,.106),(1.697,-.169,.511,.091),
                           (1.641,-.201,.242,.077),(1.643,-.22,.063,.064),(1.664,-.228,-.035,.062)]
    p=smooth(path,15)
    tube([q.xyz for q in p],[q.w*(1+.022*sin(i*2.9)) for i,q in enumerate(p)],hide,28)
    for i,t in enumerate(p[14:-2:2]):
        tangent=(p[15+i*2]-p[13+i*2]).xyz.normalized()
        axis=tangent.cross(Y).normalized()
        tube([t.xyz+(axis*cos(a)+Y*sin(a))*t.w for a in np.linspace(-1.52,.83,15)],[.0045*sin(pi*k/14)+.0002 for k in range(15)],pick([fold,earmat]),5)
    for j in range(720 if not baby else 20):
        q=pick(p[18:]);a=R(-2.47,.16)
        pos=q.xyz+V((cos(a),sin(a),0))*(q.w-.001)
        ball(pos,R(.0014,.006),pick(mottle),6)
    organ=finish('Trunk • ridges',trunk,origin=pt)
    # The elephant hangs the trunk into the water, then rolls it upwards
    # progressively from the tip. Rotate the segments of a centreline rather
    # than pushing out the tip, so the arc keeps its length at the key poses.
    pts=np.array([tuple(q.xyz) for q in p],np.float32)
    mesh=organ.data
    co=np.empty((len(mesh.vertices),3),np.float32)
    mesh.vertices.foreach_get('co',co.ravel())
    near=np.concatenate([np.argmin(np.sum((chunk[:,None]-pts)**2,axis=2),axis=1)
                         for chunk in np.array_split(co,60)])
    def roll(x,y,z,f):
        dist=np.linspace(0,1,len(p))
        angle=(2.88 if baby else 2.94)*f*ease((dist-.36)/.72)
        a=angle[1:];c=np.cos(a);si=np.sin(a)
        dx,dy,dz=np.diff(pts,axis=0).T
        travel=np.stack([c*dx-si*dz,dy,si*dx+c*dz],axis=-1)
        bends=np.vstack([pts[0],pts[0]+travel.cumsum(axis=0)])
        c,si=np.cos(angle[near]),np.sin(angle[near])
        dx,dy,dz=(co-pts[near]).T
        bx,by,bz=bends[near].T
        return bx+dx*c-dz*si-x,by+dy-y-.135*dist[near]**2*f,bz+dx*si+dz*c-z
    cycle=([(0,.72),(3.94,.71),(4.85,.86),(5.49,.46),(6.28,0),(7.14,0),(7.65,.18),(8.56,.78),(9.27,.69),
            (11,.36),(13,0),(15,.66),(19,.61),(21.37,.12),(22,0),(24.23,.84),(28.6,.47),(31.78,.93),(32,.9)]
           if baby else
           [(0,.27),(3.65,.19),(4.42,0),(5.41,0),(5.89,.16),(6.53,.61),(7.56,.96),(8.21,.82),(9.44,.04),
            (13,.1),(16.22,.85),(17.8,.93),(20.65,0),(22.85,.05),(25.48,.8),(26.1,.9),(28.87,0),(32,.14)])
    expanded=[]
    for (t0,v0),(t1,v1) in zip(cycle,cycle[1:]):
        for u in np.arange(0,1,1/max(1,round((t1-t0)*7))):
            expanded.append((t0+(t1-t0)*u,v0+(v1-v0)*u*u*(3-2*u)))
    expanded.append(cycle[-1])
    tipindex=int(np.argmin(np.sum((co-pts[-1])**2,axis=1)))
    for index,f in enumerate([.3333,.6667,1.]):
        flex(organ,'Roll %d'%(index+1),lambda x,y,z:roll(x,y,z,f),
             [(t,max(0,1-abs(3*v-(index+1)))) for t,v in expanded])
    for t,val in cycle:
        key(trunk,'rotation_euler',t,(-.049*val,.072*val,(-.19 if baby else .24)*val))
    # Little water beads detach as the trunk clears the surface.
    for i in range(12):
        start=(7.56 if baby else 5.79)+i*.041
        S.frame_set(round(start*24)+1)
        point=V(p[-1].xyz)
        for k,v in enumerate(organ.data.shape_keys.key_blocks[1:]):
            point+=V(tuple(arr[tipindex] for arr in roll(*co.T,(k+1)/3)))*v.value
        point=organ.matrix_world@point
        point.z-=size*.038
        if point.z<.02:continue
        point+=V((R(-.02,.02),R(-.02,.02),0))
        ball((0,0,0),R(.002,.006),bead,9)
        drop=finish('Bead • gravity')
        dt=sqrt(2*point.z/9.81)
        for u in (0,.5,1):
            key(drop,'location',start+dt*u,point+V((.04*u,-.012*u,-point.z*u*u)))
        for t,k in [(start-.048,0),(start,1),(start+dt,.9),(start+dt+.045,0)]:
            key(drop,'scale',t,(k,k,1.88*k))
elephant((-5.62,7.12,0),.794,-.42)
elephant((-5.39,6.03,.014),.421,-.34,True)
group('05   /   Chital • eastern bank')
coat=mat('Chestnut','844932',0,.63,0,189)
pelage=mat('Pigmented coat','844932',0,.65,0,211)
fur_dark=palette('Hairs • dusk','64361f 39271a 77512b 80522f',0,.65)
fur_tan=palette('Hairs • fawn','b9784c 9e673d 7c3e22 c89b5c',0,.65)
milk=mat('Cream spots','ead2ae',.05,.56,.06)
muzzle=mat('Sienna','62311d',0,.65)
antler=mat('Antler','774729',.12,.56,0,25)
def deer(loc,size,ang,stag=True):
    root=rig('Stag' if stag else 'Hind',loc)
    root.scale=(size,)*3
    root.rotation_euler.z=ang
    body=[(-.739,0,1.046,.058,.10),(-.577,0,1.092,.216,.306),(-.34,0,1.116,.246,.313),(.09,0,1.115,.233,.272),(.417,0,1.131,.274,.332),(.568,0,1.14,.204,.259),(.65,0,1.127,.106,.159),(.676,0,1.153,.002,.01)]
    profile(body,coat,40,6,'x')
    for h in [-1,1]:
        y=h*.135
        for f in [-1,1]:
            x=f*.51
            dx=h*(.115 if f>0 else -.088)
            if f>0:
                tube([(.433,y*.83,1.29),(.476,y,1.026),(.377+dx*.27,y,.809),(.513+dx*.53,y,.66),(.619+dx*.61,y,.531),(.543+dx*.91,y,.236),(.546+dx,y,.151),(.511+dx,y,.071)],[.152,.149,.102,.069,.044,.025,.033,.031],coat,20,5,1.25,Y)
            else:
                tube([(-.469,y,1.266),(-.463,y,.985),(-.466+dx*.32,y,.741),(-.491+dx*.53,y,.506),(-.494+dx*.57,y,.456),(-.483+dx,y,.15),(-.508+dx,y,.086)],[.125,.112,.052,.033,.042,.027,.034],coat,20,5,1.08,Y)
    body_obj=sculpt('Dappled coat',root,.0075)
    body_obj.data.materials[0]=pelage
    deer_coat(body_obj)
    flex(body_obj,'Breathing',lambda x,y,z:(0,.059*y*np.exp(-11*x**2-8*(z-1.08)**2),.009*np.exp(-9*x**2-11*(z-1.16)**2)),
         [(i*.44,cos(i*1.49+ang*19)) for i in range(75)])
    # White rump flash

    tube([(.52,0,1.34),(.683,0,1.269),(.762,-.01,1.118),(.781,-.022,1.027)],[.061,.071,.047,.005],milk,14,5)
    tube([(.513,0,1.359),(.694,0,1.308),(.792,-.005,1.137),(.787,-.022,1.051)],[.045,.061,.034,.003],muzzle,14,4)
    flag=anchored('Tail • flash',root,(.55,0,1.331))
    for h in [-1,1]:
        for f in [-1,1]:
            x=f*.51+h*(.115 if f>0 else -.088)
            tube([(x+.026,h*.135,.117),(x-.009,h*.135,.069),(x-.039,h*.135,.008)],[.024,.036,.044],black,12,3,1.31,Y)
    finish('Cloven hooves',root)
    # Low shoulder hinge keeps the lower end of the neck inside the chest.
    anchor=V((-.505,0,1.132))
    throat=rig('Cervical hinge',anchor,root)
    path=[(-.419,0,1.059),(-.544,0,1.207),(-.61,0,1.377),(-.718,0,1.588),(-.795,0,1.804)]
    radii=[.205,.191,.154,.123,.118]
    tube(path,radii,coat.copy(),80,34,1.11,Y)
    shaft=finish('Neck • guard coat',throat,origin=anchor)
    deer_coat(shaft)
    pivot=V((-.776,0,1.712))
    neck=rig('Listening',pivot-anchor,throat)
    snout=[(-1.194,0,1.664,.041,.037),(-1.118,0,1.683,.071,.063),(-.992,0,1.751,.093,.089),(-.873,0,1.795,.147,.145),(-.755,0,1.813,.125,.133),(-.649,0,1.817,.004,.016)]
    def markings(i,j):
        if j in (9,10,11,12,13,14) and i<16:return muzzle
        if 25<j<38 and i<15:return milk
        if j>29 and i>16:return muzzle
        return coat
    profile(snout,markings,40,6,'x')
    ball((-1.186,0,1.679),(.047,.063,.041),black,28)
    for h in [-1,1]:
        ball((-1.209,.047*h,1.697),(.02,.009,.009),ink,14,(0,-.41,0))
        tube([(-1.185,.059*h,1.645),(-1.111,.068*h,1.652),(-1.042,.075*h,1.672)],[.001,.004,.0003],muzzle,7,4)
    finish('Bridge and muzzle',neck,origin=pivot)
    ball((-1.075,0,1.668),(.124,.063,.034),milk,26,(0,-.288,0))
    jaw=anchored('Jaw • chewing',neck,(-.979,0,1.697),pivot)
    for h in [-1,1]:
        ball((-.956,h*.112,1.792),(.064,.019,.027),milk,20,(0,-.067,0))
        ball((-.938,h*.123,1.809),(.053,.018,.037),muzzle,24)
        ball((-.94,h*.133,1.807),(.033,.015,.023),ink,28)
        ball((-.95,h*.149,1.818),(.005,.003,.003),catch,10)
        for j in range(13):
            a=j*pi/12
            q=V((-.943+.042*cos(a),.14*h,1.811+.026*sin(a)))
            ribbon([q,q+V((.011,h*.014,.009))],[X*.00146,X*.00017],black)
        finish('Eye • dark orbital line',neck,origin=pivot)
        ball((-.939,h*.137,1.806),(.04,.016,.029),muzzle,24)
        blinks(anchored('Chital • blink',neck,(-.94,h*.137,1.806),pivot),
               [5,9.748,12.127,22.46,29.9] if stag else [2,8,10.69,12.68,16,23.16,31])
        ear=V((-.786,h*.077,1.872))
        side=V((.67,h*.253,-.673)).normalized()
        axis=V((.115,h*.263,.213))
        normal=side.cross(axis).normalized()*h
        strips=[]
        for i in range(23):
            t=i/22
            w=.078*max(.012,sin(pi*t))**.735
            strips.append([ear+axis*t+side*w*a+normal*(w*(a*a-.6)+.036*t*t) for a in np.linspace(-1,1,11)])
        rings(strips,lambda i,j:coat if j in (0,9) else (muzzle if j<3 or j>7 or i<8 else milk),False,False)
        for j in range(147):
            p=pick(pick(strips[3:20]))
            end=p+axis*R(.04,.18)-Y*R(.004,.017)
            ribbon([p,end],[X*.0017,X*.00007],pick([milk,coat,muzzle]))
        pin=anchored('Ear • swivel',neck,ear,pivot)
        for i in range(24):
            t=i*1.38+.38+h*.22+(0 if stag else .57)
            flick=R(-.46,.43)
            for dt,turn in [(-.24,.14),(-.07,1),(.04,1.13),(.32,-.18),(.6,0)]:
                key(pin,'rotation_euler',t+dt,(-.29*h+.18*h*turn,.11+flick*turn,h*(turn*.48-.17)))
        for j in range(17):
            q=V((-1.084,h*.074,1.698+R(-.024,.023)))
            end=q+V((R(-.131,-.03),R(-.084,-.046),R(-.062,.037)))
            ribbon([q,end],[Z*.0009,Z*.00005],pick([milk,muzzle]))
        tube([(-1.157,h*.041,1.671),(-1.089,h*.075,1.663),(-1.04,h*.067,1.676)],[.002,.004,.0003],muzzle,6,5)
        if stag:
            def tine(pts,r):
                tube([(x+(h*.068*(z-1.95)),h*y*1.18,z+.035*h*(z-1.95)) for x,y,z in pts],r,antler,16,6)
                for k in range(8):
                    a=2*pi*k/8
                    tube([(x+h*.068*(z-1.95)+cos(a)*rr*.92,h*y*1.18+sin(a)*rr*.92,z+.035*h*(z-1.95)) for (x,y,z),rr in zip(pts,r)],[ri*.12 for ri in r],pick([muzzle,antler]),4,5)
            tine([(-.85,.063,1.909),(-.785,.125,2.058),(-.589,.205,2.26),(-.466,.258,2.489),(-.534,.321,2.719),(-.674,.359,2.874)],[.044,.036,.034,.027,.017,.001])
            tine([(-.767,.131,2.074),(-.865,.18,2.154),(-.973,.208,2.398)],[.032,.019,.001])
            tine([(-.484,.247,2.424),(-.327,.25,2.586),(-.287,.284,2.786)],[.026,.017,.001])
    finish('Velvet • ears • muzzle',neck,origin=pivot)
    # The neck turns from the shoulder. Yaw and pitch of the muzzle are
    # independent, so the head levels as the doe looks up from grazing.
    if stag:
        scan=[(0,-.06,-.05,.14),(8.75,-.18,-.04,.26),(9.72,-.19,-.03,.24),
              (10.04,.013,.04,.619),(10.29,.034,.012,.573),(11.51,.022,.02,.53),
              (11.97,-.042,.019,.412),(12.23,-.07,-.065,-.054),(12.75,-.063,-.027,-.12),
              (15,-.11,.02,.22),(18,-.31,-.18,.06),(21,-.09,-.02,.4),
              (22,.012,.018,.52),(24.88,-.013,-.03,.45),(25.26,-.085,-.05,.03),
              (28,-.129,.02,.16),(29.6,-.049,-.03,.57),(32,-.066,-.031,.04)]
    else:
        scan=[(0,-.081,-.02,.16),(5,-.34,-.23,.12),(8.41,-1.941,-1.17,.14),
              (9.2,-1.976,-1.16,.05),(9.56,-1.91,-1.13,.12),(9.83,-1.963,-1.18,.14),
              (10.16,-1.914,-1.13,.144),(10.47,-1.794,-1.01,.126),(10.92,-.67,-.1,.059),
              (11.39,-.066,-.096,.318),(11.61,-.14,-.169,.315),(12.24,-.133,-.1,.352),
              (12.62,-.105,.007,.516),(13.24,-.074,-.014,.547),(15,-.115,-.09,.29),
              (19.4,-1.932,-1.08,.09),(21,-1.951,-1.16,.103),(22.95,-1.913,-1.143,.15),
              (24.6,-.62,-.213,.12),(25.25,-.026,.02,.37),(25.66,-.14,-.11,.481),
              (28,-.22,-.098,.429),(29.67,-.17,-.044,-.08),(32,-.193,-.084,.22)]
    # Sample the curved path of the atlas joint, not just its endpoints.
    for t,lean,tilt,az in scan:
        key(throat,'rotation_euler',t,(0,lean,.14*az))
        key(neck,'rotation_euler',t,(.045*sin(2*t),tilt-lean,az*.86))
    for i in range(17):
        t=i*1.94+.2
        for dt,v in [(-.13,0),(0,.86),(.13,.29),(.265,.73),(.46,0)]:
            key(flag,'rotation_euler',t+dt,(v*(.58 if stag else -.92),-.84*v,.13*v))
    for i in range(89):
        t=.37*i
        key(jaw,'rotation_euler',t,(0,.015*sin(i),.07*(sin(i*2.56) if not stag else 0)))
deer((4.967,6.695,.066),.965,.245)
deer((5.995,5.73,.067),.793,.272,False)
