"""Local deformations authored as native, editable Blender shape keys."""
def flex(obj,name,offset,curve):
    if obj.data.shape_keys is None:
        obj.shape_key_add(name='At rest')
    basis=obj.data.shape_keys.key_blocks[0]
    k=obj.shape_key_add(name=name,from_mix=False)
    co=np.empty((len(basis.data),3),dtype=np.float32)
    basis.data.foreach_get('co',co.ravel())
    delta=offset(*co.T)
    co+=np.stack(np.broadcast_arrays(*delta),axis=-1)
    k.data.foreach_set('co',co.ravel())
    k.slider_min=-1
    for t,a in curve:key(k,'value',t,a)
    return k

def ease(x):
    u=np.clip(x,0,1)
    return u*u*(3-2*u)

def anchored(name,parent,pivot,origin=(0,0,0)):
    # Move the origin to the hinge while keeping all the authored coordinates.
    obj=finish(name,parent)
    obj.data.transform(Matrix.Translation(-V(pivot)))
    obj.location=V(pivot)-V(origin)
    return obj

def blinks(eyelid,seconds):
    for t in seconds:
        for dt,z in [(-.091,.001),(-.041,.59),(0,1.06),(.041,.82),(.125,.001)]:
            key(eyelid,'scale',t+dt,(1,1,z))
