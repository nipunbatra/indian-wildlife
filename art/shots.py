# Five camera moves in one continuous 32-second timeline.
C=S.collection.children[0]
master=S.camera
light('Elephants • skylight',(-4.65,3.0,4.3),(-5.8,7,1),343,'ffe0bb',3.5)
light('Elephants • rim',(-6.8,8.4,3.54),(-5.8,7,1),342,'ffae50',2)
light('Chital • fill',(4.41,3.19,3.42),(5.3,6.2,1.1),125,'ffe0b6',2.5)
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
    S.timeline_markers.new(label,frame=path[0][0]*24+1).camera=camera
    return camera

# The first two moves track right, then the view across the water reverses.
rail('I • Lotus',[
    (0,(-3.41,-4.71,1.63),(-2.34,-1.16,.307),2.19),
    (1.9,(-2.65,-4.34,1.18),(-2.206,-1.16,.365),1.73),
    (4,(-1.91,-3.69,.823),(-2.086,-1.2,.365),1.38)],2.26)
rail('II • Shallows',[
    (4,(-7.73,-2.96,1.92),(-5.59,6.81,1.026),5.29),
    (6.5,(-5.89,-2.09,1.52),(-5.412,6.53,.982),4.56),
    (9,(-4.09,-1.13,1.37),(-4.99,6.27,.878),3.49)],2.3)
rail('III • Chital',[
    (9,(6.74,-3.2,1.74),(5.15,6.19,1.43),6.17),
    (11.2,(5.56,-2.63,1.93),(5.12,6.3,1.48),5.97),
    (13,(4.13,-2.36,2.14),(5.02,6.47,1.462),5.84)],2.3)
rail('IV • Crown',[
    (13,(-1.32,-4.41,2.36),(.056,-.546,2.446),1.56),
    (14.65,(-.23,-4.625,2.556),(.09,-.562,2.416),1.72),
    (16,(.81,-4.87,2.72),(.151,-.545,2.287),2.23)],2.35)
rail('V • The opening',[
    (16,(3.18,-5.93,2.04),(.164,.53,1.655),5.41),
    (17,(2.95,-6.96,2.158),(.147,.41,1.734),5.84),
    (18.8,(2.02,-9.523,2.47),(.09,.3,2.127),7.81),
    (20.5,(1.02,-11.63,2.73),(.04,.231,2.33),8.6),
    (23,(-.202,-13.68,3.25),(.005,.139,2.255),9.66),
    (25,(-.596,-14.48,3.638),(0,.134,2.227),10.04),
    (27,(-.653,-14.76,3.81),(-.022,.144,2.231),10.17),
    (30,(-.42,-15.68,3.966),(-.026,.15,2.131),9.97),
    (32,(0,-16,3.85),(0,.15,2.13),9.94)],3.4)
S.timeline_markers.new('Full spread',frame=601)

score=Path(__file__).resolve().parents[1]/'docs/media/first-light.mp3'
if score.exists():
    audio=S.sequence_editor_create().strips.new_sound('First Light • original score',str(score),1,1)
    bpy.ops.file.pack_all()
    audio.sound.filepath='//first-light.mp3'
S.frame_set(768)
S.camera=master

second=score.with_name('ripples.mp3')
if second.exists():
    audio.mute=True
    cue=S.sequence_editor.strips.new_sound('Ripples • original score',str(second),2,1)
    bpy.ops.file.pack_all()
    cue.sound.filepath='//ripples.mp3'
