"""Independent station balance using the D-091 Darcy solver in SI units."""
import math
import numpy as np
from gallery_coupled import tube


def check(data, ref, gen, coolant):
    g, h = data['geometry'], data['hydraulic']
    m = coolant.flow/gen.per_loop
    cross = h['cross_K']
    rho, hot = ref['cold_density_kg_m3'], ref['hot_density_kg_m3']
    gc, gh = [r*ref['gravity_m_s2']/1000 for r in (rho,hot)]
    z = ref['elevations_m']
    original = ref['cases']['Nominal']
    top = ref['top_pressure_kPa_g']
    # Integrate from the gas reference through each of the three circuits.
    descent = gc*(z['TopZ']-z['SGOutZ'])-(gc-gh)*ref['cold_correction_m']+h['static_kPa']
    climb = descent-(gc-gh)*(z['CoolingZ']-z['SGInZ'])
    for name, paths in [('original',g['base']), ('current',g['installed'])]:
        def bay(level, t):
            q = paths[level]
            return tube(m/(2*q['n']),q['dh_m'],q['path_m'],1,t,q['area_m2'])
        expected = [
            tube(m/gen.crossover.count,gen.crossover.bore_m,paths['cross_m'],gen.reference.crossover_k,cross),
            sum(tube(m/g['modules'],gen.header.drop_m,paths['drop_m'],gen.reference.drop_k,t)
                for t in (coolant.hot,coolant.cold)),
            2*bay('upper',cross)+bay('lower',coolant.hot)+bay('lower',coolant.cold)]
        actual = [1000*h[name][key+'_kPa'] for key in ('crossover','drops','chambers')]
        np.testing.assert_allclose(expected,actual,rtol=1e-10)
    for case in ('current','restricted','half_k','double_k'):
        item = h[case]
        for row in item['rows']:
            loss = original['circuits'][row['pair']]['losses_kPa']
            outlet = top+descent-item['cold_kPa']
            suction = outlet+gc*(z['SGOutZ']-z['SuctionZ'])-loss['SuctionLoss']
            discharge = suction+row['rise_kPa']-gc*(z['DischargeZ']-z['SuctionZ'])
            inlet = discharge+gc*(z['DischargeZ']-z['ReactorInZ'])-loss['ReturnLoss']
            bottom = inlet+gc*(z['ReactorInZ']-z['BottomZ'])-original['nozzles_kPa']/2
            back = (bottom-gc*(z['HeatingZ']-z['BottomZ'])-gh*(z['ReactorOutZ']-z['HeatingZ'])
                    -original['core_kPa']-original['nozzles_kPa']/2)
            sg = back+gh*(z['ReactorOutZ']-z['SGInZ'])-loss['HotLoss']
            assert math.isclose(sg-climb-item['hot_kPa'],top,abs_tol=1e-8,rel_tol=0)
            stations = dict(SGOut=outlet,Suction=suction,Discharge=discharge,ReactorIn=inlet,
                            Bottom=bottom,ReactorOut=back,SGIn=sg)
            for key, v in stations.items():
                assert math.isclose(row['pressures_bar_g'][key]*100,v,abs_tol=1e-8,rel_tol=0)
