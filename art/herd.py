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
hide=mat('Warm slate','615b52',0,.685,0,56)
earmat=mat('Folded ears','6b5a50',0,.7,0,49)
fold=mat('Wrinkles','473638',0,.74)
nail=mat('Toenails','aa8261',.08,.46)
weathered(hide);weathered(earmat)
mottle=palette('Mottling','ad8571 856452 947561 755850',0,.77)
def elephant(loc,size,ang,baby=False):
    root=rig('Calf' if baby else 'Mother',loc)
    root.scale=(size,)*3
    root.rotation_euler.z=ang
    profile([(-1.27,0,1.47,.01,.04),(-1.18,0,1.54,.36,.51),(-.88,0,1.52,.56,.72),(-.45,0,1.55,.624,.754),(.1,0,1.55,.647,.779),(.5,0,1.57,.58,.672),(.8,0,1.61,.416,.57),(.94,0,1.62,.15,.23)],hide,32,5,'x')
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
        ball((1.099,.138*h,2.204),(.284,.207,.236),hide,24)
        ball((1.4,.289*h,1.974),(.147,.103,.066),hide,20)
        ball((1.385,.203*h,1.65),(.235,.16,.191),hide,24)
    skin=sculpt('Hide • calf' if baby else 'Hide • cow',root,.014)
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
        # lobed, furled ear
        rows=[]
        pts=[(1.255,.314,2.197),(1.07,.447,2.324),(.78,.602,2.285),(.592,.692,2.136),(.608,.719,1.991),(.634,.731,1.95),(.608,.723,1.904),(.684,.705,1.802),(.731,.726,1.637),(.837,.684,1.438),(.938,.574,1.414),(1.078,.548,1.675),(1.205,.486,1.83),(1.254,.426,2.022)]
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
        for k in range(21):
            q=V((-1.457,-.201,.52))
            tube([q,q+V((R(-.067,.01),R(-.02,.02),-.134)),q+V((R(-.14,-.056),R(-.077,.047),R(-.28,-.14)))],[.003,.002,.0001],black,4,2)
        for i in range(8):
            line=[rows[k][8+i*5]-Y*h*.002 for k in range(1,10)]
            tube(line,[.001,.003,.004,.004,.004,.003,.002,.001,.0001],fold,4)
    tube([(-1.15,0,1.823),(-1.326,-.025,1.287),(-1.374,-.108,.783),(-1.49,-.22,.486)],[.04,.024,.021,.011],hide,9,6)
    tube([(-1.42,-.177,.656),(-1.49,-.22,.486),(-1.53,-.232,.316)],[.008,.045,.005],black,9,5)
    finish('Eyes • ears • feet',root)
    pt=V((1.46,0,1.71))
    trunk=rig('Trunk',pt,root)
    path=[(1.344,0,1.96,.235),(1.525,0,1.78,.205),(1.644,-.018,1.485,.156),(1.691,-.054,1.14,.131),(1.745,-.105,.777,.109),(1.793,-.105,.447,.088),(1.901,-.15,.159,.074),(2.02,-.17,.079,.066),(2.115,-.212,.093,.061)]
    if baby:path=path[:4]+[(1.683,-.13,.816,.115),(1.58,-.19,.522,.105),(1.415,-.201,.455,.084),(1.35,-.236,.561,.072)]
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
    organ.shape_key_add(name='Rest')
    target=organ.shape_key_add(name='Curl tip')
    for v in target.data:
        x,y,z=v.co
        t=max(0,1.14-z)
        v.co.x+=t*t*(.48 if baby else .20)
        v.co.z+=t**2*(x-1.52)*.65
        v.co.y-=t*t*.12
    for t,f in [(0,.3),(4,.05),(5.8,.72),(7.43,.05),(9,.91),(14,.53),(20,.06),(26,.83),(32,.21)]:
        key(target,'value',t,1-f if baby else f)
    for t,val in [(0,-.06),(6,.05),(10,.02),(13,-.09),(16,.015),(21,.08),(32,-.06)]:
        key(trunk,'rotation_euler',t,(.018,val*(-.98 if baby else .52),val*.44))
elephant((-5.84,7.12,0),.794,-.42)
elephant((-4.93,6.23,.014),.438,-.30,True)
group('05   /   Chital • eastern bank')
coat=mat('Chestnut','915133',0,.63,0,189)
pelage=mat('Pigmented coat','915133',0,.65,0,211)
fur_dark=palette('Hairs • dusk','64361f 39271a 77512b 80522f',0,.65)
fur_tan=palette('Hairs • fawn','b9784c 9e673d 7c3e22 c89b5c',0,.65)
milk=mat('Cream spots','ffe4ae',.05,.56,.06)
muzzle=mat('Sienna','62311d',0,.65)
antler=mat('Antler','774729',.12,.56,0,25)
def deer(loc,size,ang,stag=True):
    root=rig('Stag' if stag else 'Hind',loc)
    root.scale=(size,)*3
    root.rotation_euler.z=ang
    body=[(-.739,0,1.046,.058,.10),(-.577,0,1.092,.216,.306),(-.34,0,1.116,.246,.313),(.09,0,1.115,.233,.272),(.417,0,1.131,.274,.332),(.568,0,1.14,.204,.259),(.65,0,1.127,.106,.159),(.676,0,1.153,.002,.01)]
    profile(body,coat,40,6,'x')
    tube([(-.453,0,.988),(-.596,0,1.295),(-.731,0,1.594),(-.792,0,1.816)],[.217,.183,.127,.107],coat,22,6,1.14,Y)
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
    # cream belly and short flashing tail

    tube([(.52,0,1.34),(.683,0,1.269),(.762,-.01,1.118),(.781,-.022,1.027)],[.061,.071,.047,.005],milk,14,5)
    tube([(.513,0,1.359),(.694,0,1.308),(.792,-.005,1.137),(.787,-.022,1.051)],[.045,.061,.034,.003],muzzle,14,4)
    for h in [-1,1]:
        for f in [-1,1]:
            x=f*.51+h*(.115 if f>0 else -.088)
            tube([(x+.026,h*.135,.117),(x-.009,h*.135,.069),(x-.039,h*.135,.008)],[.024,.036,.044],black,12,3,1.31,Y)
    finish('Tail and hooves',root)
    pivot=V((-.776,0,1.712))
    neck=rig('Listening',pivot,root)
    profile([(-1.167,0,1.678,.05,.033),(-1.087,0,1.701,.081,.076),(-.964,0,1.771,.117,.102),(-.85,0,1.793,.154,.156),(-.745,0,1.811,.124,.129),(-.647,0,1.821,.001,.002)],coat,28,4,'x')
    ball((-1.145,0,1.698),(.052,.065,.044),black,16)
    ball((-1.059,0,1.676),(.132,.068,.042),milk,16,(0,.29,0))
    for h in [-1,1]:
        ball((-.956,h*.11,1.788),(.052,.022,.029),milk,20,(0,.24,0))
        ball((-.936,h*.126,1.812),(.043,.022,.033),muzzle,20)
        ball((-.937,h*.142,1.815),(.03,.016,.023),ink,16)
        ball((-.951,h*.153,1.821),.004,catch,8)
        tip=V((-.63,h*.317,2.055))
        ear=V((-.79,h*.069,1.862))
        leaf(ear,tip-ear,(.72,-h*.2,-.51),.079,V((0,h*.032,0)),coat,detail=14,flute=.5)
        leaf(ear-Y*.016,(tip-ear)*.876,(.72,-h*.2,-.51),.043,V((0,h*.032,0)),milk,detail=14,flute=.43)
        for k in range(30):
            f=R(.1,.88)
            q=ear.lerp(tip,f)-Y*.018
            end=q+V((R(-.031,.03),R(-.042,.026),R(.006,.039)))
            ribbon([q,end],[X*.001,X*.0001],pick([milk,coat,muzzle]))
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
    for t,z in [(0,-.11),(8,.14),(9.7,.03),(10.53,.48),(11.15,.42),(12.44,-.15),(13.72,.13),(16,.44),(17,.46),(19,.12),(26,-.21),(32,-.11)]:
        key(neck,'rotation_euler',t,(.05*z,z*(.41 if stag else -.29),z*(1 if stag else -.7)))
deer((5.18,6.7,.066),.985,.315)
deer((5.83,5.45,.067),.763,.45,False)
