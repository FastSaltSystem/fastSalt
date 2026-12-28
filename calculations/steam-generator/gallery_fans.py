"""Forced air through the raised annex with the salt pumps stopped.
Run from the steam-generator directory. Pressure is in Pa, temperature in K.
"""
import json
from pathlib import Path
from scipy.optimize import brentq
from gallery_annex_flow import ANNEX, MAINS, balance, a, c

OUT=Path(__file__).resolve().parent/'outputs/gallery-fans'
COUNT=3
AREA=0.915  # m² nominal outlet per fan, about 42 inches
EXTRA_K=2.0  # additional path losses, including discharge into the plenum
FAN_EFF=.70
DRIVE_EFF=.90  # motor and drive together
FREEZE=675.0
RATED_Q=15.0   # m³/s per fan
RATED_P=1350.0 # Pa total pressure per fan
MOTOR_KW=37.0

def point(pa,n=128,**opt):
    # pa is the added pressure available after the new fan-path losses.
    # The natural draft is computed separately inside each leg balance.
    hot=opt.get('hot',890.)
    guess=[143+pa*.059]*3+[27+pa*.027,hot-40]
    r=balance(ANNEX,MAINS,dict(fan_pa=pa,**opt),n=n,guess=guess)
    rho=a.rho(r['tin'])
    q=r['air']/rho/COUNT
    extra=EXTRA_K*.5*rho*(q/AREA)**2 if pa else 0.
    shaft=q*(pa+extra)/FAN_EFF/1000
    wall=min(min(x['inletWall']) for x in r['loops'])
    assert wall<=r['minSaltWall']
    r.update(net=pa,fanVolume=q,extra=extra,totalPa=pa+extra,shaft=shaft,
             electric=COUNT*shaft/DRIVE_EFF,wall=wall,margin=wall-FREEZE)
    for x in r['loops']:
        for leg in range(2):
            used=x['airFriction'][leg]+x['common']+x['airLocal'][leg]+x['duct']+x['flue']
            assert abs(used-x['airDrive'][leg]-pa)<1.e-4
    print(pa,n,opt,*(round(r[k],4) for k in ('fanVolume','totalPa','shaft','electric','air','salt','heat','wall','cold','airK')),flush=True)
    return r

def study():
    OUT.mkdir(exist_ok=True,parents=True)
    r={str(p):point(p) for p in (0,200,400,500,750,960,1000)}
    # Find the first predicted intersection along the sampled forward branch.
    assert all(x['wall']>y['wall'] for x,y in zip(list(r.values()),list(r.values())[1:]))
    assert r['960']['margin']>0>r['1000']['margin']
    def edge(p):
        r['limit']=point(p,n=512)
        return r['limit']['margin']
    p=brentq(edge,940.,1000.,xtol=.05)
    if r['limit']['net']!=p:edge(p)
    assert abs(r['limit']['margin'])<.005
    r['fine']=point(400,n=512)
    for key in ('heat','air','salt'):
        assert abs(r['fine'][key]/r['400'][key]-1)<.001
    assert abs(r['fine']['wall']-r['400']['wall'])<.1
    assert abs(r['0']['heat']-15.24175)<.001
    for key,opt in [('smaller',dict(shape=a.same_area)),('cool',dict(hot=850.)),
                    ('winter',dict(air_in=273.15)),('pump',dict(pump=100.)),
                    ('crown',dict(crown=8.)),('saltfilm',dict(salt_nu=7.32)),
                    ('coldstart',dict(air_in=273.15,hot=850.))]:
        r[key]=point(400,**opt)
    assert r['limit']['fanVolume']<RATED_Q and r['limit']['totalPa']<RATED_P
    assert RATED_P*RATED_Q/1000/FAN_EFF<MOTOR_KW
    (OUT/'results.json').write_text(json.dumps(r,indent=2)+'\n')
    return r

def worksheet(results):
    cells=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Forced air in the steam generator gallery''','¢` format = "h3" `']
    refs={}
    add=cells.append
    def val(name,v,u=''):
        add(f'¢` {name} = {v:.14g} {u} `')
    def calc(name,expr,u,ref):
        add(f'¢%%` {name} = {expr} = %% {u} `')
        refs[name]=ref
    add('This worksheet checks the fan power and salt duty from gallery_fans.py. The solver couples natural salt circulation and stack draft to forced air. Rerun the solver to change flow, temperature or geometry.')
    add('## Fan selection point')
    add('Three parallel fans share the inlet flow. Each supplies the entire pressure rise. The motor rating denotes shaft output. Drive efficiency includes motor and variable speed drive losses.')
    val('Fans',COUNT)
    val('RatedFlow',RATED_Q,'m3/s')
    val('RatedPressure',RATED_P/1000,'kPa')
    val('Efficiency',FAN_EFF)
    val('Drive',DRIVE_EFF)
    val('Motor',MOTOR_KW,'kW')
    shaft=RATED_Q*RATED_P/1000/FAN_EFF
    calc('CombinedFlow','Fans * RatedFlow','m3/s',COUNT*RATED_Q)
    calc('ShaftPower','RatedFlow * RatedPressure / Efficiency','kW',shaft)
    calc('ElectricInput','Fans * ShaftPower / Drive','kW',COUNT*shaft/DRIVE_EFF)
    calc('Installed','Fans * Motor','kW',COUNT*MOTOR_KW)
    add('## Shared assumptions')
    val('Density',a.rho(298.15),'kg/m3')
    val('Area',AREA,'m2')
    val('ExtraLoss',EXTRA_K)
    val('Liquidus',FREEZE,'K')
    val('HotSalt',890,'K')
    for key,suffix,title in [('400','A','Illustrative part load'),('limit','B','First predicted contact with the freezing temperature')]:
        r=results[key]
        add('## '+title)
        add('Flow rates are totals for six generators. Net pressure is the pressure added to the original gallery after new inlet losses. The solver accounts separately for stack draft.')
        def inp(name,v,u):val(name+suffix,v,u)
        def eq(name,expr,u,v):calc(name+suffix,expr.replace('@',suffix),u,v)
        inp('MassAir',r['air'],'kg/s')
        inp('NetPressure',r['net'],'Pa')
        eq('FanFlow','MassAir@ / (Fans * Density)','m3/s',r['fanVolume'])
        eq('Speed','FanFlow@ / Area','m/s',r['fanVolume']/AREA)
        eq('Loss','ExtraLoss * Density * Speed@^2 / 2','Pa',r['extra'])
        eq('FanPressure','NetPressure@ + Loss@','Pa',r['totalPa'])
        eq('Electric','Fans * FanFlow@ * FanPressure@ / (Efficiency * Drive)','kW',r['electric'])
        inp('MassSalt',r['salt'],'kg/s')
        inp('ReturnSalt',r['cold'],'K')
        inp('Capacity',c.saltcp((r['cold']+r['hot'])/2)/1000,'kJ/kg/K')
        eq('Heat','MassSalt@ * Capacity@ * (HotSalt - ReturnSalt@)','MW',r['heat'])
        inp('MinimumWall',r['wall'] if key=='400' else FREEZE,'K')
        if key=='400':eq('Difference','MinimumWall@ - Liquidus','K',r['margin'])
        else:add('The limiting case is defined by a zero temperature difference at the coldest modeled salt surface. This is a boundary of the liquid model. Local conditions, startup and cooldown require separate assessment.')
    (OUT/'audit-input.md').write_text('\n\n'.join(cells)+'\n')
    (OUT/'checks.json').write_text(json.dumps(refs,indent=2)+'\n')

if __name__=='__main__':
    worksheet(study())
