"""Run in Blender on the bottom-entry model. Store only cross sections, no source edits."""
import bpy, json, math
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parent
module=bpy.data.collections['Repeat | 126 water U + 144 salt + 64 air']
def dims(o):
    return [(min(v),max(v)) for v in zip(*(o.matrix_basis@Vector(p) for p in o.bound_box))]
import numpy as np
def trace(o,z):
    # Retrieve the crossing edges of every face. Walk each closed contour.
    low,high=dims(o)[2]
    if low>z or high<z:return []
    me=o.data
    if me not in arrays:
        v=np.empty((len(me.vertices),3),np.float32)
        me.vertices.foreach_get('co',v.ravel())
        ed=np.empty((len(me.edges),2),np.int32)
        me.edges.foreach_get('vertices',ed.ravel())
        arrays[me]=(v,ed)
    coords,edges=arrays[me]
    M=np.array(o.matrix_basis)
    heights=coords@M[2,:3]+M[2,3]
    mask=heights<z
    active=np.where(mask[edges[:,0]]!=mask[edges[:,1]])[0]
    if not len(active):return []
    if me not in links:
        adj=[[] for i in me.edges]
        for f in me.polygons:
            for i in f.loop_indices:adj[me.loops[i].edge_index].append(f.index)
        links[me]=adj
    chain={}
    faces={}
    for i in active:
        for j in links[me][i]:faces.setdefault(j,[]).append(i)
    for pair in faces.values():
        if len(pair)!=2:continue
        for i,j in [pair,pair[::-1]]:chain.setdefault(i,[]).append(j)
    curves=[]
    while chain:
        i=next(iter(chain));pts=[]
        while i in chain:
            p,q=edges[i]
            r=(z-heights[p])/(heights[q]-heights[p])
            pt=M[:2,:3]@(coords[p]+r*(coords[q]-coords[p]))+M[:2,3]
            pts.append(tuple(pt))
            opts=chain.pop(i)
            i=next((j for j in opts if j in chain),None)
        if len(pts)>2:curves.append(pts)
    return sorted(curves,key=lambda ps:-abs(sum(x*r-y*q for (x,y),(q,r) in zip(ps,ps[1:]+ps[:1]))))
arrays={};links={}
def geom(pts):
    ps=np.asarray(pts,dtype=float)
    area=abs(np.sum(ps[:,0]*np.roll(ps[:,1],-1)-ps[:,1]*np.roll(ps[:,0],-1)))/2
    return area,np.linalg.norm(ps-np.roll(ps,1,axis=0),axis=1).sum()
air=[o for o in module.objects if 'Air | row' in o.name]
assert len(air)==64
profiles=[geom(trace(o,3.)[-1]) for o in air]
L=np.mean([dims(o)[2][1]-dims(o)[2][0] for o in air])
A,perim=np.mean(profiles,axis=0)
zvals=[.8001,1.11,1.31,1.51,1.71,1.91,2.06,2.16,2.23,2.28,2.302,2.319,2.337,2.350,2.36,2.367,2.37199]
rows=[]
for z in zvals:
    # A single leg spans from center post to the outermost tube surface.
    # Use one full 442.8 mm repeat, and record the modeled casing separately.
    data=[]
    for o in module.objects:
        if dims(o)[0][1]<0 or o in air:continue
        p=next((q for q in trace(o,z) if sum(x for x,y in q)>0),None)
        if p:data.append((*geom(p),max(x for x,y in p)))
    assert len(data)==198,len(data)
    A0,W,X=np.array(data,dtype=float).T
    span=max(X)-.0965
    casing=np.interp(z,[0,1.1,1.92,2.372],[1.10,1.10,.82,.49])
    interior=.4428*span-sum(A0)
    rows.append(dict(z=z,span=span,inside=interior*50,full=50*((casing-.0965)*.4428-sum(A0)),wet=50*(sum(W)+.4428)))
    print(z,rows[-1]['inside'],rows[-1]['full'],flush=True)
(root/'geometry.json').write_text(json.dumps(dict(area=A,perimeter=perim,length=L,per_bank=len(air)*25,approach=rows),indent=2,default=float))
