"""Read the bottom-feed Blender scene and record envelope measurements in metres."""
from pathlib import Path
import bpy, hashlib, json
from mathutils import Vector

project = Path(__file__).resolve().parents[2]
relative = '../fastSaltModels/outputs/absorber-bottom-feed/WISTR-bottom-feed.blend'
source = (project / relative).resolve()
bpy.ops.wm.open_mainfile(filepath=str(source))
site = bpy.data.scenes['04   Complete installation']
bpy.context.window.scene = site
bpy.context.view_layer.update()
rows = []
for i in range(1, 13):
    for name in (f'equipment.absorber_reservoir_{i}.body',
                 f'equipment.absorber_module_{i}.salt_vessel_envelope',
                 f'equipment.absorber_module_{i}.control_enclosure'):
        obj = site.objects[name]
        z = [(obj.matrix_world @ Vector(p)).z for p in obj.bound_box]
        rows.append([name, *[round(v, 6) for v in (*obj.dimensions, min(z), max(z))]])
for i in range(1, 7):
    obj = site.objects[f'reactor.absorber_{i}.rectangular_tank']
    z = [(obj.matrix_world @ Vector(p)).z for p in obj.bound_box]
    rows.append([obj.name, *[round(v, 6) for v in (*obj.dimensions, min(z), max(z))]])
    for pair in ('centre','outer'):
        salt = site.objects[f'reactor.absorber_tubes_{i}.{pair}_salt']
        assert salt['receiver'] == obj.name
        assert abs((salt.matrix_world @ Vector(salt['connection_point'])).z - min(z)) < 1e-5
        assert abs(salt['outside_diameter']-.05) < 1e-6
        for service in ('chamber','reservoir'):
            gas = site.objects[f'reactor.absorber_tubes_{i}.{pair}_{service}_gas']
            assert abs(gas['outside_diameter']-.025) < 1e-6
report = dict(scene=relative, sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
              columns=['name','x_m','y_m','height_m','bottom_z_m','top_z_m'], objects=rows)
out = Path(__file__).with_name('absorber-plenum-audit.json')
out.write_text(json.dumps(report, indent=2)+'\n')
print(len(rows),rows[:3],rows[-1],report['sha256'])
