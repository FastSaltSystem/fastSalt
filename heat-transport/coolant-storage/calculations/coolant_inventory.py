"""Preliminary coolant inventory; publishes a live Hurmet volume/mass balance.

Run from any directory. Defaults to the project geometry directory; no Blender required.
Geometry remains a layout estimate, not measured internal fluid volume.
"""

# Shared Hurmet publication style; calculation inputs retain full precision.
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
from fast_salt_engineering import steam_generator

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'calculations'))
from hurmet_style import write_worksheet

import argparse,hashlib,json,math,tomllib
ROOT=Path(__file__).resolve().parent

def modular_headers(gen):
    bores=gen.header.bores
    runs=steam_generator.header_runs(gen)
    reducer=gen.header.reducer_m
    assert math.isclose(sum(runs)+(len(bores)-1)*reducer,2*gen.header.half_m)
    barrels=sum(math.pi*d*d*l/4 for d,l in zip(bores,runs))
    reducers=sum(reducer*math.pi*(a*a+a*b+b*b)/12 for a,b in zip(bores,bores[1:]))
    return 2*(barrels+reducers),sum(bores)/len(bores)


PROFILES=ROOT.parents[2]/'heat-transport/steam-generator/calculations/counterflow/straight-support-stability/inputs.json'
ROUTES=ROOT.parents[2]/'heat-transport/coolant-pump/calculations/modular-pump/routes.json'
SUPPORT=ROOT.parents[2]/'heat-transport/steam-generator-gallery/calculations/modular-generator/sg-open-plenum/expected.json'


def channel_dimensions(path):
    core=json.loads(path.read_text())['inputs']
    count,bore=core['TubeCount'],core['TubeBore']
    if (count['unit'] or bore['unit']!='m' or type(count['value']) is not int or count['value']<=0
            or type(bore['value']) not in (int,float) or not 0<bore['value']<math.inf):
        raise ValueError('Expected a positive channel count and a bore in metres')
    return count['value'],bore['value']


def extract(models,hub,*,channels=None):
    c = load_circulation(hub/'heat-transport/coolant-circuit/parameters.toml')
    gen=steam_generator.load(hub/'heat-transport/steam-generator/parameters.toml')
    bank,header,cross,ref=gen.bundle,gen.header,gen.crossover,gen.reference
    sys.path[:0]=[str(models/'src'),str(models/'models')]
    import wistr_reactor as reactor
    routes={name:dict(length_m=r['length'],start_m=r['ends'][0],end_m=r['ends'][1],
                      bore_m=c.branch if name.endswith(' tie') else c.main)
            for name,r in json.loads(ROUTES.read_text()).items()}
    assert len(routes)==27
    for k in 'ABC':
        for suffix in [' hot supply',' cold',' suction',' hot collector',' cold collector',
                       '1 hot tie','1 cold tie','2 hot tie','2 cold tie']:
            q=routes[k+suffix]
            assert q['length_m']+.0001>=math.dist(q['start_m'],q['end_m'])
            if 'tie' in suffix:
                x,y,z=q['start_m']
                assert abs(x-(gen.gallery.bank_x_m+header.half_m))<.0001 and abs(z-(gen.gallery.bank_z_m+header.axis_z_mm/1000))<.0001
        discharge=routes[k+' cold']['end_m']
        inlet=routes[k+' suction']['end_m']
        assert math.dist(discharge,[inlet[0]+c.outlet_reach_m,inlet[1],inlet[2]+c.rise])<.0001
    def length(hot,tie):
        return sum(q['length_m'] for n,q in routes.items()
                   if ('hot' in n)==hot and ('tie' in n)==tie)
    ends=[math.hypot(*routes[k+t]['start_m'][:2]) for k in 'ABC' for t in [' hot supply',' cold']]
    assert max(ends)-min(ends)<.001
    leg=steam_generator.leg_volume(gen,json.loads(PROFILES.read_text())['salt'])
    headers,mean_bore=modular_headers(gen)
    d=reactor.dimensions();p=reactor.PRESENTATION;ly=reactor.LAYERS
    storagepath=hub/'heat-transport/coolant-storage/parameters.toml'
    storage=tomllib.loads(storagepath.read_text())
    tank=storage['equipment']['TK-401'];cap=storage['capacity_screen']
    fill=storage['temperatures']['fill_and_storage_K']
    corepath=hub/'reactor/core/calculations/core-coolant-loss-results.json'
    count,bore=channels if channels is not None else channel_dimensions(corepath)
    inputs={
      'Legs':(reactor.CONNECTIONS['count_per_level'],''),
      'LowerRadius':(d['vessel_inner_radius'],'m'),'ReflectorRadius':(d['reflector_radius'],'m'),
      'HotRadius':(d['hot_inner_radius'],'m'),'BottomHeight':(ly['bottom_plenum'],'m'),
      'DownHeight':(d['hot_plenum_z']-p['downcomer_roof_thickness']-ly['bottom_plenum'],'m'),
      'HotHeight':(ly['hot_plenum'],'m'),'CoreHeight':(reactor.CORE['height'],'m'),
      'LowerReflector':(ly['bottom_reflector'],'m'),'UpperReflector':(ly['top_reflector'],'m'),
      'CoreFlowArea':(count*math.pi*bore**2/4,'m2'),
      'UnitsPerLoop':(gen.per_loop,''),'ModuleCount':(bank.modules,''),'LegsPerModule':(bank.legs_per_module,''),'LegVolume':(leg,'m3'),
      'ActiveSpan':(bank.module_m,'m'),'UpperRadius':(gen.salt.upper_m/2,'m'),'LowerChamberRadius':(gen.salt.lower_m/2,'m'),
      'BridgesPerModule':(cross.per_module,''),'CrossBore':(cross.bore_m,'m'),'CrossSpan':(cross.span_m,'m'),
      'CrossRise':(ref.rise_m,'m'),'PlugReach':(ref.blind_reach_m,'m'),
      'HeaderPair':(headers,'m3'),'MeanHeaderBore':(mean_bore,'m'),
      'DropBore':(header.drop_m,'m'),'DropRise':(header.rise_m,'m'),'DropAllowance':(ref.inventory_drop_allowance_m,'m'),
      'MainBore':(c.main,'m'),'BranchBore':(c.branch,'m'),
      'HotLength':(length(True,False),'m'),'ColdLength':(length(False,False),'m'),
      'HotTies':(length(True,True),'m'),'ColdTies':(length(False,True),'m'),
      'NozzleBore':(reactor.CONNECTIONS['pipe_diameter']-2*.035,'m'),
      'EndRadius':(sum(ends)/len(ends),'m'),
      'CollectorID':(2*1.075,'m'),'CollectorHeight':(.836+.780,'m'),
      'InletLength':(c.inlet_length_m,'m'),'OutletReach':(c.outlet_reach_m,'m'),'ServiceVolume':(2,'m3'),
      'TankOD':(tank['bare_diameter_m'],'m'),'TankHeight':(tank['bare_height_m'],'m'),
      'OldDiameter':(8.2,'m'),'OldHeight':(16,'m'),
      'Jacket':(tank['radial_insulation_m']+tank['cladding_m'],'m'),
      'TankWall':(cap['radial_wall_allowance_m'],'m'),'TankEndAllowance':(cap['total_end_height_allowance_m'],'m'),
      'FreeboardFraction':(cap['freeboard_fraction'],''),'HeelFraction':(cap['heel_fraction'],''),'InventoryMargin':(cap['inventory_uncertainty_fraction'],''),
      'FillTemperature':(fill,'K'),'StoreTemperature':(fill,'K'),
      'HotTemperature':(c.hot,'K'),'ColdTemperature':(c.cold,'K'),
      'DensityIntercept':(c.density_intercept,"'kg/m3'"),'DensitySlope':(c.density_slope,"'kg.m-3.K-1'"),
    }
    sources=[hub/'heat-transport/steam-generator/parameters.toml',Path(steam_generator.__file__),
             PROFILES,ROUTES,SUPPORT,storagepath,corepath,hub/'design/engineering/fast_salt_engineering/circulation.py',models/'models/wistr_reactor.py',
             *[hub/'heat-transport/steam-generator/geometry'/f'build_{n}.py' for n in
               ('sg_five','sg_ten','sg_upper_tees','sg_salt_tees')],
             hub/'heat-transport/steam-generator-gallery/geometry/build_sg_modular_gallery.py', hub/'heat-transport/coolant-pump/geometry/build_salt_pump.py',
             ROOT.parents[2]/'heat-transport/steam-generator/calculations/counterflow/counterflow-sizing/study.py']
    return inputs,routes,sources,dict(end_radii_m=ends,nominal_leg_height_m=bank.active_leg_m)


def publish(models,hub,out):
    count,bore=channel_dimensions(hub/'reactor/core/calculations/core-coolant-loss-results.json')
    inputs,routes,sources,extra=extract(models,hub,channels=(count,bore))
    out.mkdir(parents=True,exist_ok=True);md=[];values={};checks={}
    def text(s):md.append(s.strip())
    def inp(n):
        v,u=inputs[n];values[n]=v;text(f'¢` {n} = {v:.12g} {u} `')
    def calc(n,expr,value,u=''):
        values[n]=value;checks[n]=value;text(f'¢%%` {n} = {expr} = 〔{value:.10g}〕 {u} `')
    def C(n,expr,u=''):
        # Simple arithmetic only; equivalent Hurmet and Python expressions.
        value=eval(expr.replace('^','**'),{'__builtins__':{},'pi':math.pi,'sqrt':math.sqrt},values)
        calc(n,expr,value,u)
    text(f'''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Coolant salt inventory and TK-401

¢` format = "h3" `

D-092 tee geometry with the D-102 tank. See the installed salt study for the D-096 cover and elbow inventory.

Three circuits serve two 50-section, 10 m counterflow generators apiece. This worksheet counts the full cold fill once, then compares its volume at two temperatures with available storage. Water, steam, fuel, absorber, gas spaces and pipe insulation are excluded.

### Reactor coolant spaces

Bottom plenum and hot plenum are gross fluid envelopes, without deductions for supports, links and service hardware. The downcomer excludes the 40 mm separator thickness and starts above the bottom plenum, avoiding overlap. These are conservative geometric allowances, not exact net cavities.

Use {count:,} × {bore*1000:g} mm reactor channels, giving **{inputs['CoreFlowArea'][0]:.5f} m²**, consistently with the checked core pressure-loss calculation. Extend the area through the current {inputs['CoreHeight'][0]:g} m core and {inputs['LowerReflector'][0]:.2f}/{inputs['UpperReflector'][0]:.2f} m reflectors. The report's tabulated 3.86 m² differs by about {abs(3.86/inputs['CoreFlowArea'][0]-1):.0%}; the active estimate uses count and bore. Do not count the fuel volume as coolant. The coarse Blender hole pattern is illustrative and is not used as the engineering tube count.''')
    for n in ['Legs','LowerRadius','ReflectorRadius','HotRadius','BottomHeight','DownHeight','HotHeight','CoreHeight','LowerReflector','UpperReflector','CoreFlowArea']:inp(n)
    C('BottomVolume','pi * LowerRadius^2 * BottomHeight','m3')
    C('DownVolume','pi * (LowerRadius^2 - ReflectorRadius^2) * DownHeight','m3')
    C('HotVolume','pi * HotRadius^2 * HotHeight','m3')
    C('ChannelVolume','CoreFlowArea * (CoreHeight + LowerReflector + UpperReflector)','m3')
    C('ReactorVolume','BottomVolume + DownVolume + HotVolume + ChannelVolume','m3')
    text('''### Steam generators

Each module has five sections of 144 salt legs. Leg volume integrates 18 profiles with 3 m additional straight length and end penetrations. The active chamber length excludes solid ends and assembly gaps. Two stepped headers span 23.30 m each with four 400 mm tapered sections apiece.

Use the flooded support study convention. Count crossover bores to the plug noses and the full transverse passage. Lower drops end at the header bore and include a 500 mm horizontal allowance. Overlap at the tees and chambers is retained. Hydraulic lengths for friction exclude blind pockets.''')
    for n in ['UnitsPerLoop','ModuleCount','LegsPerModule','LegVolume','ActiveSpan','UpperRadius','LowerChamberRadius','BridgesPerModule','CrossBore','CrossSpan','CrossRise','PlugReach','HeaderPair','MeanHeaderBore','DropBore','DropRise','DropAllowance']:inp(n)
    C('SaltLegs','ModuleCount * LegsPerModule')
    C('SheetLength','ModuleCount * ActiveSpan','m')
    C('CrossCount','ModuleCount * BridgesPerModule')
    C('CrossLength','CrossSpan + 2 * (CrossRise + PlugReach)','m')
    C('DropBank','2 * ModuleCount * pi * DropBore^2 * (DropRise - MeanHeaderBore / 2 + DropAllowance) / 4','m3')
    C('Generators','Legs * UnitsPerLoop')
    C('TubeBank','SaltLegs * LegVolume','m3')
    C('Chambers','pi * SheetLength * (UpperRadius^2 + LowerChamberRadius^2)','m3')
    C('Crossovers','CrossCount * pi * CrossBore^2 * CrossLength / 4','m3')
    C('SGVolumeEach','TubeBank + Chambers + Crossovers + HeaderPair + DropBank','m3')
    C('SGVolume','Generators * SGVolumeEach','m3')
    # Independent cold flooded salt mass in the historical gravity study.
    assert math.isclose(values['SGVolumeEach']*(inputs['DensityIntercept'][0]-inputs['DensitySlope'][0]*723.15),
                        json.loads(SUPPORT.read_text())['Salt'],rel_tol=1e-9)
    text('''### Piping, pumps and services

The modular pump route export counts nine routes per circuit, including both common collectors and all four ties. Centerline lengths use fluid bores. Tee overlaps are retained. Vessel nozzles extend from the inner walls to the modeled line starts, retaining the earlier 1.33 m bore pending transition details. Use the full collector bore to its cover, inlet neck and a bounding outlet length from the shortest intersection radius to the discharge face. Omit rotor and diffuser deductions. The service allowance covers small internal spaces including the seal throat. Small services carry a combined allowance.''')
    for n in ['MainBore','BranchBore','HotLength','ColdLength','HotTies','ColdTies','NozzleBore','EndRadius','CollectorID','CollectorHeight','InletLength','OutletReach','ServiceVolume']:inp(n)
    C('HotPipeVolume','pi * (MainBore^2 * HotLength + BranchBore^2 * HotTies) / 4','m3')
    C('ColdPipeVolume','pi * (MainBore^2 * ColdLength + BranchBore^2 * ColdTies) / 4','m3')
    C('HotNozzleVolume','Legs * pi * NozzleBore^2 * (EndRadius - HotRadius) / 4','m3')
    C('ColdNozzleVolume','Legs * pi * NozzleBore^2 * (EndRadius - LowerRadius) / 4','m3')
    C('PipeVolume','HotPipeVolume + ColdPipeVolume + HotNozzleVolume + ColdNozzleVolume','m3')
    C('OutletLength','OutletReach - sqrt(CollectorID^2 - MainBore^2) / 2','m')
    C('PumpVolume','Legs * pi * (CollectorID^2 * CollectorHeight + MainBore^2 * (InletLength + OutletLength)) / 4','m3')
    C('LoopVolume','ReactorVolume + SGVolume + PipeVolume + PumpVolume + ServiceVolume','m3')
    text(f'''## Fixed charge and expansion

Use {inputs['FillTemperature'][0]-273.15:g} °C for cold fill and normal storage. Density follows the counterflow sizing study in kelvin. Hot and cold piping, plenums and nozzles use their respective temperatures. Pumps, services and downcomer use cold conditions. Channels and generator internals use the mean. Metal dimensions are held fixed. The {inputs['HotTemperature'][0]:g} K case applies the hot density to the entire charge including any salt already transferred.''')
    for n in ['FillTemperature','StoreTemperature','HotTemperature','ColdTemperature','DensityIntercept','DensitySlope']:inp(n)
    C('MeanTemperature','(HotTemperature + ColdTemperature) / 2','K')
    for n,t in [('FillDensity','FillTemperature'),('StoreDensity','StoreTemperature'),('HotDensity','HotTemperature'),('ColdDensity','ColdTemperature'),('MeanDensity','MeanTemperature')]:C(n,f'DensityIntercept - DensitySlope * {t}',"'kg/m3'")
    C('HotGroup','HotVolume + HotPipeVolume + HotNozzleVolume','m3')
    C('ColdGroup','BottomVolume + DownVolume + ColdPipeVolume + ColdNozzleVolume + PumpVolume + ServiceVolume','m3')
    C('MeanGroup','ChannelVolume + SGVolume','m3')
    C('ChargeMass','LoopVolume * FillDensity','kg')
    C('NormalLoopMass','HotGroup * HotDensity + ColdGroup * ColdDensity + MeanGroup * MeanDensity','kg')
    C('NormalExpansionMass','ChargeMass - NormalLoopMass','kg')
    C('NormalExpansionVolume','NormalExpansionMass / StoreDensity','m3')
    C('AllHotExpansionMass','ChargeMass - LoopVolume * HotDensity','kg')
    C('AllHotExpansionVolume','AllHotExpansionMass / StoreDensity','m3')
    C('NormalDrainVolume','NormalLoopMass / StoreDensity','m3')
    C('FullDrainStore','ChargeMass / StoreDensity','m3')
    C('FullDrainHot','ChargeMass / HotDensity','m3')
    text(f'''## Tank capacity

Reserve {100*inputs['FreeboardFraction'][0]:g}% of internal cylinder volume for freeboard and {100*inputs['HeelFraction'][0]:g}% for a heel. Apply {100*inputs['InventoryMargin'][0]:g}% uncertainty once to the all-hot charge. Wall and end deductions are space allowances. No credit for head volume or salt left in the loop.''')
    for n in ['TankOD','TankHeight','TankWall','TankEndAllowance','FreeboardFraction','HeelFraction','InventoryMargin','Jacket','OldDiameter','OldHeight']:inp(n)
    C('OutsideDiameter','TankOD + 2 * Jacket','m')
    C('TankID','TankOD - 2 * TankWall','m')
    C('TankClearHeight','TankHeight - TankEndAllowance','m')
    C('TankGrossEnvelope','pi * TankOD^2 * TankHeight / 4','m3')
    C('TankInternal','pi * TankID^2 * TankClearHeight / 4','m3')
    C('Freeboard','TankInternal * FreeboardFraction','m3')
    C('Heel','TankInternal * HeelFraction','m3')
    C('TankWorking','TankInternal * (1 - FreeboardFraction - HeelFraction)','m3')
    C('OldWorking','pi * (OldDiameter - 2 * TankWall)^2 * (OldHeight - TankEndAllowance) * (1 - FreeboardFraction - HeelFraction) / 4','m3')
    C('RequiredWorking','FullDrainHot * (1 + InventoryMargin)','m3')
    C('RequiredInternal','RequiredWorking / (1 - FreeboardFraction - HeelFraction)','m3')
    C('EquivalentID','sqrt(4 * RequiredInternal / (pi * TankClearHeight))','m')
    C('EquivalentOD','EquivalentID + 2 * TankWall','m')
    C('WorkingSurplus','TankWorking - RequiredWorking','m3')
    text('The minimum bare diameter assumes the selected height. Confirm net wetted volumes, actual salt charge and tank internals before fixing dimensions. The pressure wall and support design remain open.')
    assert math.isclose(values['LoopVolume'],sum(values[k+'Group'] for k in ['Hot','Cold','Mean']))
    assert math.isclose(values['NormalDrainVolume']+values['NormalExpansionVolume'],values['FullDrainStore'])
    # Extra scenarios use the same charge definition and remain externally computed.
    sensitivity=[]
    for temp in (698.15,values['FillTemperature'],773.15,values['ColdTemperature']):
        rho=values['DensityIntercept']-values['DensitySlope']*temp;mass=values['LoopVolume']*rho
        sensitivity.append(dict(fill_temperature_K=temp,normal_expansion_m3=(mass-values['NormalLoopMass'])/values['StoreDensity'],hot_drain_m3=mass/values['HotDensity']))
    results={'status':'Modular six-generator gallery, gross cavity allowances','inputs':{n:{'value':v,'unit':u} for n,(v,u) in inputs.items()},'routes':routes,'geometry_notes':extra,'hurmet_checks':checks,'fill_temperature_sensitivity':sensitivity,'sources':[{ 'path':str(p.relative_to(hub)) if p.is_relative_to(hub) else str(p), 'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sources]}
    write_worksheet(out/'Coolant inventory and storage capacity - Hurmet.md', '\n\n'.join(md)+'\n')
    (out/'coolant-inventory-results.json').write_text(json.dumps(results,indent=2)+'\n')
    for n in ['ReactorVolume','SGVolume','LoopVolume','NormalExpansionVolume','AllHotExpansionVolume','FullDrainHot','TankWorking','RequiredInternal','EquivalentOD','RequiredWorking','WorkingSurplus','SGVolumeEach','PipeVolume','ChargeMass']:print(f'{n}: {values[n]:.4f}')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--models',type=Path,default=ROOT.parents[2]/'geometry');parser.add_argument('--hub',type=Path,default=ROOT.parents[2]);parser.add_argument('--output',type=Path,default=ROOT)
    args=parser.parse_args();publish(args.models.resolve(),args.hub.resolve(),args.output.resolve())
