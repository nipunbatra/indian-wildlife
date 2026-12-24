"""Run after opening the .blend file. Arguments: file stem, width, samples, camera, frame start, frame end."""
import bpy,sys,os
s=bpy.context.scene
a=sys.argv[sys.argv.index('--')+1:]
p=bpy.context.preferences.addons['cycles'].preferences
for typ in ['METAL','OPTIX','HIP','CUDA','ONEAPI']:
    try:
        p.compute_device_type=typ
        p.refresh_devices()
        if any(d.type==typ for d in p.devices):
            for d in p.devices:d.use=d.type==typ
            s.cycles.device='GPU'
            break
    except TypeError:pass
else:s.cycles.device='CPU'
s.render.filepath=os.path.abspath(a[0])
w=int(a[1]);s.render.resolution_x=w;s.render.resolution_y=round(w*9/16)
s.cycles.samples=int(a[2])
s.cycles.denoising_use_gpu=True
if len(a)>3 and a[3]=='Display':
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
    from display import display_camera
    display_camera(s)
elif len(a)>3 and a[3]!='-':
    s.timeline_markers.clear()
    s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(a[3]))
s.render.image_settings.color_depth='8' if w<5000 else '16'
if len(a)>4:s.frame_set(int(a[4]))
if len(a)>5:
    s.render.use_persistent_data=True
    s.render.image_settings.file_format='JPEG'
    s.render.image_settings.quality=98
    s.frame_start=int(a[4]);s.frame_end=int(a[5])
    s.frame_step=int(a[6]) if len(a)>6 else 1
    bpy.ops.render.render(animation=True)
else:bpy.ops.render.render(write_still=True)
