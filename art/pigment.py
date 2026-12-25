"""Material and surface helpers shared by the three portrait rigs.
Coordinates in the swatch tables are measured in pixels from top left.
Blender stores the final UVs on the undeformed, bilateral meshes.
"""
sheet_dir=Path(__file__).resolve().parents[1]/'images'
def atlas(filename):
    return bpy.data.images.load(str(sheet_dir/filename),check_existing=True)

def pigmented(label,sheet,rough=.63,gain=.82,relief=.001,metal=0,sat=1):
    m=mat(label,'756756',metal,rough)
    nodes=m.node_tree.nodes
    link=m.node_tree.links.new
    shader=nodes['Principled BSDF']
    shader.inputs['Specular IOR Level'].default_value=.2
    texture=nodes.new('ShaderNodeTexImage')
    texture.image=atlas(sheet)
    texture.extension='EXTEND'
    texture.location=(-880,180)
    adjust=nodes.new('ShaderNodeHueSaturation')
    adjust.inputs['Value'].default_value=gain
    adjust.inputs['Saturation'].default_value=sat
    adjust.location=(-520,230)
    link(texture.outputs['Color'],adjust.inputs['Color'])
    link(adjust.outputs['Color'],shader.inputs['Base Color'])
    if relief:
        bump=nodes.new('ShaderNodeBump')
        bump.location=(-390,-83)
        bump.inputs['Distance'].default_value=relief
        bump.inputs['Strength'].default_value=.36
        link(texture.outputs[0],bump.inputs['Height'])
        link(bump.outputs[0],shader.inputs['Normal'])
    return m

def vertex_array(obj):
    xyz=np.empty((len(obj.data.vertices),3),np.float32)
    obj.data.vertices.foreach_get('co',xyz.ravel())
    return xyz

def attach_uv(obj,pixels):
    mesh=obj.data
    order=np.empty(len(mesh.loops),np.int32)
    mesh.loops.foreach_get('vertex_index',order)
    uv=np.asarray(pixels,np.float32)[order]/1254.
    uv[:,1]=1-uv[:,1]
    mesh.uv_layers.new(name='Pigment').data.foreach_set('uv',uv.ravel())
    mesh.update()
    return obj

def contour_skin(name,sections,origin,parent,m,filaments=0):
    # x, lower and upper z, cheek breadth, pigment x and two y coordinates.
    # Pole caps and bridge are fitted separately from the side of the skull.
    table=smooth(sections,12)
    rows=[];pixels=[]
    for x,b,t,r,u,top,bot in table:
        row=[]
        for j in range(112):
            a=2*pi*j/112
            d=sin(a)
            row.append(V((x,origin.y+max(.00004,r)*cos(a),.5*(b+t+(t-b)*d))))
            pixels.append((u,top+(bot-top)*(.5-.5*d)))
        rows.append(row)
    rings(rows,m)
    if filaments:
        # Use a separate random stream for fine brush along the contours.
        # Bend the fibres in the tangent plane and fade to very thin tips.
        rng=random.Random(1729+filaments)
        for k in range(filaments):
            i=random.randrange(4,len(rows)-6)
            j=random.randrange(112)
            n=V((0,cos(2*pi*j/112),sin(2*pi*j/112)))
            q=rows[i][j].lerp(rows[i][(j+1)%112],rand())
            if n.y>.35:continue
            backwards=-1 if origin.y<-.1 else 1
            d=(backwards*X+V((0,R(-.22,.22),R(-.49,.19))))*R(.002,.0068)
            side=X.cross(n)*R(.000164,.00041)
            d-=n*d.dot(n)
            length=rng.uniform(.79,1.35)
            d*=length
            if origin.y>=-.1 and i>69 and n.z<-.38:
                d+=V((.006,-.0005,-.005))
            ribbon([q+n*.0003,q+d*.55+n*.00195,q+d+n*.00168],
                   [side,side*.82,side*.04],m)
            pixels.extend([pixels[i*112+j]]*6)
    return attach_uv(finish(name,parent,origin=origin),pixels)

def orbit(name,root,origin,centre,h,radii,curve,lid_mat,rim,blink_times,brow=0):
    # The opening follows two arcs over a convex, wet cornea. Both lids
    # travel along its surface, closing on a seam below the centre.
    w,deep,tall=radii
    def at(u,v,f):
        return centre+V((w*u,h*(deep*f+curve*u-(.665*tall*v if name=="Chital" else 0)),tall*v+brow*u))
    for edge in [-1,1]:
        line=[]
        for u in np.linspace(-1,1,45):
            a=sqrt(max(0,1-u*u))
            line.append(at(u,a*edge,.11*a))
        tube(line,[.00019+tall*.087*sin(pi*j/44) for j in range(45)],rim,6)
        if edge==1:
            lash=random.Random(1945)
            if h<0 and name!='Peafowl':
                for j in range(64):
                    u=lash.uniform(-.931,.94)
                    a=sqrt(1-u*u)
                    q=at(u,a,.134*a)
                    d=V((u*.004+lash.uniform(-.002,.002),h*lash.uniform(.004,.015),
                         lash.uniform(.004,.014)*a))
                    tube([q,q+.55*d-Z*.0015,q+d],[.00027,.00019,.00002],rim,4)
            for j in range(32):
                q=pick(line[3:-3])
                end=q+V((R(-.003,.004),h*R(.002,.009),R(.002,.01)))
                tube([q,end],[.00048,.00004],rim,4)
        finish(name+' • lash line',root,origin=origin)
        rows=[];closed=[]
        for k in range(12):
            f=k/11
            row=[]
            for u in np.linspace(-1,1,43):
                a=sqrt(max(0,1-u*u))
                theta=f*(1.43 if edge>0 else 1.711)
                row.append(at(u,edge*a*(1.067-.07*f),.07*a))
                closed.append(at(u,edge*a*cos(theta),.093*a+a*sin(theta)))
            rows.append(row)
        rings(rows,lid_mat,False,False)
        lid=finish(name+' • sliding lid',root,origin=origin)
        if name in ('Chital','Peafowl'):
            # Carry pigment down from the brow and shade the margins as
            # they meet. This UV strip follows the rolling lid, even in blur.
            bird=name=='Peafowl'
            m=pigmented(name+' • eyelid grain','profiles.png',.568,.54,.00043,0,.43)
            lid.data.materials[0]=m
            positions=[]
            for i in range(12):
                for j in range(43):
                    u=j/21-1
                    v=i/11
                    positions.append((551+58*u,138+28*v+8*u*u) if bird else
                                     (813+72*u,640+32*v+23*u*u))
            attach_uv(lid,positions)
            nt=m.node_tree
            ink=nt.nodes.new('ShaderNodeVertexColor')
            ink.layer_name='Lash edge'
            ink.location=(-725,561)
            shade=lid.data.color_attributes.new(name=ink.layer_name,type='FLOAT_COLOR',domain='POINT')
            for i,point in enumerate(shade.data):
                intensity=(.27 if bird else .484)*(1-.89*((i//43)/11)**4)
                point.color=(intensity,intensity,intensity,1)
            mix=nt.nodes.new('ShaderNodeMixRGB')
            mix.location=(-231,379)
            mix.blend_type='MULTIPLY'
            mix.inputs[0].default_value=1
            base=nt.nodes['Principled BSDF'].inputs[0]
            nt.links.new(base.links[0].from_socket,mix.inputs[1])
            nt.links.new(ink.outputs[0],mix.inputs[2])
            nt.links.new(mix.outputs[0],base)
        delta=np.asarray(closed)-vertex_array(lid)
        close=[]
        for t in blink_times:
            close.extend([(t-.087,0),(t-.037,.43),(t,1),(t+.042,.98),(t+.131,0)])
        flex(lid,'Blink',lambda x,y,z:delta.T,close)
    return at

orbital=mat('Waterline • pigment','221c15',0,.38,grain=260)
def globe(name,parent,origin,point,radii,h,curve,brow):
    # The corneal cap has its own highlights and iris pigment. A small
    # saccade moves the cap under the independent lids.
    w,d,t=radii
    sheet,u,v,r,s={
        'Peafowl':('profiles.png',535,244,75,51),
        'Chital':('profiles.png',823,735,70,46),
        'Elephant':('hide.png',853,398,30,20)
    }[name]
    m=pigmented(name+' • iris',sheet,.194,1.19 if name=='Elephant' else 1.27,0,.03)
    # Keep the diffuse iris under a layer of tear fluid so reflections
    # track the lights as the animal looks around.
    surface=m.node_tree.nodes['Principled BSDF']
    surface.inputs['IOR'].default_value=1.376
    surface.inputs['Specular IOR Level'].default_value=.174
    surface.inputs['Coat Weight'].default_value=.348
    surface.inputs['Coat Roughness'].default_value=.063
    surface.inputs['Coat IOR'].default_value=1.336
    surface.inputs['Roughness'].default_value=.235
    next(n for n in m.node_tree.nodes if n.bl_idname=='ShaderNodeHueSaturation').inputs['Saturation'].default_value=1.185
    # A narrow damp margin at the lower lid catches skylight.
    if h==-1:
        margin=mat(name+' • tear film','241c16',.015,.185,glaze=.45)
        path=[];width=[]
        for j in range(41):
            a=(j/40-.5)*2.39
            along=sin(a);fall=-cos(a)
            path.append(point+V((w*along,h*(d*.159*cos(a)+curve*along-
                        (.665*t*fall if name=='Chital' else 0)),t*.93*fall+brow*along)))
            width.append(t*(.006+.021*sin(j*pi/40)))
        tube(path,width,margin,6)
        finish(name+' • wet edge',parent,origin=origin)
    rows=[];pixels=[]
    for f in np.linspace(.001,1.115,27):
        row=[]
        for j in range(64):
            theta=2*pi*j/64
            a,b=cos(theta)*f,sin(theta)*f
            q=point+V((w*a,h*(curve*a+d*(.81-.78*f*f)-(.665*t*b if name=="Chital" else 0)),t*b+brow*a))
            row.append(q)
            pixels.append((u+r*a,v-s*b))
        rows.append(row)
    rings(rows,m,True,False)
    eye=anchored(name+' • cornea',parent,point,origin)
    attach_uv(eye,pixels)
    for time,turn in [(0,0),(4.7,0),(4.81,.065),(6.39,.074),(6.5,-.035),(9.56,-.025),
                      (9.64,.065),(10.39,.068),(10.52,-.031),(12.1,-.025),(12.25,0),
                      (13.4,.008),(13.51,.096),(13.66,.013),(14.52,.011),(14.65,-.094),
                      (14.81,0),(16,0),(24,.045),(24.25,-.013),(32,0)]:
        key(eye,'location',time,point-origin+X*w*turn)
