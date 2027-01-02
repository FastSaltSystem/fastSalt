"""Recheck circulation and run-down using the existing SI solvers."""
import contextlib
import json
from pathlib import Path
import sys

import numpy as np

here = Path(__file__).resolve().parent
sg = here.parent
gallery_studies = sg.parents[1] / 'steam-generator-gallery/calculations'
pump = sg.parents[2] / 'heat-transport/coolant-pump/calculations/modular-pump'
sys.path[:0] = [str(gallery_studies/'modular-generator'), str(pump), str(gallery_studies)]
import gallery_check as gallery
import normal


def circulation(geom):
    model = gallery.circulation_model()
    def solve(paths, n=128):
        q = model.solve(ratio=gallery.exhaust['clear_m']**2/(2.02*1.12),
                        aspect='square', gallery=gallery.Gallery(passages=paths), n=n)
        assert q['errorPa'] < 1e-4 and abs(sum(q['pairHeat'])-q['heat']) < 1e-7
        for i, t in enumerate(q['coldK']):
            gas = 2*np.dot(q['bankAir'][i],model.H(np.array(q['bankOut'][i]))-model.H(q['tin']))
            assert abs(gas-q['loop'][i]*model.cp((q['hot']+t)/2)*(q['hot']-t)) < 1
        return {k:q[k] for k in ('salt','air','heat')}
    old = solve(geom['base'])
    ref = gallery.load(gallery.HERE/'gallery-check.json')['circulation']['modular']
    new = solve(geom['installed'])
    fine = solve(geom['installed'],512)
    for k in old:
        assert np.isclose(old[k],ref[k],rtol=1e-7)
        assert abs(fine[k]/new[k]-1) < 1e-4
    return dict(reference=old, installed=new, refined=fine)


def coastdown(geom, duty):
    import coastdown as c
    def terms(q):
        # Two parallel generators. Each has two lower connections in series
        # per path, one bridge, and two half-bays on each level.
        return dict(drops=2*c.group(geom['modules'],geom['drop_bore_m'],q['drop_m']),
                    crossover=c.group(geom['bridges'],geom['cross_bore_m'],q['cross_m']),
                    chambers=sum(q[k]['path_m']/(2*q[k]['n']*q[k]['area_m2'])
                                 for k in ('upper','lower')))
    old, new = terms(geom['base']), terms(geom['installed'])
    for key,value in old.items():
        assert np.isclose(value,c.loop('A')[key],rtol=1e-10)
    delta = sum(new.values())-sum(old.values())
    M = c.M + np.eye(len(c.rises))*delta*c.rho*c.Q
    assert np.all(np.linalg.eigvalsh(M) > 0)
    assert [r['pair'] for r in duty['rows']] == list(c.circuits)
    rises = np.array([r['rise_kPa']*1000 for r in duty['rows']])
    def run(step):
        c.run(c.J0,step=step,rises=rises,M=M,b=c.b*c.rises/rises,label='D-096')
        return c.summary.pop()[7]
    half = run(.05)
    assert abs(half-run(.01)) < 1e-6
    return dict(reference_s=c.summary[0][7], installed_s=half, delta_L_over_A_per_m=delta)


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run with assertions enabled')
    out = here/'outputs'
    data = gallery.load(out/'data.json')
    normal.check(data, gallery.load(gallery.CIRCUIT/'coolant-pressure-tee-reference.json'), gallery.GEN, gallery.CIRC)
    with (out/'checks.log').open('w') as log, contextlib.redirect_stdout(log):
        data['circulation'] = circulation(data['geometry'])
        data['coastdown'] = coastdown(data['geometry'],data['hydraulic']['current'])
    (out/'results.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
