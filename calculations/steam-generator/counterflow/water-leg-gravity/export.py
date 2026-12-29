"""Extract the actual spread legs including the full water U return, mm."""
import bpy, json, numpy as np
from pathlib import Path
path=Path(__file__).resolve().parent
g=bpy.data.collections['01  Water and steam U tubes']
assert len(g.objects)==126
data={}
for o in g.objects:
    idx=int(o.name.split('slot ')[1].split('.')[0])
    x=np.array([tuple(v.co) for v in o.data.vertices]).reshape(2,-1,48,3)*1000
    mid=x[0].mean(axis=1)
    assert np.allclose(np.linalg.norm(x-mid[:,None,:],axis=-1),np.array([12,10])[:,None,None],atol=.001)
    assert np.allclose(mid[:,1],0,atol=.001)
    center=mid[:,[0,2]]
    assert center[0,0]<0<center[-1,0] and min(center[1:-1,1])>0
    center[[0,-1],1]=0
    samples=np.round(center,4).tolist()
    if idx in data:assert samples==data[idx]
    data[idx]=samples
assert sorted(data)==list(range(14))
levels=sorted(set(round(o.location.z*1000,2) for o in bpy.data.collections["Twin top | straps"].objects))
print(levels,len(data[13]),data[13][:12],data[13][-2:])
(path/'paths.json').write_text(json.dumps(dict(levels=levels,paths=[data[i] for i in range(14)])))
