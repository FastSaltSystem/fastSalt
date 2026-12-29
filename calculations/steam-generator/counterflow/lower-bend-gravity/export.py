import bpy,json
from pathlib import Path
import numpy as np
g=bpy.data.collections["Top entry | salt tubes"]
data={}
for o in g.objects:
    tag=o.name.split(' |')[0].split()[-1]
    if tag in data: continue
    xyz=np.array([tuple(v.co) for v in o.data.vertices]).reshape(2,-1,48,3).transpose(1,0,2,3)*1000
    c=xyz[:,0].mean(axis=1)
    def section(ring,center):
        x,y,z=(ring-center).T
        # In-plane coordinate along the section normal to the centerline.
        u=(x*x[0]+z*z[0])/np.hypot(x[0],z[0])
        b=np.roll(u,-1);d=np.roll(y,-1)
        cross=u*d-b*y
        return abs(cross.sum()/2),abs((cross*(u*u+u*b+b*b)).sum()/12),max(abs(u))
    table=[]
    for pair,cen in zip(xyz,c):
        a,i,h=section(pair[0],cen)
        s,j,_=section(pair[1],cen)
        table.append([cen[0],cen[2],a-s,s,i-j,h])
    data[tag]=np.around(table,5).tolist()
assert len(data)==36
Path('raw.json').write_text(json.dumps(data))
print(list(data)[:3],len(table),table[:2],flush=True)
