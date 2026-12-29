"""Blender 5.2.2. Export single copies of the U and salt paths of scene 38."""
import bpy, numpy as np,json
from pathlib import Path
p=Path(__file__).resolve().parent
groups=bpy.data.collections
def meshes(label):
    return {o.data for o in groups[label].objects}
def coords(d):
    a=np.empty(len(d.vertices)*3,dtype='f')
    d.vertices.foreach_get('co',a)
    return a.reshape(2,-1,48,3).transpose(1,0,2,3).astype(float)*1000
def extract(d):
    v=coords(d)
    c=v[:,0].mean(axis=1)
    x,y,z=(v-c[:,None,None,:]).transpose(3,0,1,2)
    u=(x*x[:,:,:1]+z*z[:,:,:1])/np.hypot(x[:,:,:1],z[:,:,:1])
    b=np.roll(u,-1,axis=-1);a=np.roll(y,-1,axis=-1)
    cross=u*a-b*y
    def section(q):return abs((cross*q).sum(axis=-1))
    area=section(.5)
    ix=section((u*u+b*b+u*b)/12)
    iy=section((y*y+a*a+y*a)/12)
    diff=lambda t:t[:,0]-t[:,1]
    return np.c_[c[:,0],c[:,2],diff(area),area[:,1],diff(ix),diff(iy)]
water=sorted([extract(d) for d in meshes('Counterflow | widened water U tubes')],key=lambda r:r[0,0],reverse=True)
for w in water:
    w[[0,-1],1]=0
    w[:,2:]=np.pi*np.array([44,100,2684,2684])
assert len(water)==14 and abs(water[0][0,0]+209)<.001
salt={}
for o in groups['Split | mirrored salt paths'].objects:
    key=o.name.split('Salt ')[-1].split(' |')[0]
    if key in salt:continue
    salt[key]=extract(o.data)[1:-1].round(5).tolist()
print(list(salt))
assert len(salt)==18
air=extract(next(iter(meshes('Assembly | Air tubes'))))
print(air)
levels=sorted({round(o.location.z*1000,2) for o in groups['Assembly | local bands'].objects})
boxes=[]
for o in groups['Complete | hollow steel'].objects:
    v=np.array([v.co[:] for v in o.data.vertices])*1000
    boxes.append([*np.ptp(v,axis=0),np.min(v[:,2]),np.ptp(np.unique(abs(v[:,0])))])
boxes=np.unique(np.round(boxes,2),axis=0)
print(boxes,levels)
assert len(boxes)==2 and len(levels)==5
(p/'inputs.json').write_text(json.dumps(dict(boxes=boxes.tolist(),levels=levels,water=[w.round(5).tolist() for w in water],salt=salt,air=air.round(5).tolist())))
