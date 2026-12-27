"""Lids, wet margins and individual lashes on the moving head.

Each ring and its bristles are generated in corneal coordinates. A handful
of intermediate poses keep the skin outside the eye as it closes.
"""
orbital=mat('Waterline • pigment','221c15',0,.38,grain=260)
edges={'Chital':'281b18','Elephant':'241e1a','Peafowl':'171515'}
lashes=palette('Lash • taper','211912 1a1210 2e251c 4c3e2d',0,.62)
moist=mat('Tear • curved meniscus','412e26',0,.16,glaze=.51)
canthus=mat('Tear duct • rim','674038',0,.31,grain=620,glaze=.28)
def globe(name,parent,origin,point,radii,h,curve,brow):
    eye_shell(name,parent,origin,point,radii,h,curve,brow)

def orbit(name,root,origin,centre,h,radii,curve,lid_mat,rim,blink_times,brow=0):
    w,deep,tall=radii
    deer=name=='Chital'
    bird=name=='Peafowl'
    side=-1 if deer else 1
    # Preserve the rest of the seeded coat and ear geometry for comparisons.
    for _ in range(32):
        random.randrange(39)
        for i in range(3):rand()
    lip=mat(name+' • rolled margin',edges[name],0,.416,grain=863,glaze=.093)
    def at(u,v,relief):
        dome=max(-.22,.856-.821*(u*u+v*v))
        return centre+V((w*u,h*(deep*(dome+relief)+curve*u-
                            (.439*tall*v if deer else 0)),tall*v+brow*u))
    for edge in [-1,1]:
        upper=edge==1
        fold=pigmented(name+' • lid grain','profiles.png' if bird or deer else 'hide.png',
                       .77,.49 if not deer else .38,.0013,0,.52)
        fold.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.093
        def line(u,amount):
            arch=sqrt(max(0,1-u*u))
            x=u*side
            # Close the upper lid further than the lower. Incline the
            # corner nearest the muzzle, especially in the two mammals.
            angle=-.044*x if bird else -.137*x-.036*x*x
            base=angle+edge*(.935 if bird else (.809 if upper else .861))
            base+=.036*sin(u*4.6+.6)*arch
            seam=angle-.237+.056*sin(x*3.61)+.089*u*u
            return arch*((1-amount)*base+amount*seam)
        def make(amount):
            rng=random.Random(3217+edge+11*h)
            rows=[]
            for i in range(17):
                f=i/16
                row=[]
                for u in np.linspace(-1,1,65):
                    arc=sqrt(max(0,1-u*u))
                    v0=edge*(1.165+.045*sin(9*u))*arc
                    v=v0*(1-f)+line(u,amount)*f
                    furrow=.081*cos(19*f+1.2*sin(4.24*u))*(1-.331*amount)+.016*sin(48*f+u*3)
                    offset=.092+.19*exp(-((f-.83)/.126)**2)+furrow
                    offset*=.59+.41*arc
                    # Bury the rim only beyond the cornea. A falloff based
                    # on row number can let the iris poke through a blink.
                    x=u*(1.103-.103*f)
                    distance=sqrt(x*x+v*v)
                    sink=.49*max(0,min(1,(distance-1.023)/.129))
                    row.append(at(x,v,max(.072,offset)-sink))
                rows.append(row)
            rings(rows,lambda i,j:lip if i>=14 else fold,False,False)
            # Taper the meniscus into the corners. Wet edge and lashes
            # travel with the aperture, including the half-closed poses.
            path=[];width=[]
            for i in range(65):
                u=sin((i/64-.5)*3.107)
                v=line(u,amount)
                arc=sqrt(1-u*u)
                path.append(at(u,v,.147+.04*arc))
                width.append(tall*(.004+.029*arc**.83))
            tube(path,width,lip,7)
            if not upper:
                tube([q+V((0,h*tall*.024,tall*.031)) for q in path],
                     [r*(.248+.091*sin(j*.17)) for j,r in enumerate(width)],moist,6)
            if not bird or upper:
                count=29 if bird else (118 if upper else 31)
                for j in range(count):
                    u=rng.uniform(-.922,.934)
                    arc=sqrt(1-u*u)
                    q=at(u,line(u,amount)+edge*.045*arc,.17)
                    size=(.159 if bird else (.63 if upper else .21))*tall
                    length=size*rng.uniform(.46,1.21)*arc
                    slope=edge*((.56 if upper else .384)-1.38*amount)
                    d=V((u*.36+rng.uniform(-.19,.16),h,slope+rng.uniform(-.2,.17)))
                    bend=V((u*.09,-.26*h,edge*.439))*length
                    r=tall*rng.uniform(.006,.012)
                    tube([q,q+d*length*.46,q+d*length*.81+bend*.26,q+d*length+bend],
                         [r,r*.82,r*.52,.000044],rng.choice(lashes),4)
        make(0)
        obj=finish(name+' • sliding lid',root,origin=origin)
        # A very dark limbus falls under the skin at the orbital rim.
        # The UV patch unfolds with the lid. The dense folds near the
        # brow come from the same hide or plumage as the adjacent face.
        pixels=[];shade=[]
        for i in range(17):
            f=i/16
            for j in range(65):
                u=j/32-1
                if bird:uv=548+72*u,131+34*f+9*u*u
                elif deer:uv=822+70*u,637+41*f+16*u*u
                else:uv=830+62*u,312+59*f+16*u*u+7*u
                pixels.append(uv)
                k=(.079+.58*sin(f*pi)**.64)*(1-.48*abs(u)**4)
                k*=.83+.17*cos(f*24+2*sin(u*4))
                k*=.76 if upper else .62
                shade.append((k,k*.974,k*.952,1))
        rest=len(obj.data.vertices)-len(pixels)
        attach_uv(obj,pixels+[(0,0)]*rest)
        dye=obj.data.color_attributes.new(name='Under the brow',type='FLOAT_COLOR',domain='POINT')
        dye.data.foreach_set('color',np.array(shade+[(1,1,1,1)]*rest,np.float32).ravel())
        nt=fold.node_tree
        att=nt.nodes.new('ShaderNodeVertexColor');att.layer_name=dye.name;att.location=(-619,503)
        scale=nt.nodes.new('ShaderNodeMixRGB');scale.location=(-251,492)
        scale.blend_type='MULTIPLY';scale.inputs[0].default_value=1
        p=nt.nodes['Principled BSDF'].inputs['Base Color']
        nt.links.new(p.links[0].from_socket,scale.inputs[1])
        nt.links.new(att.outputs[0],scale.inputs[2])
        nt.links.new(scale.outputs[0],p)
        # Smoother, longer opening than closure. Unit intervals correspond
        # to stored geometry rather than a straight chord through the globe.
        for n in range(1,5):
            make(n*.25)
            delta=np.asarray(vs)-vertex_array(obj)
            batch()
            poses=[]
            for t in blink_times:
                for dt,q in [(-4,0),(-3,.077),(-2,.382),(-1,.786),(0,1),
                             (1,.972),(2,.614),(3,.271),(4,.088),(5,0)]:
                    poses.append(((round(t*24)+dt)/24,max(0,1-abs(q*4-n))))
            flex(obj,'Closure %d%%'%(25*n),lambda *_:delta.T,poses)
        if not upper and not bird:
            for j in range(4):
                u=side*(.966-.016*j)
                v=line(u,0)*.46
                ball(at(u,v,.072),(.00071,.00058,.00109-.00017*j),canthus,10)
            finish(name+' • inner corner',root,origin=origin)
