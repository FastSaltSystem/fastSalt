"""Still-air SG gallery screening calculation, SI. Standard library, Python 3.11+.
The source is a prescribed hot temperature, not a solved coolant circuit.
See gallery-air.md for geometry basis and limitations.
"""
from math import exp, log, pi, sqrt, sin, cos, hypot
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
CIRC = load_circulation()

p, R, g, Pr = 101325., 287.05, CIRC.gravity, .70
legs, rows, groups = 2, 273, 3
count = legs*rows*groups
L, z0, lip = 8.085, 1.422, 35.
flue = (2.22-2*.095)**2
intake = .50*12.48*2.27
down = 12.48*1.14
plenum = 12.48*2.30
pair_y = (6.3702, 0., -6.3702)

def profile():
    # Polar polygon of the illustrated inner contour in build_repeating_tubes.py.
    def sm(x,y,w):
        return min(x,y)-max(w-abs(x-y),0)**2/(4*w)
    pts=[]
    for i in range(96):
        t=pi*i/48
        a,b=0.,20.
        for _ in range(40):
            r=(a+b)/2
            x,y=abs(r*cos(t)),abs(r*sin(t))
            top=sm(24.6-sqrt(max(12.23**2-(12.3-x)**2,0)),15.2+(49.2-sqrt(3)*24.6)/2,2.9)
            if sm(12.03-x,top-y,1.55)>0: a=r
            else: b=r
        pts.append((a*.000835*cos(t),a*.000835*sin(t)))
    edges=list(zip(pts,pts[1:]+pts[:1]))
    area=sum(x*Y-y*X for (x,y),(X,Y) in edges)/2
    perimeter=sum(hypot(x-X,y-Y) for (x,y),(X,Y) in edges)
    return area,perimeter

formed=profile()
round20=pi*.01**2,pi*.02
def rho(t): return p/(R*t)
def cp(t):
    d=t-300
    return 1005+.08*d+.00022*d*d
def enthalpy(t):
    d=t-300
    return 1005*d+.04*d*d+.00022*d**3/3

def branch(m, y, ambient=298.15, source=850., shape=formed, active=1.,
           coupling=1., crown=2., drag=1., jacket=.1, steps=96, transition=(2300,4000)):
    """One of six bundles, equal flow within each pair. Excludes shared supply loss."""
    area,perim=shape
    dh=4*area/perim
    flux=m/(count*active*area)
    t=ambient
    dz=L/steps
    buoy=friction=0.
    for i in range(steps):
        mu=1.716e-5*(t/273.15)**1.5*384.15/(t+111)
        re=flux*dh/mu
        if i==0: first=re
        f=64/re
        nu=3.66
        if re>transition[0]:
            w=min(1.,(re-transition[0])/(transition[1]-transition[0]))
            ft=(.79*log(re)-1.64)**-2
            nt=(ft/8)*(re-1000)*Pr/(1+12.7*sqrt(ft/8)*(Pr**(2/3)-1))
            f+=w*(ft-f)
            nu+=w*(nt-nu)
        h=nu*mu*cp(t)/(Pr*dh)
        nxt=source-(source-t)*exp(-coupling*h*4*dz/(dh*flux*cp(t)))
        density=rho(.5*(nxt+t))
        buoy+=g*(rho(ambient)-density)*dz
        friction+=drag*f*dz/dh*flux**2/(2*density)
        t=nxt
    hot=rho(t)
    cold=rho(ambient)
    upper=g*(cold-hot)*(lip-z0-L)
    qi,qo=flux**2/(2*cold),flux**2/(2*hot)
    # Total-pressure budget: acceleration in static pressure is 2*(qo-qi).
    # After kinetic head recovery the net heating term is qo-qi.
    # One outlet velocity head is lost on discharge to the crown.
    width,height=2.22-2*jacket,1.32-2*jacket
    duct=width*height
    length=14.35-y
    loss=dict(friction=friction,entry=.5*qi,heating=qo-qi,exit=qo,crown=crown*qo,
              collector=(2.5+.02*length*(width+height)/(2*duct))*(2*m/duct)**2/(2*hot),
              flue=(1+.02*(lip-12.27)/sqrt(flue))*(2*m/flue)**2/(2*hot))
    return dict(m=m,heat=m*(enthalpy(t)-enthalpy(ambient))/1e6,t=t,loss=loss,
                drive=buoy+upper,upper=upper,net=buoy+upper-sum(loss.values()),
                Re_in=first,Re_end=re,vin=flux/cold,vout=flux/hot)

def solve(supply=1.,**kw):
    ambient=kw.get('ambient',298.15)
    # K=2 at each of the louver, intake turn and plenum reference sections.
    k=supply*(2/intake**2+2/down**2+2/plenum**2)/(2*rho(ambient))
    common=0.
    for _ in range(18):
        cases=[]
        for y in pair_y:
            lo,hi=.0001,20.
            for j in range(35):
                c=branch((lo+hi)/2,y,**kw)
                if c['net']>common: lo=c['m']
                else: hi=c['m']
            cases.append(c)
        total=2*sum(c['m'] for c in cases)
        common=k*total**2
        if max(abs(c['net']-common) for c in cases)<1e-5: break
    else: raise ValueError('Unbalanced pressure')
    q=2*sum(c['heat'] for c in cases)
    vol=2*sum(c['m']/rho(c['t']) for c in cases)
    return dict(mass=total,inlet=total/rho(ambient),exhaust=vol,MW=q,
                outC=vol*p/(R*total)-273.15,common=common,branches=cases)

same_area=round20[0],formed[1]*sqrt(round20[0]/formed[0])
cases={'Illustrated profile':{},'Dimpled at round area':dict(shape=same_area),
       'Dimpled at round area, half conductance':dict(shape=same_area,coupling=.5),
       'Round, half conductance':dict(shape=round20,coupling=.5),
       'Double inlet loss':dict(supply=2.),'Half conductance, high crown loss':dict(coupling=.5,crown=8.),'Round 20 mm':dict(shape=round20),'Half conductance':dict(coupling=.5),
       'Quarter conductance':dict(coupling=.25),'Cooler source 700 K':dict(source=700),
       'Hot day 40 C':dict(ambient=313.15),'High crown loss':dict(crown=8.),
       '20% passages unavailable':dict(active=.8),'High friction':dict(drag=1.5),
       'Early transition':dict(transition=(1800,3000)),'Late transition':dict(transition=(3000,5000))}
if __name__=='__main__':
    results={name:solve(**opt) for name,opt in cases.items()}
    for name,c in results.items():
        print(f"{name:26} {c['mass']:6.2f} kg/s  {c['inlet']:5.2f} m3/s  {c['outC']:5.1f} C  {c['MW']:5.2f} MW")
    ref=results['Illustrated profile']
    print(ref)
    fine=solve(steps=384)
    assert all(abs(fine[k]/ref[k]-1)<.003 for k in ['MW','mass'])
    assert abs(formed[0]*1e6-492.6754)<.001 and count==1638
    for key,r in results.items():
        Tin=cases[key].get('ambient',298.15)
        assert all(abs(x['drive']-sum(x['loss'].values())-r['common'])<1e-5
                   for x in r['branches'])
        assert abs(r['mass']-rho(Tin)*r['inlet'])<1e-8
        assert all(Tin<x['t']<cases[key].get('source',850.) for x in r['branches'])
        # Simpson's rule independently integrates quadratic cp for all six streams.
        energy=2*sum(x['m']*(x['t']-Tin)*(cp(Tin)+4*cp((x['t']+Tin)/2)+cp(x['t']))/6
                     for x in r['branches'])
        assert abs(energy/1e6-r['MW'])<1e-8
    out=Path(__file__).resolve().parent/'outputs/gallery-air'
    out.mkdir(exist_ok=True,parents=True)
    (out/'results.json').write_text(json.dumps(results,indent=2)+'\n')
    b=ref['branches'][1]
    l=b['loss']
    tm=ref['outC']+273.15
    cpmean=1e6*ref['MW']/(ref['mass']*(tm-298.15))
    refs=dict(Passages=count,BundleArea=count*formed[0],Hydraulic=4e3*formed[0]/formed[1],
              InletFlow=ref['inlet'],HotFlow=ref['exhaust'],HeatRemoved=ref['MW'],
              PerUnit=ref['MW']/6,PerPair=ref['MW']/3,MeanMass=ref['mass']/6,
              StartSpeed=b['vin'],EndSpeed=b['vout'],UpperDraft=b['upper'],
              Draft=b['drive'],PressureLoss=b['drive']-b['net']+ref['common'],
              FrictionShare=100*l['friction']/b['drive'])
    (out/'checks.json').write_text(json.dumps(refs,indent=2)+'\n')
    cells=[]
    def add(line):
        cells.append(line)
    def val(name,v,u):
        add(f'¢` {name} = {v:.13g} {u} `')
    def calc(name,expr,u=''):
        add(f'¢%%` {name} = {expr} = %% {u} `')
    add("""---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Natural draft through the six steam generators""")
    add('¢` format = "h3" `')
    add('This sheet checks the hot-wall case from gallery_air.py. The solver iterates flow and temperature. Changing a worksheet input updates the arithmetic only. Re-run the solver for a different operating point.')
    add('## Geometry per generator')
    add('Three groups across 273 rows, with a separate straight air passage beside each of the two legs. Bore measurements use the illustrative inner contour from fastSaltModels 35f6d40.')
    calc('Passages','3 * 273 * 2')
    val('Bore',formed[0]*1e6,'mm2')
    val('Perimeter',formed[1]*1e3,'mm')
    calc('BundleArea','Passages * Bore','m2')
    calc('Hydraulic','4 * Bore / Perimeter','mm')
    add('## All six generators')
    add('Dry air at 25 °C and one atmosphere absolute. A uniform 850 K air-tube wall is imposed. Air mass flow, mixed outlet temperature and mean heat capacity are imported from the three pair solutions.')
    val('Inlet',298.15,'K')
    val('Exhaust',tm,'K')
    val('Atmosphere',p/1000,'kPa')
    val('GasConstant',R,'J/kg/K')
    val('AirMass',ref['mass'],'kg/s')
    val('SpecificHeat',cpmean/1000,'kJ/kg/K')
    calc('InletFlow','AirMass * GasConstant * Inlet / Atmosphere','m3/s')
    calc('HotFlow','AirMass * GasConstant * Exhaust / Atmosphere','m3/s')
    calc('HeatRemoved','AirMass * SpecificHeat * (Exhaust - Inlet)','MW')
    calc('MeanMass','AirMass / 6','kg/s')
    calc('PerUnit','HeatRemoved / 6','MW')
    calc('PerPair','HeatRemoved / 3','MW')
    add('## Center pair pressure balance')
    add('The stack lip is at 35 m above grade. The air passages start at 1.422 m. The hot column starts above the 8.085 m heated length. Bundle draft and individual losses come from the solver.')
    val('BundleMass',b['m'],'kg/s')
    val('ExitTemp',b['t'],'K')
    calc('StartSpeed','BundleMass * GasConstant * Inlet / (Atmosphere * BundleArea)','m/s')
    calc('EndSpeed','BundleMass * GasConstant * ExitTemp / (Atmosphere * BundleArea)','m/s')
    val('Gravity',g,'m/s2')
    val('HotHeight',lip-z0-L,'m')
    val('TubeDraft',b['drive']-b['upper'],'Pa')
    calc('UpperDraft','Gravity * HotHeight * Atmosphere / GasConstant * (1 / Inlet - 1 / ExitTemp)','Pa')
    calc('Draft','UpperDraft + TubeDraft','Pa')
    val('Supply',ref['common'],'Pa')
    val('Friction',l['friction'],'Pa')
    val('Ends',l['entry']+l['exit']+l['heating'],'Pa')
    val('Crown',l['crown'],'Pa')
    val('Collector',l['collector'],'Pa')
    val('Flue',l['flue'],'Pa')
    calc('PressureLoss','Supply + Friction + Ends + Crown + Collector + Flue','Pa')
    calc('FrictionShare','100 * Friction / Draft')
    add('Friction share is expressed in percent. See gallery-air.md for the bore and thermal coupling comparisons. Actual coolant circulation and available heat are outside this calculation.')
    (out/'audit-input.md').write_text('\n\n'.join(cells)+'\n')
