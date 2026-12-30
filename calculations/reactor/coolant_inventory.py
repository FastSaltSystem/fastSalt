"""Preliminary coolant inventory; publishes a live Hurmet volume/mass balance.

Run from any directory. Defaults to sibling fastSaltModels; no Blender required.
Geometry remains a layout estimate, not measured internal fluid volume.
"""

# Shared Hurmet publication style; calculation inputs retain full precision.
import sys as _hurmet_sys
from pathlib import Path as _HurmetPath
_hurmet_sys.path.insert(0, str(_HurmetPath(__file__).resolve().parents[1]))
from hurmet_style import write_worksheet

from pathlib import Path
import argparse,hashlib,json,math,sys,tomllib
ROOT=Path(__file__).resolve().parent

def generator():
    # Match counterflow-sizing/study.py inventory(10) without a SciPy dependency.
    data=json.loads(PROFILES.read_text())['salt']
    assert len(data)==18
    total=0
    for path in data.values():
        for a,b in zip(path,path[1:]):
            total+=math.dist(a[:2],b[:2])*(a[3]+b[3])/2e9
    leg=total/len(data)+3*.0004908636913235592+.060*math.pi*.020**2/4
    area=lambda d: math.pi*d*d/4
    diam=[1,.90,.80,.65,.45]
    headers=2*sum(area(d)*2.214*m for d,m in zip(diam,[1.5,2,2,2,2.5]))
    for d,e in zip(diam,diam[1:]):
        headers+=2*(.30*(area(d)-area(e))+.40*(math.pi*(d*d+d*e+e*e)/12-area(e)))
    drops=4*area(.325)*sum(2.110-.248-.310-d/2+.31*math.pi/2-.029 for d in diam)
    return leg,headers,drops


PROFILES=ROOT.parent/'steam-generator/counterflow/straight-support-stability/inputs.json'
ROUTES=ROOT/'coolant-inventory-routes.json'


def extract(models,hub):
    sys.path[:0]=[str(models/'src'),str(models/'models')]
    import wistr_reactor as reactor
    routes=json.loads(ROUTES.read_text())
    assert len(routes)==27
    for k in 'ABC':
        for suffix in [' hot supply',' cold',' suction',' hot collector',' cold collector',
                       '1 hot tie','1 cold tie','2 hot tie','2 cold tie']:
            q=routes[k+suffix]
            assert q['bore_m']==(1 if 'tie' in suffix else 1.425) and q['length_m']>0
    def length(hot,tie):
        return sum(q['length_m'] for n,q in routes.items()
                   if ('hot' in n)==hot and ('tie' in n)==tie)
    ends=[math.hypot(*routes[k+t]['start_m'][:2]) for k in 'ABC' for t in [' hot supply',' cold']]
    assert max(ends)-min(ends)<.001
    leg,headers,drops=generator()
    d=reactor.dimensions();p=reactor.PRESENTATION;ly=reactor.LAYERS
    storagepath=hub/'design/engineering/coolant-storage.toml'
    storage=tomllib.loads(storagepath.read_text())
    tank=storage['equipment']['TK-401'];cap=storage['capacity_screen']
    inputs={
      'Legs':(reactor.CONNECTIONS['count_per_level'],''),
      'LowerRadius':(d['vessel_inner_radius'],'m'),'ReflectorRadius':(d['reflector_radius'],'m'),
      'HotRadius':(d['hot_inner_radius'],'m'),'BottomHeight':(ly['bottom_plenum'],'m'),
      'DownHeight':(d['hot_plenum_z']-p['downcomer_roof_thickness']-ly['bottom_plenum'],'m'),
      'HotHeight':(ly['hot_plenum'],'m'),'CoreHeight':(reactor.CORE['height'],'m'),
      'LowerReflector':(ly['bottom_reflector'],'m'),'UpperReflector':(ly['top_reflector'],'m'),
      'CoreFlowArea':(24576*math.pi*.014**2/4,'m2'),
      'UnitsPerLoop':(2,''),'SaltLegs':(7200,''),'LegVolume':(leg,'m3'),
      'SheetLength':(22.14,'m'),'UpperRadius':(.181,'m'),'LowerChamberRadius':(.179,'m'),
      'CrossCount':(25,''),'CrossBore':(.2,'m'),'CrossLength':(.144+math.pi*.165+.2098,'m'),
      'HeaderPair':(headers,'m3'),'DropBank':(drops,'m3'),
      'MainBore':(1.425,'m'),'BranchBore':(1,'m'),
      'HotLength':(length(True,False),'m'),'ColdLength':(length(False,False),'m'),
      'HotTies':(length(True,True),'m'),'ColdTies':(length(False,True),'m'),
      'NozzleBore':(reactor.CONNECTIONS['pipe_diameter']-2*.035,'m'),
      'EndRadius':(sum(ends)/len(ends),'m'),
      'PumpDiameter':(2.8,'m'),'PumpHeight':(1.8,'m'),
      'PumpVoidFraction':(.5,''),'ServiceVolume':(2,'m3'),
      'TankOD':(tank['bare_diameter_m'],'m'),'TankHeight':(tank['bare_height_m'],'m'),
      'OldDiameter':(8.2,'m'),'OldHeight':(16,'m'),
      'Jacket':(tank['radial_insulation_m']+tank['cladding_m'],'m'),
      'TankWall':(cap['radial_wall_allowance_m'],'m'),'TankEndAllowance':(cap['total_end_height_allowance_m'],'m'),
      'FreeboardFraction':(cap['freeboard_fraction'],''),'HeelFraction':(cap['heel_fraction'],''),'InventoryMargin':(cap['inventory_uncertainty_fraction'],''),
      'FillTemperature':(723.15,'K'),'StoreTemperature':(723.15,'K'),
      'HotTemperature':(890,'K'),'ColdTemperature':(810,'K'),
      'DensityIntercept':(2112.68,"'kg/m3'"),'DensitySlope':(.5635,"'kg.m-3.K-1'"),
    }
    sources=[PROFILES,ROUTES,storagepath,models/'models/wistr_reactor.py',
             ROOT.parent/'steam-generator/counterflow/counterflow-sizing/study.py']
    return inputs,routes,sources,dict(end_radii_m=ends,nominal_leg_height_m=10)


def publish(models,hub,out):
    inputs,routes,sources,extra=extract(models,hub)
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
    text('''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Coolant salt inventory and TK-401

¢` format = "h3" `

Three circuits serve two 50-section, 10 m counterflow generators apiece. This worksheet counts the full cold fill once, then compares its volume at two temperatures with available storage. Water, steam, fuel, absorber, gas spaces and pipe insulation are excluded.

### Reactor coolant spaces

Bottom plenum and hot plenum are gross fluid envelopes, without deductions for supports, links and service hardware. The downcomer excludes the 40 mm separator thickness and starts above the bottom plenum, avoiding overlap. These are conservative geometric allowances, not exact net cavities.

Use 24,576 × 14 mm reactor channels, giving **3.78318 m²**, consistently with the checked core pressure-loss calculation. Extend the area through the current 3.4 m core and 0.30/0.25 m reflectors. The report's tabulated 3.86 m² differs by about 2%; the active estimate uses count and bore. Do not count the fuel volume as coolant. The coarse Blender hole pattern is illustrative and is not used as the engineering tube count.''')
    for n in ['Legs','LowerRadius','ReflectorRadius','HotRadius','BottomHeight','DownHeight','HotHeight','CoreHeight','LowerReflector','UpperReflector','CoreFlowArea']:inp(n)
    C('BottomVolume','pi * LowerRadius^2 * BottomHeight','m3')
    C('DownVolume','pi * (LowerRadius^2 - ReflectorRadius^2) * DownHeight','m3')
    C('HotVolume','pi * HotRadius^2 * HotHeight','m3')
    C('ChannelVolume','CoreFlowArea * (CoreHeight + LowerReflector + UpperReflector)','m3')
    C('ReactorVolume','BottomVolume + DownVolume + HotVolume + ChannelVolume','m3')
    text('''### Steam generators

Each generator has 400 rows of nine paths with two salt legs each. Leg volume integrates the 18 exported profiles with the additional 3 m straight length and end penetrations. Two upper and two lower half chambers, 25 crossovers, two stepped headers and 20 drops follow the counterflow sizing study. Header and drop volumes are estimates.''')
    for n in ['UnitsPerLoop','SaltLegs','LegVolume','SheetLength','UpperRadius','LowerChamberRadius','CrossCount','CrossBore','CrossLength','HeaderPair','DropBank']:inp(n)
    C('Generators','Legs * UnitsPerLoop')
    C('TubeBank','SaltLegs * LegVolume','m3')
    C('Chambers','pi * SheetLength * (UpperRadius^2 + LowerChamberRadius^2)','m3')
    C('Crossovers','CrossCount * pi * CrossBore^2 * CrossLength / 4','m3')
    C('SGVolumeEach','TubeBank + Chambers + Crossovers + HeaderPair + DropBank','m3')
    C('SGVolume','Generators * SGVolumeEach','m3')
    text('''### Piping, pumps and services

The insulated gallery export counts nine routes per circuit, including both common collectors and all four ties. Centerline lengths use fluid bores. Tee overlaps are retained. Vessel nozzles extend from the inner walls to the modeled line starts, retaining the earlier 1.33 m bore pending transition details. Pump cavities use half the volute envelopes. Small services carry a combined allowance.''')
    for n in ['MainBore','BranchBore','HotLength','ColdLength','HotTies','ColdTies','NozzleBore','EndRadius','PumpDiameter','PumpHeight','PumpVoidFraction','ServiceVolume']:inp(n)
    C('HotPipeVolume','pi * (MainBore^2 * HotLength + BranchBore^2 * HotTies) / 4','m3')
    C('ColdPipeVolume','pi * (MainBore^2 * ColdLength + BranchBore^2 * ColdTies) / 4','m3')
    C('HotNozzleVolume','Legs * pi * NozzleBore^2 * (EndRadius - HotRadius) / 4','m3')
    C('ColdNozzleVolume','Legs * pi * NozzleBore^2 * (EndRadius - LowerRadius) / 4','m3')
    C('PipeVolume','HotPipeVolume + ColdPipeVolume + HotNozzleVolume + ColdNozzleVolume','m3')
    C('PumpEnvelopeVolume','Legs * pi * PumpDiameter^2 * PumpHeight / 4','m3')
    C('PumpVolume','PumpEnvelopeVolume * PumpVoidFraction','m3')
    C('LoopVolume','ReactorVolume + SGVolume + PipeVolume + PumpVolume + ServiceVolume','m3')
    text('''## Fixed charge and expansion

Use 450 °C for cold fill and normal storage. Density follows the counterflow sizing study in kelvin. Hot and cold piping, plenums and nozzles use their respective temperatures. Pumps, services and downcomer use cold conditions. Channels and generator internals use the mean. Metal dimensions are held fixed. The 890 K case applies the hot density to the entire charge including any salt already transferred.''')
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
    text('''## Tank capacity

Reserve 20% of internal cylinder volume for freeboard and 5% for a heel. Apply 10% uncertainty once to the all-hot charge. Wall and end deductions are space allowances. No credit for head volume or salt left in the loop.''')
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
    for temp in (698.15,723.15,773.15,810):
        rho=2112.68-.5635*temp;mass=values['LoopVolume']*rho
        sensitivity.append(dict(fill_temperature_K=temp,normal_expansion_m3=(mass-values['NormalLoopMass'])/values['StoreDensity'],hot_drain_m3=mass/values['HotDensity']))
    results={'status':'Counterflow six-generator gallery, preliminary capacity','inputs':{n:{'value':v,'unit':u} for n,(v,u) in inputs.items()},'routes':routes,'geometry_notes':extra,'hurmet_checks':checks,'fill_temperature_sensitivity':sensitivity,'sources':[{ 'path':str(p.relative_to(hub)) if p.is_relative_to(hub) else '../fastSaltModels/'+str(p.relative_to(models)), 'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sources]}
    write_worksheet(out/'Coolant inventory and storage capacity - Hurmet.md', '\n\n'.join(md)+'\n')
    (out/'coolant-inventory-results.json').write_text(json.dumps(results,indent=2)+'\n')
    for n in ['ReactorVolume','SGVolume','LoopVolume','NormalExpansionVolume','AllHotExpansionVolume','FullDrainHot','TankWorking','RequiredInternal','EquivalentOD','RequiredWorking','WorkingSurplus','SGVolumeEach','PipeVolume','ChargeMass']:print(f'{n}: {values[n]:.4f}')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--models',type=Path,default=ROOT.parents[1].parent/'fastSaltModels');parser.add_argument('--hub',type=Path,default=ROOT.parents[1]);parser.add_argument('--output',type=Path,default=ROOT)
    args=parser.parse_args();publish(args.models.resolve(),args.hub.resolve(),args.output.resolve())
