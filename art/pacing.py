"""Motion coupled across joints. All keys are editable on the saved rig."""
def tentative_step(mesh,small):
    # Only the near forefoot lifts. Bend the carpal joint first, then
    # clear the toes, plant the heel and transfer weight to the new support.
    def step_weights(x,y,z):
        if small:return ease((x-.24)/.24)*ease(-y/.15)*ease((1.31-z)/.955)
        return ease((-.24-x)/.148)*ease(-y/.085)*ease((.985-z)/.72)
    sign=1 if small else -1
    def reach(x,y,z):
        w=step_weights(x,y,z)
        return sign*(.182 if small else .117)*w,-.023*w,.0*w
    def fold_leg(x,y,z):
        w=step_weights(x,y,z)
        k=np.exp(-((z-.476)/.182)**2)
        # Ankle clears the short grass before the leg swings forward.
        return sign*(.165*k-.071)*w,-.037*w,(.128+.04*k)*w
    phases=[4.12,4.39,4.57,4.8,5.04,5.34] if small else [10.12,10.37,10.49,10.67,10.84,11.31]
    flex(mesh,'Place forefoot',reach,list(zip(phases,[0,.016,.275,.84,1,1])))
    flex(mesh,'Flex knee',fold_leg,list(zip(phases,[0,.31,.88,.595,.025,0])))

def drinking_posture(root,skin,bristles,baby):
    # A single nape pivot carries the ears, eyes and trunk. The shoulder
    # vertices receive the same displacement weighted smoothly into the ribs.
    moving=[obj for obj in root.children if obj.name.startswith(('Trunk','Ear •','Elephant •'))]
    pivot=V((.66,0,1.724))
    base=rig('Nape • drinking',pivot,root)
    local=rig('Head • attachments',-pivot,base)
    for obj in moving:obj.parent=local
    times=([(0,.11),(3.8,-.14),(4.32,.38),(4.64,.54),(5.16,-.24),(5.82,-.42),
            (6.39,0),(7.25,0),(7.69,.18),(8.23,.88),(8.83,.64),(9.3,.43),
            (14,0),(19,.61),(21.5,0),(24.6,.36),(28,-.28),(31.4,.76),(32,.74)]
           if baby else
           [(0,.24),(3.58,-.13),(4.38,0),(5.68,0),(6.19,.12),(6.86,.47),
            (7.67,.81),(8.22,.69),(8.67,.44),(9.31,.07),(13,0),(16.74,.62),
            (18.1,.75),(20.63,0),(22.88,0),(25.53,.7),(28.58,0),(32,.11)])
    def weighted(x,y,z):
        return ease((x-.289)/.634)*ease((z-.816)/.658)
    for axis,amount,delay in [(1,-.119 if baby else -.086,0),(2,-.126 if baby else .084,.137)]:
        curve=[(t+delay,value) for t,value in times]
        for t,val in curve:
            base.rotation_euler[axis]=amount*val
            base.keyframe_insert(data_path='rotation_euler',index=axis,frame=round(t*24)+1)
        def shift(x,y,z):
            u,v,w=x-pivot.x,y,z-pivot.z
            blend=weighted(x,y,z)
            s=sin(amount);c=cos(amount)-1
            if axis==1:return (c*u+s*w)*blend,0,(c*w-s*u)*blend
            return (c*u-s*v)*blend,(s*u+c*v)*blend,0
        for obj in [skin,bristles]:
            flex(obj,('Lift chin' if axis==1 else 'Turn at shoulder'),shift,curve)
    if baby:
        tentative_step(skin,True)
        for foot in root.children:
            if foot.name.startswith('Feet •'):tentative_step(foot,True)
