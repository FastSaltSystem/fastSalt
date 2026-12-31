from pathlib import Path
import bpy,bmesh,json
repo=next(a for a in Path.cwd().parents if a.name=='calculations').parents[1]/'fastSaltModels'
# Standalone full five-section D-095 welded set, access variant and one circular repeat.
data=[]
for kind,p in [('welded','baselines/sg-lower-covers-2026-12-31/WISTR-lower-assembly.blend'),('access','baselines/sg-secondary-access-2026-12-31/WISTR-secondary-access.blend'),('round','outputs/sg-skirtless/WISTR-skirtless.blend')]:
 bpy.ops.wm.open_mainfile(filepath=str(repo/p),load_ui=False)
 C=bpy.data.collections
 if kind=='round':groups=[C[x] for x in ['07 | Drilled circular sheets','08 | Hemispherical chambers','09 | Peripheral fasteners','10 | Nozzle joints','11 | Fixed branch connections']]
 else:
  groups=[c for c in C['Study | Module with fixed rims'].children if c.name[:2] in ['01','02','03','04','12']]
  if kind=='access':groups.extend([C['Access | Eight removable plugs'],C['Access | Eight hollow saddles']])
 for c in groups:
  print(kind,c.name,len(c.objects),[o.name for o in c.objects][:5])
  for o in c.objects:
   if o.type!='MESH':continue
   if c.name.startswith('01') and 'Spread' not in o.name: continue
   bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world)
   bad=sum(not e.is_manifold for e in bm.edges)
   bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
   vol=bm.calc_volume(signed=True)
   assert bad==0 and vol>0,(o.name,bad,vol)
   xmax=max(abs(v.co.x) for v in bm.verts)
   xmin=min(abs(v.co.x) for v in bm.verts)
   data.append(dict(model=kind,file=p,group=c.name,name=o.name,volume_m3=vol,nonmanifold=bad,dim=list(o.dimensions),xmin=xmin,xmax=xmax))
   bm.free()
Path('parts.json').write_text(json.dumps(data,indent=1))
