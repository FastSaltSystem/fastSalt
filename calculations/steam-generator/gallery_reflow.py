"""Full-load and air cooling comparisons for the paired 1 m branches. SI except MW, kW."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
CIRC = load_circulation()

import json
import math
from gallery_annex_flow import ANNEX, MAINS, balance, a, c
from gallery_pumped import FLOW, PUMP_EFF, MOTOR_EFF, coupled
from gallery_branches import MAIN, BRANCH
from gallery_louvres import NEW, FREE
from gallery_50mw import target

HERE=Path(__file__).resolve().parent
OUT=HERE/'outputs/gallery-reflow'
# Common length in each loop, hot + cold branches in series, and the
# flow-weighted length of the headers carrying one branch flow.
SNAPSHOT=((52.983324,28.68425,52.32925),2.7584,2.6851)

def geometry(path):
    if not path.is_file():
        return SNAPSHOT
    routes=json.loads(path.read_text())['routes']
    common=[]
    for k in 'ABC':
        hot,cold,header,suction=(routes[k+' '+i] for i in ('hot','cold','cold header','suction'))
        assert all(r['bore']==MAIN for r in (hot,cold,header,suction))
        span=header['length']
        legs=[]
        for j in '12':
            pair=[routes[k+j+' '+i+' branch'] for i in ('hot','cold')]
            assert all(r['bore']==BRANCH for r in pair)
            legs.append(sum(r['length'] for r in pair))
        assert abs(legs[0]-legs[1])<1.e-6
        offset=suction['points'][0][0]-header['points'][0][0]
        # The Blender suction jacket begins inside the header. Restore
        # the offset to the hydraulic centerline of the collection tee.
        common.append(hot['length']-span+cold['length']+suction['length']+offset)
        assert abs(legs[0]-SNAPSHOT[1])<1.e-5 and abs(span-SNAPSHOT[2])<1.e-5
    print('Geometry',common,legs[0],span,flush=True)
    return tuple(common),legs[0],span

def normal(lengths,diam=.62,branch=6.,split=0.,k=3.,cooling=None):
    # Hydraulic screen with imposed normal temperatures. Equal heat per metre
    # in each formed leg sets the centre of heat rejection at mid-height.
    hot,cold=CIRC.hot,CIRC.cold
    mean=(hot+cold)/2
    if cooling is None:
        cooling=ANNEX.base+a.z0+ANNEX.length/2
    total=FLOW
    flow=total/CIRC.loops
    unit=flow/2
    tube_flow=unit/(9*ANNEX.rows)
    area,perimeter=a.formed
    d=4*area/perimeter
    oval=math.pi*.011*.027/4
    od=4*oval/(math.pi*(3*(.0055+.0135)-math.sqrt((3*.0055+.0135)*(.0055+3*.0135))))
    # Preserve the gallery model's pressure-loss laws and mean properties.
    base=dict(core=c.tube(total,.014,3.95,1.5,mean,c.Acore),
              straight=c.tube(tube_flow,d,2*ANNEX.length,0.,mean,area),
              ends=c.tube(tube_flow,.020,3.73,3.,mean)+c.tube(tube_flow,od,1.,2.,mean,oval),
              nozzle=c.tube(flow,1.33,4.53,1.5,mean),
              branches=c.tube(unit,diam,branch,k,mean),
              headers=c.tube(unit,MAIN,split,0.,mean))
    loops=[]
    head=a.g*(c.density(cold)-c.density(hot))*(cooling-c.core_z)
    for length in lengths:
        loss=dict(base,common=c.tube(flow,MAIN,length,CIRC.main_k,mean))
        rise=sum(loss.values())-head
        hyd=rise*flow/c.density(cold)/1e6
        loops.append(dict(loss=loss,head=head,rise=rise,hydraulicMW=hyd,cold=cold,salt=flow))
    shaft=sum(l['hydraulicMW'] for l in loops)/PUMP_EFF
    return dict(loops=loops,salt=total,hot=hot,cold=cold,shaftMW=shaft,pumpMW=shaft/MOTOR_EFF,
                cooling=cooling,thermalMW=total*c.saltcp(mean)*(hot-cold)/1e6)

def study(path):
    OUT.mkdir(parents=True,exist_ok=True)
    lengths,branch,split=geometry(path)
    data={}
    def save(key,r):
        if 'pumpMW' not in r:
            r.update(netMW=r['heat'],shaftMW=0.,pumpMW=0.)
        r['electricKW']=r['pumpMW']*1000
        r['riseKPa']=sum(i.get('rise',0) for i in r['loops'])/3000
        if 'air' in r:
            assert abs(r['airMW']-r['heat'])<1e-6
            assert max(abs(x) for i in r['loops'] for x in i['airNet'])<.001
        for i in r['loops']:
            if 'rise' in i:
                assert abs(i['rise']*i['salt']/c.density(i['cold'])-i['hydraulicMW']*1e6)<.001
        assert max(abs(i['head']+i.get('rise',0)-sum(i['loss'].values())) for i in r['loops'])<.001
        data[key]=r
        print(key,*(round(r.get(k,0.),6) for k in ('salt','air','heat','netMW','electricKW','riseKPa','cold','airK')),flush=True)
        (OUT/'results.json').write_text(json.dumps(data,indent=2)+'\n')
    for case,mains,opt in [('old',MAINS,dict(branch_id=.62)),('bore',MAINS,dict(branch_id=BRANCH)),
                           ('new',lengths,dict(branch_id=BRANCH,branch_length=branch,split_length=split))]:
        save(case+'Normal',normal(mains,opt['branch_id'],opt.get('branch_length',6.),opt.get('split_length',0.)))
        draft=dict(opt,intake_area=FREE*NEW)
        for f in (1.,.30):
            save(case+str(round(100*f)),coupled(f,0.,mains=mains,**draft))
        save(case,balance(ANNEX,mains,draft))
    save('refined',balance(ANNEX,lengths,draft,n=512,guess=data['new']['solution']))
    save('resist',balance(ANNEX,lengths,dict(draft,pump=100.)))
    for k in (1.5,6.):
        save('k'+str(k),normal(lengths,BRANCH,branch,split,k=k))
    save('target',target(mains=lengths,**opt))
    assert abs(data['new']['heat']-data['refined']['heat'])<.001
    assert abs(data['new']['salt']-data['refined']['salt'])<.05
    return data

def worksheet(results):
    cells=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Pump power and natural circulation with 1 m branches''','¢` format = "h3" `']
    refs={}
    add=cells.append
    def val(name,v,u=''):
        add(f'¢` {name} = {v:.14g} {u} `')
    def calc(name,expr,u,ref):
        add(f'¢%%` {name} = {expr} = %% {u} `')
        refs[name]=ref
    add('The Python solver computes individual circuit losses and coupled salt and air flows. This worksheet checks the balances at those operating points. Rerun the solver after changing geometry or boundary conditions.')
    add('## Normal steam production')
    old=results['oldNormal']
    new=results['newNormal']
    val('PlantFlow',FLOW,'kg/s')
    val('Supply',new['hot'],'K')
    val('ReturnTemp',new['cold'],'K')
    val('MeanCp',c.saltcp(CIRC.mean)/1000,'kJ/kg/K')
    calc('ThermalPower','PlantFlow * MeanCp * (Supply - ReturnTemp)','MW',new['thermalMW'])
    calc('LoopMass','PlantFlow / 3','kg/s',FLOW/3)
    calc('UnitMass','LoopMass / 2','kg/s',FLOW/6)
    val('MeanDensity',c.density(CIRC.mean),'kg/m3')
    val('InletDensity',c.density(CIRC.cold),'kg/m3')
    val('Fittings',3)
    add('Each path includes one hot and one cold branch. Both carry the flow for one generator. Velocities use the mean salt density.')
    for label,d,length,case in [('Old',.62,6.,old),('New',BRANCH,results['new']['options']['branch_length'],new)]:
        val(label+'Bore',d*1000,'mm')
        val(label+'Length',length,'m')
        v=4*FLOW/6/(math.pi*d*d*c.density(CIRC.mean))
        calc(label+'Speed',f'4 * UnitMass / (pi * {label}Bore^2 * MeanDensity)','m/s',v)
        val(label+'Darcy',(.79*math.log(v*d*c.density(CIRC.mean)/c.viscosity(CIRC.mean))-1.64)**-2)
        calc(label+'Loss',f'({label}Darcy * {label}Length / {label}Bore + Fittings) * MeanDensity * {label}Speed^2 / 2','kPa',case['loops'][0]['loss']['branches']/1000)
    add('## Three pumps with the revised routing')
    val('PumpEfficiency',PUMP_EFF)
    val('MotorEfficiency',MOTOR_EFF)
    r=new['loops'][0]
    for key in ('core','straight','ends','nozzle','headers'):
        val(key.capitalize()+'Loss',r['loss'][key]/1000,'kPa')
    val('Buoyancy',r['head']/1000,'kPa')
    calc('SharedTerms','CoreLoss + StraightLoss + EndsLoss + NozzleLoss + HeadersLoss + NewLoss - Buoyancy','kPa',(r['rise']-r['loss']['common'])/1000)
    for tag,loop in zip('ABC',new['loops']):
        val('Mains'+tag,loop['loss']['common']/1000,'kPa')
        calc('Rise'+tag,'SharedTerms + Mains'+tag,'kPa',loop['rise']/1000)
        calc('Hydraulic'+tag,'LoopMass * Rise'+tag+' / InletDensity','kW',loop['hydraulicMW']*1000)
    calc('MeanRise','(RiseA + RiseB + RiseC) / 3','kPa',new['riseKPa'])
    calc('ShaftPower','(HydraulicA + HydraulicB + HydraulicC) / PumpEfficiency','MW',new['shaftMW'])
    calc('Electric','ShaftPower / MotorEfficiency','MW',new['pumpMW'])
    val('PreviousRise',old['riseKPa'],'kPa')
    calc('PreviousPower','PlantFlow * PreviousRise / InletDensity / PumpEfficiency / MotorEfficiency','MW',old['pumpMW'])
    calc('Savings','PreviousPower - Electric','MW',old['pumpMW']-new['pumpMW'])
    calc('FractionSaved','Savings / PreviousPower','',1-new['pumpMW']/old['pumpMW'])
    add('## Natural circulation with pumps and fans off')
    add('Steam duty is zero. All seven bypass louvres are open. The solver finds three salt flows, a shared air intake flow and a mixed salt return temperature.')
    val('FreeArea',FREE*NEW,'m2')
    val('Stack',ANNEX.stack,'m')
    b=results['new']
    r=b['loops'][1]
    for label,key in [('Salt','salt'),('Air','air')]:
        for letter,loop in zip('ABC',b['loops']):
            val(label+letter,loop[key],'kg/s')
        calc(label+'Total',' + '.join(label+i for i in 'ABC'),'kg/s',b[key])
        calc(label+'PerUnit',label+'Total / 6','kg/s',b[key]/6)
    add('## Energy balance')
    add('Return and exhaust temperatures are enthalpy averages. The mean heat capacities cover the corresponding temperature intervals.')
    val('HotSalt',b['hot'],'K')
    val('ColdSalt',b['cold'],'K')
    val('SaltCp',c.saltcp((b['hot']+b['cold'])/2)/1000,'kJ/kg/K')
    calc('SaltDrop','HotSalt - ColdSalt','K',b['hot']-b['cold'])
    calc('SaltDuty','SaltTotal * SaltCp * SaltDrop','MW',b['heat'])
    val('Outside',b['tin'],'K')
    val('Exhaust',b['airK'],'K')
    val('AirCp',(a.enthalpy(b['airK'])-a.enthalpy(b['tin']))/(b['airK']-b['tin'])/1000,'kJ/kg/K')
    calc('AirDuty','AirTotal * AirCp * (Exhaust - Outside)','MW',b['airMW'])
    calc('MeanDuty','AirDuty / 6','MW',b['heat']/6)
    add('## Salt pressure balance for the middle circuit')
    add('The individual return streams mix at the bottom of the active core. The second term corrects for the difference between the middle circuit and the mixed return.')
    val('Gravity',a.g,'m/s2')
    val('HotDensity',c.density(b['hot']),'kg/m3')
    val('PairDensity',c.density(r['cold']),'kg/m3')
    val('MixedDensity',c.density(b['cold']),'kg/m3')
    val('Cooling',r['center'],'m')
    val('Heating',c.core_z,'m')
    val('MixPoint',c.core_z-1.70,'m')
    calc('SaltHead','Gravity * ((PairDensity - HotDensity) * (Cooling - Heating) + (PairDensity - MixedDensity) * (Heating - MixPoint))','Pa',r['head'])
    for k,v in r['loss'].items():val(k.capitalize(),v,'Pa')
    calc('SaltResistance','Core + Straight + Ends + Mains + Pump','Pa',r['head'])
    add('## Air pressure balance for the middle circuit')
    add('This path follows the rising salt leg. The local term includes the inlet, heating, exit and U-bend bank.')
    val('AirHead',r['airDrive'][0],'Pa')
    for k,v in zip(['Inlet','Friction','Local','Collector','Flue'],[r['common'],r['airFriction'][0],r['airLocal'][0],r['duct'],r['flue']]):val(k,v,'Pa')
    calc('AirResistance','Inlet + Friction + Local + Collector + Flue','Pa',r['airDrive'][0])
    add('## Change in natural circulation')
    val('OldSalt',results['old']['salt'],'kg/s')
    val('OldDuty',results['old']['heat'],'MW')
    calc('SaltGain','SaltTotal - OldSalt','kg/s',b['salt']-results['old']['salt'])
    calc('HeatGain','SaltDuty - OldDuty','kW',(b['heat']-results['old']['heat'])*1000)
    add('## Forced air at 30% salt flow')
    add('The fan solver targets 50 MW net. The energy balance charges pump shaft work to the salt. The electrical total includes the fan and pump motors.')
    t=results['target']
    val('GrossHeat',t['heat'],'MW')
    val('PumpInput',t['electricKW'],'kW')
    val('FanInput',t['fanKW'],'kW')
    calc('NetHeat','GrossHeat - PumpInput * MotorEfficiency','MW',t['netMW'])
    calc('TotalInput','PumpInput + FanInput','kW',t['totalKW'])
    (OUT/'audit-input.md').write_text('\n\n'.join(cells)+'\n')
    (OUT/'checks.json').write_text(json.dumps(refs,indent=2)+'\n')

if __name__=='__main__':
    worksheet(study(HERE.parents[2]/'fastSaltModels/outputs/sg-gallery-branches/routes.json'))
