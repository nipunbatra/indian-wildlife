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
group('04   /   Elephants • western shallows')
hide=mat('Warm slate','645459',.065,.65,0,36)
earmat=mat('Folded ears','735855',.08,.59,0,26)
fold=mat('Wrinkles','473638',0,.74)
nail=mat('Toenails','aa8261',.08,.46)
def elephant(loc,size,ang,baby=False):
    root=rig('Calf' if baby else 'Mother',loc)
    root.scale=(size,)*3
    root.rotation_euler.z=ang
    profile([(-1.27,0,1.47,.01,.04),(-1.18,0,1.54,.36,.51),(-.88,0,1.52,.56,.72),(-.45,0,1.55,.64,.803),(.1,0,1.55,.658,.81),(.5,0,1.57,.58,.735),(.8,0,1.61,.416,.57),(.94,0,1.62,.15,.23)],hide,32,5,'x')
    for h in (-1,1):
        for end in (-1,1):
            x=.81*end-.07
            y=h*.32
            dx=h*(.10 if end==1 else -.056)
            profile([(x+dx,y,-.08,.175,.16),(x+dx,y,.04,.199,.184),(x+dx,y,.21,.172,.164),(x+dx*.9-.052,y,.49,.161,.155),(x+dx*.6-.075*end,y,.75,.193,.173),(x-.055*end,y,1.16,.26,.245),(x-.14*end,y*.85,1.48,.311,.31),(x-.2*end,y*.82,1.8,.169,.17)],hide,24)
            for a in [-1.4,-.83,-.25,.33,.91]:
                ball((x+dx+.177*cos(a),y+.169*sin(a),.055),(.046,.042,.059),hide,10)
    ball((.995,0,1.865),(.56,.485,.55),hide,32)
    ball((1.27,0,1.865),(.372,.391,.484),hide,32)
    for h in [-1,1]:
        ball((1.099,.138*h,2.204),(.309,.222,.251),hide,24)
        ball((1.4,.289*h,1.974),(.17,.108,.083),hide,20)
        ball((1.385,.203*h,1.65),(.235,.16,.191),hide,24)
    sculpt('Hide • calf' if baby else 'Hide • cow',root,.021)
    for h in [-1,1]:
        ball((1.433,h*.38,1.895),(.062,.028,.038),fold,18)
        ball((1.447,h*.4,1.901),(.035,.02,.028),ink,16)
        ball((1.459,h*.419,1.911),.007,catch,10)
        for end in (-1,1):
            for a in [-1.31,-.65,.01,.65,1.31]:
                x=.81*end-.07+h*(.10 if end==1 else -.056)
                ball((x+.192*cos(a),h*.32+.176*sin(a),.054),(.025,.044,.048),nail,12,(0,0,a))
        if not baby:
            tube([(1.46,h*.202,1.6),(1.624,h*.226,1.478),(1.779,h*.236,1.459)],[.065,.045,.002],bone,12,6)
        # lobed, furled ear
        rows=[]
        pts=[(1.255,.314,2.197),(1.07,.447,2.324),(.78,.602,2.285),(.584,.692,2.148),(.61,.739,1.939),(.677,.725,1.806),(.723,.727,1.665),(.871,.652,1.482),(.985,.567,1.468),(1.078,.548,1.675),(1.205,.486,1.83),(1.254,.426,2.022)]
        outline=smooth(pts[-1:]+pts+pts[:2],5)[5:-6]
        for i in range(13):
            f=1-i/12.01
            row=[]
            for j,p in enumerate(outline):
                v=V((1,.53,1.92)).lerp(p,f)
                v.y=h*(v.y+.104*sin(pi*f)+.025*f*sin(7*pi*j/len(outline)+2*f))
                row.append(v)
            rows.append(row)
        rings(rows,earmat,True,False)
        tube(rows[0]+rows[0][:1],.014,hide,6)
        for i in range(7):
            line=[rows[k][9+i*4]-Y*h*.002 for k in range(1,10)]
            tube(line,[.001,.003,.004,.004,.004,.003,.002,.001,.0001],fold,4)
    tube([(-1.15,0,1.823),(-1.326,-.025,1.287),(-1.374,-.108,.783),(-1.49,-.22,.486)],[.04,.024,.021,.011],hide,9,6)
    tube([(-1.42,-.177,.656),(-1.49,-.22,.486),(-1.53,-.232,.316)],[.008,.045,.005],black,9,5)
    finish('Eyes • ears • feet',root)
    pt=V((1.46,0,1.71))
    trunk=rig('Trunk',pt,root)
    path=[(1.344,0,1.96,.235),(1.525,0,1.78,.205),(1.644,-.018,1.485,.156),(1.713,-.054,1.14,.131),(1.735,-.105,.777,.108),(1.788,-.105,.452,.091),(1.94,-.15,.314,.078),(2.1,-.203,.425,.069),(2.09,-.231,.549,.061)]
    if baby:path=path[:4]+[(1.683,-.13,.816,.115),(1.58,-.19,.522,.105),(1.415,-.201,.455,.084),(1.35,-.236,.561,.072)]
    p=smooth(path,12)
    tube([q.xyz for q in p],[q.w for q in p],hide,24)
    for i,t in enumerate(p[14:-2:2]):
        tangent=(p[15+i*2]-p[13+i*2]).xyz.normalized()
        axis=tangent.cross(Y).normalized()
        tube([t.xyz+(axis*cos(a)+Y*sin(a))*t.w for a in np.linspace(-1.52,.83,15)],[.0045*sin(pi*k/14)+.0002 for k in range(15)],pick([fold,earmat]),5)
    finish('Trunk • ridges',trunk,origin=pt)
    for t,val in [(0,-.06),(6,.05),(10,.02),(13,-.09),(16,.015),(21,.08),(32,-.06)]:
        key(trunk,'rotation_euler',t,(.018,val*(-1 if baby else 1),val*.44))
elephant((-5.84,7.12,0),.794,-.42)
elephant((-4.93,6.23,.014),.416,-.38,True)
group('05   /   Chital • eastern bank')
coat=mat('Chestnut','b15b23',.08,.6,0,98)
milk=mat('Cream spots','ffe4ae',.05,.56,.06)
muzzle=mat('Sienna','62311d',0,.65)
antler=mat('Antler','774729',.12,.56,0,25)
def deer(loc,size,ang,stag=True):
    root=rig('Stag' if stag else 'Hind',loc)
    root.scale=(size,)*3
    root.rotation_euler.z=ang
    body=[(-.739,0,1.046,.058,.10),(-.577,0,1.092,.216,.306),(-.34,0,1.082,.265,.333),(.09,0,1.09,.255,.319),(.417,0,1.131,.27,.323),(.568,0,1.14,.204,.259),(.65,0,1.127,.106,.159),(.676,0,1.153,.002,.01)]
    profile(body,coat,40,6,'x')
    tube([(-.453,0,.988),(-.576,0,1.295),(-.746,0,1.585),(-.791,0,1.81)],[.195,.191,.134,.094],coat,22,6,1.14,Y)
    for h in [-1,1]:
        y=h*.135
        for f in [-1,1]:
            x=f*.51
            dx=h*(.115 if f>0 else -.088)
            tube([(x*.82,y,1.239),(x*.975,y,1.034),(x-.041*f,y,.752),(x+dx*.65+(.116 if f>0 else .012),y,.482),(x+dx+.052,y,.16),(x+dx,y,.078)],[.135,.127 if f<0 else .165,.072,.048,.031,.041],coat,16,4,1.18,Y)
    sculpt('Dappled coat',root,.012)
    # cream belly and short flashing tail
    ball((-.026,0,.882),(.536,.22,.123),milk,30)
    tube([(.52,0,1.34),(.683,0,1.269),(.762,-.01,1.118),(.781,-.022,1.027)],[.061,.071,.047,.005],milk,14,5)
    tube([(.513,0,1.359),(.694,0,1.308),(.792,-.005,1.137),(.787,-.022,1.051)],[.045,.061,.034,.003],muzzle,14,4)
    for h in [-1,1]:
        for f in [-1,1]:
            x=f*.51+h*(.115 if f>0 else -.088)
            tube([(x+.026,h*.135,.117),(x-.009,h*.135,.069),(x-.039,h*.135,.008)],[.027,.048,.051],black,12,3,1.37,Y)
    for i,q in enumerate(smooth(body,11)[5:-16]):
        if i%4:continue
        x,y,z,r,d=q
        for j in range(6):
            a=.34*j-.55+R(-.082,.082)
            ball((x+.021*(j%2),-r*cos(a),z+d*sin(a)),(R(.021,.037),.016,R(.018,.029)),milk,10,(-a,0,0))
    tube([(-.661,0,1.11),(-.78,0,1.34),(-.874,0,1.583),(-.899,0,1.722)],[.079,.052,.038,.029],milk,16,4)
    finish('White flecks • bib • hooves',root)
    pivot=V((-.776,0,1.712))
    neck=rig('Listening',pivot,root)
    profile([(-1.167,0,1.678,.05,.033),(-1.087,0,1.701,.081,.076),(-.964,0,1.771,.117,.102),(-.85,0,1.793,.154,.156),(-.745,0,1.811,.136,.144),(-.647,0,1.821,.001,.002)],coat,28,4,'x')
    ball((-1.145,0,1.698),(.052,.065,.044),black,16)
    ball((-1.059,0,1.676),(.103,.063,.031),milk,16,(0,.29,0))
    for h in [-1,1]:
        ball((-.956,h*.11,1.788),(.069,.024,.048),milk,20,(0,.24,0))
        ball((-.936,h*.126,1.812),(.046,.021,.035),muzzle,20)
        ball((-.937,h*.142,1.815),(.027,.012,.025),ink,16)
        ball((-.951,h*.153,1.821),.006,catch,8)
        tip=V((-.63,h*.317,2.055))
        ear=V((-.79,h*.069,1.862))
        leaf(ear,tip-ear,(.72,-h*.2,-.51),.079,V((0,h*.032,0)),coat,detail=14,flute=.5)
        leaf(ear-Y*.016,(tip-ear)*.876,(.72,-h*.2,-.51),.043,V((0,h*.032,0)),milk,detail=14,flute=.43)
        if stag:
            def tine(pts,r):
                tube([(x,h*y,z) for x,y,z in pts],r,antler,12,6)
            tine([(-.85,.063,1.909),(-.785,.125,2.058),(-.589,.205,2.26),(-.466,.258,2.489),(-.534,.321,2.719),(-.674,.359,2.874)],[.044,.036,.034,.027,.017,.001])
            tine([(-.767,.131,2.074),(-.865,.18,2.154),(-.973,.208,2.398)],[.032,.019,.001])
            tine([(-.484,.247,2.424),(-.327,.25,2.586),(-.287,.284,2.786)],[.026,.017,.001])
    finish('Velvet • ears • muzzle',neck,origin=pivot)
    for t,z in [(0,-.11),(8,.34),(13,-.1),(16,.45),(17,.46),(19,.12),(26,-.21),(32,-.11)]:
        key(neck,'rotation_euler',t,(0,z*.28,z))
deer((5.18,6.7,.066),.985,.315)
deer((5.83,5.45,.067),.763,.45,False)
