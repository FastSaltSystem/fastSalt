"""Supply the live normal thermal profile and independent geometry checks to Julia."""
from pathlib import Path
from math import pi, sqrt
import hashlib
import json
import shutil
import sys

from scipy.integrate import quad
import numpy as np

HERE = Path(__file__).resolve().parent
SG = HERE.parent
WORK = HERE / 'outputs'
if not __debug__:
    sys.exit('Run with assertions enabled')
WORK.mkdir(exist_ok=True)
# Reject stale upstream studies before using their unchanged balances.
for name, file in [('inventory', 'coolant-inventory-results.json'),
                   ('tee pressure', 'coolant-pressure-tee-reference.json')]:
    owner = 'coolant-storage' if name == 'inventory' else 'coolant-circuit'
    src = SG.parents[1] / owner / 'calculations' / file
    hashes = json.loads(src.read_text())['sources']
    if isinstance(hashes, list):
        hashes = {item['path']:item['sha256'] for item in hashes}
    for path, expected in hashes.items():
        if hashlib.sha256((SG.parents[2]/path).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Review {name} reference after changes to {path}')

sys.path.insert(0, str(SG.parents[2] / 'design/engineering'))
cf = SG / 'counterflow'
for name in ('thermal.py', 'model.json', 'water.csv'):
    shutil.copyfile(cf/'counterflow-sizing'/name, WORK/name)
shutil.copyfile(cf/'straight-support-stability/inputs.json', WORK/'inputs.json')
sys.path.insert(0, str(WORK))
import thermal as th
from fast_salt_engineering import steam_generator

gen = th.GEN
b, h, s, c = gen.bundle, gen.header, gen.salt, gen.crossover
v = th.evaluate(b.rows)
x, t = v['X']/v['leg'], v['S']
fraction = np.diff(np.minimum(x, 1))/np.diff(x)
cold_fraction = float(np.dot(np.diff(t), fraction)/(t[-1]-t[0]))
# Independent check in Cartesian coordinates. Integrate only the part of
# each circular port outside the adjoining cylinder, to the bend tangent.
def stub(bore, barrel, distance):
    r, R = bore/2, barrel/2
    assert distance >= R >= r
    return 4*quad(lambda x: sqrt(r*r-x*x)*(distance-sqrt(R*R-x*x)),
                  0, r, epsabs=1e-13, epsrel=1e-12)[0]

ru = c.bend_radius_mm/1000
upper = 2*stub(c.bore_m, s.upper_m, (s.radius_mm+c.straight_mm)/1000)
upper += (c.span_m-2*ru+pi*ru)*pi*c.bore_m**2/4
rl = h.elbow_radius_mm/1000
lower = stub(h.drop_m, s.lower_m, (h.axis_x_mm-s.lower_sheet_x_mm-gen.cover.lift_mm)/1000-rl)
lower += pi*rl/2*pi*h.drop_m**2/4
drops = [lower+stub(h.drop_m, d, h.rise_m-rl) for d in h.bores]
assert h.land_m > h.drop_m/2 and h.first_m > h.drop_m/2
assert min(steam_generator.header_runs(gen)) > h.drop_m
# Check each cover independently with the resolved dimensions from the builder.
width = s.upper_m
corner = .004
opening = width*(b.module_m-2*corner) + 2*corner*(width-2*corner) + pi*corner**2
result = dict(covers_m3=4*b.modules*opening*gen.cover.lift_mm/1000,
              cross_K=float(v['Ts']), cold_fraction=cold_fraction,
              leg_m3=steam_generator.leg_volume(gen, th.data["salt"]),
              bridges_m3=c.count*upper, drops_m3=2*h.drops_per_size*sum(drops),
              module_m=b.module_m, axis_m=c.axis_mm/1000, drop_volumes_m3=drops)
(WORK/'profile.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
