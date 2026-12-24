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
    (40,2.55,'ffd793','daa271',1.44),(33,2.06,'eeb67e','b47853',1.25),
    (27,1.26,'edb778','705b4a',1.23),(22,.85,'d4a277','344c46',1.13),
    (17,.11,'7e8969','1d372f',.97),(13,-.22,'3b5239','112825',.82)]):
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
# Local trees with real branch forks and leaf clusters. Each of the nine
# meshes is instanced along one depth band, with independent crown shapes.
group('06b  /   Gallery forest')
random.seed(1295)
for layer,(depth,base,mist) in enumerate([(30,4.21,'ba966c'),(19,3.44,'857963'),(12.97,2.83,'485347')]):
    barkm=mat('Sal • bark','302821',0,.79,0,18)
    leaves=palette('Sunlit canopy','27351a 354622 1d3323 3e4f20 5a5125 344122 63622b 716938 8b8046',.0,.69)
    for m in leaves+[barkm]:
        nt=m.node_tree
        p=nt.nodes.get('Principled BSDF')
        p.inputs['Specular IOR Level'].default_value=.16
        p.inputs['Emission Color'].default_value=rgb(mist)
        coords=nt.nodes.new('ShaderNodeTexCoord');coords.location=(-1080,-480)
        axis=nt.nodes.new('ShaderNodeSeparateXYZ');axis.location=(-831,-580)
        nt.links.new(coords.outputs['Generated'],axis.inputs[0])
        fog=nt.nodes.new('ShaderNodeMapRange');fog.location=(-433,-450)
        nt.links.new(axis.outputs['Z'],fog.inputs[0])
        for socket,v in enumerate([.045,.84,[1.5,1.16,1.35][layer],[.83,.52,.173][layer]],1):
            fog.inputs[socket].default_value=v
        nt.links.new(fog.outputs[0],p.inputs['Emission Strength'])
    templates=[]
    for variant in range(3):
        start=V((0,0,-.18))
        trunk=V((R(-.2,.2),R(-.11,.11),1.7))
        tube([start,trunk*.43-X*.056,trunk*.81+X*.017,trunk+Z*.456],[.118,.063,.037,.012],barkm,7,3)
        spread=R(.72,1.38)
        for j in range(13):
            a=j*2.41
            root=trunk*R(.35,.97)
            v=V((sin(a),cos(a),0))
            width=R(.51,1.26)*spread
            branch=trunk+Z*R(.074,.87)+v*width
            joint=root.lerp(branch,.51)+Z*R(-.08,.19)
            tube([root,joint,joint.lerp(branch,.61)+Y*.1,branch],[.039,.022,.012,.005],barkm,5,2)
            for k in range(6):
                angle=R(-1.19,1.19)
                end=branch+V((sin(a+angle)*R(.07,.63),cos(a+angle)*R(.15,.54),R(.09,.583)))
                o=joint.lerp(branch,R(.35,.92))
                tube([o,o.lerp(end,.57)+v*.127,end],[.011,.006,.0016],barkm,4)
                for l in range(5):
                    pos=end+V((R(-.207,.207),R(-.242,.242),R(-.23,.159)))
                    tube([end-Z*.091,pos],[.0033,.0013],barkm,3)
                    for count in range(11):
                        b=R(0,6.28)
                        d=V((sin(b),cos(b),R(-.91,1.2)))*R(.056,.192)
                        q=pos+V((R(-.107,.107),R(-.114,.114),R(-.073,.082)))
                        c=pick(leaves[:6] if q.z<2.43 else leaves[1:])
                        u=V((cos(b),-sin(b),R(-.52,.62)))*R(.017,.046)
                        # Curved lamina made of two triangles through the midrib.
                        i=len(vs)
                        vs.extend([q,q+d*.51+u,q+d-Z*.027,q+d*.51-u])
                        face((i,i+1,i+2),c);face((i,i+2,i+3),c)
        templates.append(finish('Branching crown • %d.%s'%(layer,variant)))
    for j in range(39 if layer<2 else 27):
        x=(j- (19 if layer<2 else 13))*[1.46,1.18,1.03][layer]+R(-.58,.58)
        factor=1-.75*exp(-.5*((x+.19*(16+depth))/2.55)**2)
        h=base*factor*R(.72,1.31)/3
        tree=templates[j] if j<3 else pick(templates).copy()
        if j>=3:C.objects.link(tree)
        tree.location=(x,depth+R(-1.39,1.63),R(-.23,.29))
        tree.scale=(h*R(.71,1.21),h,h)
        tree.rotation_euler=(R(-.081,.09),R(-.146,.146),R(-pi,pi))
        if layer<2:tree.visible_shadow=False
