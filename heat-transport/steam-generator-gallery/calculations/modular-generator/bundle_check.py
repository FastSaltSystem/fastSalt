"""Adapt the earlier gravity model to the 50 identical modular sections."""
from pathlib import Path
import importlib.util
import json
import numpy as np

HERE = Path(__file__).resolve().parent


def bundle(takeoff,inventory, *, installed_upper=None):
    gen=takeoff['GEN']
    # Isolated solver instance so the five-band historical model remains intact.
    path = HERE.parents[2]/'steam-generator/calculations/counterflow/straight-support-stability/study.py'
    spec = importlib.util.spec_from_file_location('bundle_solver',path)
    model = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model)
    # Same mesh transform as build_gallery_counterflow.extend. The original
    # drilled sheets and profiled ends move as rigid units above the straight.
    for path in [*model.data['water'],*model.data['salt'].values(),model.data['air']]:
        for point in path:
            if point[1]>gen.bundle.cut_m*1000:
                point[1]+=gen.bundle.extension_m*1000
    group = takeoff['group']
    support = group('Repeat | support')['items']
    levels = [sum(o[1][2])*500 for o in support if 'common band' in o[0]]
    assert np.allclose(sorted(levels),gen.bundle.first_band_mm+gen.bundle.band_pitch_mm*np.arange(gen.bundle.bands))
    model.levels = np.array(sorted(levels))
    bounds = support[0][1]
    assert np.allclose(np.diff(bounds).ravel(),[.193,.4146,12.889])
    model.data['boxes'][1][2] = 12889.
    # One module has two drilled upper sheets, end caps and three twin tees.
    # Assign supported hardware and salt to all 720 legs. Separate crown
    # support load sharing is unknown. Compare zero and full transfer.
    def upper_mass(prefix):
        return sum(takeoff['weight'](o) for o in group(prefix)['items'] if o[1][2][0]>13)
    upper = takeoff['mass']('06 |')+upper_mass('01 |')+upper_mass('11 |')
    volume = np.pi*(gen.salt.upper_m/2)**2*gen.bundle.module_m+inventory['Crossovers']/gen.bundle.modules
    wet = upper+volume*1611.165
    if installed_upper is not None:
        wet = installed_upper
    model.head = wet*model.g/gen.bundle.legs_per_module
    bands = sum(takeoff['weight'](o) for o in support
                if any(k in o[0] for k in ('common band','outside bearing','across both banks')))
    hardware = bands+takeoff['subset']('Repeat | 126','Air')
    model.hardware = lambda last: hardware
    assert hardware>bands>0
    # Check lateral compliance at every modeled band against cantilever solutions.
    for axis in (1,2):
        m = model.compliance(axis=axis)
        a = model.levels-model.box(False)[3]
        assert min(np.linalg.eigvalsh(m))>0
        np.testing.assert_allclose(np.diag(m),a**3/(3*model.E*model.box(False)[axis]))
    def case(step=150,**kw):
        v = model.solve(step=step,**kw)
        return {k:float(v[k]) for k in ('mass_kg','fx','fy','peak_x_z','peak_y_z')}
    results = dict(dry_upper_kg=upper,wet_upper_kg=wet,air_and_bands_kg=hardware,
                   bands_mm=model.levels.tolist(),module_metal_kg=takeoff['parts']['module'])
    if installed_upper is not None:
        # The caller supplies its own installed metal takeoff.
        results = dict(wet_upper_kg=wet, bands_mm=model.levels.tolist())
    for name,kwargs in [('free',dict(case='open')),('engaged',{}),
                        ('engaged_upper_supported',dict(headmult=0.)),
                        ('low_contact_stiffness',dict(spring=1.)),
                        ('water_only_free',dict(scope='water',case='open',hangers=False)),
                        ('salt_only_free',dict(scope='salt',case='open'))]:
        coarse=case(**kwargs)
        fine=case(step=75,**kwargs)
        for k in ('fx','fy','mass_kg'):
            assert abs(coarse[k]/fine[k]-1)<.01,(name,coarse,fine)
        results[name]=fine
    return results


if __name__=='__main__':
    import runpy
    work=HERE.parent/'outputs/geometry-review'
    study=runpy.run_path(str(work/'gravity/study.py'))
    inv=json.loads((HERE.parents[3]/'heat-transport/coolant-storage/calculations/coolant-inventory-results.json').read_text())
    print(json.dumps(bundle(study,inv['hurmet_checks']),indent=2))
