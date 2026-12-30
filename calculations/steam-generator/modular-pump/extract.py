"""Run in Blender on the transverse plenum or installed gallery pump model. Sample pipe ring centers in metres."""
import bpy, json, sys, numpy as np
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
        if ob.get('nozzle_jacket'):
            # The installer splits the last 64 edges. Blender appends the
            # intermediate bare-neck ring after the original terminal face.
            assert n==64 and abs(path[-1,0]-path[-2,0]-.28)<1e-4
            path[[-2,-1]]=path[[-1,-2]]
        out[ob.name.split('.')[0]]=dict(length=round(sum(np.linalg.norm(np.diff(path,axis=0),axis=1)),6),
            ends=path[[0,-1]].round(5).tolist())
assert len(out)==27
dest=Path(__file__).with_name('routes.json')
if '--verify' in sys.argv:
    reference=json.loads(dest.read_text())
    assert reference.keys()==out.keys()
    for name,actual in out.items():
        for key in ('length','ends'):
            assert np.allclose(actual[key],reference[name][key],rtol=0,atol=.0001), (name,key)
    print('Verified all 27 route lengths and endpoints within 0.1 mm')
else:
    dest.write_text(json.dumps(out,indent=2)+'\n')
