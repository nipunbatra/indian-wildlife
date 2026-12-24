# Seven camera moves in one continuous 32-second timeline.
C=S.collection.children[0]
master=S.camera
light('Elephants • skylight',(-4.65,3.0,4.3),(-5.8,7,1),301,'fff0dc',5.5)
light('Elephants • rim',(-6.8,8.4,3.54),(-5.8,7,1),271,'ffcd84',2.4)
light('Chital • fill',(4.41,3.19,3.42),(5.3,6.2,1.1),118,'fff2e1',4)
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
    (0,(-4.89,-1.19,1.47),(-4.864,6.387,1.553),1.228),
    (1.29,(-4.84,-1.18,1.474),(-4.822,6.382,1.546),1.205),
    (2.73,(-4.776,-1.168,1.48),(-4.77,6.376,1.506),1.19),
    (4,(-4.719,-1.157,1.489),(-4.71,6.373,1.483),1.174)],3.97)
rail('II • Drinking',[
    (4,(-4.88,-7.66,1.13),(-5.354,6.54,1.012),4.391),
    (5.58,(-4.82,-7.65,1.142),(-5.261,6.321,.988),4.22),
    (6.35,(-4.80,-7.63,1.167),(-5.201,6.263,.97),4.19),
    (7.73,(-4.77,-7.609,1.182),(-5.087,6.186,1.003),4.205),
    (9,(-4.73,-7.59,1.20),(-5.06,6.156,.998),4.216)],2.23)
# The doe comes up fast. The lens follows her with a short delay. Track
# the distance to the eye, even during the tilt through the grass.
rail('III • Alert',[
    (9,(5.043,-3.39,1.06),(5.28,5.428,.622),1.766),
    (10.26,(5.003,-3.38,1.075),(5.19,5.394,.634),1.717),
    (10.56,(4.989,-3.38,1.079),(5.094,5.374,.728),1.644),
    (10.94,(4.967,-3.37,1.089),(5.064,5.383,1.266),1.605),
    (11.51,(4.941,-3.36,1.104),(5.27,5.391,1.493),1.538),
    (12.34,(4.902,-3.35,1.121),(5.298,5.392,1.509),1.486),
    (13,(4.87,-3.34,1.127),(5.31,5.388,1.518),1.441)],2.045)
rail('IV • Listening',[
    (13,(-.41,-5.62,2.318),(.178,-.665,2.501),1.309),
    (13.69,(-.326,-5.596,2.33),(.21,-.665,2.524),1.278),
    (14.64,(-.194,-5.568,2.347),(.264,-.691,2.529),1.275),
    (16,(-.015,-5.536,2.39),(.253,-.705,2.473),1.198)],4.51)
rail('V • The opening',[
    (16,(4.529,-6.42,1.753),(.181,.52,1.674),5.44),
    (17.17,(4.039,-7.58,1.848),(.154,.46,1.83),6.245),
    (18.91,(2.8,-10.12,2.177),(.125,.267,2.186),7.987),
    (20.64,(1.03,-12.37,2.484),(.062,.255,2.341),8.924),
    (22.95,(-.38,-14.276,2.887),(.012,.18,2.363),9.856),
    (25.5,(-.936,-15.721,3.153),(.013,.123,2.288),10.32)],2.95)
S.timeline_markers.new('Full spread',frame=601)
rail('VI • Rattle',[
    (25.5,(.197,-3.85,3.326),(.612,.328,3.376),1.248),
    (26.88,(.338,-3.842,3.434),(.546,.373,3.451),1.105),
    (28.5,(.49,-3.807,3.548),(.419,.408,3.535),1.064)],4.86)
rail('VII • The pool',[
    (28.5,(-.057,-16.358,3.469),(-.094,.173,2.215),10.622),
    (30.29,(-.044,-16.43,3.528),(-.06,.174,2.219),10.658),
    (32,(0,-16.517,3.616),(0,.178,2.229),10.736)],3.54)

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
