"""Compare behaviour from a locked viewpoint at the same frame in each scene.

Run in Blender. Pass a scratch directory, the version 18 scene and the
version 24 scene, in that order. Each pair shares one encoded video clock.
"""
from pathlib import Path
import subprocess
import sys

import bpy
from mathutils import Vector


studies = {
    'blink': (1, 96, (-4.779,-1.18,1.48),(-4.803,6.38,1.509),1.231),
    'elephants': (97, 216, (-5.74,-1.28,1.52), (-5.30,6.391,1.031), 4.45),
    'chital': (217, 312, (5.64,-2.51,2.15), (5.1,5.49,1.052), 4.073),
    'peacock': (313, 384, (.42,-5.45,2.482), (.17,-.667,2.501), 1.296),
    'feathers': (613, 684, (.42,-4.36,3.56), (.43,.37,3.45), 1.24)
}
work, older, current = sys.argv[sys.argv.index('--')+1:]
work = Path(work).resolve()
destination = Path(__file__).resolve().parents[1]/'docs/media/iv/movement'
destination.mkdir(exist_ok=True, parents=True)
for study, source in [('18', older), ('24', current)]:
    bpy.ops.wm.open_mainfile(filepath=str(Path(source).resolve()))
    scene = bpy.context.scene
    scene.timeline_markers.clear()
    scene.camera = camera = scene.objects['Lake • Master']
    scene.render.use_persistent_data = True
    scene.render.resolution_x, scene.render.resolution_y = 1024, 576
    scene.render.image_settings.file_format = 'JPEG'
    scene.render.image_settings.color_depth = '8'
    scene.render.image_settings.quality = 97
    scene.cycles.samples = 6
    if sys.platform == 'darwin':
        pref = bpy.context.preferences.addons['cycles'].preferences
        pref.compute_device_type = 'METAL'
        pref.refresh_devices()
        for device in pref.devices:
            device.use = device.type == 'METAL'
    for name, (first, last, eye, aim, width) in studies.items():
        camera.location = eye
        direction = Vector(aim)-camera.location
        camera.rotation_euler = direction.to_track_quat('-Z','Y').to_euler()
        camera.data.dof.focus_distance = direction.length
        camera.data.dof.aperture_fstop = 5.2
        camera.data.lens = direction.length*36/width
        scene.frame_start = first
        scene.frame_end = last
        scene.render.filepath = str(work/study/name)
        # A finished range can be reused for the second layout or after
        # an interrupted encode. Use fresh work directories for new scenes.
        if not all((work/study/f'{name}{n:04}.jpg').is_file() for n in range(first,last+1)):
            bpy.ops.render.render(animation=True)
        if study!='24':
            continue
        base = ['ffmpeg','-v','error','-y']
        for version in ('18','24'):
            base += ['-framerate','24','-start_number',str(first),
                     '-i',str(work/version/(name+'%04d.jpg'))]
        # Two compositions keep both animals large even on narrow screens.
        for orient, layout in [('h','hstack'),('v','vstack')]:
            convert = (',scale=in_range=full:out_range=tv:in_color_matrix=bt601:'
                       'out_color_matrix=bt709,format=yuv420p')
            subprocess.run(base + ['-filter_complex',layout+convert,
                '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
                '-an','-vcodec','libx264','-crf','18','-preset','slow','-g','24','-movflags','+faststart',
                str(destination/f'{name}-{orient}.mp4')],check=True)
            poster = name + ('-mobile' if orient=='v' else '') + '.jpg'
            subprocess.run(base + ['-filter_complex',layout,'-frames:v','1',
                           '-q:v','2',str(destination/poster)],check=True)
