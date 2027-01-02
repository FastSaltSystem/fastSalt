"""Verify the saved comparison inputs against local geometry reports."""
import json
import tomllib
from pathlib import Path

here=Path(__file__).resolve().parent
out=here.parent/'geometry/outputs'
def read(path):
    return json.loads(path.read_text())

geo=read(here.parent/'heat-transport/steam-generator-gallery/calculations/modular-generator/installed-geometry.json')
for key,folder in [('module','sg-five'),('bank','sg-ten'),('upper','sg-upper-tees'),
                   ('lower','sg-salt-tees'),('gallery','sg-modular-gallery'),
                   ('frame','sg-transverse-plenum'),('exhaust','sg-square-exhaust'),
                   ('covers','insulated-covers')]:
    data=read(out/folder/('fit.json' if key=='covers' else 'checks.json'))
    if key=='upper':
        data=data['per_generator']
    for name,value in geo[key].items():
        assert data[name]==value,(folder,name,data[name],value)
    if key=='covers':
        assert len(data['sampled_lifts_m'])==29 and len(data['sectors'])==6
        assert all(not row['lift_contacts'] for row in data['sectors'])
    if key=='frame':
        assert data['nominal_plug_edges']['Steam outer']['deck_mm']==8.
    if key=='gallery':
        assert data['slot_size_m'][0]==23.4 and data['gas_jumpers']==54
assert geo['stack_move_m']==read(out/'sg-wool-panels/checks.json')['stack_move_m']
tanks=read(here/'../reactor/fuel-maintenance/calculations/curved-tanks.json')
assert geo['model_revision']==tanks['model_revision']
fit=read(out.parent/tanks['source'])
assert fit['layout']==tanks['layout']
assert len(fit['tanks'])==tanks['tank_count']
assert all(row['bores']==tanks['bores_per_tank'] for row in fit['tanks'])
compare=read(out/'tall-tanks/comparison.json')
layout=fit['layout']
surface=layout['bottom_m']+.040+layout['net_height_m']/1.25
assert abs(surface-compare['surface_m'])<1e-6
assert abs(surface-compare['core_base_m']-2.0764)<1e-5
print('Matched gallery, frame, covers, exhaust, tee, module, bank and maintenance tank reports.')

ins=read(out/'insulation-fit/checks.json')
design=tomllib.loads((here.parent/'design/engineering/insulation.toml').read_text())
assert ins['basis']==design
gallery=read(here.parent/'heat-transport/steam-generator-gallery/calculations/modular-generator/gallery-check.json')
panels=gallery['panels']
cover=gallery['covers']
assert ins['end_faces']==12 and ins['generator_count']==6 and ins['moving_covers']==6
assert not ins['contacts'] and ins['panel_mesh_tests']>0 and ins['lifts_per_cover']==29
assert abs(ins['end_projected_m2']-panels['ends_m2'])<.001
assert ins['depth_mm']==panels['panel_mm']<ins['jacket_start_mm']
assert abs(ins['outer_length_m']-23.60-2*panels['panel_mm']/1000)<1e-6
assert ins['rail_clearance_mm']>0
assert ins['minimum_cover_mm']==cover['depth_mm']>=design['cover']['calcium_silicate_mm']
assert cover['residual_mm']==cover['depth_mm']-design['cover']['calcium_silicate_mm']
print('Matched D-093 panel areas, depths, clearances and all six covers.')
