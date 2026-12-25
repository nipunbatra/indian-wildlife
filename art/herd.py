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
source('dermis')
source('pacing')
random.seed(374)
group('04   /   Elephants • western shallows')
hide=mat('Warm slate','54514e',0,.72,0,78)
bead=mat('Water on trunk','c6cfcd',.22,.13,.11,0,0,.43)
earmat=mat('Folded ears','59504a',0,.7,0,49)
fold=mat('Wrinkles','473638',0,.74)
nail=mat('Toenails','6f6054',.02,.71,0,68)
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
        ball((1.099,.138*h,2.204),(.304,.204,.242),hide,24)
        ball((1.4,.289*h,1.974),(.147,.103,.066),hide,20)
        ball((1.385,.203*h,1.65),(.235,.16,.191),hide,24)
    # Bridge of the nose flows into the thicker root of the proboscis.
    tube([(1.312,0,2.109),(1.478,0,1.998),(1.554,-.003,1.834),
          (1.608,-.011,1.624),(1.621,-.018,1.532)],
         [.221,.204,.211,.155,.121],hide,36,6)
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
            shoulder=exp(-((x-.43+.21*(z-1.39))/.31)**2-((z-1.48)/.511)**2)
            groove=sin(x*32+z*5+2.54*cos(z*4.73+y*4)+.23*sin(30*z))
            depth=.0043*(.5+.5*a)**4*(.27+.66*abs(x))+.0017*b
            depth+=shoulder*(.014*(.5+.5*groove)**4-.038)
            # Hummocks at the brow and short radial creases in the socket.
            r=math.hypot((x-1.447)*.78,z-1.901+.047*(x-1.447))
            if x>1.13 and abs(y)>.24 and r<.218:
                roll=sin(164*r+sin(58*x+26*z)+.27*sin(z*133))
                depth+=(.0029*roll-.0031)*exp(-((r-.091)/.067)**2)
        v.co+=norm*(-depth*(.51 if baby else 1))
    skin.data.update()
    stained_skin(skin,baby)
    # Ribcage motion diminishes before it reaches either foot.
    def inhale(x,y,z):
        chest=np.exp(-3.7*(x+.21)**2-2.6*(z-1.42)**2)
        return .008*chest,.052*chest*y,.027*chest*(z-1.9)
    breath=[(i*.55,sin(i*(1.32 if baby else .86)+size+.29*sin(.52*i))) for i in range(60)]
    flex(skin,'Ribcage',inhale,breath)
    def load(x,y,z):
        a=ease((z-.14)/.97)*ease((.93-x)/.78)
        return -.038*a,.045*a,-.023*a
    pressure=([(0,.2),(4,-.12),(4.47,.89),(5.03,-.81),(5.52,-.44),(6.41,-.82),
               (7.37,-.7),(8.22,.36),(10,0),(18,.53),(21.9,-.38),(27,.42),(32,-.34)] if baby else
              [(0,0),(4,-.41),(5.91,-.37),(7.5,.74),(9.35,.6),(16,0),(21,-.48),(26,.7),(32,.15)])
    flex(skin,'Shift weight',load,pressure)
    # Sparse tapered bristles across the calf’s head, back and shoulders.
    rng=np.random.default_rng(401)
    for i in rng.choice(len(skin.data.vertices),size=10400 if baby else 5900,replace=False):
        v=skin.data.vertices[i];n=v.normal;pt0=v.co
        if pt0.z<1.61 or n.z<.26:continue
        d=(n*.63-X*.93)*R(.012,.047 if baby else .034)
        ribbon([pt0-n*.002,pt0+d*.61+n*.006,pt0+d],[Y*.0011,Y*.0009,Y*.00007],pick([fold,hide,black]))
    bristles=finish('Sparse dorsal bristles',root)
    flex(bristles,'Breath',inhale,breath)
    flex(bristles,'Lean',load,pressure)
    for mesh in (skin,bristles):shoulder_roll(mesh,baby)
    for h in [-1,1]:
        for end in (-1,1):
            for a in [-1.31,-.65,.01,.65,1.31]:
                x=.81*end-.07+h*(.10 if end==1 else -.056)
                ball((x+.192*cos(a),h*.32+.176*sin(a),.054),(.019,.043,.045),nail,12,(0,0,a))
        finish('Feet • nail beds',root)
        centre=V((1.447,h*.378,1.901))
        radius=(.038,.01,.0215)
        globe('Elephant',root,V((0,0,0)),centre,radius,h,-.014,-.003)
        orbit('Elephant',root,V((0,0,0)),centre,h,radius,-.014,hide,orbital,
              [3.26,4.78,7.85,14.67,18.6,23.68,29.82] if baby else
              [1.23,5.51,8.41,15.33,21.55,28.08],-.003)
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
        tube(rows[0]+rows[0][:1],.0028,hide,5)
        # Thick turned-back upper rim with fine, light-catching hair.
        tube(rows[0][:19],[.001+.006*sin(k*pi/18) for k in range(19)],hide,8,3)
        for j in range(164):
            q=pick(rows[0])
            ribbon([q,q-X*R(.002,.012)-Z*R(.003,.021)],[Y*.00081,Y*.00004],fold)
        pinna=finish('Ear • folding rim',root)
        ear_pigment(pinna,len(outline),baby)
        pulses=[1.61,4.83,5.54,8.55,13.65,16.36,20.31,24.6,28.14,31.23] if baby else [2.22,5.95,7.18,12.1,15.66,18.74,22.46,27.04,27.81,30.33]
        curve=[(0,0)]
        for i,t in enumerate(pulses):
            strength=.59+.36*cos(i*4.81+h)
            curve.extend((t+.05*h+dt,val*strength) for dt,val in [(-.27,.01),(-.073,.84),(.023,1),(.273,-.12),(.39,0)])
        def wave(x,y,z):
            w=ease((1.238-x)/.75)
            return .252*w,.383*w*h,.06*w*(z-1.36)
        flex(pinna,'Flare',wave,curve)
        def cup(x,y,z):
            w=ease((1.225-x)/.55)
            a=(z-1.882)*13.1+x*6.2
            return -.021*w,.047*h*w*np.cos(a),.019*w*np.sin(a)
        flex(pinna,'Cartilage recoil',cup,[(t+.155,v) for t,v in curve])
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
    path=[(1.344,0,1.96,.241),(1.518,0,1.78,.196),(1.634,-.019,1.485,.149),
          (1.674,-.054,1.14,.127),(1.699,-.085,.777,.105),(1.744,-.098,.447,.091),
          (1.805,-.15,.189,.077),(1.847,-.162,.041,.068),(1.849,-.168,-.022,.056)]
    if baby:path=path[:4]+[(1.71,-.126,.784,.106),(1.697,-.169,.511,.091),
                           (1.641,-.201,.242,.077),(1.643,-.22,.063,.064),(1.664,-.228,-.035,.062)]
    p=smooth(path,28)
    def fold_depth(j):
        # Vary both interval and depth as the trunk narrows toward the tip.
        angle=1.47*j+1.7*sin(.217*j)+.049*j*sin(.083*j)
        return .032*(.5+.5*sin(angle))**4
    tube([q.xyz for q in p],[q.w*(1-fold_depth(j)) for j,q in enumerate(p)],hide,44)
    organ=finish('Trunk • ridges',trunk,origin=pt)
    nose_pigment(organ,p,baby)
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
        # A curl starts at the distal tip. The heavier base follows later.
        angle=(3.4 if baby else 3.56)*f*ease((dist-.47+.146*f)/.708)
        angle+=.33*sin(f*pi)*ease((dist-.749)/.245)
        a=angle[1:];c=np.cos(a);si=np.sin(a)
        dx,dy,dz=np.diff(pts,axis=0).T
        travel=np.stack([c*dx-si*dz,dy,si*dx+c*dz],axis=-1)
        bends=np.vstack([pts[0],pts[0]+travel.cumsum(axis=0)])
        c,si=np.cos(angle[near]),np.sin(angle[near])
        dx,dy,dz=(co-pts[near]).T
        bx,by,bz=bends[near].T
        return bx+dx*c-dz*si-x,by+dy-y-.135*dist[near]**2*f,bz+dx*si+dz*c-z
    cycle=([(0,.72),(3.94,.45),(4.49,.625),(4.91,.67),(5.49,.32),(6.28,0),(7.14,0),(7.65,.18),(8.56,.78),(9.27,.69),
            (11,.36),(13,0),(15,.66),(19,.61),(21.37,.12),(22,0),(24.23,.84),(28.6,.47),(31.78,.93),(32,.9)]
           if baby else
           [(0,.27),(3.65,.19),(4.42,0),(5.41,0),(5.89,.16),(6.53,.61),(7.42,.97),(7.73,1.),(8.04,.978),(8.27,.92),(9.44,.04),
            (13,.1),(16.22,.85),(17.8,.93),(20.65,0),(22.85,.05),(25.48,.8),(26.1,.9),(28.87,0),(32,.14)])
    expanded=[]
    for (t0,v0),(t1,v1) in zip(cycle,cycle[1:]):
        for u in np.arange(0,1,1/max(1,round((t1-t0)*7))):
            expanded.append((t0+(t1-t0)*u,v0+(v1-v0)*u*u*(3-2*u)))
    expanded.append(cycle[-1])
    tipindex=int(np.argmin(np.sum((co-pts[-1])**2,axis=1)))
    for index,f in enumerate([.2,.4,.6,.8,1.]):
        flex(organ,'Roll %d'%(index+1),lambda x,y,z:roll(x,y,z,f),
             [(t,max(0,1-abs(5*v-(index+1)))) for t,v in expanded])
    for t,val in cycle:
        key(trunk,'rotation_euler',t,(-.049*val,.072*val,(-.19 if baby else .24)*val))
    drinking_posture(root,skin,bristles,baby)
    # Little water beads detach as the trunk clears the surface.
    for i in range(12):
        start=(7.56 if baby else 5.79)+i*.041
        S.frame_set(round(start*24)+1)
        point=V(p[-1].xyz)
        for k,v in enumerate(organ.data.shape_keys.key_blocks[1:]):
            point+=V(tuple(arr[tipindex] for arr in roll(*co.T,(k+1)/5)))*v.value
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
antler=mat('Antler','856848',.01,.77,0,87)
source('cervical')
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
    add_scruff()
    body_obj=sculpt('Dappled coat',root,.0062)
    guard=deer_coat(body_obj)
    for part in (body_obj,guard):
        flex(part,'Breathing',lambda x,y,z:(0,.059*y*np.exp(-11*x**2-8*(z-1.08)**2),
             .009*np.exp(-9*x**2-11*(z-1.16)**2)),[(i*.44,cos(i*1.49+ang*19+.21*sin(.9*i))) for i in range(75)])
    # White rump flash

    tube([(.52,0,1.34),(.683,0,1.269),(.762,-.01,1.118),(.781,-.022,1.027)],[.061,.071,.047,.005],milk,14,5)
    tube([(.513,0,1.359),(.694,0,1.308),(.792,-.005,1.137),(.787,-.022,1.051)],[.045,.061,.034,.003],muzzle,14,4)
    for k in range(490):
        j=R(0,2*pi)
        p=V((.714+.041*sin(j),.053*cos(j),1.228+R(-.061,.028)))
        d=V((R(.041,.094),.021*cos(j),R(-.212,-.084)))
        ribbon([p,p+d*.57+X*.012,p+d],[X*.0017,X*.0011,X*.00004],milk if sin(j)<0 else pick(fur_dark))
    flag=anchored('Tail • flash',root,(.55,0,1.331))
    for h in [-1,1]:
        for f in [-1,1]:
            x=f*.51+h*(.115 if f>0 else -.088)
            tube([(x+.026,h*.135,.117),(x-.009,h*.135,.069),(x-.039,h*.135,.008)],[.024,.036,.044],black,12,3,1.31,Y)
    hooves=finish('Cloven hooves',root)
    if not stag:
        for part in (body_obj,guard,hooves):tentative_step(part,False)
    # The sternum follows the raised neck. Keep the hooves on the bank.
    load=([(0,0),(9,.19),(9.63,.13),(10.17,-.52),(10.61,-.36),(11.6,-.21),
           (12.46,.13),(23,.24),(28,-.22),(32,-.09)] if stag else
          [(0,0),(8.6,.22),(10.23,.61),(10.57,.98),(10.83,.25),(11.38,-.42),
           (11.9,-.27),(13,-.36),(19,.09),(21,.71),(24.1,.44),(25.57,-.25),(32,.03)])
    def shoulders(x,y,z):
        w=ease((.42-x)/.74)*ease((z-.17)/.72)
        return -.039*w,.026*w,-.032*w
    for part in (body_obj,guard):flex(part,'Balance',shoulders,load)
    anchor=withers
    throat=rig('Cervical hinge',anchor,root)
    for t,val in load:key(throat,'location',t,anchor+V((-.039,.026,-.032))*val)
    for part in (body_obj,guard):cervical_skin(part,throat)
    pivot=V((-.776,0,1.712))
    neck=rig('Listening',pivot-anchor,throat)
    facecoat=pigmented('Chital • short facial fur','profiles.png',.69,.79,.00168,0,.91)
    chin=pigmented('Chital • chin','profiles.png',.72,.82,.0012)
    bridge=[(-1.214,1.673,1.681,.011,60,1032,1061),
            (-1.201,1.643,1.711,.052,111,975,1124),
            (-1.173,1.638,1.726,.066,180,948,1127),
            (-1.106,1.651,1.766,.071,345,846,1110),
            (-1.029,1.671,1.819,.083,498,765,1091),
            (-.978,1.662,1.863,.106,666,641,1154),
            (-.93,1.655,1.902,.127,823,608,1184),
            (-.858,1.667,1.945,.142,996,612,1222),
            (-.775,1.694,1.936,.127,1130,623,1226),
            (-.706,1.734,1.912,.088,1205,645,1195),
            (-.648,1.813,1.82,.002,1248,794,842)]
    # Raise the orbit relative to the muzzle, retaining the white tear duct.
    contour_skin('Chital • cheeks, poll and muzzle',bridge,pivot,neck,facecoat,34400)
    jaw=contour_skin('Chital • working jaw',[
        (-1.19,1.631,1.641,.025,166,1131,1153),
        (-1.159,1.609,1.643,.054,221,1133,1173),
        (-1.11,1.604,1.651,.062,324,1122,1199),
        (-1.041,1.624,1.678,.076,457,1098,1196),
        (-.96,1.633,1.694,.093,676,1118,1193),
        (-.897,1.679,1.704,.071,741,1100,1201),
        (-.868,1.706,1.714,.002,803,1111,1201)],pivot,neck,chin,5200)
    hinge=V((-.898,0,1.698))
    jaw.data.transform(Matrix.Translation(-hinge));jaw.location=hinge-pivot
    for h in [-1,1]:
        centre=V((-.926,h*(.103 if h<0 else .093),1.849))
        radius=(.0291,.00925,.0182)
        globe('Chital',neck,pivot,centre,radius,h,.014,.002)
        orbit('Chital',neck,pivot,centre,h,radius,.014,muzzle,orbital,
               [5,9.748,12.127,22.46,29.9] if stag else [2,8,10.69,12.68,16,23.16,31],.002)
        q=V((-1.195,h*.053,1.675))
        ball(q,(.011,.002,.005),orbital,16,(0,-.38,0))
        finish('Chital • nostril',neck,origin=pivot)
        ear=V((-.786,h*.077,1.872))
        side=V((.67,h*.253,-.673)).normalized()
        axis=V((.114,h*.216,.173))
        normal=side.cross(axis).normalized()*h
        strips=[]
        for i in range(23):
            t=i/22
            w=.078*max(.012,sin(pi*t))**.825
            strips.append([ear+axis*t+side*w*a+normal*(w*(a*a-.63)+.034*t*t+.006*sin(pi*3*t+a)) for a in np.linspace(-1,1,11)])
        lining=pigmented('Chital • velvet ears','profiles.png',.72,.78,.0012,0,.71)
        rings(strips,lining,False,False)
        uv=[];dye=[]
        for i in range(23):
            for j in range(11):
                f=i/22;v=(j-5)/5
                uv.append((324+243*f,885+74*v+21*sin(4*f+v)))
                cream=max(0,1-abs(v)**2.6)*min(1,f*2.25)
                q=.305+cream**2*.556+.19*sin(pi*f)
                dye.append((q,q+cream*.441,q+cream*.61,1))
        for j in range(2180):
            a=random.randrange(2,22);b=random.randrange(11)
            q=strips[a][b].lerp(strips[a+1][b],rand())
            d=axis*R(.018,.093)+normal*R(-.004,.012)+side*R(-.006,.006)
            c=pick([milk,fur_tan[3],fur_tan[1]]) if 2<b<8 and a>4 else pick(fur_dark+fur_tan)
            ribbon([q,q+d*.72+normal*.002,q+d],[side*.00055,side*.0004,side*.00004],c)
        pin=anchored('Ear • swivel',neck,ear,pivot)
        count=len(pin.data.vertices)-len(uv)
        attach_uv(pin,uv+[(410,944)]*count)
        tone(pin,lining,dye+[(1,1,1,1)]*count)
        listens=([.87,2.1,6.2,8.66,9.48,10.27,12.65,15,17.9,22.61,24.42,29.8,31.2]
                 if stag else [1.34,5.9,7.62,9.67,10.57,11.89,12.36,14.2,20.37,23.6,27.1,30.19])
        for i,beat in enumerate(listens):
            t=beat+h*(.092+.08*sin(i*1.84))
            flick=R(-.53,.57)*(.41 if i%4==1 and h==1 else 1)
            for dt,turn in [(-.24,.14),(-.07,1),(.04,1.13),(.32,-.18),(.6,0)]:
                key(pin,'rotation_euler',t+dt,(-.182*h+.214*h*turn,.08+flick*turn,
                    h*(turn*.492-.27)+.21*sin(i*1.89)))
        for j in range(25):
            q=V((-1.102,h*.07,1.688+R(-.024,.023)))
            end=q+V((R(-.079,-.021),h*R(.046,.084),R(-.062,.037)))
            ribbon([q,end],[Z*.00044,Z*.00004],pick([milk,muzzle]))
        finish('Whiskers',neck,origin=pivot)
        if stag:
            def tine(pts,r):
                tube([(x+(h*.068*(z-1.95)),h*y*1.18,z+.035*h*(z-1.95)) for x,y,z in pts],r,antler,16,6)
                for k in range(8):
                    a=2*pi*k/8
                    tube([(x+h*.068*(z-1.95)+cos(a)*rr*.92,h*y*1.18+sin(a)*rr*.92,z+.035*h*(z-1.95)) for (x,y,z),rr in zip(pts,r)],[ri*.12 for ri in r],pick([antler,fur_dark[1]]),4,5)
            tine([(-.85,.063,1.909),(-.785,.125,2.058),(-.589,.205,2.26),(-.466,.258,2.489),(-.534,.321,2.719),(-.674,.359,2.874)],[.044,.036,.034,.027,.017,.001])
            tine([(-.767,.131,2.074),(-.865,.18,2.154),(-.973,.208,2.398)],[.032,.019,.001])
            tine([(-.484,.247,2.424),(-.327,.25,2.586),(-.287,.284,2.786)],[.026,.017,.001])
            finish('Antler • tines',neck,origin=pivot)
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
    # Short twitch of the chin after swallowing, distinct from the jaw cycle.
    flex(jaw,'Swallow',lambda x,y,z:(0,0,.0047*ease((x+.31)/.257)),
         [(0,0),(10.63,0),(10.78,1),(10.95,-.173),(11.15,0),(12.76,.31),(12.93,0)])
    for t in ([1.42,6.31,10.87,15.73,19.18,21.66,27.31,30.8] if stag else
              [2.11,4.63,8.46,9.55,12.61,17.12,21.7,25.22,28.45,31.65]):
        for dt,v in [(-.18,0),(0,.86),(.17,.19),(.31,.62),(.58,0)]:
            key(flag,'rotation_euler',t+dt,(v*(.52 if stag else -.76),-.61*v,.117*v))
    # The lower jaw travels in small lateral arcs. A chewing bout ends when
    # the animal listens, then starts again after the pause.
    for i in range(289):
        t=i/9
        phase=2*pi*(1.36*t+.11*sin(3*t))
        a=.42 if stag else 1
        if stag and 9.57<t<12.37:a=0
        if not stag and 10.65<t<11.81:a=.055
        key(jaw,'rotation_euler',t,(0,-.022*a*(1+cos(phase)),.035*a*sin(phase+.37)))
deer((4.967,6.695,.066),.965,.245)
deer((5.995,5.73,.067),.793,.272,False)
