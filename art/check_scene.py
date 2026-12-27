"""Preflight the packed Blender scene and every camera move before a long render."""
from math import degrees
import bpy

scene = bpy.context.scene
train = scene.objects['Train • lift from rump']
quills = list(train.children)
cuts = {m.frame: m.camera for m in scene.timeline_markers if m.camera}
assert sorted(cuts) == [1, 49, 97, 181, 217, 313, 385, 613, 685], 'Check shot times against the web player'
assert (scene.frame_start, scene.frame_end, scene.render.fps) == (1, 768, 24)
assert len(quills) == 157 and all(q.animation_data and q.type == 'MESH' for q in quills)
assert len(bpy.data.sounds) == 3 and all(s.packed_file for s in bpy.data.sounds)
for resource in ('Ocellus • pigment field','profiles.png','hide.png'):
    assert bpy.data.images[resource].packed_file, resource
for species in ('Elephant','Chital','Peafowl'):
    cups=[o for o in scene.objects if o.name.startswith(species+' • cornea')]
    assert len(cups)==(2 if species=='Peafowl' else 4)
    for cup in cups:
        assert 'Iris' in cup.data.color_attributes
        assert all(n in cup.data.shape_keys.key_blocks for n in ('Left glance','Right glance','Aperture'))
        assert not any(n.type=='TEX_IMAGE' for n in cup.active_material.node_tree.nodes)
assert not scene.objects['Far bank • reflected canopy'].visible_camera
assert len([o for o in scene.objects if o.name.startswith('Ground mist')])==3
lids=[o for o in scene.objects if ' • sliding lid' in o.name]
assert len(lids)==20
poses_lid=['Closure %d%%'%n for n in (25,50,75,100)]
for o in lids:
    assert all(key in o.data.shape_keys.key_blocks for key in poses_lid)
    assert len(o.data.vertices)>17*65  # The moist edge is part of the same rig.
assert all('Web hue' in q.data.attributes for q in quills)
assert 'Hindcrown • blue fringe' in scene.objects
drops=[o for o in scene.objects if o.name.startswith('Runoff • separation')]
assert len(drops)==20
assert len([o for o in scene.objects if o.name.startswith('Splash • expanding rim')])==8
for drop in drops:
    frame=drop['impact_frame']
    scene.frame_set(int(frame),subframe=frame-int(frame))
    target=(drop['impact_x'],drop['impact_y'],0)
    assert max(abs(i-j) for i,j in zip(drop.location,target))<.0001
scene.frame_set(768)
fly=scene.objects['Dragonfly • flight']
assert fly.parent.parent==scene.objects['Lotus • nod']
wings=[o for o in fly.children if 'wing' in o.name]
feet=[o for o in fly.children if 'foot' in o.name]
assert len(wings)==4 and len(feet)==6
assert all(w.animation_data and w.cycles.motion_steps>=3 for w in wings)
landing=[]
flight=[]
glances=[]
for name in ('Hide • calf','Dappled coat.001'):
    assert 'Flex knee' in scene.objects[name].data.shape_keys.key_blocks
for obj in quills:
    for name in ('Shaft flex', 'Vane flutter', 'Elastic return'):
        assert name in obj.data.shape_keys.key_blocks
assert not any(obj.name.startswith('Neck • guard coat') for obj in scene.objects)
doe = scene.objects['Dappled coat.001']
spine = doe.modifiers['Volume through the turn'].object
assert spine.type == 'ARMATURE'
assert doe.modifiers['Volume through the turn'].use_deform_preserve_volume
assert scene.objects['Directional guard hairs.001'].modifiers['Volume through the turn'].object == spine
assert all(name in doe.vertex_groups for name in ('Withers','Chest','Atlas'))
atlas = spine.pose.bones['Atlas']
hinge = scene.objects['Cervical hinge.001']
chin = scene.objects['Listening.001']
assert atlas.constraints[0].target == chin
assert spine.pose.bones['Withers'].constraints[0].target == hinge
calf = scene.objects['Hide • calf'].data.shape_keys.key_blocks
assert 'Take weight' in calf and 'Advance scapula' in calf
muzzle = scene.objects['Chital • cheeks, poll and muzzle.001'].data.shape_keys.key_blocks
assert not any(o.name.startswith('Chital • working jaw') for o in scene.objects)
assert all(name in muzzle for name in ('Lower mandible','Grinding stroke','Masseter','Swallow'))
waves = scene.objects['Lake • wave field'].data.shape_keys.key_blocks
wake = [key for key in waves if key.name.startswith('Wake •')]
assert len(wake)>32
flower = scene.objects['Lotus • nod']
chew, water, stalk = [], [], []
flexion, tremor = [], []

poses = {}
motion = {}
original = scene.frame_current
try:
    for frame in range(1, scene.frame_end + 1):
        scene.frame_set(frame)
        keys=scene.objects['Peafowl • cornea'].data.shape_keys.key_blocks
        glances.append(keys['Right glance'].value-keys['Left glance'].value)
        if 49 <= frame < 97:
            stalk.append(flower.rotation_euler.x)
            if 70<=frame<=84:
                landing.append(fly.location.length)
                assert all(leg.rotation_euler.to_matrix().to_quaternion().angle<.001 for leg in feet)
            if 50<=frame<=62:
                flight.append(wings[0].rotation_euler.x)
            if frame==76:
                assert .99<=fly.scale.z<=1.01
                assert (fly.matrix_world.translation-flower.matrix_world.translation).length<.4
        if 181 <= frame < 217:
            water.append(max(key.value for key in wake))
        if 271 <= frame < 313:
            chew.append([muzzle[key].value for key in ('Lower mandible','Grinding stroke','Masseter')])
        if frame in (225, 282):
            flexion.append(hinge.rotation_euler.y)
        # The poll must follow all three axes of the face, even mid-turn.
        attached = spine.matrix_world @ atlas.matrix
        assert (attached.translation-chin.matrix_world.translation).length < .0001, frame
        assert abs(attached.to_quaternion().dot(chin.matrix_world.to_quaternion())) > .99999, frame
        if frame == 122:
            assert calf['Take weight'].value > .61
        if 613 <= frame < 685:
            angles = [q.data.shape_keys.key_blocks['Vane flutter'].value for q in quills]
            tremor.append(max(angles)-min(angles))
        if frame in (27, 29, 31, 33, 36):
            for lid in ('Elephant • sliding lid', 'Elephant • sliding lid.001',
                        'Elephant • sliding lid.002', 'Elephant • sliding lid.003'):
                keys = scene.objects[lid].data.shape_keys.key_blocks
                travel=sum((n+1)*keys[name].value*.25 for n,name in enumerate(poses_lid))
                assert abs(travel-{27:0,29:.382,31:1,33:.614,36:0}[frame])<.001
        if frame in cuts:
            camera = cuts[frame]
            peak = motion[camera.name] = [0, 0, 0]
        assert scene.camera == camera, f'Unexpected cut at {frame}'
        position = camera.matrix_world.translation.copy()
        rotation = camera.matrix_world.to_quaternion()
        lens = camera.data.lens
        if frame not in cuts:
            # Large one-frame jumps can reveal mismatched key tangents or a flipped aim.
            steps = [(position-last_position).length,
                     degrees(rotation.rotation_difference(last_rotation).angle),
                     abs(lens-last_lens)]
            peak[:] = map(max, peak, steps)
            assert steps[0] < .2 and steps[1] < 2 and steps[2] < 1.5, (frame, steps)
        last_position, last_rotation, last_lens = position, rotation, lens
        if frame in (385, 433, 481, 529, 577, 601, 768):
            angles = [degrees(q.rotation_euler.y) for q in quills]
            poses[frame] = (degrees(train.rotation_euler.x), max(angles)-min(angles))
finally:
    scene.frame_set(original)

assert max(landing)<.001 and max(flight)-min(flight)>1.4
print('Verified all 20 water impacts, six feet on the seed cup and wing motion')
assert max(glances)>.9 and min(glances)<-.9
assert max(stalk)-min(stalk)>.018
assert max(water)>.9 and min(water)>.01
assert max(c[0] for c in chew[:10])<.06
assert all(max(track)-min(track)>.6 for track in zip(*chew))
print('Verified a feeding pause, grinding stroke, lotus sway and traveling wakes')
assert flexion[0]<-1.8 and flexion[1]>-.27, flexion
assert max(tremor)>1 and min(tremor)<.05, (max(tremor),min(tremor))
print('Skull attachment and quill response verified',flexion,max(tremor))
assert poses[385][0] < -90 and poses[385][1] < 10
assert abs(poses[601][0]) < 2 and poses[601][1] > 180
assert abs(poses[768][0]) < 2 and poses[768][1] > 180
samples = [span for _, span in list(poses.values())[:-1]]
assert samples == sorted(samples), 'Train reversed during the lift'
for name, (distance, turn, zoom) in motion.items():
    print(f'{name}   max per frame   {distance:.3f} m   {turn:.2f}°   {zoom:.2f} mm')
for frame, (tilt, span) in poses.items():
    print(f'Frame {frame}   tilt {tilt:.1f}°   quill range {span:.1f}°')
print('Passed all 768 frames')
