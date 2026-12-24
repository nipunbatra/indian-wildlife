"""Render the physical camera arc and four individual studies from the final scene."""
import bpy,sys,math
from mathutils import Vector
from pathlib import Path
s=bpy.context.scene
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
out.mkdir(parents=True,exist_ok=True)
s.render.use_persistent_data=True
s.render.image_settings.file_format='WEBP'
s.render.image_settings.quality=91
s.render.image_settings.color_depth='8'
s.cycles.denoising_use_gpu=True
p=bpy.context.preferences.addons["cycles"].preferences
if sys.platform=="darwin":
    p.compute_device_type="METAL";p.refresh_devices()
    for d in p.devices:d.use=d.type=="METAL"
s.cycles.samples=16
def write(name,width):
    s.render.resolution_x=width
    s.render.resolution_y=width*9//16
    s.render.filepath=str(out/name)
    bpy.ops.render.render(write_still=True)
for name,frame in [('lotus',67),('elephants',148),('chital',271),('crown',359)]:
    s.frame_set(frame)
    write(name,3840)
s.timeline_markers.clear()
s.camera=s.objects['Lake • Master']
s.frame_set(768)
s.cycles.samples=8
s.camera.data.lens*=9.8/9.94
s.render.image_settings.quality=86
for i in range(-9,10):
    t=math.radians(i)
    c=s.camera
    c.location=(16*math.sin(t),-16*math.cos(t),3.85)
    c.rotation_euler=(Vector((0,.15,2.13))-c.location).to_track_quat('-Z','Y').to_euler()
    if i:write(str(i),1920)

# An unmoving camera makes the raising and opening actions easy to study.
c.location=(1.36,-13.95,3.118)
target=Vector((0,.02,2.235))
c.rotation_euler=(target-c.location).to_track_quat('-Z','Y').to_euler()
c.data.lens=36*(target-c.location).length/8.92
c.data.dof.focus_distance=(target-c.location).length
out=out.parent/'fan'
out.mkdir(exist_ok=True)
s.cycles.samples=6
s.render.image_settings.quality=78
for step in range(49):
    s.frame_set(385+round(step*4.5))
    write(f'{step:02d}',1344)
