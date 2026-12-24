# Seven camera moves in one continuous 32-second timeline.
C=S.collection.children[0]
master=S.camera
light('Elephants • skylight',(-4.65,3.0,4.3),(-5.8,7,1),236,'ffe7c6',5.5)
light('Elephants • rim',(-6.8,8.4,3.54),(-5.8,7,1),271,'ffcd84',2.4)
light('Chital • fill',(4.41,3.19,3.42),(5.3,6.2,1.1),95,'ffebcf',4)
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
rail('I • Waterline',[
    (0,(-3.13,-6.48,.738),(-2.344,-1.141,.304),1.392),
    (2,(-2.94,-6.37,.707),(-2.245,-1.182,.341),1.365),
    (4,(-2.75,-6.21,.676),(-2.167,-1.196,.367),1.323)],2.78)
rail('II • Drinking',[
    (4,(-4.46,-6.98,1.393),(-5.47,6.8,1.013),4.535),
    (5.88,(-4.38,-6.91,1.386),(-5.44,6.54,1.006),4.327),
    (7.24,(-4.32,-6.83,1.366),(-5.276,6.242,.975),4.192),
    (9,(-4.21,-6.73,1.34),(-5.232,6.184,.981),4.127)],1.64)
rail('III • Alarm',[
    (9,(4.994,-8.39,1.127),(5.296,5.92,1.368),5.93),
    (10.49,(4.935,-8.27,1.144),(5.286,6.001,1.388),5.93),
    (11.67,(4.863,-8.18,1.181),(5.267,6.16,1.447),5.838),
    (13,(4.757,-8.09,1.21),(5.252,6.245,1.454),5.79)],1.25)
rail('IV • Listening',[
    (13,(-.813,-5.47,2.368),(.14,-.68,2.452),1.444),
    (13.69,(-.695,-5.42,2.383),(.151,-.693,2.46),1.4),
    (14.64,(-.517,-5.344,2.417),(.202,-.735,2.479),1.368),
    (16,(-.263,-5.262,2.441),(.225,-.68,2.432),1.409)],3.4)
rail('V • The opening',[
    (16,(4.529,-6.42,1.753),(.181,.52,1.674),5.44),
    (17.17,(4.039,-7.58,1.848),(.154,.46,1.83),6.245),
    (18.91,(2.8,-10.12,2.177),(.125,.267,2.186),7.987),
    (20.64,(1.03,-12.37,2.484),(.062,.255,2.341),8.924),
    (22.95,(-.38,-14.276,2.887),(.012,.18,2.363),9.856),
    (25.5,(-.936,-15.721,3.153),(.013,.123,2.288),10.32)],2.95)
S.timeline_markers.new('Full spread',frame=601)
rail('VI • Rattle',[
    (25.5,(.197,-3.85,3.326),(.612,.328,3.376),1.15),
    (26.88,(.338,-3.842,3.434),(.546,.373,3.451),1.105),
    (28.5,(.49,-3.807,3.548),(.419,.408,3.535),1.064)],2.265)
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
