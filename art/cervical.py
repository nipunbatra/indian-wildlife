"""Continuous skin from the front legs over the scapulae to the poll.

Model the neck halfway between grazing and alert so neither end of the
movement needs an extreme stretch. Evaluate pitch along a circular arc.
"""
rest_pitch=-.91
withers=V((-.505,0,1.132))

def add_scruff():
    points=[(-.402,0,1.068),(-.53,0,1.203),(-.603,0,1.357),
            (-.689,0,1.54),(-.779,0,1.713),(-.801,0,1.831)]
    rest=Matrix.Rotation(rest_pitch,3,'Y')
    path=[withers+rest@(V(p)-withers) for p in points]
    tube(path,[.15,.193,.176,.13,.128,.101],coat,40,8,.929,Y)
    for h in (-1,1):
        # Long muscle at the front edge of the shoulder blade.
        tube([(-.328,.086*h,1.341),(-.521,.125*h,1.191),
              (-.574,.125*h,1.055),(-.509,.131*h,.868)],
             [.071,.119,.094,.065],coat,18,5,.86,Y)

def pose_key(mesh,name,delta,bone,axis,expression):
    k=flex(mesh,name,lambda x,y,z:delta,[])
    driver=k.driver_add('value').driver
    driver.type='SCRIPTED'
    var=driver.variables.new()
    var.name='angle'
    var.type='SINGLE_PROP'
    var.targets[0].id=bone
    var.targets[0].data_path=f'rotation_euler[{axis}]'
    driver.expression=expression

def cervical_skin(part,bone):
    x,y,z=vertex_array(part).T
    dx=x-withers.x
    dz=z-withers.z
    # Two overlapping zones across the withers. Middle vertices follow
    # the half-angle arc so the muscle retains its volume in flexion.
    a=ease((-x-.442)/.48)*ease((z-.756)/.296)
    half=4*a*(1-a)
    end=a*(2*a-1)
    zero=np.zeros_like(dx)
    for label,w,speed in [('Nape',end,1),('Withers',half,.5)]:
        angle=f'((angle-({rest_pitch}))*{speed})'
        pose_key(part,label+' • arc',(dz*w,zero,-dx*w),bone,1,'sin('+angle+')')
        pose_key(part,label+' • depth',(dx*w,zero,dz*w),bone,1,'cos('+angle+')-1')
    pose_key(part,'Lateral flexion',(-y*a,dx*a*.72,zero),bone,2,'sin(angle)')
    # A low ridge glides over the near scapula as the neck straightens.
    blade=np.exp(-((x+.503+.29*(z-1.09))/.117)**2-((z-1.145)/.241)**2)
    pose_key(part,'Scapular glide',(-.024*blade,.099*y*blade,.023*blade),
             bone,1,'sin(angle+.84)')
