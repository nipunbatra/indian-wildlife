"""First Light. Run with Blender 5.3, e.g. blender -b -t 12 -P art/build.py -- scene.blend"""
import bpy, os, sys, random, math, time
from mathutils import Vector as V, Euler, Matrix, noise
from math import pi, sin, cos, sqrt, exp, radians, atan2
from random import uniform as R, choice as pick, random as rand
from pathlib import Path
import numpy as np
random.seed(68)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.name="First Light | India"
S.render.engine='CYCLES'
S.render.fps=24
S.render.use_motion_blur=True
S.render.motion_blur_shutter=.569
S.frame_end=768
S.render.resolution_percentage=100
S.render.resolution_x=7680
S.render.resolution_y=4320
S.render.image_settings.file_format='PNG'
S.render.image_settings.color_mode='RGB'
S.render.image_settings.color_depth='16'
S.render.image_settings.compression=18
S.cycles.max_bounces=5
S.cycles.diffuse_bounces=2
S.cycles.glossy_bounces=3
S.cycles.sample_clamp_indirect=3
S.cycles.samples=64
# Stable subpixel sampling for foliage, quill tips and facial hairs.
S.cycles.use_animated_seed=False
S.cycles.pixel_filter_type='BLACKMAN_HARRIS'
S.cycles.filter_width=2.26
S.cycles.adaptive_threshold=.025
S.cycles.use_denoising=True
S.cycles.denoising_use_gpu=True
S.view_settings.look='AgX - Medium High Contrast'
S.world=bpy.data.worlds.new('Skylight')
S.world.use_nodes=True
W=S.world.node_tree.nodes.get('Background')
W.inputs[0].default_value=(.621,.749,.87,1)
W.inputs[1].default_value=.467
X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
def rgb(c):
    return tuple((int(c[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def mat(name,color,metal=0,rough=.49,light=0,grain=0,film=0,glaze=0):
    m=bpy.data.materials.new(name)
    m.diffuse_color=rgb(color)
    m.use_nodes=True
    n=m.node_tree.nodes
    p=n.get("Principled BSDF")
    for k,v in [('Base Color',rgb(color)),('Metallic',metal),('Roughness',rough),('Emission Color',rgb(color)),('Emission Strength',light),('Coat Weight',glaze),('Thin Film Thickness',film),('Thin Film IOR',1.48)]:
        p.inputs[k].default_value=v
    if grain:
        link=m.node_tree.links.new
        t=n.new("ShaderNodeTexNoise")
        t.location=(-680,-30)
        t.inputs['Scale'].default_value=grain
        t.inputs['Detail'].default_value=4
        b=n.new("ShaderNodeBump")
        b.location=(-290,-110)
        b.inputs['Strength'].default_value=.32
        b.inputs['Distance'].default_value=.24/grain
        link(t.outputs[0],b.inputs["Height"])
        link(b.outputs['Normal'],p.inputs['Normal'])
        tex=n.new("ShaderNodeTexCoord")
        tex.location=(-960,0)
        link(tex.outputs["Object"],t.inputs["Vector"])
        mix=n.new("ShaderNodeMixRGB")
        mix.location=(-300,190)
        mix.inputs[1].default_value=tuple(x*.34 for x in rgb(color))
        mix.inputs[2].default_value=tuple(x*1.4 for x in rgb(color))
        link(t.outputs[0],mix.inputs[0])
        link(mix.outputs[0],p.inputs[0])
    return m
def palette(name,colors,*args,**kw):
    return [mat(name+' '+str(i+1),c,*args,**kw) for i,c in enumerate(colors.split())]
def group(name):
    global C
    C=bpy.data.collections.new(name)
    S.collection.children.link(C)
def rig(name,xyz,parent=None):
    o=bpy.data.objects.new(name,None)
    C.objects.link(o)
    o.empty_display_size=.16
    o.location=xyz
    if parent:o.parent=parent
    return o
def key(o,k,t,value):
    setattr(o,k,value)
    o.keyframe_insert(data_path=k,frame=round(24*t)+1)
def batch():
    global vs,fs,mi,ms
    vs=[];fs=[];mi=[];ms={}
batch()
def face(v,m):
    fs.append(v);mi.append(ms.setdefault(m,len(ms)))
def finish(name,parent=None,smooth=True,origin=(0,0,0)):
    if not vs:return
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(vs,[],fs)
    for m in ms:mesh.materials.append(m)
    mesh.polygons.foreach_set('material_index',np.array(mi,dtype=np.int32))
    if smooth:mesh.polygons.foreach_set('use_smooth',np.ones(len(fs),dtype=bool))
    mesh.update()
    obj=bpy.data.objects.new(name,mesh)
    C.objects.link(obj)
    if parent:
        obj.parent=parent
        obj.location=-V(origin)
    batch()
    return obj
def rings(rows,m,closed=True,cap=True):
    n=len(rows[0]);start=len(vs)
    for i,row in enumerate(rows):
        a=len(vs)
        vs.extend(row)
        if i:
            for j in range(n if closed else n-1):
                k=(j+1)%n
                face((a-n+j,a-n+k,a+k,a+j),m(i,j) if callable(m) else m)
    if cap:
        face(tuple(range(start+n-1,start-1,-1)),m(0,0) if callable(m) else m)
        face(tuple(range(a,a+n)),m(len(rows),0) if callable(m) else m)
def smooth(points,steps):
    p=[V(q) if len(q)<=4 else np.array(q) for q in points]
    if steps<=1:return p
    a=[p[0]]+p+[p[-1]]
    out=[]
    for i in range(len(p)-1):
        v,w,x,y=a[i:i+4]
        for j in range(steps):
            t=j/steps
            out.append(w+.5*t*((x-v)+t*((2*v-5*w+4*x-y)+t*(3*(w-x)+y-v))))
    return out+[p[-1]]
def profile(data,m,n=32,steps=4,axis='z',mod=None):
    rows=[]
    for i,(x,y,z,r,d) in enumerate(smooth(data,steps)):
        o=V((x,y,z))
        u,v=(X,Y) if axis=='z' else ((Y,Z) if axis=='x' else (Z,X))
        rows.append([o+(u*(max(.0001,r)*cos(a))+v*(max(.0001,d)*sin(a)))*(mod(i,a) if mod else 1) for a in (j*2*pi/n for j in range(n))])
    rings(rows,m)
def ball(pt,rad,m,n=16,rot=None,rough=0):
    o=V(pt)
    a,b,c=rad if type(rad) in (tuple,list,V) else (rad,)*3
    u,v,w=(X,Y,Z) if rot is None else [Euler(rot).to_matrix()@q for q in (X,Y,Z)]
    k=max(n//2,4)
    rows=[]
    for i in range(k+1):
        t=(i/k-.5)*(pi-.001)
        rows.append([o+((u*(a*cos(j*2*pi/n))+v*(b*sin(j*2*pi/n)))*cos(t)+w*(c*sin(t)))*(R(1-rough,1+rough) if rough else 1) for j in range(n)])
    rings(rows,m)
def tube(points,r,m,n=7,steps=1,flat=1,ref=None):
    p=smooth([(*q,rad) for q,rad in zip(points,r if isinstance(r,(list,tuple)) else [r]*len(points))],steps)
    w=ref
    rows=[]
    for i,q in enumerate(p):
        a=(p[min(i+1,len(p)-1)].xyz-p[max(i-1,0)].xyz).normalized()
        if w is None or abs(a.dot(w))>.998:w=Z if abs(a.z)<.9 else Y
        u=w.cross(a).normalized(); w=a.cross(u)
        rows.append([q.xyz+(u*cos(j*2*pi/n)+w*(flat*sin(j*2*pi/n)))*max(.00005,q.w) for j in range(n)])
    rings(rows,m)
def ribbon(p,w,m):
    rings([[v-t,v+t] for v,t in zip(p,w)],m,False,False)
def leaf(p,d,side,width,bend,m,vein=None,detail=6,flute=.13,power=.8):
    p,d,bend,side=map(V,(p,d,bend,side))
    side.normalize()
    u=d.cross(side).normalized()
    rows=[];mid=[]
    for i in range(detail+1):
        t=i/detail
        a=width*max(.002,sin(pi*t))**power
        o=p+d*t+bend*(4*t*(1-t))
        mid.append(o)
        rows.append([o+side*(a*j)+u*(a*flute*abs(j)) for j in (-1,0,1)])
    rings(rows,m,False,False)
    if vein:tube(mid,[width*.025*(1-i/detail)+.00022 for i in range(detail+1)],vein,4)
def add_camera(name,pt,target,width,stop=0):
    cam=bpy.data.cameras.new(name)
    o=bpy.data.objects.new(name,cam);C.objects.link(o)
    o.location=pt
    direct=V(target)-V(pt)
    o.rotation_euler=direct.to_track_quat('-Z','Y').to_euler()
    cam.lens=36*direct.length/width
    cam.clip_end=200
    if stop:
        cam.dof.use_dof=True
        cam.dof.focus_distance=direct.length
        cam.dof.aperture_fstop=stop
        cam.dof.aperture_blades=9
    return o
group('01   /   Camera & sunlight')
S.camera=add_camera('Lake • Master',(0,-16,3.85),(0,.15,2.13),10.42,3.18)
def light(name,pt,target,power,col,size,typ='AREA'):
    l=bpy.data.lights.new(name,typ)
    l.energy=power
    l.color=rgb(col)[:3]
    if typ=='AREA':
        l.shape='DISK';l.size=size
    else:l.angle=radians(size)
    o=bpy.data.objects.new(name,l)
    C.objects.link(o)
    o.location=pt
    o.rotation_euler=(V(target)-V(pt)).to_track_quat('-Z','Y').to_euler()
    return o
light('Dawn • rim',(-4.6,12,4.1),(0,0,0),5.87,'ffdaaa',3.05,'SUN')
light('Silk • soft key',(-4,-5,6),(0,0,1.6),276,'fff4d9',5.56)
light('Water • bounce',(4,-3,3),(0,0,1.65),152,'bee5fb',4.52)
light('Amber • edge',(-1,2,5),(0,0,2),248,'ffca89',3.16)
gold=mat('Brushed gold','f5b645',.71,.3,.09,80)
bright=mat('Champagne','ffe397',.62,.27,.17)
ink=mat('Obsidian','071221',.1,.2,glaze=.4)
bone=mat('Ivory','fff1ce',.06,.36)
amber=mat('Topaz','be6224',.41,.28,glaze=.4)
black=mat('Kohl','090f16',0,.52)
catch=mat('Catchlight','fffce5',0,.3,2)
def source(name):
    p=Path(__file__).resolve().with_name(name+'.py')
    exec(compile(p.read_text(),str(p),'exec'),globals())
source('motion')
source('pigment')
source('peacock')
source('herd')
source('lake')
source('breeze')
source('shots')
source('morning')
source('visitor')
source('bank')
S.frame_set(768)
for a in bpy.context.screen.areas:
    if a.type=='VIEW_3D':
        s=a.spaces.active
        s.overlay.show_overlays=False
        s.region_3d.view_perspective='CAMERA'
        s.shading.color_type='MATERIAL'
        s.shading.light='STUDIO'
        s.clip_end=250
S.cycles.device='GPU'
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
bpy.context.preferences.filepaths.save_version=0
print('Built',sum(len(o.polygons) for o in bpy.data.meshes),'faces',flush=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)
