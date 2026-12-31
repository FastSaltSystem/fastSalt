"""Run in Blender with D-095 open. Cold mesh intersections, mm. No model edits."""
from pathlib import Path
import bpy,json,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
def visit(g,t=None):
 for o in g.objects:
  a=t@o.matrix_basis if t is not None else o.matrix_basis
  if o.instance_collection:yield from visit(o.instance_collection,a)
  elif o.type=='MESH':yield o,a
 for c in g.children:yield from visit(c,t)
def tree(v,f):
 return BVHTree.FromPolygons(v,f)
def cylinder(x,y,z,r,H,n=96):
 v=[(x+r*math.cos(i*2*math.pi/n),y+r*math.sin(i*2*math.pi/n),k) for k in (z,z-H) for i in range(n)]
 return tree(v,[list(range(n)),list(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)])
def block(x1,x2,z,h):
 v=[(x,y,k) for k in [z,z-h] for x,y in [(x1,-1117),(x2,-1117),(x2,1117),(x1,1117)]]
 return tree(v,[(0,1,2,3),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)])
targets=[]
for o,t in visit(bpy.data.collections['Study | Module with fixed rims']):
 if min((t@Vector(p)).z for p in o.bound_box)>-.21 or ' | row ' in o.name:continue
 name=o.name.split('.')[0].split(' / ')[-1]
 if 'integral vertical tee' in name or 'half shell' in name:group=name
 elif any(k in name for k in ['gusset','Outrigger','seat','sole','plinth','web','pad','anchor','lug','riser','cap']):group='Frame'
 else:continue
 targets.append((group,tree([1000*(t@v.co) for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons])))
def hits(obj):return sorted({name for name,b in targets if b.overlap(obj)})
records={}
for service,sign,depth,x,h,w,rn,hn,rs,hs in [('Feedwater',-1,214.4,261.9,200,100,145/math.sqrt(3),80,102.5,248),('Steam',1,284.6,296.2,260,110,155/math.sqrt(3),88,107.5,255)]:
 for name,c in [('inner',335),('outer',815)]:
  label=service+' '+name
  result={}
  for j in (-1,1):
   axis=sign*(c+j*x)
   side='inboard' if j<0 else 'outboard'
   rail=block(sign*(c+j*152.5),axis+sign*j*w,-depth-.05,h-.05)
   result[side]={'rail':[k for k in hits(rail) if k!=label+' half shell'],'nut':{},'socket':{}}
   for i in range(10):
    y=(i-4.5)*223.4
    for key,r,l in [('nut',rn,hn),('socket',rs,hs)]:
     collided=hits(cylinder(axis,y,-depth-h,r,l))
     assert label+' half shell' not in collided
     if collided: result[side][key][str(i+1)]=collided
  records[label]=result
  print(label,[(k,v['rail'],len(v['nut']),len(v['socket']),[i for i,x in v['socket'].items() if label+' | integral vertical tee' in x]) for k,v in result.items()])
assert len([k for k,b in targets if 'half shell' in k])==4
Path(__file__).with_name('fit.json').write_text(json.dumps(records,indent=2))
