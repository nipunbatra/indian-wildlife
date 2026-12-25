"""Sedge seed heads, floating litter and moist margins at the waterline."""
group('08d   /   Wet margins')
random.seed(846)
straw=palette('Mature sedge','aea464 9c803d b69852 b4a16c 857544 6e6031',0,.597,.025)
husk=palette('Spent leaves','967044 b9833a 74381c 537030 934a25 584831',.021,.597,.007,48)
for x,y,w,count in [(-6.64,5.68,.51,49),(-3.81,6.84,.604,75),(-1.48,8.12,1.9,65),
                    (4.32,5.51,.44,32),(6.08,5.029,.57,21),(7.34,5.012,.914,64)]:
    for i in range(count):
        pos=V((x+R(-w,w),y+R(-.146,.327),.012))
        height=R(.117,.442)*(1.42 if x<0 else .71)
        d=Z*height+V((R(-.094,.14),R(-.089,.116),0))
        end=pos+d
        u=V((R(.001,.05),R(.01,.073),.056))
        tube([pos,pos+d*.39+Z*.035,end,end+u],[.00161,.00137,.00115,.0006],pick(grass),4,3)
        for j in range(20):
            a=2.39*j
            tip=V((cos(a),sin(a),0))
            o=end+u*(j/20)
            arm=tip*R(.006,.02)+Z*R(.012,.024)
            leaf(o,arm,tip.cross(Z),R(.00076,.0015),Z*.0036,pick(straw),detail=3)
        for k in range(3):
            leaf(pos,d*.54+V((R(-.129,.139),R(-.111,.156),0)),Y,.006,
                 Z*R(.045,.108),pick(grass),detail=7,flute=.29)
finish('Scattering sedge • spikes')
for i in range(158):
    x=R(-6.84,7.59)
    y=R(3.59,5.2) if i%3 else R(-1.78,3.15)
    if abs(x)<1.42 and y<.93:continue
    for dx,dy,r in occupied:
        if math.hypot(x-dx,y-dy)<r:break
    else:
        a=R(-pi,pi)
        u=V((cos(a),sin(a),0))
        length=R(.022,.089)
        leaf((x,y,.0048),length*u,Z.cross(u),length*R(.12,.29),
             Z*R(-.002,.0041),pick(husk),detail=8,flute=.298)
detritus=finish('Floating leaves')
for j in range(65):
    t=j*.5
    key(detritus,'location',t,(.04*sin(.24*t)+.009*t,.021*cos(.713*t),.0019*sin(t*3.19)))
# A darker, smoother band where capillary action keeps the stone wet.
for material in rocks+moss:
    nt=material.node_tree
    shader=nt.nodes['Principled BSDF']
    geom=nt.nodes.new('ShaderNodeNewGeometry');geom.location=(-1140,758)
    axes=nt.nodes.new('ShaderNodeSeparateXYZ');axes.location=(-929,758)
    valid=nt.nodes.new('ShaderNodeMapRange');valid.location=(-745,740)
    valid.inputs[1].default_value=.012;valid.inputs[2].default_value=.093
    valid.inputs[3].default_value=.173;valid.inputs[4].default_value=.68
    nt.links.new(geom.outputs[0],axes.inputs[0])
    nt.links.new(axes.outputs['Z'],valid.inputs[0])
    nt.links.new(valid.outputs[0],shader.inputs['Roughness'])
    glaze=nt.nodes.new('ShaderNodeMixRGB');glaze.location=(-295,565)
    glaze.inputs[1].default_value=rgb('291f19')
    nt.links.new(valid.outputs[0],glaze.inputs[0])
    nt.links.new(shader.inputs[0].links[0].from_socket,glaze.inputs[2])
    nt.links.new(glaze.outputs[0],shader.inputs[0])
