"""Run in Blender on the transverse plenum model. Sample pipe ring centers in metres."""
import bpy, json, numpy as np
from pathlib import Path
col=bpy.data.collections
out={}
for k in 'ABC':
    group=col['Loop '+k+' | new connections']
    for ob in group.objects:
        if not ob.name.startswith(k) or ob.type!='MESH':continue
        if not (ob.name.split('.')[0].endswith((' supply',' suction',' collector',' tie')) or ob.name.split('.')[0]==k+' cold'):continue
        pts=np.array([ob.matrix_world@v.co for v in ob.data.vertices],dtype=float)
        n=64 if ob.name.split('.')[0]==k+' cold' else 48
        assert len(pts)%n==0
        path=pts.reshape(-1,n,3).mean(axis=1)
        out[ob.name.split('.')[0]]=dict(length=round(sum(np.linalg.norm(np.diff(path,axis=0),axis=1)),6),
            ends=path[[0,-1]].round(5).tolist())
assert len(out)==27
Path(__file__).with_name('routes.json').write_text(json.dumps(out,indent=2)+'\n')
