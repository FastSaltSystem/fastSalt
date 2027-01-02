"""Check the installed modular geometry against the earlier studies, SI units."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
from fast_salt_engineering import steam_generator
CIRC = load_circulation()
GEN = steam_generator.load()

import contextlib
import json
import math
import runpy
import shutil
import subprocess
import tomllib

import numpy as np

HERE = Path(__file__).resolve().parent
SG = HERE.parent
WORK = SG / 'outputs' / 'geometry-review'
WORK.mkdir(exist_ok=True, parents=True)
CF = SG.parents[1] / 'steam-generator/calculations/counterflow'
CIRCUIT = SG.parents[1] / 'coolant-circuit/calculations'
STORAGE = SG.parents[1] / 'coolant-storage/calculations'
COVERS = SG.parents[2] / 'reactor/vessel/insulated-covers/calculations'
PUMP = SG.parents[2] / 'heat-transport/coolant-pump/calculations/modular-pump'
load = lambda p: json.loads(p.read_text())
inventory = load(STORAGE / 'coolant-inventory-results.json')
routes = load(PUMP / 'routes.json')
nozzles = load(CIRCUIT / 'coolant-pressure-tee-reference.json')['nozzle_length_m']
pi = math.pi
basis = tomllib.loads((SG.parents[2]/'design/engineering/insulation.toml').read_text())
sg_ins = basis['generator']
cap = basis['cover']
conditions = basis['comparison']


geo = load(HERE/'installed-geometry.json')
bank, frame, site = (geo[k] for k in ('bank','frame','gallery'))
upper, lower = geo['upper'], geo['lower']
exhaust = geo['exhaust']
assert upper['crossovers']==upper['gas_taps']==GEN.crossover.count and lower['branches_per_side']==bank['modules']==GEN.bundle.modules
assert lower['bore_mm']==GEN.header.drop_id_mm and bank['module_pitch_m']==GEN.bundle.step_m and len(routes)==27
assert frame['under_manifold_louver_rows']==0 and frame['post_outside_mm']==210
assert exhaust['lip_above_grade_m']==45 and exhaust['flue_clear_m']==2.03
assert site['gas_taps']==6*upper['gas_taps'] and site['modules']==6*bank['modules']
centres = site['generator_centres_y_m']
slot_length = 23.4
widths = np.array(frame['slot_widths_m'][::-1])


class Gallery:
    """Same equal split and local K assumptions as modular-pump/study.py."""
    active_base = 9.10 + site['bank_datum_z_m'] + 2.372
    turn = 9.10 + exhaust['center_z_m']
    # Approximate full pair flow from each pair midpoint to its flue.
    trunks = 22.85 + geo['stack_move_m'] - np.array([
        (centres[k+'1']+centres[k+'2'])/2 for k in 'ABC'])

    def __init__(self, entry_k=2., *, passages=None):
        self.passages = passages
        self.entry_k = entry_k

    def entry(self, flow, rho):
        # Column order matches the solver. An open slot still has entry losses.
        areas = slot_length * widths
        return self.entry_k * (flow / areas)**2 / (2*rho)

    def distribution(self, loop, hot, cold, cross, scale, dp):
        m = loop/GEN.per_loop
        tm = (hot+cold)/2
        paths = self.passages
        headers = np.zeros(3)
        mains = dp(loop, tm, 1.33, nozzles, 1.5) + dp(loop, tm, CIRC.main, 0, CIRC.main_k)
        for side, t in [('hot', hot), ('cold', cold)]:
            for i,k in enumerate('ABC'):
                temp = hot if side=='hot' else cold[i]
                main = routes[k+(' hot supply' if side=='hot' else ' suction')]
                length = main['length'] + (routes[k+' cold']['length'] if side=='cold' else 0.)
                mains[i] += dp(loop[i], temp, CIRC.main, length, 0.)
                datum = main['ends'][1 if side=='hot' else 0][1]
                ties = [routes[k+j+' '+side+' tie'] for j in '12']
                ports = [tie['ends'][1][1] for tie in ties]
                span = sorted([datum]+ports)
                for a,b in zip(span,span[1:]):
                    n = sum(min(y,datum)<(a+b)/2<max(y,datum) for y in ports)
                    mains[i] += n/2 * dp(n*m[i],temp,CIRC.main,b-a,0.)
                for tie in ties:
                    mains[i] += dp(m[i],temp,CIRC.branch,tie['length'],CIRC.branch_k)/2
            h, ref, crossovers = GEN.header, GEN.reference, GEN.crossover
            for f,d,length,prev in steam_generator.header_segments(GEN):
                if prev is not None:
                    headers += f*(dp(m*f,t,prev,h.land_m,0.)+dp(m*f,t,(prev+d)/2,h.reducer_m,.15))
                headers += f*dp(m*f,t,d,length,.10)
            # Default reproduces the published tee case. The D-096 study
            # supplies wall-to-wall lengths and the two enlarged sections.
            length = paths['drop_m'] if paths else ref.drop_m
            headers += dp(m/GEN.bundle.modules,t,h.drop_m,length,ref.drop_k)
            for key,d,n in [('lower',GEN.salt.lower_m,GEN.bundle.modules),
                            ('upper',GEN.salt.upper_m,crossovers.count)]:
                if paths:
                    q = paths[key]
                    assert q['n'] == n
                    dh, area = q['dh_m'], q['area_m2']
                else:
                    dh, area = pi*d/(pi+2), pi*d*d/8
                headers += dp(m/(2*n),t,dh,GEN.bundle.active_m/(6*n),1.,area)
        bridge = paths['cross_m'] if paths else ref.cross_m
        return dict(mains=mains, headers=scale*headers,
                    crossover=scale*dp(m/crossovers.count,cross,crossovers.bore_m,bridge,ref.crossover_k))


def circulation_model():
    for folder, names in [('counterflow-natural',['circulation.py','gallery.json','prior.json']),
                          ('air-inlet-resistance',['resistance.py','geometry.json','bottom.json','flows.json']),
                          ('straight-support-stability',['inputs.json'])]:
        for name in names:
            shutil.copyfile(CF/folder/name, WORK/name)
    sys.path.insert(0,str(WORK))
    import circulation as c
    for k in ('air_tubes','salt_tubes','water_U','sections'):
        assert c.gal[k]==bank['counts_per_generator'][k]==bank['modules']*geo['module'][k]
    assert abs(c.z0+geo['module']['base_drop_m']-Gallery.active_base)<.0001
    return c


def circulation():
    c = circulation_model()
    cases = {}
    for name, opts in [('historical',dict(gallery=None)), ('modular',{}), ('refined',dict(n=512)),
                       ('open entry K=0.5',dict(gallery=Gallery(.5))),
                       ('entry K=10',dict(gallery=Gallery(10.))),
                       ('higher stopped pump loss',dict(pump=100.)), ('higher crown loss',dict(crown=8.))]:
        kw=dict(ratio=exhaust['clear_m']**2/(2.02*1.12),aspect='square',gallery=Gallery())
        kw.update(opts)
        q=c.solve(**kw)
        assert q['errorPa']<1e-4 and abs(sum(q['pairHeat'])-q['heat'])<1e-7
        for i,t in enumerate(q['coldK']):
            gas=2*np.dot(q['bankAir'][i],c.H(np.array(q['bankOut'][i]))-c.H(q['tin']))
            assert abs(gas-q['loop'][i]*c.cp((q['hot']+t)/2)*(q['hot']-t))<1
        cases[name]={k:q[k] for k in ('salt','air','heat','cold','airK','pairHeat','errorPa')}
    assert abs(cases['historical']['heat']-20.60)<.01
    for key in ('heat','salt','air'):
        assert abs(cases['refined'][key]/cases['modular'][key]-1)<1e-4
    return cases


def supports(panel, *, flooded_kg=None, upper_kg=None):
    # Keep the original gravity study and its regression outputs intact.
    beam=WORK/'gravity'
    beam.mkdir(exist_ok=True)
    for file in ('study.py','geometry.json'):
        shutil.copyfile(HERE/'sg-open-plenum'/file, beam/file)
    with (WORK/'gravity.log').open('w') as log, contextlib.redirect_stdout(log):
        study=runpy.run_path(str(beam/'study.py'))
    assert np.allclose(study['stations'],frame['post_stations_m'])
    wall=GEN.frame.post_wall_mm/1000
    side_web=GEN.frame.side_web_mm/1000
    parts=study['parts']
    assert math.isclose(parts['saltVolume'],inventory['hurmet_checks']['SGVolumeEach'],rel_tol=1e-9)
    solve=study['solve']
    # Projected brace envelopes have unspecified sections. No stiffness credit.
    # Preserve the previous jacket allowance (400 mm full field, including skins).
    extra=panel['ends_m2']*(sg_ins['end_wool_mm']-sg_ins['side_wool_mm'])/1000
    increment=extra*sg_ins['wool_density_kg_m3']*study['allowance']
    load=parts['gross']-parts['dampers']*study['allowance']+increment
    if flooded_kg is not None:
        assert flooded_kg > 0 and upper_kg is not None and upper_kg > 0
        load = flooded_kg
    results={'end_increment_kg':increment,'flooded_kg':load,'removed_damper_kg':parts['dampers']*study['allowance']}
    for name,width,web,share in [('center',.382,GEN.frame.center_web_mm/1000,.60),('steam',.260,side_web,.416),('feed',.260,side_web,.384)]:
        def run(n):
            return solve(width,share,True,wall=wall,n=n,scale=1.10*load/parts['gross'],tw=web)[0]
        v=run(8)
        fine=run(16)
        assert all(abs(v[k]/fine[k]-1)<.005 for k in ('M','R','shear'))
        results[name]=dict(shear=v['shear'],bending=v['flex'],post=v['Pbase']/study['post'](wall)['P'],
                           post_k2=v['Pbase']/study['post'](wall,2)['P'],
                           shear_kN=v['V']/1000, shear_limit_kN=study['capacity'](width,web)['Vallow']/1000,
                           peak_reaction_kN=v['R']/1000)
    from bundle_check import bundle
    return results,bundle(study,inventory['hurmet_checks'], installed_upper=upper_kg)


def panels():
    out=WORK/'panels'
    out.mkdir(exist_ok=True)
    shutil.copyfile(CF/'enclosure-insulation/insulation.py',out/'insulation.py')
    with (out/'study.log').open('w') as log, contextlib.redirect_stdout(log):
        case=runpy.run_path(str(out/'insulation.py'))['case']
    # build_sg_modular_gallery.py, outside envelope excluding openings and deck.
    length, wide, narrow = 23.60, 5.20, 2.48
    low, high = 3.18+.79, 14.55-3.18
    sides = length*(2*(low+high)+wide-narrow)
    ends = 2*(low*wide+high*narrow)-2*1.10**2-2*.89*.84-.13*.25
    # Reuse the historical solver with its fixed reference temperatures.
    constants=case.__globals__
    for key in ('hot','room','target'):
        assert constants[key]==conditions[key+'_K']
    h,e=conditions['convection_W_m2K'],conditions['emissivity']
    k=sg_ins['conductivity_W_mK']
    required, skin, flux = case(k,h,e,sg_ins['side_wool_mm']/1000)
    _, thin_skin, thin_flux = case(k,h,e,.13)
    _, end_skin, end_flux = case(k,h,e,sg_ins['end_wool_mm']/1000)
    assert end_skin+273.15 <= conditions['target_K']
    return dict(sides_m2=sides,ends_m2=ends,minimum_mm=required,skin_C=skin,flux_W_m2=flux,
                end_skin_if_130mm_C=thin_skin,end_flux_if_130mm_W_m2=thin_flux,
                end_skin_C=end_skin,end_flux_W_m2=end_flux,
                panel_mm=sg_ins['end_wool_mm']+sg_ins['end_facings_total_mm'],
                previous_thin_kW=(sides*flux+ends*thin_flux)/1000,
                uniform_kW=(sides+ends)*flux/1000,mixed_kW=(sides*flux+ends*end_flux)/1000)


def covers():
    shapes=load(COVERS/'cover-envelopes.json')
    moving=[v for k,v in shapes.items() if k.startswith('Insulation ')]
    fixed=[v for k,v in shapes.items() if k.startswith('Exhaust ')]
    assert len(moving)==6 and len(fixed)==1
    area=pi*geo['covers']['moving_radius_m']**2
    depth=min(q['min_vertical_depth_mm'] for q in moving)
    layer=cap['calcium_silicate_mm']
    assert depth>=layer and all(abs(q['top_m']+1.036-cap['rise_mm']/1000)<1e-6 for q in moving)
    with (WORK/'panels/cover.log').open('w') as log, contextlib.redirect_stdout(log):
        case=runpy.run_path(str(WORK/'panels/insulation.py'))['case']
    required,skin,flux=case(cap['conductivity_W_mK'],conditions['convection_W_m2K'],
                           conditions['emissivity'],layer/1000)
    assert skin+273.15 <= conditions['target_K']
    return dict(plan_disk_m2=area,moving_m3=sum(q['envelope_m3'] for q in moving),
                outlet_m3=fixed[0]['envelope_m3'],required_mm=required,depth_mm=depth,
                residual_mm=depth-layer,skin_C=skin,flux_W_m2=flux,disk_kW=area*flux/1000)


def worksheet(data,refresh):
    q=data['circulation']['modular']
    v=data['gravity']['center']
    t=data['panels']
    name='Modular gallery review - Hurmet.md'
    refs={}
    lines=['''---------------
decimalFormat: 1,000,000.
dateFormat: yyyy-mm-dd
fontSize: 12
pageSize: letter
saveDate: 2026-12-30
---------------

# Modular gallery review

=format = "h3"

Source fastSaltModels 5bd4b5b with the D-093 insulation revision and gallery_check.py. These balances check selected results imported from the coupled flow, beam and panel solvers. Rerun Python to change the geometry or boundary conditions.

## Open deck slots per generator

Gross opening before posts and ties. The circulation study lumps entrance losses into a coefficient of 2.''']
    def inp(key,value,unit):
        lines.append(f'={key} = {value:.14g} {unit}')
    def eq(key,expr,result,unit=''):
        lines.append(f'>{key} = {expr} = %% {unit}'.rstrip())
        refs[key]=result
    inp('Length',slot_length,'m')
    inp('SteamWidth',widths[0],'m')
    inp('FeedWidth',widths[1],'m')
    eq('Opening','Length * (SteamWidth + FeedWidth)',slot_length*sum(widths),'m2')
    lines.append('## Six generators with pumps and fans off\n\nAir enters at 25 °C. The salt heat capacity below is evaluated at the mean temperature of the mixed stream.')
    inp('AirFlow',q['air'],'kg/s')
    inp('SaltFlow',q['salt'],'kg/s')
    inp('Supply',CIRC.hot,'K')
    inp('ReturnTemp',q['cold'],'K')
    inp('Intercept',GEN.thermal.cp_intercept_J_kgK,'J/kg/K')
    inp('Slope',GEN.thermal.cp_slope_J_kgK2,'J/kg/K2')
    eq('SpecificHeat','Intercept - Slope * (Supply + ReturnTemp) / 2',GEN.thermal.cp_intercept_J_kgK-GEN.thermal.cp_slope_J_kgK2*(CIRC.hot+q['cold'])/2,'J/kg/K')
    eq('Heat','SaltFlow * SpecificHeat * (Supply - ReturnTemp)',q['heat'],'MW')
    lines.append('## Gravity case per generator\n\nCold flooded mass before girders. The point-load sensitivity assigns 60% to the center girder and adds 10%. The web is 20 mm thick.')
    g=data['gravity']
    inp('EarlierMass',g['flooded_kg']+g['removed_damper_kg']-g['end_increment_kg'],'kg')
    inp('Removed',g['removed_damper_kg'],'kg')
    lines.append('Retain the previous 400 mm jacket allowance and add the extra end wool with the same 5% parts allowance.')
    inp('Ends',t['ends_m2'],'m2')
    inp('SideWool',sg_ins['side_wool_mm'],'mm')
    inp('EndWool',sg_ins['end_wool_mm'],'mm')
    inp('Density',sg_ins['wool_density_kg_m3'],'kg/m3')
    eq('Increment','Ends * (EndWool - SideWool) * Density * 1.05',g['end_increment_kg'],'kg')
    eq('Flooded','EarlierMass - Removed + Increment',g['flooded_kg'],'kg')
    inp('Shear',v['shear_kN'],'kN')
    inp('Limit',v['shear_limit_kN'],'kN')
    eq('Utilization','Shear / Limit',v['shear'])
    b=data['bundle']
    lines.append('## Tube bundle stability\n\nThe Python beam model uses seven bands with 1.5 m pitch. It assigns the full wet upper assembly to the salt tubes in the reference case. Lowest linear gravity multipliers below one flag instability in the assumed restraint state. Actual contact and clearance remain unknown.')
    inp('UpperMass',b['wet_upper_kg'],'kg')
    lines.append('=Sections = 5')
    eq('UpperPerSection','UpperMass / Sections',b['wet_upper_kg']/5,'kg')
    for case,key in [('free','Free'),('engaged','Engaged'),('low_contact_stiffness','Soft')]:
        lines.append(f"={key}InPlane = {b[case]['fx']:.12g}")
        lines.append(f"={key}Transverse = {b[case]['fy']:.12g}")
    lines.append('Soft contact assumes 1 N/mm per band. The engaged case couples each band to the central post without a gap.')
    lines.append('## Enclosure heat loss per generator\n\nFlat fields only. The Python solver balances conduction, convection and radiation. Skin temperatures below are solver results. Facings receive no thermal credit.')
    inp('HotFace',conditions['hot_K'],'K')
    inp('Room',conditions['room_K'],'K')
    inp('Target',conditions['target_K'],'K')
    inp('Film',conditions['convection_W_m2K'],'W/m2/K')
    lines.append(f"=Emissivity = {conditions['emissivity']}")
    inp('RadiationConstant',5.670374419e-8,'W/m2/K4')
    boundary=conditions['target_K']
    ambient=conditions['room_K']
    target_flux=conditions['convection_W_m2K']*(boundary-ambient)+conditions['emissivity']*5.670374419e-8*(boundary**4-ambient**4)
    eq('TargetFlux','Film * (Target - Room) + Emissivity * RadiationConstant * (Target^4 - Room^4)',target_flux,'W/m2')
    inp('Facings',sg_ins['end_facings_total_mm'],'mm')
    eq('EndPanel','EndWool + Facings',t['panel_mm'],'mm')
    inp('Sides',t['sides_m2'],'m2')
    inp('WoolK',sg_ins['conductivity_W_mK'],'W/m/K')
    eq('MinWool','WoolK * (HotFace - Target) / TargetFlux',t['minimum_mm'],'mm')
    lines.append(f"At a 40 °C room temperature the side skin is {t['skin_C']:.2f} °C and the end skin is {t['end_skin_C']:.2f} °C. A negative margin exceeds the target.")
    inp('SideSkin',t['skin_C']+273.15,'K')
    inp('EndSkin',t['end_skin_C']+273.15,'K')
    eq('SideMargin','Target - SideSkin',conditions['target_K']-273.15-t['skin_C'],'K')
    eq('EndMargin','Target - EndSkin',conditions['target_K']-273.15-t['end_skin_C'],'K')
    eq('FullFlux','WoolK * (HotFace - SideSkin) / SideWool',t['flux_W_m2'],'W/m2')
    eq('EndFlux','WoolK * (HotFace - EndSkin) / EndWool',t['end_flux_W_m2'],'W/m2')
    eq('Installed','Sides * FullFlux + Ends * EndFlux',t['mixed_kW'],'kW')
    lines.append('## Six removable reactor covers\n\nMinimum vertical depth above the service recesses. Only the specified calcium silicate counts toward the thermal calculation. The projected disk excludes the separate exhaust piece. Joints, metal bridges and penetrations require local checks.')
    r=data['covers']
    inp('RecessDepth',r['depth_mm'],'mm')
    inp('Silicate',cap['calcium_silicate_mm'],'mm')
    eq('Remaining','RecessDepth - Silicate',r['residual_mm'],'mm')
    inp('DiskArea',r['plan_disk_m2'],'m2')
    inp('SilicateK',cap['conductivity_W_mK'],'W/m/K')
    eq('MinSilicate','SilicateK * (HotFace - Target) / TargetFlux',r['required_mm'],'mm')
    lines.append(f"The cover skin is {r['skin_C']:.2f} °C. The envelope includes uncredited depth for skins, clearances and structure.")
    inp('CoverSkin',r['skin_C']+273.15,'K')
    eq('CoverMargin','Target - CoverSkin',conditions['target_K']-273.15-r['skin_C'],'K')
    eq('CoverFlux','SilicateK * (HotFace - CoverSkin) / Silicate',r['flux_W_m2'],'W/m2')
    eq('DiskLoss','DiskArea * CoverFlux',r['disk_kW'],'kW')
    dims=geo['module']['bounds_xyz_m']
    lines.append('## Five-section shipping comparison\n\nEnvelope in the upright attitude, excluding shared headers and site framing. Retain the previous 5% parts allowance and 8% framing allowance for comparison.')
    inp('SteelMass',b['module_metal_kg'],'kg')
    inp('Width',dims[0][1]-dims[0][0],'m')
    inp('Depth',dims[1][1]-dims[1][0],'m')
    inp('Height',dims[2][1]-dims[2][0],'m')
    eq('DryMass','SteelMass * 1.05',b['module_metal_kg']*1.05,'kg')
    eq('FramedMass','DryMass * 1.08',b['module_metal_kg']*1.05*1.08,'kg')
    (WORK/'refs.json').write_text(json.dumps(refs,indent=2)+'\n')
    (WORK/'source.txt').write_text('\n\n'.join(lines)+'\n')
    subprocess.run(['node',str(PUMP/'check.cjs'),name,
                    '../../../../coolant-storage/calculations/outputs/coolant-inventory/coolant-inventory.html'],cwd=WORK,check=True)
    if refresh:
        shutil.copyfile(WORK/name,HERE/name)
    assert (HERE/name).read_bytes()==(WORK/name).read_bytes()


if __name__=='__main__':
    panel=panels()
    gravity,bundle=supports(panel)
    results=dict(circulation=circulation(),gravity=gravity,bundle=bundle,panels=panel)
    results["covers"]=covers()
    text=json.dumps(results,indent=2,allow_nan=False)+'\n'
    (WORK/'gallery-check.json').write_text(text)
    refresh='--refresh' in sys.argv
    worksheet(results,refresh)
    if refresh:
        (HERE/'gallery-check.json').write_text(text)
    saved=load(HERE/'gallery-check.json')
    for group,items in results.items():
        for key,row in items.items():
            old=saved[group][key]
            if isinstance(row,dict):
                assert all(np.allclose(value,old[k],rtol=1e-7,atol=1e-6) for k,value in row.items())
            elif isinstance(row,list):
                assert np.allclose(row,old)
            else:
                assert math.isclose(row,old,rel_tol=1e-8)
    print(text)
