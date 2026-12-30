import bpy, os, re, json, math, bmesh
from pathlib import Path
# A fresh Blender export must never overwrite the historical input snapshot.
export_dir = Path(__file__).resolve().parents[2] / 'outputs' / 'modular-generator' / 'new-exports' / Path(__file__).parent.name
export_dir.mkdir(parents=True, exist_ok=True)
from mathutils import Vector
from collections import Counter
p=export_dir
data={}
cache={}
for c in bpy.data.collections:
 if len(c.objects)==0:continue
 obs=[]
 for o in c.objects:
    if o.type!='MESH':continue
    M=o.matrix_basis
    bounds=[[round(min(t),6),round(max(t),6)] for t in zip(*(M@Vector(x) for x in o.bound_box))]
    if o.data not in cache:
        b=bmesh.new();b.from_mesh(o.data)
        if len(b.faces)>0:
            bmesh.ops.recalc_face_normals(b,faces=list(b.faces))
            vol=abs(b.calc_volume())
        else:vol=0
        closed=all(e.is_manifold for e in b.edges)
        cache[o.data]=(vol,closed)
        b.free()
    vol,closed=cache[o.data]
    obs.append([o.name,bounds,round(abs(vol*M.determinant()),9),closed])
 data[c.name]=obs
key=bpy.path.basename(bpy.data.filepath).split('.')[0]
(p/"parts.json").write_text(json.dumps(data))
print(key,len(data))
