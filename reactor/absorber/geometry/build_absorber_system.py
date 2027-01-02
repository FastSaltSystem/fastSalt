"""Build the complete installed absorber assembly directly from Python and P&ID tags."""
import argparse
import json
from pathlib import Path
import sys

import bpy

ROOT = Path(__file__).resolve().parents[3] / 'geometry'
sys.path[:0] = [str(ROOT/f) for f in ('scripts','src','models')]
sys.path[:0] = [str(ROOT.parent / folder) for folder in (
    "reactor/absorber/geometry", "reactor/absorber",
)]
import tank_dimensions as tank
import wistr_reactor as reactor
import absorber_layout as layout
from textual_graphics.blender_detail import add_detail_argument, save_model
from textual_graphics.static_scene import SceneBuilder
from textual_graphics.reactor_checks import closed_mesh
from textual_graphics import reactor_geometry as geo
from textual_graphics.reactor_tubing import build_absorber_tubing
from textual_graphics.reactor_plugs import build_absorber_plugs
from textual_graphics.installation_catwalk import build_module
from textual_graphics.building_hardware import palette as building_palette
from absorber_equipment import build_equipment
from absorber_bottom_feed import tank_assembly
from absorber_network import build_network
from absorber_interface import category, labels, GROUPS, INTERNAL
import absorber_maintenance as service
from plant_geometry import group, fitted_view, mat
from mathutils import Matrix, Vector
import bmesh
import math

D = bpy.data
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--build-only', action='store_true')
add_detail_argument(parser)
args = parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
out = ROOT/'outputs/absorber-system'
out.mkdir(exist_ok=True, parents=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
win = bpy.context.window
source = win.scene
b = SceneBuilder()
geo.palette(b)
b.material('plug_steel','#66818D',metallic=.6,roughness=.3)
b.material('plug_seal','#C08A4B',metallic=.7,roughness=.3)
d = reactor.dimensions()
# The spider supplies the fastener seating surfaces. Only absorber hardware is exported.
geo.build_spider(b,reactor,d)
geo.build_separator_supports(b,reactor,d)
end = tank.END
chambers = tank.CHAMBERS
low, high = d['core_z'], d['hot_plenum_z']
tank_top = d['top_reflector_z']
tank_mid = (low+tank_top)/2 + layout.ORIGIN_Z
shift = d['reflector_radius'] - end
ports = tank.ports(reactor.ABSORBER_TUBES['pair_connection_spacing'])
for i in range(1,7):
    tank_assembly(b,d,i,ports)
build_absorber_tubing(b,reactor,d,interfaces_only=True)
for i in range(1,7):
    for (pair,side),radius in ports.items():
        datum = D.objects[f'reactor.absorber_tubes_{i}.{pair}_{side}']
        datum['connection_point'][0] = radius
build_absorber_plugs(b,reactor,d)
datum = b.assembly('equipment.reactor_vessel','Datum',(0,0,layout.ORIGIN_Z),layout.ROTATION)
for ob in b.assemblies.values():
    if ob != datum and ob.parent is None:
        ob.parent = datum
building_palette(b)
b.material('catwalk_frame','#536774',metallic=.5,roughness=.4)
mods = []
for i in range(6):
    for sign,pair in ((-1,'centre'),(1,'outer')):
        angle = layout.ROTATION+i*60+sign*layout.ABSORBER_RESERVOIRS['module_angle_offset']
        mods.append(build_module(b,layout,len(mods)+1,i+1,pair,angle,'equipment.reactor_catwalk'))
bpy.context.view_layer.update()
pid,pid_hash = service.tags()
parts = build_equipment(b,source,mods,bottom=True,maintenance_ports=True,pid=pid,divided=True)

# Check the replacement socket meshes before baking to plant coordinates.
for i in range(1,7):
    receiver = D.objects[f'reactor.absorber_{i}.rectangular_tank']
    assert abs(receiver.dimensions.y-tank.WIDTH)<1e-6
    for pair in ('centre','outer'):
        vent = D.objects[f'reactor.absorber_tubes_{i}.{pair}_chamber_gas']
        x,y,z = vent['connection_point']
        assert abs(y)<1e-6 and abs(z-tank_top)<1e-6
        assert not receiver.ray_cast((x-receiver.location.x,y,z-receiver.location.z+.01),
                                     (0,0,-1),distance=.035)[0]

# Freeze the installed pose in world coordinates as in the reference site.
scene = D.scenes.new('Assembly')
groups = {k:group(n) for k,n in GROUPS.items()}
for c in groups.values():
    scene.collection.children.link(c)
dg = bpy.context.evaluated_depsgraph_get()
baked = {}
for ob in list(source.objects):
    key = category(ob.name)
    if ob.type != 'MESH' or not key:
        continue
    mesh = D.meshes.new_from_object(ob.evaluated_get(dg),depsgraph=dg)
    mesh.transform(ob.matrix_world)
    mesh.update()
    obj = D.objects.new('tmp',mesh)
    # The Compact exporter recognizes fixed swept pipes by their original ID.
    obj['source_id'] = ob.name
    for prop in ('pid_tag','service','pair','absorber_number','scope','from','to','reservoir','receiver','envelope_width_m'):
        if prop in ob:
            obj[prop] = ob[prop]
    if key == 'Reflectors':
        obj['attachment'] = ob['attachment']
        if 'through_hole_count' in ob:
            obj['through_hole_count'] = ob['through_hole_count']
    elif key == 'Braces':
        obj['service'] = 'Tube support'
    groups[key].objects.link(obj)
    baked[ob.name] = obj
win.scene = scene
D.scenes.remove(source)
D.orphans_purge(do_recursive=True)
for name,obj in baked.items():
    obj.name = name
bpy.context.view_layer.update()
network,pipes,modules,headers,connections,touch,crossings = build_network(scene,pid,list(baked.values()))
for obj in network:
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    groups['Distribution'].objects.link(obj)
    baked[obj.name] = obj
for obj in baked.values():
    obj.data.name = 'tmp'
for name,obj in baked.items():
    names = labels(name)
    obj.name,obj.data.name = names
    assert (obj.name,obj.data.name)==names
    obj['absorber_finish'] = obj.active_material.name
counts = {k:len(c.objects) for k,c in groups.items()}
print(counts,flush=True)
assert counts['Reflectors']==12
assert len(baked)==862 and sum(counts[k] for k in INTERNAL)==186
assert counts['Tanks']==6 and len(parts.bodies)==12
(out/'checks.json').write_text(json.dumps(dict(groups=counts,meshes=len(baked),pid_sha256=pid_hash,
    receivers=counts['Tanks'],tank_width_m=tank.WIDTH,gas_sockets_checked=12,
    inner_radius_m=tank.START,outer_radius_m=end,
    dividers=6,divider_radius_m=tank.DIVIDER,divider_thickness_m=tank.THICKNESS,
    primary_pair_center_m=tank.PRIMARY_CENTER,secondary_pair_center_m=tank.SECONDARY_CENTER,
    tank_height_m=tank_top-low,top_reflector_m=high-tank_top,radial_reflector_m=shift,
    salt_sockets_checked=len(parts.lines),reservoirs=len(parts.bodies),modules=len(modules),
    branches=connections,module_contacts=len(touch),fitting_contacts=len(crossings)),indent=2)+'\n')
shots = []
fitted_view(shots,'01 | Absorber system','overview',[c for k,c in groups.items() if k!='Distribution'],(.4,-1,.6))
fitted_view(shots,'02 | Internal tanks and reservoirs','interior',[groups[k] for k in INTERNAL],(.32,-1,.72))
fitted_view(shots,'03 | Complete services','services',list(groups.values()),(1,-.55,.65))
# A shared-object inspection view keeps both reservoirs and their tank visible.
station = group('Review | Tank 1 and reservoirs')
for name,ob in baked.items():
    if name.startswith(('reactor.absorber_1.', 'reactor.absorber_tubes_1.',
                        'reactor.separator_supports.absorber_1_', 'equipment.absorber_reservoir_1.',
                        'equipment.absorber_reservoir_2.', 'maintenance.station_1.',
                        'reactor.absorber_plug_1.', 'reactor.absorber_plug_fasteners_1.')):
        station.objects.link(ob)
fitted_view(shots,'04 | One tank and two reservoirs','station',[station],(1,-.45,.28),1650,1420)
# Review only. Slice a copy of tank 1 just inside the near wall. The installed
# assembly always uses the complete watertight body in the Tanks collection.
cut = group('Review | Tank 1 section')
body = baked['reactor.absorber_1.rectangular_tank']
slice_obj = D.objects.new('Section | Primary and secondary', body.data.copy())
cut.objects.link(slice_obj)
angle = math.radians(layout.ROTATION)
pose = Matrix.Rotation(angle,4,'Z')
mesh = slice_obj.data
mesh.transform(pose.inverted())
bm = bmesh.new()
bm.from_mesh(mesh)
bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),
    plane_co=(0,-tank.INNER_HALF+.001,0),plane_no=(0,1,0),clear_inner=True,dist=1e-7)
bm.to_mesh(mesh)
bm.free()
mesh.update()
for label, color in [('Primary','16887F'),('Secondary','3865A6'),('Divider','FFBD49')]:
    mesh.materials.append(mat(label+' section',color))
for face in mesh.polygons:
    if abs(face.center.x-tank.DIVIDER)<tank.THICKNESS:
        face.material_index = 3
    elif face.center.y>tank.INNER_HALF-1e-5:
        face.material_index = 1 if face.center.x<tank.DIVIDER else 2
# Cap only the exposed divider at the cutting plane to show its true thickness.
bm = bmesh.new()
bm.from_mesh(mesh)
edge = [v for v in bm.verts if abs(v.co.y+tank.INNER_HALF-.001)<1e-5
        and abs(v.co.x-tank.DIVIDER)<tank.THICKNESS]
assert len(edge)==4
face = bm.faces.new(sorted(edge,key=lambda v:math.atan2(v.co.z-tank_mid,v.co.x-tank.DIVIDER)))
face.material_index = 3
bm.to_mesh(mesh)
bm.free()
mesh.transform(pose)
mesh.update()
for pair in tank.CHAMBERS:
    for part in ('inlet','salt','chamber_gas'):
        cut.objects.link(baked[f'reactor.absorber_tubes_1.{pair}_{part}'])
white = mat('Section labels','FFFFFF')
for label,(lo,hi) in zip(('A   Primary','B   Secondary'),chambers.values()):
    data = D.curves.new(label,'FONT')
    data.body = label
    data.align_x = data.align_y = 'CENTER'
    data.size = .113
    data.materials.append(white)
    note = D.objects.new(label,data)
    note.matrix_world = pose @ Matrix.Translation(((lo+hi)/2,-.04,tank_mid)) @ Matrix.Rotation(math.pi/2,4,'X')
    cut.objects.link(note)
fitted_view(shots,'05 | One divider and two chambers','chambers',[cut],(1,-1,0),2160,1610)
sc = shots[-1][0]
sc.camera.location = pose @ Vector((1.49,-15,-5.445))
sc.camera.data.ortho_scale = 3.39
sc.display.shading.light = 'FLAT'
sc.display.shading.show_cavity = False
sc.world.color = (.04,.075,.105)
cut.objects.link(baked['reactor.absorber_1.radial_reflector'])
cut.objects.link(baked['reactor.absorber_1.top_reflector'])
braces = group('Review | Tube braces')
for level in ('bottom','middle','top'):
    brace = baked[f'reactor.separator_supports.absorber_1_{level}']
    braces.objects.link(brace)
    start = min((pose.inverted() @ v.co).x for v in brace.data.vertices)
    assert abs(start - end - shift) < 1e-5

def annotate(collection, text, point, tilt=0):
    label = D.curves.new(text,'FONT')
    label.body = text
    label.align_x = label.align_y = 'CENTER'
    label.size = .095
    label.materials.append(mat(text+' lettering','162C3A'))
    note = D.objects.new(text,label)
    note.matrix_world = (pose @ Matrix.Translation(point) @ Matrix.Rotation(math.pi/2,4,'X')
                         @ Matrix.Rotation(tilt,4,'Z'))
    collection.objects.link(note)

annotate(cut, 'Top reflector', ((tank.START+end)/2,-.04,(tank_top+high)/2+layout.ORIGIN_Z))
annotate(cut, 'Radial reflector', (end+shift/2,-.04,(low+high)/2+layout.ORIGIN_Z), math.pi/2)
middle = baked['reactor.separator_supports.absorber_1_middle']
center = sum((pose.inverted() @ Vector(v) for v in middle.bound_box),Vector()) / 8
center.y = -d['absorber_brace_width']/2-.01
annotate(braces, 'Tube brace', center)
fitted_view(shots,'06 | Reflectors and tube braces','outer-end',[cut,braces],(1,-1,0),2160,1800)
sc = shots[-1][0]
sc.camera.location = pose @ Vector((1.65,-15,-5.445))
sc.camera.data.ortho_scale = 3.7
sc.display.shading.light = 'FLAT'
sc.display.shading.show_cavity = False
sc.world.color = (.04,.075,.105)
# A separate section exposes the actual two bores and the tubes inside them.
detail = group('Review | Top reflector section')
top = baked['reactor.absorber_1.top_reflector']
section = D.objects.new('Section | Top reflector',top.data.copy())
detail.objects.link(section)
section.data.transform(pose.inverted())
bm = bmesh.new()
bm.from_mesh(section.data)
bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),
    plane_co=(0,0,0),plane_no=(0,1,0),clear_inner=True,dist=1e-7)
boundary = [e for e in bm.edges if e.is_boundary]
bmesh.ops.holes_fill(bm,edges=boundary,sides=0)
bm.to_mesh(section.data)
bm.free()
section.data.transform(pose)
section.data.update()
closed_mesh(section)
detail.objects.link(slice_obj)
detail.objects.link(baked['reactor.absorber_1.radial_reflector'])
for pair in chambers:
    detail.objects.link(baked[f'reactor.absorber_tubes_1.{pair}_chamber_gas'])
fitted_view(shots,'07 | Gas lines through top reflector','top-reflector',[detail],(1,-1,0),940,2100)
close = shots[-1][0]
close.camera.location = pose @ Vector((1.10,-15,layout.ORIGIN_Z+tank_top+.105))
close.camera.data.ortho_scale = 2.34
close.display.shading.light = 'FLAT'
close.display.shading.show_cavity = False
close.world.color = (.04,.075,.105)
win.scene = shots[0][0]
D.scenes.remove(scene)
D.orphans_purge(do_recursive=True)
for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        sp = area.spaces.active
        sp.overlay.show_overlays = False
        sp.clip_end = 600
        sp.use_local_camera = False
        sp.shading.type = 'SOLID'
        sp.shading.color_type = 'MATERIAL'
        sp.region_3d.view_location = (0,0,-5)
        sp.region_3d.view_distance = 15
        sp.region_3d.view_rotation = win.scene.camera.rotation_euler.to_quaternion()
        sp.region_3d.view_perspective = 'CAMERA'
bpy.context.preferences.filepaths.save_version = 0
save_model(out/'WISTR-absorber-system.blend',args.detail,intermediate=True)
if not args.build_only:
    for sc,key in shots:
        win.scene = sc
        sc.render.filepath = str(out/(key+'.png'))
        bpy.ops.render.render(write_still=True)
