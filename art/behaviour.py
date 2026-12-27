"""Compare behaviour from a locked viewpoint at the same frame in each scene.

Pass a scratch folder and the scenes from studies 35 and 39.
The --reference option renders the first half for a later paired encode.
"""
from pathlib import Path
import subprocess
import sys

import bpy
from mathutils import Vector


studies = {
    'visitor': (54,94,(-1.96,-2.68,1.126),(-2.202,-1.198,.381),.396),
    'drops': (181,216,(-3.04,-1.47,.644),(-4.648,5.64,.133),.714),
    'lotus': (49,96,(-1.92,-2.95,.946),(-2.18,-1.16,.351),.94),
    'water': (169,216,(-2.89,-1.96,.65),(-4.729,5.84,.084),2.172),
    'gaze': (283,324,(6.29,2.09,1.51),(5.303,5.4,1.503),.355),
    'blink': (1,48,(-5.18,2.3,1.494),(-4.688,6.385,1.518),.31),
    'peacock': (313,384,(.36,-3.212,2.416),(.169,-.7,2.403),.452),
    'dawn': (513,584,(0,-16,3.85),(0,.15,2.13),10.42),
    'feathers': (613,684,(.42,-4.36,3.56),(.43,.37,3.45),1.24)
}
args = sys.argv[sys.argv.index('--')+1:]
versions = ('35','39')
reference = args[0] == '--reference'
if reference:
    work, older = args[1:]
    sources = (older,)
else:
    work, *sources = args
    assert len(sources) == len(versions)
work = Path(work).resolve()
destination = Path(__file__).resolve().parents[1]/'docs/media/viii/movement'
destination.mkdir(exist_ok=True, parents=True)
for study, source in zip(versions, sources):
    bpy.ops.wm.open_mainfile(filepath=str(Path(source).resolve()))
    scene = bpy.context.scene
    scene.timeline_markers.clear()
    scene.camera = camera = scene.objects['Lake • Master']
    scene.render.use_persistent_data = True
    scene.render.resolution_x, scene.render.resolution_y = 1024, 576
    scene.render.image_settings.file_format = 'JPEG'
    scene.render.image_settings.color_depth = '8'
    scene.render.image_settings.quality = 97
    if sys.platform == 'darwin':
        pref = bpy.context.preferences.addons['cycles'].preferences
        pref.compute_device_type = 'METAL'
        pref.refresh_devices()
        for device in pref.devices:
            device.use = device.type == 'METAL'
    for name, (first, last, eye, aim, width) in studies.items():
        scene.cycles.samples = 12
        camera.location = eye
        direction = Vector(aim)-camera.location
        camera.rotation_euler = direction.to_track_quat('-Z','Y').to_euler()
        camera.data.dof.focus_distance = direction.length
        camera.data.dof.aperture_fstop = {'visitor':14,'drops':13,'lotus':6.7,'water':6.95,'gaze':12,'peacock':12,'blink':15,'dawn':3.18}.get(name,5.2)
        camera.data.lens = direction.length*36/width
        scene.frame_start = first
        scene.frame_end = last
        scene.render.filepath = str(work/study/name)
        # A finished range can be reused for the second layout or after
        # an interrupted encode. Use fresh work directories for new scenes.
        if not all((work/study/f'{name}{n:04}.jpg').is_file() for n in range(first,last+1)):
            bpy.ops.render.render(animation=True)
        if study != versions[-1]:
            continue
        base = ['ffmpeg','-v','error','-y']
        for version in versions:
            base += ['-framerate','24','-start_number',str(first),
                     '-i',str(work/version/(name+'%04d.jpg'))]
        # Two compositions keep both animals large even on narrow screens.
        for orient, layout in [('h','hstack'),('v','vstack')]:
            convert = (',scale=in_range=full:out_range=tv:in_color_matrix=bt601:'
                       'out_color_matrix=bt709,format=yuv420p')
            subprocess.run(base + ['-filter_complex',layout+convert,
                '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
                '-an','-vcodec','libx264','-crf','21','-preset','veryslow','-g','24','-movflags','+faststart',
                str(destination/f'{name}-{orient}.mp4')],check=True)
            poster = name + ('-mobile' if orient=='v' else '') + '.jpg'
            # Show the moment of contact before playback in each layout.
            frame = {'visitor':76,'lotus':76,'drops':202,'water':202,
                     'blink':31,'gaze':305}.get(name,first)
            still = [str(frame) if arg == str(first) else arg for arg in base]
            subprocess.run(still + ['-filter_complex',layout,'-frames:v','1',
                           '-q:v','2',str(destination/poster)],check=True)
