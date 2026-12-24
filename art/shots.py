# Five camera moves in one continuous 32-second timeline.
C=S.collection.children[0]
master=S.camera
light('Elephants • skylight',(-4.65,3.0,4.3),(-5.8,7,1),343,'ffe0bb',3.5)
light('Elephants • rim',(-6.8,8.4,3.54),(-5.8,7,1),342,'ffae50',2)
light('Chital • fill',(4.41,3.19,3.42),(5.3,6.2,1.1),125,'ffe0b6',2.5)
def shot(label,start,end,pairs,width,stop):
    o=add_camera(label,pairs[0][0],pairs[0][1],width,stop)
    for t,(p,q) in zip([start,end],pairs):
        v=V(q)-V(p)
        key(o,'location',t,p)
        key(o,'rotation_euler',t,v.to_track_quat('-Z','Y').to_euler())
        key(o.data.dof,'focus_distance',t,v.length)
    S.timeline_markers.new(label,frame=start*24+1).camera=o
    return o
shot('I • Lotus',0,5,[((-2.83,-4.55,1.23),(-2.24,-1.18,.337)),((-2.24,-4.29,1.04),(-2.09,-1.17,.341))],1.76,1.6)
shot('II • Shallows',5,11,[((-6.74,-3.12,2.12),(-5.56,6.7,.939)),((-5.62,-2.46,1.9),(-5.34,6.67,.877))],4.84,2.7)
shot('III • Chital',11,16,[((5.98,-4.74,2.21),(5.35,6.1,1.404)),((5.03,-3.83,2.31),(5.19,6.19,1.371))],6.88,3.4)
shot('IV • Crown',16,22,[((-1.33,-5.15,2.83),(.05,-.51,2.384)),((.29,-5.86,2.53),(.155,-.46,2.32))],2.39,2.36)
shot('V • Display',22,32,[((-.68,-14.21,3.24),(-.031,0,2.205)),((0,-16,3.85),(0,.15,2.13))],8.72,4.5)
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
