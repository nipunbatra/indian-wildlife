"""Water clings to a rising trunk, necks down and separates under gravity.

All times in this file are Blender frames. The impact position and time of
each large drop also drive displacement in the continuous pond surface.
"""
glass=mat('Runoff • water','b4b8a1',0,.046,.097,glaze=.279)
shader=glass.node_tree.nodes['Principled BSDF']
shader.inputs['IOR'].default_value=1.333
shader.inputs['Transmission Weight'].default_value=.876
shader.inputs['Coat IOR'].default_value=1.333
nostril=mat('Trunk • inside','201b18',0,.38,grain=140)
mucosa=mat('Trunk • wet edge','4c3930',0,.34,grain=146,glaze=.14)

def trunk_tip(points):
    end=points[-1].xyz
    normal=(end-points[-3].xyz).normalized()
    across=normal.cross(X).normalized()
    up=across.cross(normal).normalized()
    radius=points[-1].w
    # Roll the rim inward and carry two dark oval passages on the end.
    ring=list(vs[-44:])
    fs.pop();mi.pop()
    loops=[ring]
    for fac,d in [(.969,.093),(.861,.158),(.74,.157),(.525,.11),(.011,.10)]:
        row=[]
        for a,q in enumerate(ring):
            lobe=max(0,up.dot(q-end)/radius)**9
            depth=radius*(d+.24*lobe*fac+sin(a*.571)*.019)
            row.append(end+fac*(q-end)+normal*depth)
        loops.append(row)
    rings(loops,mucosa,True,False)
    for sign in (-1,1):
        rows=[]
        for factor,height in [(1,.115),(.889,.193),(.705,.182),(.57,.138),(.02,.131)]:
            row=[]
            for a in np.linspace(0,2*pi,24,endpoint=False):
                x=sign*(.389+.273*cos(a)*factor)
                y=-.031+.397*sin(a)*factor-.134*x*x
                row.append(end+radius*(x*across+y*up+normal*height))
            rows.append(row)
        rings(rows,lambda i,j:nostril if i>=2 else mucosa,True,False)

def discharge(organ,points,baby):
    rng=random.Random(434+int(baby))
    def pose(obj,frame,location,scale):
        obj.location=location
        obj.scale=scale
        for channel in ('location','scale'):
            obj.keyframe_insert(data_path=channel,frame=frame)
    def sphere(label,size):
        ball((0,0,0),size,glass,14)
        return finish(label)
    def crown(point,frame,r):
        # The crown is a thin rising sheet. It grows in diameter as it
        # falls, then sinks below the animated surface.
        rings([[(cos(a)*s,sin(a)*s,z+z**2*.21*sin(9*a+.98*cos(4*a)))
                for a in np.linspace(0,2*pi,51,endpoint=False)]
               for s,z in [(.24,-.45),(.41,.14),(.59,.44),(.83,.94),(.86,.99)]],glass,True,False)
        cap=finish('Splash • expanding rim')
        for f,rad,height in [(-1,.03,.01),(0,.38,.29),(.95,.91,.81),
                              (1.82,1.27,.54),(3,1.63,.19),(4,1.83,.041),(5,1.85,.0)]:
            pose(cap,frame+f,point-Z*(.017 if f in (-1,5) else .002),
                 (rad*r,rad*r,height*r))
        for j in range(6):
            a=j*2.39996+rng.uniform(-.26,.26)
            q=point+V((cos(a),sin(a),0))*.47*r
            v=V((.29*cos(a),.29*sin(a),rng.uniform(.51,.911)))
            obj=sphere('Splash • satellites',rng.uniform(.00086,.00206))
            for dt in range(-1,7):
                t=dt/24
                k=min(1,max(0,(2*v.z/9.81-t)*28)) if dt>0 else 0
                pose(obj,frame+dt,q+v*t-Z*(4.905*t*t),(k,k,k*(1.22-.062*dt)))
    # Use the evaluated lower rim, including the parent's weight shift,
    # not the rest pose. Cache its points for repeated emissions.
    ring_stop=44*len(points)
    first=184 if baby else 144
    positions={}
    for f in range(first-2,first+26):
        S.frame_set(f)
        tip=organ.evaluated_get(bpy.context.evaluated_depsgraph_get())
        positions[f]=[tip.matrix_world@tip.data.vertices[k].co
                      for k in range(ring_stop-44,ring_stop)]
    schedule=[(3,.0091),(4,.0082),(5,.0076),(6,.0072),(7,.0064),
              (8,.0059),(10,.0063),(13,.0064),(16,.0057),(22,.0047)]
    for i,(offset,r) in enumerate(schedule):
        f=first+offset
        ring=positions[f]
        k=min(range(44),key=lambda j:ring[j].z+ring[j].y*.135)
        k=(k+rng.choice([-3,-1,0,2,3]))%44
        start=ring[k]-Z*.0031
        velocity=(ring[k]-positions[f-1][k])*15
        velocity.z=min(.09,velocity.z*.23)-.253
        velocity.x+=rng.uniform(-.079,.052)
        velocity.y+=rng.uniform(-.038,.049)
        duration=(velocity.z+sqrt(velocity.z**2+19.62*max(.002,start.z)))/9.81
        impact=start+duration*velocity
        impact.z=0
        end=f+duration*24
        splash_points.append((impact.x,impact.y,(end-1)/24,r*.413))
        # Attach for two frames, stretch, then let the free drop round out.
        obj=sphere('Runoff • separation',r)
        obj['impact_frame']=end
        obj['impact_x']=impact.x
        obj['impact_y']=impact.y
        for df,s in [(-2,0),(-1,.75)]:
            pose(obj,f+df,positions[f+df][k],(s,s,1.6*s))
        for n in range(8):
            u=n/7
            t=duration*u
            q=start+velocity*t-Z*(4.905*t*t)
            stretch=1.16+.71*(1-u)**4+.119*sin(9*u)
            pose(obj,f+t*24,q,(1/sqrt(stretch),1/sqrt(stretch),stretch))
        pose(obj,end+.68,impact-Z*.032,(0,0,0))
        if i in (2,5,7,9):
            crown(impact,end,3.98*r)
            # A faint ring of air bubbles persists after the splash.
            for j in range(9):
                a=rng.random()*2*pi
                v=V((cos(a),sin(a),0))
                ball((0,0,0),(1,1,.78),glass,10)
                bubble=finish('Splash • air')
                rad=rng.uniform(.0013,.004)
                d=rng.uniform(.008,.034)
                for dt,scale in [(0,0),(2,1),(6,.8),(rng.uniform(9,23),0)]:
                    pose(bubble,end+dt,impact+v*(d+.002*dt)+Y*.001*dt,(rad*scale,)*3)
