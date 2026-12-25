"""Continuous pelt from the withers to the jaw, bound in mid flexion."""
rest_pitch=-.91
withers=V((-.505,0,1.132))
poll=V((-.776,0,1.712))
rest=Matrix.Rotation(rest_pitch,3,'Y')

def bind_point(p):
    return withers+rest@(V(p)-withers)

def upright(x,y,z):
    # Rotate back to the modelling frame to share the facial colour chart.
    u=x-withers.x
    v=z-withers.z
    return (withers.x+cos(rest_pitch)*u-sin(rest_pitch)*v,y,
            withers.z+sin(rest_pitch)*u+cos(rest_pitch)*v)

def add_scruff():
    path=[(-.402,0,1.068),(-.53,0,1.203),(-.603,0,1.357),
          (-.687,0,1.54),(-.754,0,1.681),(-.79,0,1.792)]
    tube([bind_point(p) for p in path],[.15,.193,.161,.121,.126,.097],coat,48,8,.96,Y)
    # Sculpt the rear cheek, angle of the mandible and throat together.
    # The forward end tucks into the independently deformable muzzle.
    sections=[(-.982,1.705,1.744,.039),(-.923,1.656,1.832,.115),
              (-.877,1.646,1.879,.143),(-.836,1.645,1.894,.146),
              (-.783,1.647,1.9,.141),(-.717,1.692,1.899,.105),
              (-.664,1.751,1.865,.053),(-.651,1.801,1.822,.007)]
    rows=[]
    for x,low,high,w in smooth(sections,10):
        rows.append([bind_point((x,w*cos(a),.5*(low+high+(high-low)*sin(a))))
                     for a in np.linspace(0,2*pi,60,endpoint=False)])
    rings(rows,coat)
    for h in (-1,1):
        tube([(-.328,.086*h,1.341),(-.521,.125*h,1.191),
              (-.574,.125*h,1.055),(-.509,.131*h,.868)],
             [.071,.119,.094,.065],coat,18,5,.86,Y)

def cervical_skin(root,throat,neck,parts):
    # A pair of world-space constraints preserves the skull's pitch, yaw
    # and roll as well as the motion of the joint carrying the muzzle.
    bones=bpy.data.armatures.new('Chital • spine')
    spine=bpy.data.objects.new('Chital • pelt rig',bones)
    C.objects.link(spine)
    spine.parent=root
    bpy.context.view_layer.objects.active=spine
    spine.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    for name,p in [('Chest',withers),('Withers',withers),('Atlas',bind_point(poll))]:
        bone=bones.edit_bones.new(name)
        bone.head=p
        bone.tail=p+.11*Y
        bone.roll=rest_pitch
    bpy.ops.object.mode_set(mode='OBJECT')
    for name,target in [('Withers',throat),('Atlas',neck)]:
        con=spine.pose.bones[name].constraints.new('COPY_TRANSFORMS')
        con.target=target
    spine.select_set(False)
    for part in parts:
        x,y,z=vertex_array(part).T
        a,_,c=upright(x,y,z)
        mobile=ease((-x-.423)/.509)*ease((z-.741)/.292)
        # Let the throat turn over the shoulder. Preserve the rear third
        # of the jaw as a rigid unit with the skull, including in profile.
        reach=ease((c-1.461-.24*(a+.812))/.239)*mobile
        for name,weight in [('Chest',1-mobile),('Withers',mobile-reach),('Atlas',reach)]:
            group=part.vertex_groups.new(name=name)
            values=np.rint(255*weight).astype(np.int32)
            order=np.argsort(values)
            for q in np.unique(values):
                if q:
                    start,end=np.searchsorted(values,[q,q+1],sorter=order)
                    group.add(order[start:end].tolist(),int(q)/255,'REPLACE')
        deform=part.modifiers.new('Volume through the turn','ARMATURE')
        deform.object=spine
        deform.use_deform_preserve_volume=True
        blade=np.exp(-((x+.503+.29*(z-1.09))/.117)**2-((z-1.145)/.241)**2)
        k=flex(part,'Scapular glide',lambda *_:(-.024*blade,.099*y*blade,.023*blade),[])
        driver=k.driver_add('value').driver
        var=driver.variables.new()
        var.name='angle'
        var.type='SINGLE_PROP'
        var.targets[0].id=throat
        var.targets[0].data_path='rotation_euler[1]'
        driver.expression='sin(angle+.84)'
