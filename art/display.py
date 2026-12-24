"""Fixed camera shared by the opening study and its interactive poses."""
from mathutils import Vector


def display_camera(scene):
    scene.timeline_markers.clear()
    c = scene.camera = scene.objects['Lake • Master']
    c.location = (1.36, -13.95, 3.118)
    aim = Vector((0, .02, 2.235)) - c.location
    c.rotation_euler = aim.to_track_quat('-Z', 'Y').to_euler()
    c.data.lens = 36 * aim.length / 8.92
    c.data.dof.focus_distance = aim.length
