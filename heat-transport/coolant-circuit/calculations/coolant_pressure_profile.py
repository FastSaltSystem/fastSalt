"""Normal modular-gallery pressures. Use the reviewed pump study at the same flow."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
from fast_salt_engineering import steam_generator
CIRC = load_circulation()
GEN = steam_generator.load()

import hashlib
import json
import math
import runpy
import tomllib
from types import SimpleNamespace

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
GENERATOR = ROOT / 'heat-transport/steam-generator/calculations'
GALLERY = ROOT / 'heat-transport/steam-generator-gallery/calculations'
PUMP = ROOT / 'heat-transport/coolant-pump/calculations/modular-pump'
PID = ROOT / 'design/pids/coolant-system/coolant-gallery.toml'
OUT = HERE / 'outputs/coolant-pressure'
NAME = 'Normal coolant pressure profile - Hurmet.md'


def check(x, y):
    if not math.isclose(x, y, abs_tol=1e-9, rel_tol=1e-10):
        raise ValueError(f'Pressure balance mismatch {x} vs {y}')


def load_pump():
    # Rebuild sizing and check all 38 pump results against the versioned worksheet.
    if sys.argv[1:] not in ([], ['--reference']) or not __debug__:
        sys.exit('Run python3 -B coolant_pressure_profile.py with optional --reference')
    p = SimpleNamespace(**runpy.run_path(str(PUMP/'study.py'), init_globals={'STUDY_OUTPUT': OUT/'pump'}))
    file = 'Modular coolant pumps - Hurmet.md'
    if (p.OUT/file).read_bytes() != (PUMP.parent/file).read_bytes():
        raise ValueError('Review changed modular duty before publishing pressures')
    return p


def geometry(p):
    # Start at the D-091 tee datum for the reference calculation.
    # Original floor -9.100 m. All heights here are above this floor.
    floor = GEN.gallery.grade_z_m
    z = dict(TopZ=GEN.gallery.bank_z_m+GEN.reference.tee_axis_z_m-floor, BottomZ=.78+.75/2,
             HeatingZ=p.prev.c.core_z, CoolingZ=float(p.zmean))
    for k in 'ABC':
        for key, path, end in [
            ('SGInZ', '1 hot tie', 0), ('SGOutZ', '1 cold tie', 0),
            ('SGInZ', '2 hot tie', 0), ('SGOutZ', '2 cold tie', 0),
            ('SuctionZ', ' suction', 1), ('DischargeZ', ' cold', 1),
            ('ReactorInZ', ' cold', 0), ('ReactorOutZ', ' hot supply', 0)
        ]:
            height = round(p.routes[k+path]['ends'][end][2]-floor, 6)
            check(z.setdefault(key, height), height)
    check(z['SGInZ'], z['SGOutZ'])
    check(z['DischargeZ'], CIRC.discharge_z)
    check(z['SuctionZ'], CIRC.suction_z)
    return z


def cold_leg(p, z):
    """Split the formed-leg friction and the hydrostatic integral at the crossover."""
    s = p.s
    # The upstream profile runs from the lower cold outlet to the upper
    # crossover and then back to the hot inlet. Split the straddling cell.
    x = s.v['X'] / s.v['leg']
    t = s.v['S']
    mid = (t[1:]+t[:-1])/2
    diameter = 4*s.sa/s.sp
    cold_length = GEN.bundle.active_leg_m*np.diff(np.minimum(x, 1))
    def drag(length):
        return float(np.sum(s.resist(p.m/s.ns, s.density(mid), mid, s.sa, diameter, length)))
    check(drag(GEN.bundle.active_leg_m*np.diff(x)), s.formed)
    # Normalize the small mismatch between the 809.95 K thermal outlet and
    # 810 K duty. Use the same temperature-weighted elevations as study.py.
    weights = np.diff(t) / (t[-1]-t[0])
    fraction = cold_length / (GEN.bundle.active_leg_m*np.diff(x))
    zm = (p.z[1:]+p.z[:-1])/2
    check(float(weights @ zm), z['CoolingZ'])
    # Express cold-side descent as cold density over the full height minus
    # the integrated density reduction above each temperature increment.
    correction_m = float((weights*fraction) @ (z['TopZ']-zm))
    return drag(cold_length), correction_m


def cold_generator_loss(p, formed, scale):
    s = p.s
    ends = s.ends(p.m/s.ns, s.cold).mean()
    fittings = sum(s.resist(p.m/s.ns, s.density(s.cold), s.cold, area, d, k=k)
                   for area, d, k in [(s.A,s.D,1.5),(s.oval,.016,1)])
    drop = p.loss(p.m/GEN.bundle.modules,p.cold,GEN.header.drop_m,GEN.reference.drop_m,GEN.reference.drop_k*scale)
    return float(formed + ends + scale*fittings + p.header(p.cold,scale) + drop
                 + p.chamber(GEN.salt.lower_m,GEN.bundle.modules,p.cold,scale) + p.chamber(GEN.salt.upper_m,GEN.crossover.count,p.cross,scale))


def pipes(p, k, scale, loop):
    def route(name):
        return p.routes[k+name]
    def main(name, temp):
        return p.loss(p.flow,temp,CIRC.main,route(name)['length'])
    def branch(side, temp):
        return sum(p.loss(p.m,temp,CIRC.branch,route(j+' '+side+' tie')['length'],CIRC.branch_k*scale)
                   for j in '12')/2
    # Provisional split of the combined main K. The straight losses retain
    # the exact lengths, diameters, flow weights and temperatures in study.py.
    local = p.loss(p.flow,CIRC.mean,CIRC.main,K=CIRC.main_k)
    discharge = main(' cold',p.cold) + local/4
    suction = main(' suction',p.cold) + local/4
    datum = route(' suction')['ends'][0][1]
    ys = [route(j+' cold tie')['ends'][1][1] for j in '12']
    span = sorted(ys+[datum])
    for a,b in zip(span,span[1:]):
        n = sum(min(y,datum)<(a+b)/2<max(y,datum) for y in ys)
        suction += n/2*p.loss(p.m*n,p.cold,CIRC.main,b-a)
    hot = loop['mains']-suction-discharge
    assert hot >= main(' hot supply',p.hot)+local/2-1e-9
    check(branch('hot',p.hot)+branch('cold',p.cold),loop['branches'])
    return dict(SuctionLoss=suction+branch('cold',p.cold), ReturnLoss=discharge,
                HotLoss=hot+branch('hot',p.hot))


def calculate(p, installed=None):
    gas = tomllib.loads(PID.read_text())['gas_pressure_control']
    assert gas['bias_pressure_reference']=='gauge'
    top = gas['bias_pressure_Pa']/1000
    z = geometry(p)
    if installed:
        z['TopZ'] = GEN.gallery.bank_z_m + GEN.crossover.axis_mm/1000 - GEN.gallery.grade_z_m
        check(z['TopZ'], installed['geometry']['top_m'])
        hydraulic = installed['hydraulic']
        check(top, hydraulic['gas_kPa_g'])
        check(3*p.flow, hydraulic['flow_kg_s'])
    formed, correction = cold_leg(p,z)
    cold, hot = p.rho(p.cold), p.rho(p.hot)
    gc, gh = cold*p.g/1000, hot*p.g/1000
    descend = gc*(z['TopZ']-z['SGOutZ']) - (gc-gh)*correction
    climb = descend-(gc-gh)*(z['CoolingZ']-z['SGInZ'])
    check(descend-climb+(gc-gh)*(z['SGInZ']-z['HeatingZ']), p.lift)
    result = dict(nozzle_length_m=p.nozzle_length,revision='D-091', date='2026-12-30', elevations_m=z,
                  top_pressure_kPa_g=top, cold_density_kg_m3=cold, hot_density_kg_m3=hot,
                  gravity_m_s2=p.g, flow_m3_s=p.Q, pump_efficiency=p.ep, motor_efficiency=p.em,
                  cold_correction_m=correction, buoyancy_kPa=p.lift, cases={})
    if installed:
        result.update(revision='D-103', date='2027-01-01')
    for case, scale in [('Nominal',1),('Half',.5),('Double',2)]:
        # Installed sensitivity changes only the crossover and lower junctions.
        if installed:
            scale = 1
        budget = p.cases['Nominal' if installed else case]
        core, nozzles = budget['common']['core'], budget['common']['nozzles']
        if installed:
            point = hydraulic[{'Nominal':'current', 'Half':'half_k', 'Double':'double_k'}[case]]
            cold_sg, hot_sg = point['cold_kPa'], point['hot_kPa']
            check(cold_sg+hot_sg, point['generator_kPa'])
            expected = {r['pair']:r for r in point['rows']}
        else:
            cold_sg = cold_generator_loss(p,formed,scale) + budget['bank']['crossover']/2
            hot_sg = budget['sg']-cold_sg
        row = dict(cold_sg_kPa=cold_sg, hot_sg_kPa=hot_sg, core_kPa=core,
                   nozzles_kPa=nozzles, circuits={})
        for k, loop in budget['loops'].items():
            loss = pipes(p,k,scale,loop)
            rise = sum(loss.values())+core+nozzles+cold_sg+hot_sg-p.lift
            if installed:
                r = expected[k]
                shaft = rise*p.Q/p.ep
                loop = dict(rise=rise, head=rise/gc, shaft=shaft, electric=shaft/p.em)
                check(rise, r['rise_kPa'])
                check(loop['head'], r['head_m'])
                check(shaft, r['shaft_kW'])
                check(loop['electric'], r['electric_kW'])
            else:
                check(rise, loop['rise'])
            # Pressure in kPa(g), elevations in m, friction losses in kPa.
            sgout = top + descend - cold_sg
            suction = sgout + gc*(z['SGOutZ']-z['SuctionZ']) - loss['SuctionLoss']
            discharge = suction + loop['rise'] - gc*(z['DischargeZ']-z['SuctionZ'])
            inlet = discharge + gc*(z['DischargeZ']-z['ReactorInZ']) - loss['ReturnLoss']
            bottom = inlet + gc*(z['ReactorInZ']-z['BottomZ']) - nozzles/2
            outlet = (bottom - gc*(z['HeatingZ']-z['BottomZ'])
                      - gh*(z['ReactorOutZ']-z['HeatingZ']) - core - nozzles/2)
            sgin = outlet + gh*(z['ReactorOutZ']-z['SGInZ']) - loss['HotLoss']
            closure = sgin - hot_sg - climb - top
            check(closure,0)
            stations = dict(SGOut=sgout,Suction=suction,Discharge=discharge,ReactorIn=inlet,
                            Bottom=bottom,ReactorOut=outlet,SGIn=sgin)
            if installed:
                for key, pressure in stations.items():
                    check(pressure/100, r['pressures_bar_g'][key])
            row['circuits'][k] = dict(rise_kPa=loop['rise'],head_m=loop['head'],
                shaft_kW=loop['shaft'],electrical_kW=loop['electric'],losses_kPa=loss,
                pressures_bar_g={key:x/100 for key,x in stations.items()},closure_Pa=closure*1000)
        row['total_electrical_MW'] = sum(c['electrical_kW'] for c in row['circuits'].values())/1000
        check(row['total_electrical_MW'], point['electric_MW'] if installed else budget['total']/1000)
        result['cases'][case]=row
    return result


def worksheet(d):
    lines = ['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2027-01-01
---------------

# Normal coolant pressure profile''', '¢` format = "h3" `']
    add = lines.append
    checks = {}
    def val(name, x, unit=''):
        add(f'¢` {name} = {x:.15g} {unit}'.rstrip()+' `')
    def eq(name, expression, unit, ref):
        add(f'¢` {name} = {expression} = %% {unit} `')
        checks[name] = ref

    add('D-103 · Six modular generators, three pumps and 18,500 kg/s. Each pump serves two equally loaded generators. Station pressures are gauge. The pump rise is a differential including the head needed to lift the salt between the ports.')
    add('The crossover centerline represents the gas reference until the liquid level is defined. All elevations are above the reactor building floor. The installed hydraulic study supplies the generator losses for the full chamber area and curved elbows. Rebuild for changes in flow or geometry.')
    add('## Reference and thermal head')
    val('TopPressure',d['top_pressure_kPa_g']/100,'bar')
    for name, height in d['elevations_m'].items():
        val(name,height,'m')
    val('ColdDensity',d['cold_density_kg_m3'],'kg/m3')
    val('HotDensity',d['hot_density_kg_m3'],'kg/m3')
    val('Gravity',d['gravity_m_s2'],'m/s2')
    val('VolumeRate',d['flow_m3_s'],'m3/s')
    val('PumpEfficiency',d['pump_efficiency'])
    val('MotorEfficiency',d['motor_efficiency'])
    val('ColdCorrection',d['cold_correction_m'],'m')
    add('ColdCorrection is the temperature-weighted height correction for the descending generator leg. Both lower salt ports have the same elevation. Buoyancy is already included in each imported pump rise.')
    gc = d['cold_density_kg_m3']*d['gravity_m_s2']/1000
    gh = d['hot_density_kg_m3']*d['gravity_m_s2']/1000
    z = d['elevations_m']
    descent = gc*(z['TopZ']-z['SGOutZ'])-(gc-gh)*d['cold_correction_m']
    eq('ColdGradient','ColdDensity * Gravity','kPa/m',gc)
    eq('HotGradient','HotDensity * Gravity','kPa/m',gh)
    eq('Descent','ColdGradient * (TopZ - SGOutZ) - (ColdGradient - HotGradient) * ColdCorrection','kPa',descent)
    eq('Climb','Descent - (ColdGradient - HotGradient) * (CoolingZ - SGInZ)','kPa',descent-(gc-gh)*(z['CoolingZ']-z['SGInZ']))
    eq('Buoyancy','(ColdGradient - HotGradient) * (CoolingZ - HeatingZ)','kPa',d['buoyancy_kPa'])
    eq('PortLift','ColdGradient * (DischargeZ - SuctionZ)','kPa',gc*(z['DischargeZ']-z['SuctionZ']))
    base = d['cases']['Nominal']
    val('ColdSG',base['cold_sg_kPa'],'kPa')
    val('HotSG',base['hot_sg_kPa'],'kPa')
    val('CoreLoss',base['core_kPa'],'kPa')
    val('Nozzles',base['nozzles_kPa'],'kPa')
    eq('SGOut','TopPressure + Descent - ColdSG','bar',base['circuits']['A']['pressures_bar_g']['SGOut'])
    add('The paths start at the shared pressure datum, pass through the cold leg, pump and reactor, then return through the hot leg. Half the combined vessel nozzle loss is assigned to each side. The cold descent to the bottom includes no extra downcomer allowance.')
    for i,(k,loop) in enumerate(base['circuits'].items(),101):
        add(f'## P-{i} · Circuit {k}')
        for name,x in loop['losses_kPa'].items():
            val(name+k,x,'kPa')
        val('Rise'+k,loop['rise_kPa'],'kPa')
        def station(name,expr):
            eq(name+k,expr.replace('@',k),'bar',loop['pressures_bar_g'][name])
        station('Suction','SGOut + ColdGradient * (SGOutZ - SuctionZ) - SuctionLoss@')
        station('Discharge','Suction@ + Rise@ - PortLift')
        station('ReactorIn','Discharge@ + ColdGradient * (DischargeZ - ReactorInZ) - ReturnLoss@')
        station('Bottom','ReactorIn@ + ColdGradient * (ReactorInZ - BottomZ) - Nozzles / 2')
        station('ReactorOut','Bottom@ - ColdGradient * (HeatingZ - BottomZ) - HotGradient * (ReactorOutZ - HeatingZ) - CoreLoss - Nozzles / 2')
        station('SGIn','ReactorOut@ + HotGradient * (ReactorOutZ - SGInZ) - HotLoss@')
        eq('ReturnTop'+k,f'SGIn{k} - Climb - HotSG','bar',d['top_pressure_kPa_g']/100)
        eq('Head'+k,f'Rise{k} / ColdGradient','m',loop['head_m'])
        eq('Shaft'+k,f'Rise{k} * VolumeRate / PumpEfficiency','kW',loop['shaft_kW'])
        eq('Input'+k,f'Shaft{k} / MotorEfficiency','kW',loop['electrical_kW'])
    add('## Three pumps in service')
    eq('MeanRise','(RiseA + RiseB + RiseC) / 3','kPa',sum(x['rise_kPa'] for x in base['circuits'].values())/3)
    eq('MeanBottom','(BottomA + BottomB + BottomC) / 3','bar',sum(x['pressures_bar_g']['Bottom'] for x in base['circuits'].values())/3)
    eq('TotalShaft','ShaftA + ShaftB + ShaftC','MW',sum(x['shaft_kW'] for x in base['circuits'].values())/1000)
    eq('TotalInput','InputA + InputB + InputC','MW',base['total_electrical_MW'])
    add('## Fitting sensitivity')
    add('The half and double cases vary only the crossover and lower elbow junction loss coefficients. Branch losses and flow stay fixed.')
    for name in ('Half','Double'):
        case = d['cases'][name]
        loops = list(case['circuits'].values())
        val('ColdSG'+name,case['cold_sg_kPa'],'kPa')
        val('SuctionLoss'+name,sum(o['losses_kPa']['SuctionLoss'] for o in loops)/3,'kPa')
        val('Rise'+name,sum(o['rise_kPa'] for o in loops)/3,'kPa')
        for tag,expr in [('Suction','TopPressure + Descent - ColdSG@ + ColdGradient * (SGOutZ - SuctionZ) - SuctionLoss@'),
                         ('Discharge','Suction@ + Rise@ - PortLift')]:
            eq(tag+name,expr.replace('@',name),'bar',sum(o['pressures_bar_g'][tag] for o in loops)/3)
        eq('Input'+name,f'3 * Rise{name} * VolumeRate / (PumpEfficiency * MotorEfficiency)','MW',case['total_electrical_MW'])
    add('## Interpretation')
    add('Each return to the crossover should reproduce the pressure reference. The small spread at the common bottom plenum measures the inconsistency of imposed equal flows. Use its mean for the drawing. Changing the gas reference shifts gauge pressures equally without changing pump power.')
    add('Velocity-head changes, gas space levels, detailed flow sharing, suction margin and transients remain open. TK-401 is isolated in this calculation. Pressure ratings, protection settings and motor selection are separate decisions. See coolant-pressure-check.md for allocations, sources and verification.')
    d['hurmet_checks'] = checks
    return '\n\n'.join(lines)+'\n'


if __name__ == '__main__':
    p = load_pump()
    files = [ROOT/'heat-transport/coolant-storage/calculations/coolant-inventory-results.json', PUMP/'study.py', PUMP/'routes.json', PUMP.parent/'Modular coolant pumps - Hurmet.md',
             GALLERY/'gallery_coupled.py', GENERATOR/'counterflow/counterflow-sizing/study.py',
             GENERATOR/'counterflow/counterflow-sizing/thermal.py', GENERATOR/'counterflow/counterflow-sizing/water.csv',
             GENERATOR/'counterflow/straight-support-stability/inputs.json', GALLERY/'gallery_pumped.py',
             GALLERY/'gallery_reflow.py', GALLERY/'gallery_branches.py', GALLERY/'gallery_air.py', Path(__file__),
             ROOT/'design/engineering/fast_salt_engineering/circulation.py',
             steam_generator.DEFAULT_MODEL, Path(steam_generator.__file__)]
    reference = HERE/'coolant-pressure-tee-reference.json'
    OUT.mkdir(parents=True,exist_ok=True)
    if '--reference' in sys.argv:
        data = calculate(p)
        target = OUT/reference.name
    else:
        passages = GENERATOR/'installed-hydraulics/results.json'
        data = calculate(p, json.loads(passages.read_text()))
        files.extend([reference, passages])
        target = OUT/'coolant-pressure-results.json'
    data['circulation_inputs_sha256'] = CIRC.fingerprint()
    data['sources'] = {str(f.relative_to(ROOT)):hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
    if '--reference' not in sys.argv:
        (OUT/NAME).write_text(worksheet(data))
    target.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    print(json.dumps(data['cases']['Nominal'],indent=2))
