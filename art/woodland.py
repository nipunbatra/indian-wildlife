"""Sunlit haze and treelines at different distances."""
random.seed(1422)
def treeline_material(i,depth,low,high,power):
    m=glow('Haze • ridge %02d'%i,low,power)
    nt=m.node_tree
    n=nt.nodes
    c=nt.links.new
    def node(kind,x,y):
        o=n.new('ShaderNode'+kind);o.location=(x,y)
        return o
    xyz=node('TexCoord',-1500,0).outputs['Object']
    sep=node('SeparateXYZ',-1300,280)
    c(xyz,sep.inputs[0])
    tex=node('TexNoise',-1290,-165);tex.inputs['Scale'].default_value=1.6;tex.inputs['Detail'].default_value=7;tex.inputs['Roughness'].default_value=.69
    c(xyz,tex.inputs[0])
    cloud=node('Math',-1000,205);cloud.operation='MULTIPLY_ADD'
    c(tex.outputs[0],cloud.inputs[0]);cloud.inputs[1].default_value=1.47
    c(sep.outputs['Z'],cloud.inputs[2])
    remap=node('MapRange',-825,180);c(cloud.outputs[0],remap.inputs[0])
    remap.inputs[1].default_value=.6+(5-i)*.213
    remap.inputs[2].default_value=2.12+(5-i)*.59
    pal=node('MixRGB',-550,250)
    c(remap.outputs[0],pal.inputs[0]);pal.inputs[1].default_value=rgb(low);pal.inputs[2].default_value=rgb(high)
    ray=node('VectorMath',-1000,-230);ray.operation='DISTANCE'
    c(xyz,ray.inputs[0]);ray.inputs[1].default_value=(-.1872*(16+depth),depth,3.38)
    factor=node('Math',-795,-176);factor.operation='MULTIPLY_ADD'
    c(ray.outputs['Value'],factor.inputs[0]);factor.inputs[1].default_value=-1/(3.7+depth*.094);factor.inputs[2].default_value=1;factor.use_clamp=True
    fall=node('Math',-568,-152);fall.operation='POWER'
    c(factor.outputs[0],fall.inputs[0]);fall.inputs[1].default_value=2.75
    tint=node('MixRGB',-221,340);tint.blend_type='ADD'
    c(fall.outputs[0],tint.inputs[0]);c(pal.outputs[0],tint.inputs[1])
    t=.235+(5-i)**1.6*.085
    tint.inputs[2].default_value=(1.3*t,.531*t,.18*t,1)
    c(tint.outputs[0],n.get('Emission').inputs[0])
    return m
for i,(depth,z0,low,high,power) in enumerate([
    (40,2.89,'ffd793','daa271',1.44),(33,2.06,'eeb67e','b47853',1.25),
    (27,1.26,'edb778','705b4a',1.23),(22,.85,'d4a277','344c46',1.13),
    (17,.57,'7e8969','1d372f',.97),(13,.23,'3b5239','112825',.82)]):
    material=treeline_material(i,depth,low,high,power)
    line=[]
    for j in range(1801):
        x=j*.035-31.5
        z=z0+.36*sin(x*.58+2*i)+.39*cos(.374*x-i*1.51)+.94*noise.fractal(V((x*.26,i*.85,.2)),1,2.2,7)
        z+=max(.01,(x-4)/6)*(.55 if i<4 else .14)
        if i<3:z-=exp(-.13*(x+(.191*(depth+16)))**2)*.87
        if i>=3:z=max(.04,z*.53+.26*(6-i))
        line.append([(x,depth,-.68),(x,depth,z)])
        if i>=2 and abs(x)<15 and rand()<.34:
            h=R(.09,.46)
            for q in range(3):
                a=x+R(-.11,.11);b=z+h*R(.35,.65)
                w=R(.04,.149)
                leaf(V((a,depth-.05,b-h*.55)),Z*R(.56,1.02)*h,X,w,V((R(-.07,.07),0,0)),material,detail=5,power=.49)
    rings(line,material,False,False)
    finish('Forest • ridge '+str(i)).visible_shadow=False
# A thin line of interleaved tree crowns. Each crown has lobes, twigs and a ragged edge.
for i in (3,4,5):
    depth=[0,0,0,19.7,15.2,11.75][i]
    material=treeline_material(i,depth,*[('ad8962','49463c',1.12),('6d7959','283930',1.1),('576145','1e3227',.93)][i-3])
    for l in range(57):
        x=R(-14,14)
        h=R(.76,2.48)
        if i==5:h*=.71
        if x<0:h*=.85
        wd=h*R(.27,.52)
        p=V((x,depth,.02))
        tube([p,p+Z*h*.49,p+Z*h*.906+X*.09],[h*.029,h*.013,.003],material,5)
        for q in range(11):
            a=R(-1,1)*wd
            b=h*(.78+.19*(1-abs(a/wd)**2)+R(-.17,.12))
            o=p+X*a+Z*b
            tube([p+Z*h*.31,p+Z*h*.61+X*a*.39,o],[h*.013,.014,.0005],material,4)
            for k in range(9):
                f=R(-.41,.41)
                root=o+X*wd*f+Z*h*R(-.124,.086)
                leaf(root,Z*R(.07,.2)*h,X,R(.042,.174)*h,V((R(-.031,.041),0,0)),material,detail=5,power=.53)
            for k in range(12):
                o2=o+V((R(-.39,.39)*wd,-.01,R(-.025,.126)*h))
                leaf(o2,X*R(-.074,.084)+Z*.034,X,.035,V((0,.006,0)),material,detail=2)
    finish('Tree crowns • layer %d'%i).visible_shadow=False
