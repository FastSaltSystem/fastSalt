"""Run with Blender on the removable-covers scene. Measure envelope solids only."""
import bpy
import bmesh
from pathlib import Path
import json
import math
import sys

HERE = Path(__file__).resolve().parent
data = {}
scene = bpy.data.scenes.get('01 | Seated covers') or bpy.data.scenes['04   Building | gas connections']
for o in scene.objects:
    if not (o.name.endswith(' | recessed underside') or o.name.endswith('outlet jacket')):
        continue
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.transform(o.matrix_world)
    assert all(e.is_manifold for e in bm.edges)
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    z = [v.co.z for v in bm.verts]
    data[o.name] = dict(envelope_m3=round(abs(bm.calc_volume()),6),
                        height_m=round(max(z)-min(z),5))
    if o.name.startswith('Insulation '):
        # Highest point of a bottom relief, with all pickups now on top.
        top=max(z)
        roof=max(h for h in z if h < top-.0001)
        data[o.name].update(min_vertical_depth_mm=round((top-roof)*1000,2),
                            top_m=round(top,5),highest_recess_m=round(roof,5))
    bm.free()
assert len(data)==7, list(data)
print(data)
file=HERE/'cover-envelopes.json'
if '--refresh' in sys.argv:
    file.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
expected=json.loads(file.read_text())
assert expected.keys()==data.keys()
for k,v in expected.items():
    for field,val in v.items():
        assert math.isclose(val,data[k][field],abs_tol=2e-5)
