"""Matched camera plates. Pass the first study number followed by scene files in order."""
from pathlib import Path
import sys
import bpy
from mathutils import Vector

root = Path(__file__).resolve().parents[1] / 'docs/media/details'
root.mkdir(parents=True, exist_ok=True)
eyes = {
    'chital-eye': (288, (6.29,2.09,1.51), (5.282,5.396,1.493), .22, 16),
    'elephants-eye': (23, (-5.18,2.3,1.494), (-4.688,6.385,1.518), .253, 17),
    'peacock-eye': (345, (.36,-3.212,2.416), (.212,-.704,2.426), .213, 16),
}
inserts = {
    'jaw': (301, (6.87,1.04,1.362), (5.243,5.41,1.407), .61, 7.8),
    'lotus': (74, (-1.92,-2.95,.946), (-2.18,-1.16,.351), .94, 6.7),
    'water': (184, (-2.89,-1.96,.65), (-4.729,5.84,.084), 2.172, 6.95),
}
macros = {
    'visitor': (76, (-1.96,-2.68,1.126), (-2.202,-1.198,.381), .317, 14),
    'drops': (202, (-3.04,-1.47,.644), (-4.648,5.64,.133), .714, 13),
}
inserts.update(eyes)
inserts.update(macros)
studies = [(name,*data[1:4]) for name,data in inserts.items()] + [
    ('peacock', (.66,-5.72,2.525), (.076,-.562,2.387), 2.07),
    ('elephants', (-5.74,-1.28,1.52), (-5.36,6.391,.987), 3.953),
    ('chital', (5.64,-2.51,2.15), (5.048,6.161,1.439), 5.599),
    ('feathers', (.42,-4.36,3.56), (.43,.37,3.45), 1.24),
    ('peacock-face', (.26,-4.0,2.454),(.181,-.664,2.397),.816),
    ('elephants-face', (-4.779,-1.18,1.48),(-4.803,6.38,1.509),1.231),
    ('chital-face', (4.91,-3.36,1.121),(5.309,5.387,1.502),1.235),
    ('chital-shoulder',(5.19,-2.75,1.293),(5.429,5.48,1.118),1.679),
    ('elephants-shoulder',(-5.45,-1.21,1.15),(-5.215,5.85,.592),1.528)
]
args=sys.argv[sys.argv.index('--')+1:]
missing=args[0]=='--missing'
start, *paths=args[1:] if missing else args
for rev, path in enumerate(paths, start=int(start)):
    bpy.ops.wm.open_mainfile(filepath=str(Path(path).resolve()))
    s = bpy.context.scene
    s.timeline_markers.clear()
    default_frame=477 if rev == 11 else 768
    s.camera = s.objects['Lake • Master']
    c = s.camera
    c.data.dof.aperture_fstop = 3.8
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = 2240, 1260
    s.render.image_settings.file_format = 'WEBP'
    s.render.image_settings.quality = 92
    s.render.image_settings.color_depth = '8'
    s.cycles.denoising_use_gpu = True
    s.cycles.samples = 16
    if sys.platform == 'darwin':
        p = bpy.context.preferences.addons['cycles'].preferences
        p.compute_device_type = 'METAL'
        p.refresh_devices()
        for d in p.devices:
            d.use = d.type == 'METAL'
    for name, position, target, width in studies:
        if (rev < 35 and name in macros) or (missing and (root / f'{rev:02d}-{name}.webp').is_file()):
            continue
        if (rev<33 and name in eyes) or (rev==33 and name not in eyes):
            continue
        if (rev<30 and name in inserts) or (rev==30 and name not in inserts):
            continue
        if name.endswith('-shoulder') and rev<24:
            continue
        if rev==24 and not name.endswith('-shoulder'):
            continue
        if name == 'feathers' and rev < 12:
            continue
        if name.endswith('-face') and rev<18:
            continue
        if rev == 18 and not name.endswith('-face'):
            continue
        if rev == 12 and name != 'feathers':
            continue
        # Freeze both shoulders at the exact instant of transfer.
        s.render.use_motion_blur=not name.endswith('-shoulder')
        s.frame_set({'peacock-face':345,'elephants-face':42,'chital-face':281,'chital-shoulder':265,'elephants-shoulder':114}.get(name,default_frame))
        c.data.dof.aperture_fstop = 6 if name == 'feathers' or name.endswith('-face') else 3.8
        if name in inserts:
            s.frame_set(inserts[name][0])
            c.data.dof.aperture_fstop = inserts[name][4]
        c.location = position
        focus = Vector(target) - c.location
        c.rotation_euler = focus.to_track_quat('-Z','Y').to_euler()
        c.data.dof.focus_distance = focus.length
        c.data.lens = 36 * focus.length / width
        s.render.filepath = str(root / f'{rev:02d}-{name}.webp')
        bpy.ops.render.render(write_still=True)
