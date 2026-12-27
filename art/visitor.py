"""A red dragonfly visits the first flower. Coordinates in metres.

The flower's swaying local frame carries the seed cup and feet together.
The abdomen, head, six folding legs and four wing roots have their own keys.
"""
group('12   /   Dragonfly • a brief landing')
def visit():
    rng=random.Random(384)
    plane=rig('Lotus • landing plane',landing_point,landing_parent)
    plane.rotation_euler=landing_orientation
    insect=rig('Dragonfly • flight',(0,0,0),plane)
    for f,x,y,z,yaw,pitch,bank in [
            (1,.87,.34,.32,-2.96,-.12,.13),(43,.713,.20,.239,-2.93,0,-.11),
            (49,.552,.148,.184,-2.886,.055,-.21),(53,.199,.057,.14,-2.71,-.08,-.072),
            (56,.088,.029,.106,-2.468,-.176,.223),(59,.041,.004,.105,-2.321,-.104,.079),
            (63,.011,-.003,.068,-2.4,-.042,-.07),(66,0,0,.026,-2.51,-.03,.03),
            (68,0,0,.0001,-2.516,0,0),(69,0,0,-.00035,-2.516,0,0),
            (71,0,0,0,-2.516,0,0),(84,0,0,0,-2.516,0,0),
            (86,0,0,.0021,-2.515,-.035,.01),(89,-.015,-.013,.056,-2.646,-.12,-.125),
            (92,-.106,-.052,.146,-2.879,-.081,-.088),
            (96,-.472,-.073,.231,-3.106,-.14,.22),(106,-2.12,.42,1.164,-3.481,.042,.12)]:
        key(insect,'location',(f-1)/24,(x,y,z))
        key(insect,'rotation_euler',(f-1)/24,(bank,pitch,yaw))
    # Hide the off-camera travel outside the insert.
    for f,s in [(1,0),(43,0),(44,1),(104,1),(105,0)]:
        key(insect,'scale',(f-1)/24,(s,)*3)
    dark=mat('Cuticle • bronze black','241711',.139,.465,grain=1982)
    red=mat('Carmine • red abdomen','c32713',.109,.415,.018,1906,glaze=.104)
    ocher=mat('Ochre • underside','d96b1a',.122,.524,.014,1901)
    rust=mat('Thorax • red earth','82240e',.113,.442,.01,1490)
    scarlet=mat('Scarlet • dorsal plates','e13a13',.147,.396,.028,1731)
    gold=mat('Side stripe • amber','f7ab44',.149,.311)
    eye=mat('Compound eye • garnet','87230e',.196,.331,grain=3100,glaze=.319)
    velvet=mat('Compound eye • umber','49140e',.136,.32,grain=4956,glaze=.189)
    body=V((0,0,.021))
    ball(body,(.0123,.00719,.0091),rust,28,(0,.2,0))
    ball(body+Z*.003,(.0114,.00714,.0068),red,26)
    for h in [-1,1]:
        for j in range(3):
            x=.009-.005*j
            tube([body+V((x,h*.0034,.0081)),body+V((x-.002,h*.0069,.002)),
                  body+V((x-.008,h*.0051,-.004))],[.00045,.00076,.00026],
                 gold if j==1 else dark,5,4)
    finish('Dragonfly • thorax',insect)
    # The abdomen tapers behind its hinge.
    pivot=body-X*.007
    widths=[.0048,.0053,.004,.0037,.00356,.00341,.00314,.00355,.00271,.00156,.0011]
    for j,(a,b) in enumerate(zip(widths,widths[1:])):
        x=-j*.00758
        start=V((x,0,-.00066*j))
        end=start+V((-.00786,0,-.00066))
        tube([start,start.lerp(end,.23),start.lerp(end,.91),end],
             [a*.89,a,b,b*.83],lambda i,k:dark if i>=3 else
             (ocher if k<2 else scarlet if k>7 else red),16)
        if j>1:
            leaf(start+Z*a,-X*.0068,Y,a*.289,-Z*.00033,dark,detail=4)
    for sign in (-1,1):
        tube([end,end+V((-.0017,sign*.001,-.00039)),end+V((-.0037,sign*.00066,.00032))],
             [.00065,.00046,.000089],dark,6)
    abdomen=finish('Dragonfly • ten abdominal segments',insect)
    abdomen.location=pivot
    for f,a in [(48,.11),(56,.216),(60,.178),(66,.08),(69,.043),(72,.182),
                (78,.161),(81,.206),(86,.119),(91,.341),(95,.16)]:
        key(abdomen,'rotation_euler',(f-1)/24,(0,a,.028*sin(f)))
    ball((0,0,0),(.0059,.0083,.00665),dark,24)
    ball((.0042,0,-.0025),(.0038,.0065,.0033),ocher,21)
    for h in (-1,1):
        # A single dome has a darker lower hemisphere and small
        # ommatidia picking up highlights over the outer quadrant.
        center=V((.00025,h*.00457,.00094))
        def facet(a,b):
            return center+V((.0065*cos(a)*cos(b),h*.00591*sin(a)*cos(b),.00746*sin(b)))
        rings([[facet(a,b) for a in np.linspace(0,2*pi,39,endpoint=False)]
               for b in np.linspace(-1.569,1.569,22)],lambda i,j:eye if i>8 else velvet)
        for l in range(17):
            for i in range(27):
                a=(i+.5*(l%2))*.081
                b=-.54+l*.071
                ball(facet(a,b),.000202,eye if b>-.246 else velvet,6)
        # Sensory bristles are shorter around the mouth.
        for j in range(36):
            a=rng.uniform(.16,2.348)
            n=V((cos(a),h*sin(a),-.242))
            p=V((.0031,0,-.0025))+n*.0058
            tube([p,p+n*.00207-Z*rng.uniform(0,.0012)],[.000098,.000032],dark,3)
        tube([(.006,.0026*h,.002),(.00781,.003*h,.003),(.00961,.0037*h,.00465)],
             [.00038,.000216,.000051],dark,5)
    face=finish('Dragonfly • eyes and frons',insect)
    face.location=body+V((.0144,0,.0026))
    for f,a,pitch in [(50,-.21,.02),(61,-.131,.12),(68,.059,.183),(71,.118,.17),
                      (73,.404,-.043),(78,.392,-.025),(80,.196,.096),(85,.171,.088),(88,0,0)]:
        key(face,'rotation_euler',(f-1)/24,(0,pitch,a))
    for h in (-1,1):
        for j in range(3):
            c=V((.0071-.0063*j,h*.0037,.0158))
            knee=V((.014-.011*j,h*(.0096+.002*j),.012))
            foot=V((.015-.014*j,h*(.0127+.0024*j),.00014))
            tube([c,knee,knee.lerp(foot,.891),foot,foot-X*.0021],
                 [.00082,.00059,.000391,.000301,.000101],dark,6)
            for n in range(7):
                pt=knee.lerp(foot,(n+1)/9)
                tube([pt,pt-X*.00137-Z*.00064],[.00016,.000052],dark,4)
            leg=anchored('Dragonfly • foot',insect,c)
            for f,v in [(49,1),(59,.77),(65,.12),(68,0),(86,0),(89,.61),(93,1)]:
                key(leg,'rotation_euler',(f-1)/24,(-h*v*.396,.79*v,0))
    dragonfly_wings(insect,body,dark,rng)

def dragonfly_wings(insect,body,dark,rng):
    film=mat('Wing • vitreous membrane','dfb86d',.062,.244,film=353)
    nt=film.node_tree
    clear=nt.nodes.new('ShaderNodeBsdfTransparent');clear.location=(-238,-227)
    bs=nt.nodes['Principled BSDF']
    mix=nt.nodes.new('ShaderNodeMixShader');mix.location=(263,208)
    mix.inputs[0].default_value=.174
    nt.links.new(clear.outputs[0],mix.inputs[1]);nt.links.new(bs.outputs[0],mix.inputs[2])
    nt.links.new(mix.outputs[0],nt.nodes['Material Output'].inputs[0])
    amber=mat('Wing • amber basal patch','aa4c0b',.211,.334,.018)
    vein=mat('Wing • fine venation','685332',.372,.267)
    amber_nt=amber.node_tree
    bare=amber_nt.nodes.new('ShaderNodeBsdfTransparent')
    bare.location=(-207,-337)
    tint=amber_nt.nodes.new('ShaderNodeMixShader');tint.location=(197,308)
    tint.inputs[0].default_value=.52
    amber_nt.links.new(bare.outputs[0],tint.inputs[1])
    amber_nt.links.new(amber_nt.nodes['Principled BSDF'].outputs[0],tint.inputs[2])
    amber_nt.links.new(tint.outputs[0],amber_nt.nodes['Material Output'].inputs[0])
    stigma=mat('Wing • pterostigma','361c0d',.074,.438)
    for h in (-1,1):
        for fore in (True,False):
            length=.074 if fore else .067
            def plane(u,v):
                chord=(.0146 if fore else .0181)*max(.001,sin(u*pi))**.518
                chord*=.58+.68*u if fore else 1.19-.406*u
                dx=.015*u+.0052*sin(u*pi) if fore else -.015*u-.002*sin(u*pi)
                return V((dx+chord*v,length*h*u,
                          .0036*sin(4.7*u)+.00163*(v*v+v)*sin(u*pi)))
            rings([[plane(j/48,k/8-.5) for k in range(9)] for j in range(49)],
                  lambda j,k:amber if (j<4+k*.62 or (not fore and j<12-abs(k-3)*1.5)) else film,False,False)
            for k,v in enumerate([-.495,-.31,-.14,.076,.231,.306,.488]):
                tube([plane(u,v) for u in np.linspace(0,1,40)],
                     .000227 if k in (0,6) else .000091,dark if k==6 else vein,4)
            for k in range(1,39):
                start=(k+rng.uniform(-.19,.19))/40
                pts=[plane(start+rng.uniform(-.006,.006),v) for v in np.linspace(-.475,.485,6)]
                tube(pts,.000063,vein,3)
                for v in [-.371,-.218,.032]:
                    tube([plane(start,v),plane(start+.016,v+.038),plane(start+.029,v+.014)],
                         .000053,vein,3)
            rings([[plane(u,.291)+Z*.00014,plane(u,.49)+Z*.00014] for u in (.776,.827,.862)],
                  stigma,False,False)
            wing=finish('Dragonfly • '+('forewing' if fore else 'hindwing'),insect)
            wing.location=body+V((.0026 if fore else -.0038,.003*h,.0079))
            wing.cycles.motion_steps=3
            # Resolve fast flight for the shutter with six keys per frame.
            for n in range(45*6,99*6):
                frame=n/6
                wave=frame*(2*pi*1.238)+(.67 if fore else -.69)
                flying=min(1,max(0,(68-frame)/5,(frame-84)/3))
                settle=max(0,frame-67)
                alight=.13*exp(-.43*settle)*sin(2.01*settle)
                bank=.142 if fore else -.016
                pitch=.068+.061*sin(frame*.55)
                wing.rotation_euler=(h*(bank+alight+flying*.939*sin(wave)),
                                     pitch+.513*flying*cos(wave),h*.083*flying*sin(wave))
                wing.keyframe_insert(data_path='rotation_euler',frame=frame)

visit()
