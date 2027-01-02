"""Standalone seated WISTR sectors in plant coordinates, from local Python sources."""
import argparse
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parents[3] / 'geometry'
sys.path[:0] = [str(ROOT/p) for p in ('scripts', 'src', 'models')]
sys.path[:0] = [str(ROOT.parent / folder) for folder in (
    "reactor/core/geometry", "reactor/absorber/geometry",
    "reactor/vessel/sector-caps/geometry",
)]
import absorber_layout as layout
import core_interface as core
import coolant_lattice as lattice
from absorber_bottom_feed import tank_assembly
import wistr_reactor as reactor
from plant_geometry import fitted_view, group, geom, mat
from sector_interface import labels
from textual_graphics import reactor_geometry as geo
from textual_graphics.blender_detail import add_detail_argument, save_model
from textual_graphics.reactor_checks import closed_mesh
from textual_graphics.perforated import perforated_prism
from textual_graphics.reactor_extraction import build_pickups
from textual_graphics.reactor_plugs import plug_steel
from textual_graphics.reactor_tubing import build_core_tubing, build_sector_tubing_support
from textual_graphics.static_scene import SceneBuilder

D = bpy.data
LAYERS = ('core','top_reflector','bottom_reflector')


def build():
    b = SceneBuilder()
    geo.palette(b)
    d = reactor.dimensions()
    checks = lattice.verify(d, reactor.CORE['sectors'])
    points = lattice.centres()
    holes = [(x,y,lattice.OD/2) for x,y in points]
    def layer(b, root, name, radius, bottom, top, material):
        # Build the repeated perforated layers once. The other five use
        # simple temporary parents for hardware before instancing in freeze.
        if root.name == 'reactor.sector_1':
            obj = perforated_prism(b, name, root, lattice.outline(radius),
                                   holes, bottom, top, material)
            obj['hole_pattern'] = 'WISTR triangular lattice, tube OD seats'
        else:
            geo.sector(b,name,root,reactor.PRESENTATION['central_clearance_radius'],radius,bottom,top,lattice.GAP/2,material)
    geo.build_core(b, reactor, d, include_absorbers=False, sector_layers=layer)
    print('Sector layers ready',flush=True)
    ports = lattice.tank.ports(reactor.ABSORBER_TUBES['pair_connection_spacing'])
    for station in core.SUPPORTS:
        tank_assembly(b,d,station,ports)
    geo.build_supports(b, reactor, d, core_only=True)
    build_core_tubing(b, reactor, d)
    plug_steel(b)
    for i in core.SUPPORTS:
        build_sector_tubing_support(b, reactor, d, i)
    # Only the seated sector 1 reliefs are used for all six repeated layers.
    build_pickups(b, reactor, d)
    bpy.context.view_layer.update()
    for part in LAYERS:
        obj = D.objects['reactor.sector_1.'+part]
        closed_mesh(obj)
        assert obj['through_hole_count'] == len(points)
        assert all(not obj.ray_cast((x,y,d['top_z']+1),(0,0,-1))[0] for x,y in points)
    checks['layer_axes_clear_before_hardware'] = True
    print('Checked tube seats',flush=True)
    datum = b.assembly('equipment.reactor_vessel','Datum',(0,0,layout.ORIGIN_Z),layout.ROTATION)
    for root in b.assemblies.values():
        if root != datum and root.parent is None:
            root.parent = datum
    bpy.context.view_layer.update()
    return checks


def freeze(source):
    """Bake the seated pose. Keep the support IDs required by the installed model."""
    groups = {key: group(name) for key, name in core.GROUPS.items()}
    # Context only. The site imports the actual hardware from the absorber subsystem.
    groups[0,'absorbers'] = group('Core context | Absorber tanks and reflectors')
    work = D.scenes.new('Assembly')
    for c in groups.values():
        work.collection.children.link(c)
    dg = bpy.context.evaluated_depsgraph_get()
    parts = {}
    for ob in source.objects:
        if ob.type != 'MESH':
            continue
        key = (0,'absorbers') if ob.name.startswith('reactor.absorber_') else core.classify(ob.name)
        assert key in groups, ob.name
        layer = ob.name.rsplit('.',1)[-1] if ob.name.startswith('reactor.sector_') else ''
        if layer in LAYERS and key[0] != 1:
            continue
        mesh = D.meshes.new_from_object(ob.evaluated_get(dg), depsgraph=dg)
        if layer not in LAYERS:
            mesh.transform(ob.matrix_world)
        mesh.update()
        obj = D.objects.new('tmp', mesh)
        if layer in LAYERS:
            obj.matrix_world = ob.matrix_world
        obj['source_id'] = ob.name
        obj['sector'] = key[0]
        if key[1] == 'frame':
            assert ob.parent.parent.name == ob['owner'] == f'reactor.sector_{key[0]}.core'
            obj['sector_finish'] = ob.active_material.name
        for prop in ('owner', 'role', 'through_hole_count', 'hole_pattern', 'attachment',
                     'station_index', 'connection_type', 'pair_number', 'outside_diameter'):
            if prop in ob:
                obj[prop] = ob[prop]
        groups[key].objects.link(obj)
        parts[ob.name] = obj
    bpy.context.window.scene = work
    D.scenes.remove(source)
    D.orphans_purge(do_recursive=True)
    for obj in parts.values():
        obj.data.name = 'tmp'
    for name, obj in parts.items():
        key = core.classify(name)
        ids = labels(name) if key and key[1] == 'frame' else (name, name)
        obj.name, obj.data.name = ids
        assert (obj.name, obj.data.name) == ids
    for i in range(2,7):
        for layer in LAYERS:
            obj = parts['reactor.sector_1.'+layer].copy()
            obj.name = obj['source_id'] = f'reactor.sector_{i}.{layer}'
            obj.rotation_euler.z += math.radians(60*(i-1))
            obj['sector'] = i
            groups[core.classify(obj.name)].objects.link(obj)
    for i in core.SUPPORTS:
        counts = {k:len(groups[i,k].objects) for k in core.PARTS}
        assert counts == dict(tank=1, reflectors=4, services=6, pickups=12, top_pickups=4, frame=6), counts
    assert len(groups[0,'base'].objects) == 30
    assert len(groups[0,'absorbers'].objects)==18
    return work, groups


def tube_bank(c, points, d):
    """One mesh of through tubes, shared across all six copies."""
    vertices, faces = [], []
    n = 16  # matches the through holes
    ring = [(math.cos(i*math.tau/n),math.sin(i*math.tau/n)) for i in range(n)]
    for x,y in points:
        start = len(vertices)
        for z in (d['bottom_reflector_z'],d['hot_plenum_z']):
            for r in (lattice.OD/2,lattice.BORE/2):
                vertices.extend((x+r*u,y+r*v,z) for u,v in ring)
        for i in range(n):
            a,b = start+i,start+(i+1)%n
            faces.extend(((a,b,b+2*n,a+2*n),(b+n,a+n,a+3*n,b+3*n),
                          (a+n,b+n,b,a),(a+2*n,b+2*n,b+3*n,a+3*n)))
    ob = geom(c,'Coolant bank 1',vertices,faces,mat('Tube steel','4999AC'))
    ob.data.materials.append(mat('Bore','103749'))
    ob.data.materials.append(mat('Tube ends','D3EEF0'))
    ob.data.polygons.foreach_set('material_index', [0,1,2,2]*(len(points)*n))
    ob['tube_count'] = len(points)
    ob['outside_diameter_m'] = lattice.OD
    ob['bore_m'] = lattice.BORE
    ob['pitch_m'] = lattice.PITCH
    closed_mesh(ob)
    bpy.context.view_layer.update()
    above = d['hot_plenum_z'] + 1
    for x,y in points:
        assert not ob.ray_cast((x,y,above),(0,0,-1))[0]
        assert ob.ray_cast((x+(lattice.OD+lattice.BORE)/4,y,above),(0,0,-1))[0]
    return ob


def section(c, name, path, low, high, finish):
    n = len(path)
    faces = [tuple(reversed(range(n))),tuple(range(n,2*n))]
    faces += [(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    return geom(c,name,[(x,y,z) for z in (low,high) for x,y in path],faces,finish)


def wall(c, d):
    outer = lattice.outline(d['core_radius'])
    inner = lattice.outline(d['core_radius']-lattice.WALL,lattice.GAP/2+lattice.WALL)
    n = len(outer)
    vertices = [(x,y,z) for z in (d['core_z'],d['top_reflector_z'])
                for profile in (outer,inner) for x,y in profile]
    faces = []
    for i in range(n):
        j = (i+1)%n
        faces.extend(((i,j,j+2*n,i+2*n),(j+n,i+n,i+3*n,j+3*n),
                      (i+n,j+n,j,i),(i+2*n,j+2*n,j+3*n,i+3*n)))
    return geom(c,'Fuel sector wall 1',vertices,faces,mat('Tank sides','F8B650'))


def tree(ob):
    return BVHTree.FromPolygons([ob.matrix_world @ v.co for v in ob.data.vertices],
                                [tuple(p.vertices) for p in ob.data.polygons])


def banks(groups, report):
    d = reactor.dimensions()
    points = lattice.centres()
    one = group('01 | Tube bank')
    div = group('01 | Tank walls and partitions')
    groups[1,'bank'], groups[1,'div'] = one, div
    bpy.context.scene.collection.children.link(one)
    ob = tube_bank(one,points,d)
    wall(div,d)
    steel = mat('Fuel region dividers','FF5C31')
    for k,s in enumerate(lattice.STATIONS,1):
        # End each sheet at the inner face of each straight side.
        path = []
        for side,sign in ((-1,-1),(1,-1),(1,1),(-1,1)):
            u = s+sign*lattice.PARTITION/2
            v = side*(u/2-lattice.GAP/2-lattice.WALL)/lattice.COS
            path.append((u*lattice.COS-v/2,u/2+v*lattice.COS))
        section(div,f'Sector 1 | R{k} to R{k+1}',path,d['core_z'],d['top_reflector_z'],steel)
    for i in core.SUPPORTS:
        pose = D.objects[f'reactor.sector_{i}.core'].matrix_world.copy()
        for key,label in (('bank','Tube bank'),('div','Tank walls and partitions')):
            if i==1:
                for item in groups[1,key].objects:
                    item.matrix_world = pose
                continue
            c = groups[i,key] = group(f'{i:02} | {label}')
            for item in groups[1,key].objects:
                other = item.copy()
                other.name = item.name.replace(' 1',f' {i}',1)
                other.matrix_world = pose
                c.objects.link(other)
    centre = groups[0,'channel'] = group('Channel | clear envelope')
    t = lattice.CHANNEL/(2*lattice.COS)
    hexagon = [(t*math.cos(math.pi/6+i*math.pi/3),t*math.sin(math.pi/6+i*math.pi/3)) for i in range(6)]
    axis = section(centre,'Central channel | reference volume',hexagon,d['core_z'],
                   d['top_reflector_z'],mat('Channel reference','629C83'))
    axis.matrix_world = ob.matrix_world
    width = lattice.tank.WIDTH
    comparison = groups[0,'comparison'] = group('Interface | absorber tank envelopes')
    red = mat('Original positions','C63635')
    # Longitudinally sectioned tank in the core plan. Chamber colors identify
    # spaces, independent of the actual liquid levels.
    radial = groups[0,'radial'] = group('Reference | six absorbers in active core')
    t = lattice.tank
    steel = mat('Absorber shell','C0CFD5')
    primary, secondary = t.CHAMBERS.values()
    def band(label, lo, hi, left, right, material):
        model = section(comparison, label+' 1',[(lo,left),(hi,left),(hi,right),(lo,right)],
                        d['core_z'],d['top_reflector_z'],material)
        model.matrix_world = ob.matrix_world
        radial.objects.link(model)
        for i in range(2,7):
            copy = model.copy()
            copy.name = f'{label} {i}'
            copy.matrix_world = D.objects[f'reactor.sector_{i}.core'].matrix_world
            radial.objects.link(copy)
    half = t.INNER_HALF
    band('Primary chamber',*primary,-half,half,mat('Primary region','23B3A6'))
    band('Secondary chamber',*secondary,-half,half,mat('Secondary region','528FDD'))
    band('Tank partition',primary[1],secondary[0],-half,half,mat('Steel divider','FFBD49'))
    band('Tank inner end',t.START,primary[0],-half,half,steel)
    band('Tank outer end',secondary[1],t.END,-half,half,steel)
    for i in core.SUPPORTS:
        radial.objects.link(D.objects[f'reactor.absorber_{i}.radial_reflector'])
    band('Tank wall left',t.START,d['core_radius'],-width/2,-half,steel)
    band('Tank wall right',t.START,d['core_radius'],half,width/2,steel)
    report['absorber_tanks'] = dict(stations=6,inner_radius_m=t.START,outer_radius_m=t.END,
            height_m=d['top_reflector_z']-d['core_z'],radial_reflector_m=d['reflector_radius']-t.END,
            top_reflector_m=d['hot_plenum_z']-d['top_reflector_z'],gas_passages=12)
    report['absorber_divider'] = dict(radius_m=t.DIVIDER,thickness_m=t.THICKNESS,count=6)
    bpy.context.scene.collection.children.link(div)
    bpy.context.view_layer.update()
    bank = tree(ob)
    assert all(not bank.overlap(tree(item)) for item in div.objects)
    # Overlap indices are original polygon IDs, 4 faces per side per tube.
    per_tube = len(ob.data.polygons)//len(points)
    conflicts = {}
    for key in ('services','pickups','top_pickups','frame'):
        ids = set()
        for item in groups[1,key].objects:
            ids.update(a//per_tube for a,b in bank.overlap(tree(item)))
        conflicts[key] = sorted(ids)
    report['hardware_review'] = dict(installed_absorber_width_m=width,
                clearance_per_side_m=(lattice.GAP-width)/2,
                sector_one_intersections={k:len(v) for k,v in conflicts.items()},
                sector_one_indices=conflicts)
    print('Hardware review', report['hardware_review']['sector_one_intersections'],flush=True)
    markers = groups[0,'markers'] = group('Review | published and working positions')
    green = mat('Replacement positions','24EC98')
    for source,target in lattice.MOVES.items():
        for (i,j),label,color in [(source,'Figure 81',red),(target,'Replacement',green)]:
            x,y = lattice.point(i,j)
            circle = [(x+.0068*math.cos(k*math.tau/32),y+.0068*math.sin(k*math.tau/32)) for k in range(32)]
            marker = section(markers,f'{label} | column {i+1}, row {j+1}',circle,
                             d['hot_plenum_z'],d['hot_plenum_z']+.001,color)
            marker.matrix_world = ob.matrix_world
    review = groups[0,'hits'] = group('Review | sector 1 hardware')
    assigned = set()
    for label,keys,color in [('Service tubes',['services'],'FE705D'),
                             ('Lifting attachments',['pickups','top_pickups'],'FFC249'),
                             ('Support frame',['frame'],'B581FF')]:
        indices = set().union(*(conflicts[k] for k in keys)) - assigned
        assigned.update(indices)
        verts, faces = [], []
        for index in sorted(indices):
            x,y = points[index]
            faces.append(tuple(range(len(verts),len(verts)+16)))
            verts.extend((x+.0068*math.cos(j*math.tau/16),y+.0068*math.sin(j*math.tau/16),
                          d['hot_plenum_z']+.002) for j in range(16))
        if verts:
            overlay = geom(review,label+' | review',verts,faces,mat(label+' | marker',color))
            overlay.matrix_world = ob.matrix_world
    report['hardware_review']['distinct_tubes_sector_1'] = len(assigned)


def views(groups):
    shots = []
    def show(title, key, indices, parts, direction, h=1600, w=1720, base=False):
        selected = [groups[i,p] for i in indices for p in parts]
        if base:
            selected.extend([groups[0,'base'],groups[0,'absorbers']])
        fitted_view(shots, title, key, selected, direction, h, w)

    all_six = range(1,7)
    show('01 | Six fuel sectors', 'sectors', all_six, ('tank','bank','services','frame','pickups'), (.48,-1,.83))
    show('02 | Core and reflectors', 'assembled', all_six, (*core.PARTS,'bank'), (.48,-1,.83), base=True)
    show('03 | Sector 1 with reflectors', 'sector', [1], (*core.PARTS,'bank'), (.88,-.55,.45), 1780, 1150)
    show('04 | Sector 1 tank and tubing', 'tank', [1], ('div','bank','services','frame'), (.88,-.55,.52), 1780, 1150)
    fitted_view(shots,'05 | Coolant passages','plan',
                [groups[i,k] for i in all_six for k in ('div','bank')]+[groups[0,'channel'],groups[0,'radial']],(0,0,1),2300,2300)
    show('06 | Sector 1 service tubes and frame', 'tubes', [1], ('services','frame'), (.55,-1,.27), 1780, 1100)
    show('07 | Installed tubing supports', 'frames', all_six, ('frame',), (-.6,-1,.76))
    show('08 | Sector 1 - six regions', 'regions', [1], ('bank','div'), (0,0,1), 1800, 1920)
    camera = shots[-1][0].camera
    camera.rotation_euler.z = math.radians(layout.ROTATION)
    camera.location.xy = (Matrix.Rotation(camera.rotation_euler.z,3,'Z') @ Vector((.96,.84,0))).xy
    camera.data.ortho_scale = 2.04
    show('09 | Tube wall and pitch', 'detail', [1], ('bank','div'), (0,0,1), 1100, 1600)
    camera = shots[-1][0].camera
    camera.rotation_euler.z = math.radians(layout.ROTATION)
    camera.location.xy = (Matrix.Rotation(camera.rotation_euler.z,3,'Z') @
                          Vector((lattice.STATIONS[2]*lattice.COS,lattice.STATIONS[2]/2,0))).xy
    camera.data.ortho_scale = .165
    fitted_view(shots,'10 | Absorber and sector clearances','interface',
                [groups[i,k] for i in (1,6) for k in ('div','bank')]+[groups[0,'comparison'],groups[0,'channel']],
                (0,0,1),1220,1800)
    camera = shots[-1][0].camera
    camera.rotation_euler.z = math.radians(layout.ROTATION)
    camera.location.xy = (Matrix.Rotation(camera.rotation_euler.z,3,'Z') @ Vector((lattice.tank.START+.039,0,0))).xy
    camera.data.ortho_scale = .34
    fitted_view(shots,'11 | Original red and relocated green','edge',
                [groups[1,k] for k in ('div','bank')]+[groups[0,'markers']],(0,0,1),1500,1250)
    camera = shots[-1][0].camera
    camera.rotation_euler.z = math.radians(layout.ROTATION)
    camera.location.xy = (Matrix.Rotation(camera.rotation_euler.z,3,'Z') @ Vector((1.736,.435,0))).xy
    camera.data.ortho_scale = .81
    fitted_view(shots,'12 | Sector 1 hardware conflicts','conflicts',
                [groups[1,k] for k in ('div','bank')]+[groups[0,'hits']],(0,0,1),1800,1920)
    camera = shots[-1][0].camera
    reference = next(scene.camera for scene,key in shots if key=='regions')
    camera.rotation_euler = reference.rotation_euler
    camera.location = reference.location
    camera.data.ortho_scale = reference.data.ortho_scale
    fitted_view(shots,'13 | Primary and secondary chambers','divider',
                [groups[i,k] for i in (1,6) for k in ('div','bank')]+[groups[0,'comparison']],
                (0,0,1),1080,1920)
    camera = shots[-1][0].camera
    camera.rotation_euler.z = math.radians(layout.ROTATION)
    camera.location.xy = (Matrix.Rotation(camera.rotation_euler.z,3,'Z') @
                          Vector((lattice.tank.DIVIDER,0,0))).xy
    camera.data.ortho_scale = .265
    fitted_view(shots,'14 | Inner tank ends and central channel','inner-ends',
                [groups[i,k] for i in all_six for k in ('div','bank')]+[groups[0,'channel'],groups[0,'radial']],
                (0,0,1),1152,1360)
    camera = shots[-1][0].camera
    camera.rotation_euler.z = math.radians(layout.ROTATION)
    camera.location.xy = (0,0)
    camera.data.ortho_scale = .305
    fitted_view(shots,'15 | Absorber tanks with top and radial reflectors','absorbers',
                [groups[0,'absorbers']],(.32,-1,.71),1500,1800)
    for sc,key in shots:
        if key in ('inner-ends','divider','plan','regions','detail','interface','edge','conflicts'):
            sc.display.shading.light = 'FLAT'
            sc.display.shading.show_cavity = False
            sc.world.color = (.05,.09,.12)
    return shots


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build-only', action='store_true')
    add_detail_argument(parser)
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    out = ROOT/'outputs/reactor-core'
    out.mkdir(exist_ok=True, parents=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    win = bpy.context.window
    report = build()
    work, groups = freeze(win.scene)
    banks(groups, report)
    report.update(collections={c.name:len(c.objects) for c in groups.values()},
                  installed_in_d096=list(core.SUPPORTS.values()),
                  scope='WISTR Table 1 with reconstructed edge rows. See hardware conflicts.')
    shots = views(groups)
    win.scene = shots[0][0]
    D.scenes.remove(work)
    D.orphans_purge(do_recursive=True)
    assert not D.libraries and len(D.meshes) == 250 + len(groups[0,'hits'].objects)
    for area in bpy.context.screen.areas:
        if area.type == 'VIEW_3D':
            sp = area.spaces.active
            sp.overlay.show_overlays = False
            sp.clip_end = 600
            sp.use_local_camera = False
            sp.shading.type = 'SOLID'
            sp.shading.color_type = 'MATERIAL'
            sp.region_3d.view_location = (0,0,-5)
            sp.region_3d.view_distance = 10
            sp.region_3d.view_rotation = win.scene.camera.rotation_euler.to_quaternion()
            sp.region_3d.view_perspective = 'CAMERA'
    (out/'checks.json').write_text(json.dumps(report, indent=2)+'\n')
    bpy.context.preferences.filepaths.save_version = 0
    save_model(out/'WISTR-reactor-core.blend', args.detail, intermediate=True)
    if not args.build_only:
        for scene,key in shots:
            win.scene = scene
            scene.render.filepath = str(out/(key+'.png'))
            bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    main()
