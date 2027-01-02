"""Measure the six installed radial tanks in their local planes, after Blender export."""
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT/'reactor/absorber'),str(ROOT/'geometry/models')]
import absorber_layout as layout
import wistr_reactor as reactor
import tank_dimensions as tank


def measure(*, check_ports=True, volumes=None):
    g = tank.GEOMETRY
    ports = tank.ports(reactor.ABSORBER_TUBES['pair_connection_spacing'])
    rows = []
    for i in range(1,7):
        a = math.radians(layout.ROTATION+(i-1)*60)
        radial = Vector((math.cos(a),math.sin(a),0))
        transverse = Vector((-math.sin(a),math.cos(a),0))
        obj = bpy.data.objects[f'reactor.absorber_{i}.rectangular_tank']
        pts = [obj.matrix_world @ v.co for v in obj.data.vertices]
        xs = [v.dot(radial) for v in pts]
        ys = [v.dot(transverse) for v in pts]
        zs = [v.z for v in pts]
        assert abs(min(xs)-tank.START)<1e-5 and abs(max(xs)-tank.END)<1e-5
        assert abs(min(ys)+tank.WIDTH/2)<1e-6 and abs(max(ys)-tank.WIDTH/2)<1e-6
        assert abs(min(zs)-g['absorber_bottom_z_m'])<1e-5 and abs(max(zs)-g['absorber_top_z_m'])<1e-5
        def reflector(part,expected):
            piece = bpy.data.objects[f'reactor.absorber_{i}.'+part]
            assert piece['attachment']==obj.name
            points = [piece.matrix_world @ v.co for v in piece.data.vertices]
            verts = [(v.dot(radial),v.dot(transverse),v.z) for v in points]
            for values, (lo, hi) in zip(zip(*verts),expected,strict=True):
                assert abs(min(values)-lo)<1e-5 and abs(max(values)-hi)<1e-5, piece.name
            return BVHTree.FromPolygons(verts,[list(f.vertices) for f in piece.data.polygons])
        width = (-tank.WIDTH/2,tank.WIDTH/2)
        high = g['plenum_floor_z_m']
        assert abs(high-max(zs)-reactor.LAYERS['top_reflector'])<1e-5
        cap = reflector('top_reflector',[(tank.START,tank.END),width,(max(zs),high)])
        reflector('radial_reflector',[(tank.END,reactor.dimensions()['reflector_radius']),width,(min(zs),high)])
        # Inspect both sides of the one plate and both through-bores for
        # each region in the exported tank, independently of scene visibility.
        local = [(u,v,w) for u,v,w in zip(xs,ys,zs)]
        tree = BVHTree.FromPolygons(local,[list(f.vertices) for f in obj.data.polygons])
        faces = [f for f in obj.data.polygons if all(abs(xs[j]-tank.DIVIDER)<.001 for j in f.vertices)]
        assert len(faces)==2
        for f in faces:
            assert abs(f.area-2*tank.INNER_HALF*(max(zs)-min(zs)-2*tank.WALL))<1e-5
        for pair,(lo,hi) in tank.CHAMBERS.items():
            mid = (lo+hi)/2
            for dx, end in ((-1,lo),(1,hi)):
                point = tree.ray_cast((mid,0,(max(zs)+min(zs))/2),(dx,0,0))[0]
                assert point and abs(point.x-end)<1e-5
            center = (mid,0,(max(zs)+min(zs))/2)
            spans = []
            for axis in range(3):
                direction = Vector((0,0,0))
                direction[axis] = 1
                hits = [tree.ray_cast(center,ray)[0] for ray in (-direction,direction)]
                spans.append(round(hits[1][axis]-hits[0][axis],6))
            target = (hi-lo,2*tank.INNER_HALF,g['active_height_m']-2*tank.WALL)
            assert all(abs(a-b)<1e-6 for a,b in zip(spans,target)),spans
            if volumes is not None:
                volumes.append(dict(tank=i,chamber='primary' if pair=='centre' else 'secondary',
                                    inside_m=spans,volume_L=round(math.prod(spans)*1000,8)))
            x = ports[pair,'a']
            for offset,clear in [(0,True),(g['gas_tube_od_m']/2,True),
                                 (g['reflector_gas_hole_diameter_m']/2+.0001,False)]:
                hit = cap.ray_cast((x+offset,0,max(zs)-.001),(0,0,1),high-max(zs)+.002)[0]
                assert (hit is None)==clear
            if not check_ports:
                continue
            for service,bottom in [('inlet',True),('chamber_gas',False)]:
                item = bpy.data.objects[f'reactor.absorber_tubes_{i}.{pair}_{service}']
                points = [item.matrix_world @ v.co for v in item.data.vertices]
                level = min(zs) if bottom else max(zs)
                edge = [pt.dot(radial) for pt in points if abs(pt.z-level)<1e-5]
                assert edge and tank.START<min(edge)<max(edge)<tank.END,item.name
                port = (min(edge)+max(edge))/2
                assert abs(port-ports[pair,'b' if bottom else 'a'])<1e-5
                # The collar is external. Compare the actual opening to the cavity.
                bore = .023 if bottom else .0105
                assert lo < port-bore and port+bore < hi
                dz = 1 if bottom else -1
                assert tree.ray_cast((port,0,level-.01*dz),(0,0,dz),.04)[0] is None
                assert tree.ray_cast((port+.026*dz,0,level-.01*dz),(0,0,dz),.04)[0] is not None
            inlet = bpy.data.objects[f'reactor.absorber_tubes_{i}.{pair}_inlet']
            lip = [transverse.dot(inlet.matrix_world @ v.co) for v in inlet.data.vertices]
            assert abs(min(lip)+.031)<1e-6 and abs(max(lip)-.031)<1e-6
        # Micrometre rounding suppresses rotation noise in the baked world mesh.
        rows.append([obj.name, *[round(v,6) for v in (max(xs)-min(xs),max(ys)-min(ys),
                                                     max(zs)-min(zs),min(zs),max(zs))]])
    return rows


if __name__ == '__main__':
    scene = 'geometry/outputs/absorber-system/WISTR-absorber-system-full.blend'
    bpy.ops.wm.open_mainfile(filepath=str(ROOT/scene),load_ui=False)
    volumes = []
    report = dict(scene=scene,columns=['name','radial_m','width_m','height_m','bottom_z_m','top_z_m'],
                  objects=measure(volumes=volumes),chambers=volumes,reflectors_checked=12,gas_passages_checked=12,inlet_collar_od_m=.062,
                  inner_radius_m=tank.START,outer_radius_m=tank.END,
                  divider_radius_m=tank.DIVIDER,divider_thickness_m=tank.THICKNESS,
                  partitions_checked=6,through_ports_checked=24)
    (ROOT/tank.GEOMETRY['tank_audit']).write_text(json.dumps(report,indent=2)+'\n')
    print(report['objects'])
