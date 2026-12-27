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

source('iris')
source('blink')
