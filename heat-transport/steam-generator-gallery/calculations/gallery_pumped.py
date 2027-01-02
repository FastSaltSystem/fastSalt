"""Three prescribed equal salt flows, common inlet and fan limits, SI except MW and kW."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
CIRC = load_circulation()

import json
from scipy.optimize import brentq
from gallery_fans import (ANNEX,MAINS,a,c,COUNT,AREA,EXTRA_K,FAN_EFF,DRIVE_EFF,
                          RATED_P,RATED_Q,FREEZE,MOTOR_KW)
OUT=Path(__file__).resolve().parent/'outputs/gallery-pumped'
FLOW=float(CIRC.total_flow)
PUMP_EFF=CIRC.pump_efficiency
MOTOR_EFF=CIRC.motor_efficiency

def coupled(fraction,pressure,n=128,*,mains=MAINS,**opts):
    salt=FLOW*fraction
    tin=opts.get('air_in',298.15)
    hot=opts.get('hot',CIRC.hot)
    rho=a.rho(tin)
    air=27*(1+pressure/303)**.5
    for _ in range(15):
        loops=[c.solve(fixed=salt,layout=ANNEX,duct_length=14.35-y,main_length=l,
                       shared_air=air,fan_pa=pressure,pumped=True,pump=0.,n=n,**opts)
               for y,l in zip(a.pair_y,mains)]
        flow=sum(r['air'] for r in loops)/3
        if abs(flow-air)<1e-6:break
        air=flow
    else:raise ValueError('Common plenum balance failed')
    heat=sum(r['heat'] for r in loops)/3
    cold=brentq(lambda t:salt*c.saltcp((hot+t)/2)*(hot-t)-heat*1e6,675.,hot)
    qair=sum(r['air']*(a.enthalpy(r['mixedK'])-a.enthalpy(tin)) for r in loops)/3e6
    tout=brentq(lambda t:flow*(a.enthalpy(t)-a.enthalpy(tin))-1e6*heat,tin,hot)
    assert abs(heat-qair)<1.e-6
    core=c.tube(salt,.014,3.95,1.5,(hot+cold)/2,c.Acore)
    for r in loops:
        r['loss']['core']=core
        r['head']+=a.g*c.slope*(cold-r['cold'])*1.7
        r['rise']=sum(r['loss'].values())-r['head']
        r['saltNet']=-r['rise']
        r['hydraulicMW']=r['rise']*salt/3/c.density(r['cold'])/1e6
        assert r['rise']>0 and max(map(abs,r['airNet']))<.0001
        # c.solve reports plant-equivalent totals. Store one pair per loop.
        for k in ('air','heat','salt'):r[k]/=3
        for k in ('axial_MW','dutyLegs'):r[k]=[v/3 for v in r[k]]
    shaft=sum(r['hydraulicMW'] for r in loops)/PUMP_EFF
    vol=flow/COUNT/rho
    total=pressure+EXTRA_K*.5*rho*(vol/AREA)**2 if pressure else 0.
    fan_kw=total*vol*COUNT/FAN_EFF/DRIVE_EFF/1000
    wall=min(min(min(r['inletWall']),r['minSaltWall']) for r in loops)
    return dict(fraction=fraction,salt=salt,air=flow,hot=hot,cold=cold,airK=tout,tin=tin,
                heat=heat,airMW=qair,netMW=heat-shaft,wall=wall,shaftMW=shaft,pumpMW=shaft/MOTOR_EFF,
                fanKW=fan_kw,totalPa=total,fanVolume=vol,addedPa=pressure,loops=loops)

def maximum(fraction,n=128,**opts):
    # The catalog selection is a flow/pressure envelope, not a measured fan curve.
    def residual(p):
        r=coupled(fraction,p,n,**opts)
        return max(r['fanVolume']/RATED_Q,r['totalPa']/RATED_P)-1
    p=brentq(residual,200.,RATED_P,xtol=.001)
    r=coupled(fraction,p,n,**opts)
    assert r['fanKW']*DRIVE_EFF/COUNT<MOTOR_KW
    assert r['wall']>FREEZE
    return r

def study():
    OUT.mkdir(parents=True,exist_ok=True)
    data={}
    def save(k,r):
        data[k]=r
        print(k,*(round(r[v],5) for v in ('air','totalPa','fanVolume','fanKW','heat','shaftMW','netMW','cold','wall')),flush=True)
        (OUT/'results.json').write_text(json.dumps(data,indent=2)+'\n')
    for fraction in (1.,.5,.3,.25,.2,.1,.75,.4):
        save(str(int(100*fraction)),maximum(fraction))
    save('draft',coupled(1.,0.))
    save('part',coupled(1.,400.))
    save('fine',maximum(1.,n=512))
    for key in ('heat','netMW','air','shaftMW'):
        assert abs(data['fine'][key]/data['100'][key]-1)<.001
    for key,opts in [('small',dict(shape=a.same_area)),('crown',dict(crown=8.)),
                     ('branch',dict(branch_id=.80)),('warm',dict(air_in=313.15)),
                     ('cool',dict(hot=850.))]:
        save(key,maximum(1.,**opts))
    return data

def worksheet(results):
    cells=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Pumped salt and forced air''','¢` format = "h3" `']
    refs={}
    add=cells.append
    def val(name,v,u=''):
        add(f'¢` {name} = {v:.14g} {u} `')
    def calc(name,expr,u,ref):
        add(f'¢%%` {name} = {expr} = %% {u} `')
        refs[name]=ref
    add('The Python solver fixes the salt flow, solves the air flow against the fan envelope and computes the pressure rise required in each coolant circuit. The steam side is inactive. Totals cover all six generators.')
    add('## Reference conditions')
    val('Nominal',FLOW,'kg/s')
    val('Hot',CIRC.hot,'K')
    val('Inlet',298.15,'K')
    val('PumpEfficiency',PUMP_EFF)
    val('MotorEfficiency',MOTOR_EFF)
    val('Fans',COUNT)
    val('MaxVolume',RATED_Q,'m3/s')
    val('MaxPressure',RATED_P/1000,'kPa')
    val('AirDensity',a.rho(298.15),'kg/m3')
    val('FanEfficiency',FAN_EFF)
    val('DriveEfficiency',DRIVE_EFF)
    for tag,key,title in [('A','100','Full salt flow'),('B','30','Thirty percent salt flow')]:
        r=results[key]
        add('## '+title)
        def inp(name,v,u=''):val(name+tag,v,u)
        def eq(name,expr,u,v):calc(name+tag,expr.replace('@',tag),u,v)
        inp('Fraction',r['fraction'])
        eq('Salt','Nominal * Fraction@','kg/s',r['salt'])
        inp('ReturnSalt',r['cold'],'K')
        inp('SaltCapacity',c.saltcp((r['cold']+r['hot'])/2)/1000,'kJ/kg/K')
        eq('SaltDrop','Hot - ReturnSalt@','K',r['hot']-r['cold'])
        eq('Gross','Salt@ * SaltCapacity@ * SaltDrop@','MW',r['heat'])
        inp('Air',r['air'],'kg/s')
        inp('Exhaust',r['airK'],'K')
        inp('AirCapacity',(a.enthalpy(r['airK'])-a.enthalpy(r['tin']))/(r['airK']-r['tin'])/1000,'kJ/kg/K')
        eq('AirDuty','Air@ * AirCapacity@ * (Exhaust@ - Inlet)','MW',r['airMW'])
        eq('FanVolume','Air@ / (Fans * AirDensity)','m3/s',r['fanVolume'])
        eq('FanPower','Fans * FanVolume@ * MaxPressure / (FanEfficiency * DriveEfficiency)','kW',r['fanKW'])
        add('The three pressure rises include the core, generator, main and branch losses less the calculated buoyancy. Each loop carries one third of the total salt flow.')
        for label,l in zip(('North','Middle','South'),r['loops']):
            inp(label+'Rise',l['rise']/1000,'kPa')
            inp(label+'Density',c.density(l['cold']),'kg/m3')
            eq(label+'Power',f'Salt@ / 3 * {label}Rise@ / {label}Density@','kW',1000*l['hydraulicMW'])
        eq('Shaft','(NorthPower@ + MiddlePower@ + SouthPower@) / PumpEfficiency','MW',r['shaftMW'])
        eq('NetHeat','Gross@ - Shaft@','MW',r['netMW'])
        eq('TotalElectric','Shaft@ / MotorEfficiency + FanPower@','MW',r['pumpMW']+r['fanKW']/1000)
    add('Net heat assumes all pump shaft work heats the salt. Motor and fan losses remain outside the salt circuit. The two flow rates require confirmation against pump curves.')
    (OUT/'audit-input.md').write_text('\n\n'.join(cells)+'\n')
    (OUT/'checks.json').write_text(json.dumps(refs,indent=2)+'\n')

if __name__=='__main__':
    worksheet(study())
