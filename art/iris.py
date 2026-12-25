"""Pigment, corneal profile and iris movement in the three portrait rigs.

The lid margins stay put. Move the coloured interior tangentially over the
same dome. A highlight belongs to the environment and can cross the pupil.
"""
def eye_shell(name,parent,origin,point,radii,h,curve,brow):
    w,d,t=radii
    deer=name=='Chital'
    depth=(.439*t if deer else 0)
    mat_eye=mat(name+' • limbus','190f09',0,.57)
    nt=mat_eye.node_tree
    tear=nt.nodes['Principled BSDF']
    tear.inputs['Specular IOR Level'].default_value=.036
    tear.inputs['Coat Weight'].default_value=.6 if deer else .78
    tear.inputs['Coat Roughness'].default_value=.029
    tear.inputs['Coat IOR'].default_value=1.336
    # Distinct outlines for the long horizontal pupil, the round bird
    # pupil and the smaller opening in the elephant's amber iris.
    px,py,power,radius,base={
        'Chital':(.662,.418,2.64,.924,(.037,.015,.006)),
        'Peafowl':(.471,.582,2.0,.808,(.059,.021,.009)),
        'Elephant':(.393,.573,2.2,.76,(.068,.026,.011))
    }[name]
    n=224
    phi=np.arange(n)*2*pi/n
    f=np.linspace(.0001,1.009,97)[:,None]
    a,b=np.cos(phi)*f,np.sin(phi)*f
    i=a+(.071 if deer else -.013)
    j=b-(.042 if deer else .076)
    dist=np.sqrt(i*i+(j*t/w)**2)
    theta=np.arctan2(j*t/w,i)
    warp=theta+.017*np.sin(17*theta+dist*4)+.012*np.sin(7*theta-dist*8)
    fibers=np.sin(59*warp+3*dist)*.16+np.cos(94*warp-2*dist)*.19
    fibers+=.13*np.sin(36*theta+np.sin(dist*19+theta*7))+.094*np.sin(23*theta)
    furrow=(abs(i/px)**power+abs(j/py)**power)**(1/power)
    ring=np.exp(-((furrow-1.14-.044*np.cos(warp*13))/.103)**2)
    radial=(.81+fibers+.45*ring)*(1-.66*ease((dist-radius+.167)/.15))
    radial*=.11+.76*ease((.46-b)/.89)
    color=np.stack([radial*(c+.003) for c in base],axis=-1)
    color*=1-.86*ease((f-.688)/.299)[...,None]
    pigment=ease((furrow-.973)/.065)[...,None]
    color=color*pigment+np.array([.0027,.0021,.0019])*(1-pigment)
    color=np.concatenate([color,np.ones_like(furrow)[...,None]],axis=2)
    def cap(x,z):
        height=d*(.856-.821*(x*x+z*z))
        return h*(curve*x+height-depth*z)
    y=cap(a,b)
    rows=np.stack([w*a,y,t*b+brow*a],axis=-1)
    rings(rows.tolist(),mat_eye,True,False)
    eye=finish(name+' • cornea',parent)
    eye.location=point-origin
    dye=eye.data.color_attributes.new(name='Iris',type='FLOAT_COLOR',domain='POINT')
    dye.data.foreach_set('color',color.astype(np.float32).ravel())
    source=nt.nodes.new('ShaderNodeVertexColor')
    source.layer_name=dye.name
    source.location=(-345,212)
    nt.links.new(source.outputs[0],tear.inputs[0])
    # Keep a trace of colour in the shaded iris below the lashes.
    nt.links.new(source.outputs[0],tear.inputs['Emission Color'])
    tear.inputs['Emission Strength'].default_value=.139
    shifts=[(0,0),(.42,0),(.54,-.075),(.87,-.07),(1.29,-.06),(1.47,.059),
            (2,.047),(4.7,0),(4.81,.065),(6.39,.074),(6.5,-.035),(9.56,-.025),
            (9.64,.065),(10.39,.068),(10.52,-.031),(11.38,-.047),(11.47,.073),
            (12.1,.063),(12.25,-.028),(13.4,.008),(13.51,.096),(13.66,.013),
            (14.52,.011),(14.65,-.094),(14.81,0),(15.38,0),(15.46,-.063),
            (16,0),(24,.045),(24.25,-.013),(32,0)]
    weight=ease((1-f)/.393)
    def glide(dx,dz):
        x,z=a+dx,b+dz
        return tuple(q.ravel() for q in [dx*w,cap(x,z)-y,dz*t+brow*dx])
    for sign,label in [(-1,'Left'),(1,'Right')]:
        dx=sign*.1*weight*np.ones_like(a)
        offsets=glide(dx,-dx*.146)
        flex(eye,label+' glance',lambda *_:offsets,
             [(sec,max(0,turn*sign*10)) for sec,turn in shifts])
    offsets=glide(-i*.077*weight,-j*.078*weight)
    flex(eye,'Aperture',lambda *_:offsets,[(0,.4),(.52,.37),(1.67,.67),(10,.22),
         (11.46,.42),(12,.83),(13,.42),(14.3,.51),(15.16,.89),(18,.43),(32,.36)])
    return eye
