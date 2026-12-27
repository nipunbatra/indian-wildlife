# Nine camera moves in one continuous 32-second timeline.
C=S.collection.children[0]
master=S.camera
light('Elephants • skylight',(-4.65,3.0,4.3),(-5.8,7,1),214,'ffe6c3',4.7)
light('Elephants • rim',(-6.8,8.4,3.54),(-5.8,7,1),456,'ffcd90',2.7)
light('Chital • catchlight',(4.59,3.71,2.54),(5.18,5.4,1.39),11,'ffecd8',.325)
light('Chital • fill',(4.41,3.19,3.42),(5.3,6.2,1.1),86,'ffeacc',3.48)
light('Chital • morning rim',(6.36,6.86,3.58),(5.32,5.37,1.511),221,'ffe0ac',2.03)
light('Crown • edge',(-1.7,.62,4.286),(.11,-.67,2.38),158,'ffdfb2',1.818)
def rail(label,path,stop):
    # Key aim and focus at each station. Interpolate in continuous Euler space
    # so a camera crossing the symmetry axis never flips.
    _,p,q,width=path[0]
    camera=add_camera(label,p,q,width,stop)
    previous=None
    for t,p,q,width in path:
        v=V(q)-V(p)
        rot=v.to_track_quat('-Z','Y').to_euler()
        if previous is not None:rot.make_compatible(previous)
        previous=rot
        key(camera,'location',t,p)
        key(camera,'rotation_euler',t,rot)
        key(camera.data,'lens',t,36*v.length/width)
        key(camera.data.dof,'focus_distance',t,v.length)
    S.timeline_markers.new(label,frame=round(path[0][0]*24)+1).camera=camera
    return camera

# Keep the optical centre close to water or eye level. Most of the movement
# comes from the animals. A short insert after the reveal shows the shiver.
# Start on the eye. The first blink comes before the cut to the calf.
rail('I • First blink',[
    (0,(-4.961,-1.204,1.386),(-4.761,6.39,1.532),.776),
    (.96,(-4.955,-1.201,1.388),(-4.753,6.385,1.526),.766),
    (1.49,(-4.949,-1.195,1.387),(-4.751,6.382,1.52),.762),
    (2.72,(-4.929,-1.186,1.392),(-4.725,6.371,1.502),.755),
    (4,(-4.901,-1.177,1.397),(-4.702,6.368,1.492),.751)],3.51)
rail('II • Lotus',[
    (2,(-1.976,-2.981,1.021),(-2.175,-1.184,.353),.901),
    (2.41,(-1.969,-2.886,1.018),(-2.175,-1.198,.372),.811),
    (2.932,(-1.961,-2.704,.991),(-2.19,-1.196,.366),.702),
    (3.614,(-1.949,-2.61,.964),(-2.216,-1.19,.361),.661),
    (4.035,(-1.946,-2.59,.961),(-2.246,-1.18,.384),.656)],6.86)
rail('III • Drinking',[
    (4,(-5.022,-7.75,.901),(-5.399,6.419,.892),4.26),
    (4.63,(-5.012,-7.746,.91),(-5.363,6.225,.861),4.179),
    (5.41,(-4.998,-7.735,.918),(-5.306,5.991,.857),4.11),
    (6.23,(-4.968,-7.724,.929),(-5.24,6.255,.924),4.177),
    (7.69,(-4.902,-7.704,.94),(-5.052,6.46,1.021),4.342),
    (9,(-4.841,-7.7,.946),(-5.038,6.408,1.034),4.32)],2.85)
# A grazing doe gathers herself before she straightens. Leave a little room
# for the shoulder, then follow her eye from just below the line of sight.
rail('IV • Surface',[
    (7.5,(-3.07,-1.472,.638),(-4.761,5.711,.099),1.289),
    (8.22,(-3.046,-1.46,.644),(-4.655,5.61,.123),1.168),
    (9,(-3.013,-1.45,.652),(-4.592,5.505,.146),1.071)],10.8)
rail('V • Alert',[
    (9,(2.478,-2.72,.911),(5.268,5.357,.58),1.856),
    (10.26,(2.503,-2.709,.914),(5.221,5.383,.63),1.76),
    (10.58,(2.514,-2.696,.92),(5.082,5.366,.811),1.715),
    (10.77,(2.52,-2.688,.931),(5.068,5.372,1.077),1.672),
    (11.107,(2.532,-2.675,.952),(5.184,5.394,1.398),1.596),
    (11.55,(2.552,-2.659,.963),(5.278,5.391,1.495),1.495),
    (12.35,(2.584,-2.633,.974),(5.231,5.399,1.509),1.363),
    (13,(2.623,-2.61,.981),(5.225,5.404,1.511),1.314)],2.986)
rail('VI • Listening',[
    (13,(-.066,-5.66,2.347),(.156,-.666,2.397),.862),
    (13.49,(-.031,-5.642,2.343),(.174,-.672,2.422),.882),
    (13.962,(.01,-5.629,2.351),(.252,-.692,2.426),.924),
    (14.683,(.088,-5.603,2.355),(.269,-.723,2.467),.986),
    (15.14,(.141,-5.593,2.357),(.235,-.738,2.481),1.034),
    (16,(.228,-5.585,2.363),(.209,-.707,2.482),1.111)],3.918)
rail('VII • The opening',[
    (16,(4.529,-6.42,1.753),(.181,.52,1.674),5.44),
    (17.17,(4.039,-7.58,1.848),(.154,.46,1.83),6.245),
    (18.91,(2.8,-10.12,2.177),(.125,.267,2.186),7.987),
    (20.64,(1.03,-12.37,2.484),(.062,.255,2.341),8.924),
    (22.95,(-.38,-14.276,2.887),(.012,.18,2.363),9.856),
    (25.5,(-.936,-15.721,3.153),(.013,.123,2.288),10.32)],2.95)
S.timeline_markers.new('Full spread',frame=601)
# Stay over the eye of one feather while the fibres along its edges stir.
rail('VIII • Rattle',[
    (25.5,(.558,-3.869,3.261),(.323,.301,3.454),.937),
    (26.26,(.571,-3.864,3.27),(.304,.307,3.469),.912),
    (27.38,(.595,-3.853,3.286),(.275,.301,3.484),.886),
    (28.5,(.627,-3.846,3.32),(.239,.319,3.496),.878)],2.33)
rail('IX • The pool',[
    (28.5,(-.11,-16.296,3.079),(-.081,.171,2.16),10.249),
    (30.29,(-.083,-16.393,3.135),(-.051,.168,2.137),10.401),
    (32,(-.041,-16.491,3.194),(.009,.175,2.13),10.54)],2.971)

# A longer exposure over the train smooths the fastest changes in the
# fine fringe. Return to the shorter shutter for the final wide shot.
for frame,shutter in [(1,.569),(173,.569),(181,.317),(216,.317),(227,.569),(598,.569),(613,.774),(683,.774),(696,.569)]:
    S.render.motion_blur_shutter=shutter
    S.render.keyframe_insert(data_path='motion_blur_shutter',frame=frame)

# Keep the former Ripples cue available, muted. The other two strips
# reproduce the field mix. Mute channel one to isolate pond ambience.
media=Path(__file__).resolve().parents[1]/'docs/media'
strips=S.sequence_editor_create().strips
sounds=[]
for i,(name,path,volume) in enumerate([('Still water',media/'first-light.mp3',.32),
        ('Dawn • water and birds',media/'iii/marsh.mp3',1.),('Ripples',media/'ripples.mp3',1.)],1):
    sound=strips.new_sound(name,str(path),i,1)
    sound.volume=volume
    sound.mute=i==3
    sounds.append(sound.sound)
bpy.ops.file.pack_all()
for sound in sounds:sound.filepath='//'+Path(sound.filepath).name
S.frame_set(768)
S.camera=master
