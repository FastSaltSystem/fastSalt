"""Extract existing generator components, once per mesh and placement."""
import bpy,bmesh,json
from pathlib import Path
# A fresh Blender export must never overwrite the historical input snapshot.
export_dir = Path(__file__).resolve().parents[2] / 'outputs' / 'modular-generator' / 'new-exports' / Path(__file__).parent.name
export_dir.mkdir(parents=True, exist_ok=True)
from mathutils import Vector
cache={}
def vol(o):
    if o.data not in cache:
        b=bmesh.new()
        b.from_mesh(o.data)
        closed=all(e.is_manifold for e in b.edges)
        bmesh.ops.recalc_face_normals(b,faces=list(b.faces))
        cache[o.data]=(abs(b.calc_volume()),closed)
        b.free()
    value,closed=cache[o.data]
    return value*abs(o.matrix_basis.determinant()), closed
def snapshot(c):
    items=[]
    for o in c.objects:
        if o.instance_collection:
            items.append([o.name,o.instance_collection.name])
        elif o.type=='MESH':
            limits=[[round(min(t),6),round(max(t),6)] for t in zip(*(o.matrix_basis@Vector(x) for x in o.bound_box))]
            v,closed=vol(o)
            items.append([o.name,limits,v,closed])
    return dict(children=[a.name for a in c.children],items=items)
d={}
def collect(c):
    if c.name in d:return
    d[c.name]=snapshot(c)
    for o in c.objects:
        if o.instance_collection:collect(o.instance_collection)
    for a in c.children:collect(a)
for k in ['X2 | Generator with headers and covers','J | Three braced bays across A and B','Frame | three longitudinal I beams','Frame | plenum posts and shoes','Air | two open damper cassettes','Secondary | twenty branch pairs per bank','K | Removable side panel envelopes']:
    collect(bpy.data.collections[k])
(export_dir/'geometry.json').write_text(json.dumps(d))
for k,g in sorted(d.items()):
    meshes=[a for a in g['items'] if len(a)==4]
    if meshes:print(k,len(meshes),round(sum(a[2]*7850 for a in meshes),2),'open',sum(not a[3] for a in meshes))
