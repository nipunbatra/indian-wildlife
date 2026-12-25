"""Reflections from the opposite bank and thin drifting veils of mist."""
group('11   /   Dawn • far shore')
def colour_field(obj,material,colors):
    field=obj.data.color_attributes.new(name='Light',type='FLOAT_COLOR',domain='POINT')
    field.data.foreach_set('color',np.array(colors,np.float32).ravel())
    nt=material.node_tree
    dye=nt.nodes.new('ShaderNodeVertexColor')
    dye.layer_name=field.name
    dye.location=(-318,242)
    nt.links.new(dye.outputs[0],nt.nodes['Emission'].inputs[0])
    obj.visible_shadow=False
    obj.visible_diffuse=False
    obj.visible_transmission=False
    obj.visible_volume_scatter=False

def return_sky():
    # A bright gap in the trees behind the cinematographer. This hemisphere
    # is visible only in reflections, including on the curved corneas.
    sky=glow('Reflected sky • silver light','fff8de',1)
    rows=[];colors=[]
    for az in np.linspace(-1.63,1.63,337):
        row=[]
        hill=.123+.052*cos(az*4.1)+.025*sin(17*az+.8)
        for height in np.linspace(-.42,1.56,97):
            p=V((sin(az)*cos(height),-cos(az)*cos(height),sin(height)))
            row.append(62*p+Z*1.12)
            detail=noise.fractal(p*13,1,2.22,4)
            leaves=hill+.047*detail+.042*noise.noise(p*7.24)
            gate=max(0,min(1,(height-leaves)*54))
            opening=exp(-((az+.47)/.86)**2-((height-.365)/.269)**2)
            luminance=.27+3.82*opening+1.8*exp(-((az-.714)/.412)**2-((height-.35)/.246)**2)
            if height>.36 and detail>.24 and abs(az)>.525:luminance*=.21
            k=gate*luminance*.445
            # Skylight through irregular breaks between the leaves.
            k+=18.2*exp(-((az+.25)/.25)**2-((height-.437)/.157)**2)*max(0,1-2.45*abs(detail))
            colors.append((.021+.709*k,.026+.86*k,.022+k,1))
        rows.append(row)
    rings(rows,sky,False,False)
    obj=finish('Far bank • reflected canopy')
    obj.visible_camera=False
    colour_field(obj,sky,colors)

def veil(index,depth,strength,rise):
    # Sparse, additive single scattering. Each strip has its own parallax,
    # edge profile and drift. A ray that hits a nearer animal never sees it.
    material=glow('Sunlit vapour %d'%index,'ffda99',strength)
    nt=material.node_tree
    add=nt.nodes.new('ShaderNodeAddShader')
    add.location=(324,217)
    transparent=nt.nodes.new('ShaderNodeBsdfTransparent')
    transparent.location=(24,436)
    nt.links.new(transparent.outputs[0],add.inputs[0])
    nt.links.new(nt.nodes['Emission'].outputs[0],add.inputs[1])
    nt.links.new(add.outputs[0],nt.nodes['Material Output'].inputs[0])
    rows=[];colors=[]
    for x in np.linspace(-19,19,461):
        row=[]
        peak=.13*sin(x*1.76+index)+.18*sin(.674*x+index*2.81)
        for z in np.linspace(-.14,2.59,47):
            row.append((x,depth+.26*sin(1.19*x+index),z))
            billow=noise.fractal(V((.54*x,index*1.57,z*3.25)),1,2,4)
            distance=x+.19*(16+depth)
            height=(z-.175-peak-.11*billow)/rise
            light=exp(-height*height)*(.27+1.33*exp(-.12*distance*distance))
            f=max(0,light*(.55+.63*billow+.154*cos(2.67*x)))
            colors.append((1.32*f,.774*f,.378*f,1))
        rows.append(row)
    rings(rows,material,False,False)
    obj=finish('Ground mist • %d'%index)
    colour_field(obj,material,colors)
    for t in range(0,34,4):
        key(obj,'location',t,((t-16)*(.019+index*.008),0,.033*sin(.41*t+index)))

return_sky()
veil(1,3.8,.055,.247)
veil(2,8.74,.162,.528)
veil(3,11.12,.235,.81)
# Cool diffuse skylight with a low, honey-coloured rim and a soft bounce.
W.inputs[0].default_value=(.511,.687,.93,1)
W.inputs[1].default_value=.396
sun=S.objects['Dawn • rim']
sun.data.energy=7.04
sun.data.color=rgb('ffcf8f')[:3]
sun.data.angle=radians(2.36)
sun.rotation_euler=V((4.7,-14,-3.69)).to_track_quat('-Z','Y').to_euler()
light('Pool • glancing light',(-3.41,-1.72,3.63),(.14,.21,2.63),189,'ffdeae',3.57)
light('Blue hour • fill',(3.69,-2.71,4.36),(-.35,-.61,2.36),162,'b0deff',3.29)
light('Bank • reflected glow',(-3.12,3.03,2.519),(-4.74,6.421,1.51),35,'fff1c9',1.071)
S.objects['Chital • catchlight'].data.energy=.39
S.objects['Chital • catchlight'].data.shape='RECTANGLE'
S.objects['Chital • catchlight'].data.size=.173
S.objects['Chital • catchlight'].data.size_y=.094

for lamp in S.objects:
    if lamp.type=='LIGHT' and lamp.data.type=='AREA' and lamp.data.size>.85:
        lamp.visible_glossy=False

# Small slits of open sky reflected between the leaves. Keep the larger
# area lights out of the cornea so the pinpricks move as the head turns.
for name,at,aim,watts,span in [
    ('Western bank',(-5.93,4.66,2.41),(-4.69,6.38,1.519),9,.167),
    ('Crown',(-.79,-2.43,3.55),(.18,-.665,2.43),8,.189),
    ('Doe',(4.95,3.73,2.36),(5.237,5.397,1.509),5,.137)]:
    gap=light('Skylight • '+name,at,aim,watts,'fff6db',span)
    gap.data.shape='ELLIPSE'
    gap.data.size_y=span*.61
