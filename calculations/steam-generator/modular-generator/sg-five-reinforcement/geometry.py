"""Temporary contour check, run from Blender after opening WISTR-five-section.blend."""
import bpy,bmesh,json,math
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from math import sqrt,pi,cos,sin,radians
from pathlib import Path
# A fresh Blender export must never overwrite the historical input snapshot.
export_dir = Path(__file__).resolve().parents[2] / 'outputs' / 'modular-generator' / 'new-exports' / Path(__file__).parent.name
export_dir.mkdir(parents=True, exist_ok=True)
out=export_dir
sc=next(s for s in bpy.data.scenes if s.name.startswith('05 |'))
def walk(coll,M=Matrix.Identity(4)):
    for o in coll.objects:
        T=M@o.matrix_basis
        if o.instance_collection:yield from walk(o.instance_collection,T)
        elif o.type=='MESH':
            box=[(min(p),max(p)) for p in zip(*(T@Vector(v) for v in o.bound_box))]
            yield o,T,box
    for g in coll.children:yield from walk(g,M)
meshes=list(walk(sc.collection))
def tree(o,T):
    return BVHTree.FromPolygons([T@v.co for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons])
data={}
N=160
gold=bpy.data.materials.new('Indicative reinforcement')
gold.diffuse_color=(.82,.50,.1,1)
bpy.context.window.scene=next(s for s in bpy.data.scenes if s.name.startswith('01 |'))
for name,s,z,R,b,B,L,h in [('Feedwater',-1,214.4,196.9,45,88,72,45),('Steam',1,284.6,226.2,58,125,103,55)]:
    a=radians(32)
    D=Vector((s*sin(a),0,-cos(a)))
    T=Vector((s*cos(a),0,sin(a)))
    for tag,x,y in [('inner',335,-221.4),('outer',815,221.4)]:
        n=name+' '+tag
        c=Vector((s*x,y,-z))
        vs=[];fs=[]
        # Axis-parallel buildup above the saddle surface. Rings follow shell curvature.
        for i,(r1,r2,h1,h2) in enumerate([(b,B,0,0),(B,L,0,h),(L,b,h,h),(b,b,h,0)]):
            for j in range(32):
                r=r1+(r2-r1)*j/32
                ht=h1+(h2-h1)*j/32
                for k in range(N):
                    t=2*pi*k/N
                    u=r*cos(t)
                    vs.append((c+T*u+Vector((0,r*sin(t),0))+D*(sqrt(R*R-u*u)+ht))*.001)
                    l=(i*32+j)*N
                    m=(l+N)%(128*N)
                    q=(k+1)%N
                    fs.append((l+k,l+q,m+q,m+k))
        me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs)
        ob=bpy.data.objects.new(n+' tapered boss',me)
        bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
        assert all(e.is_manifold for e in bm.edges)
        v=bm.calc_volume();bm.to_mesh(me);bm.free();me.update()
        me.materials.append(gold)
        for p in me.polygons:p.use_smooth=True
        for scn in bpy.data.scenes:
            if scn.name[:2] in ('01','03','04','05'):scn.collection.objects.link(ob)
        bbox=[(min(p),max(p)) for p in zip(*vs)]
        A=tree(ob,Matrix.Identity(4));clashes=[]
        for o,M,box in meshes:
            if o.name in (n+' half shell',n+' side branch'):continue
            if any(b1<a2 or b2<a1 for (a1,b1),(a2,b2) in zip(bbox,box)):continue
            if A.overlap(tree(o,M)):clashes.append(o.name)
        data[n]=dict(mass_kg=v*7850,other_intersections=clashes)
print(data,flush=True)
(out/'fit.json').write_text(json.dumps(data,indent=2))
for scn in bpy.data.scenes:
    if scn.name[:2] in ('01','03'):
        bpy.context.window.scene=scn
        scn.render.resolution_percentage=65
        scn.render.filepath=str(out/(scn.name[:2]+'.png'))
        bpy.ops.render.render(write_still=True)
