"""Wind waves and localized impacts on a continuous reflecting surface."""
group('07   /   Water • pond and wave trains')
water=mat('Fresh water • suspended silt','162421',0,.112)
nt=water.node_tree
p=nt.nodes['Principled BSDF']
p.inputs['IOR'].default_value=1.334
p.inputs['Specular IOR Level'].default_value=.545
p.inputs['Coat Weight'].default_value=.054
p.inputs['Coat IOR'].default_value=1.334
nodes=nt.nodes
link=nt.links.new
def ocean_node(kind,pos,operation=None):
    n=nodes.new('ShaderNode'+kind)
    n.location=pos
    if operation:n.operation=operation
    return n
coord=ocean_node('TexCoord',(-1530,150))
depth=ocean_node('TexNoise',(-913,493))
depth.inputs['Scale'].default_value=.62
depth.inputs['Detail'].default_value=3.8
link(coord.outputs['Object'],depth.inputs[0])
sediment=ocean_node('MixRGB',(-535,473))
sediment.inputs[1].default_value=rgb('101e20')
sediment.inputs[2].default_value=rgb('3a3921')
link(depth.outputs[0],sediment.inputs[0])
link(sediment.outputs[0],p.inputs[0])
# Translate capillary waves across the reflecting surface. In contrast
# to cycling a noise coordinate, the crests travel downwind.
prev=None
for layer,(scale,speed,distance,amplitude) in enumerate([
        ((3.75,10.1,1),(.061,.145),.017,.346),
        ((21.4,16.2,1),(-.049,.187),.0037,.273)]):
    y=99-354*layer
    adv=ocean_node('VectorMath',(-1295,y),'ADD')
    link(coord.outputs['Object'],adv.inputs[0])
    for frame in range(1,770,24):
        t=(frame-1)/24
        adv.inputs[1].default_value=(-speed[0]*t,-speed[1]*t,layer*3.15+.12*t)
        adv.inputs[1].keyframe_insert(data_path='default_value',frame=frame)
    freq=ocean_node('VectorMath',(-1081,y),'MULTIPLY')
    freq.inputs[1].default_value=scale
    link(adv.outputs[0],freq.inputs[0])
    tex=ocean_node('TexNoise',(-854,y))
    tex.inputs['Scale'].default_value=1
    tex.inputs['Detail'].default_value=2.85
    tex.inputs['Roughness'].default_value=.453
    link(freq.outputs[0],tex.inputs[0])
    bump=ocean_node('Bump',(-565+layer*252,y))
    bump.inputs['Strength'].default_value=amplitude
    bump.inputs['Distance'].default_value=distance
    link(tex.outputs[0],bump.inputs['Height'])
    if prev:link(prev,bump.inputs['Normal'])
    prev=bump.outputs[0]
link(prev,p.inputs['Normal'])

# Concentrate samples under the elephants and at the near bank.
xs=np.r_[-58.,np.arange(-13,-6.1,.124),np.arange(-6.1,-3.41,.018),np.arange(-3.41,12,.087),58.]
ys=np.r_[-24.,np.arange(-6,4.55,.071),np.arange(4.55,7.09,.018),np.arange(7.09,13,.15),48.]
rings([[(x,y,0.) for x in xs] for y in ys],water,False,False)
surface=finish('Lake • wave field')
xx,yy,zz=vertex_array(surface).T
shore=ease((14-np.abs(xx))/6)*ease((11-np.abs(yy))/4)
for i,(length,amp,angle) in enumerate([(.96,.00332,1.21),(.675,.00231,1.87),(.461,.00145,.613)]):
    k=2*pi/length
    phase=k*(xx*cos(angle)+yy*sin(angle))+.47*np.sin(1.63*xx-yy*.712+2*i)
    omega=sqrt(9.81*k)
    for func in (np.sin,np.cos):
        samples=[(f/24,float(func(omega*f/24))) for f in range(0,770,2)]
        flex(surface,'Swell %d • %s'%(i+1,func.__name__),
             lambda x,y,z:(0,0,shore*amp*func(phase)),samples)

# Pressure waves from immersion and water dripping off the curled trunks.
# Build each surface dislocation from a moving packet of alternating
# crests, then sample in time. Only the current pair contributes in Cycles.
pulses=[(-5.16,5.78,5.03,.006),(-4.346,6.41,4.64,.0062),
        (-4.26,6.36,5.94,.0057),(-4.82,5.72,6.31,.0061),
        (-4.76,5.71,7.13,.0058),(-4.723,5.68,7.44,.0082),(-4.704,5.66,7.74,.0071),
        (-4.82,5.69,21.88,.004),(-4.36,6.42,28.43,.004)]
pulses+=splash_points
near=np.where((xx<-2.78)&(xx>-6.72)&(yy>4.09)&(yy<8.12))[0]
radii=[(np.hypot(xx[near]-x,yy[near]-y),start,amp) for x,y,start,amp in pulses]
for f in [*range(96,264,2),*range(524,572,2),*range(682,730,2)]:
    t=f/24
    rise=np.zeros_like(xx)
    for dist,start,strength in radii:
        age=t-start
        if not 0<age<1.98:continue
        lag=dist-.716*age
        # Faster, longer gravity waves lead a finer trailing ripple.
        spread=.094+.051*age
        packet=np.exp(-((lag+.02)/spread)**2)*np.cos(48*lag)
        packet+=.41*np.sin(73*(lag+.16*age))*np.exp(-((lag+.18*age)/.111)**2)
        rise[near]+=packet*strength*(min(age*12,1)*exp(-1.84*age)/(1+3.1*age)**.52)
    if np.max(np.abs(rise))<.00003:continue
    flex(surface,'Wake • %03d'%(f+1),lambda x,y,z:(0,0,rise),
         [((f-2)/24,0),(t,1),((f+2)/24,0)])
