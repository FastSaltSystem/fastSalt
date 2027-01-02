"""Coupled SG screening calculation. Run alongside gallery_air.py with NumPy and SciPy.
SI units. A representative symmetric loop, forward single-phase flow only.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
from fast_salt_engineering import steam_generator
GEN = steam_generator.load()
CIRC = load_circulation()

from math import pi, log, sqrt
from dataclasses import dataclass
import json
import numpy as np
from scipy.optimize import least_squares, brentq
import gallery_air as a

@dataclass(frozen=True)
class Layout:
    rows: int = 273
    length: float = a.L
    base: float = 0.
    stack: float = a.lip
    clear_width: float = 12.48
    duct_z: float = 12.27


core_z=.78+.75+.30+3.40/2
Acore=24576*pi*.014**2/4
ambient=298.15
slope=CIRC.density_slope
density=CIRC.density
def viscosity(t): return GEN.thermal.viscosity_factor_Pa_s*np.exp(GEN.thermal.viscosity_exponent_K/t)
def saltcp(t): return GEN.thermal.cp_intercept_J_kgK-GEN.thermal.cp_slope_J_kgK2*t

def tube(m,d,l,k,t,area=None):
    # Darcy, laminar or smooth turbulent. m is flow through this area.
    flux=m/(pi*d*d/4 if area is None else area)
    re=flux*d/viscosity(t)
    f=64/re if re<2300 else (.79*log(re)-1.64)**-2
    return (k+f*l/d)*flux**2/(2*density(t))

def film(t,m,shape,transition,N=3*a.rows):
    area,perim=shape
    d=4*area/perim
    G=m/(area*N)
    mu=1.716e-5*(t/273.15)**1.5*384.15/(t+111)
    re=G*d/mu
    w=np.clip((re-transition[0])/(transition[1]-transition[0]),0,1)
    ft=(.79*np.log(re)-1.64)**-2
    nt=(ft/8)*(re-1000)*a.Pr/(1+12.7*np.sqrt(ft/8)*(a.Pr**(2/3)-1))
    return (3.66+w*(nt-3.66))*mu*a.cp(t)/(a.Pr*d),64/re+w*(ft-64/re)

def solve(hot=CIRC.hot,shape=a.formed,contact=2000.,flat=100.,bridge=True,
          pump=5.,crown=2.,n=128,source_z=core_z,main=1.,branch_id=.62,
          salt_shape=None,fixed=120.,film_area=1.,salt_nu=3.66,transition=(2300.,4000.),
          layout=Layout(),duct_length=14.35,air_in=ambient,
          main_length=47.,shared_air=None,core_loss=None,fan_pa=0.,pumped=False,
          branch_length=6.,branch_k=3.,split_length=0.,intake_area=None):
    # With unequal loops, fixed is 3 times this loop flow. Use the
    # shared core pressure loss and actual total inlet flow in those cases.
    N=layout.rows*3  # air tubes per leg
    Ns=3*N           # salt U tubes per generator
    L=layout.length
    z0=layout.base+a.z0
    width_scale=layout.clear_width/12.48
    inlet = a.intake if intake_area is None else intake_area/width_scale
    ambient=air_in
    # The two legs of each U touch different vertical air streams. Arrays run
    # bottom to top in both legs. Salt runs up column 0, down column 1.
    area,perim=shape
    d=4*area/perim
    sa,sp=salt_shape or shape
    sd=4*sa/sp
    assert n%8==0
    dz=L/n
    z=z0+(np.arange(n)+.5)*dz
    coldair=a.rho(ambient)
    def salt_transport(t,flux):
        # MSU equations E33 and E34. Use the hydraulic diameter of the formed bore.
        k=.65318-.00026*t
        mu=viscosity(t)
        re=flux*sd/mu
        if not pumped or re.max()<2300:
            return salt_nu*k/sd,64/re
        pr=mu*saltcp(t)/k
        ft=(.79*np.log(re)-1.64)**-2
        nt=(ft/8)*(re-1000)*pr/(1+12.7*np.sqrt(ft/8)*(pr**(2/3)-1))
        w=np.clip((re-2300)/1700,0,1)
        return (salt_nu+w*(nt-salt_nu))*k/sd,64/re+w*(ft-64/re)
    def evaluate(x,details=False):
        total=x[0]
        m=total/6
        flows=x[1:,None]
        G=flows/(N*area)
        ta=np.full((2,n),ambient)
        ts=np.full((2,n),float(hot))
        # Two 20 mm flat strips and four indirect bridges via the neighboring
        # steam-tube walls, per air passage. Film uses the full air perimeter.
        for it in range(120):
            ha,f=film(ta,flows,shape,transition,N)
            hs,friction_s=salt_transport(ts,m/(Ns*sa))
            ss=.002/19.
            direct=2*.020/(1/hs+2*ss+1/flat)
            arc=pi*.024/6
            indirect=4/((1/hs+2*ss+2/contact)/arc+arc/(19.*.002)) if bridge else 0.
            pre=direct+indirect
            overall=1/(1/pre+1/(perim*ha*film_area))
            # Integrate the linear air equation over each cell for the current
            # salt and property fields. Use an integrating factor for the air temperature.
            beta=overall*N*dz/(flows*a.cp(ta))
            decay=np.exp(-np.cumsum(beta,axis=1))
            end=decay*(ambient+np.cumsum(-ts*np.expm1(-beta)/decay,axis=1))
            beg=np.column_stack((np.full(2,ambient),end[:,:-1]))
            q=flows*(a.enthalpy(end)-a.enthalpy(beg))
            # Invert integrated salt enthalpy from the hot inlet.
            path=np.r_[q[0],q[1,::-1]]
            cumulative=(np.cumsum(path)-.5*path)/m
            delta=2*cumulative/(saltcp(hot)+np.sqrt(saltcp(hot)**2+cumulative))
            newts=hot-np.array([delta[:n],delta[n:][::-1]])
            newta=(beg+end)*.5
            err=max(np.max(abs(newta-ta)),np.max(abs(newts-ts)))
            if err<1.e-6:break
            ta=.60*newta+.40*ta
            ts=.60*newts+.40*ts
        if err>1.e-5:raise ValueError(('temperature convergence',err,x))
        cold=hot-2*(q.sum()/m)/(saltcp(hot)+sqrt(saltcp(hot)**2+q.sum()/m))
        tm=(cold+hot)/2
        # For a linear density law, line-integrate the U and its adiabatic
        # connecting runs against the uniform axial temperature rise in core.
        head=a.g*slope*((hot-cold)*(z0-source_z)+dz*(ts[0]-ts[1]).sum())
        center=z0+dz*(ts[0]-ts[1]).sum()/(hot-cold)
        flow=total/3
        Re=m*sd/(Ns*sa*viscosity(ts))
        assert pumped or Re.max()<2300
        straight=np.sum(friction_s*dz/sd*(m/Ns/sa)**2/(2*density(ts)))
        # Beyond the two formed legs, an additional 4.73 m approximated by 3.73 m round and
        # 1 m oval with 11 x 27 mm bore (hydraulic diameter from ellipse).
        oval=pi*.011*.027/4
        oval_d=4*oval/(pi*(3*(.0055+.0135)-sqrt((3*.0055+.0135)*(.0055+3*.0135))))
        losses=dict(core=tube(total,.014,3.95,1.5,tm,Acore),
                    straight=straight,
                    ends=tube(m/Ns,.020,3.73,3.,tm)+tube(m/Ns,oval_d,1.,2.,tm,oval),
                    mains=main*(tube(flow,CIRC.main,main_length,CIRC.main_k,tm)+tube(flow,1.33,4.53,1.5,tm)
                                +tube(m,branch_id,branch_length,branch_k,tm)
                                +tube(m,CIRC.main,split_length,0.,tm)),
                    pump=tube(flow,CIRC.main,0,pump,cold))
        if core_loss is not None:losses["core"]=core_loss
        salt_net=head-sum(losses.values())
        # Air discharge temperatures and pressure balances for the two legs.
        out=end[:,-1]
        mix=np.average(out,weights=x[1:])
        if shared_air is not None:
            target=np.average(a.enthalpy(out),weights=x[1:])
            mix=brentq(lambda t:a.enthalpy(t)-target,ambient,hot)
        air=x[1:].sum()
        rho=a.rho(ta)
        pressure=a.g*((coldair-rho).sum(axis=1)*dz+
                       (coldair-a.rho(mix))*(layout.stack-z0-L))
        qi=G[:,0]**2/(2*coldair)
        qo=G[:,0]**2/(2*a.rho(out))
        friction=(f*dz/d*G**2/(2*rho)).sum(axis=1)
        common=(6*air if shared_air is None else shared_air)**2*(1/inlet**2+1/a.down**2+1/a.plenum**2)/(coldair*width_scale**2)
        duct=(2.5+.02*duct_length*(2.02+1.12)/(2*2.02*1.12))*(2*air/(2.02*1.12))**2/(2*a.rho(mix))
        flue=(1+.02*(layout.stack-layout.duct_z)/sqrt(a.flue))*(2*air/a.flue)**2/(2*a.rho(mix))
        air_net=pressure+fan_pa-(friction+.5*qi+(qo-qi)+qo*(1+crown)+common+duct+flue)
        if not details:return air_net
        wall=ts-q/(N*dz*pre)
        mins=(ts-(ts-wall)*direct/(.04*hs)).min()
        if bridge:
            mins=min(mins,(ts-(ts-wall)*indirect/(4*arc*hs)).min())
        # At the inlet the down-flow salt is coldest and the air film sees
        # undisturbed ambient air. Evaluate both legs at the actual boundary
        # using the same fully developed film and parallel conduction paths.
        t0=np.array([hot,cold])
        h0=film(np.full(2,ambient),x[1:],shape,transition,N)[0]
        hs0,_=salt_transport(t0,m/(Ns*sa))
        d0=.040/(1/hs0+2*ss+1/flat)
        b0=4/((1/hs0+2*ss+2/contact)/arc+arc/(19.*.002)) if bridge else 0.
        diff=(t0-ambient)/(1+(d0+b0)/(perim*h0*film_area))
        surface=t0-diff*np.maximum(d0/.040,b0/(4*arc))/hs0
        rise=np.diff(np.r_[hot,ts[0],ts[1,::-1],cold])
        assert abs(-np.dot(rise,np.r_[z0+np.arange(n+1)*dz,z0+np.arange(n-1,-1,-1)*dz])
                   /(hot-cold)-center)<1e-6
        assert abs(6*np.dot(x[1:],a.enthalpy(out)-a.enthalpy(ambient))-6*q.sum())<.01
        return dict(airDrive=pressure.tolist(),airFriction=friction.tolist(),common=common,
                    airLocal=(.5*qi+(qo-qi)+qo*(1+crown)).tolist(),duct=duct,flue=flue,airOut=out.tolist(),mixedK=mix,
                    airRe=(G*d/(1.716e-5*(ambient/273.15)**1.5*384.15/(ambient+111)))[:,0].tolist(),
                    salt=total,air=6*air,hot=hot,cold=cold,
                    heat=q.sum()*6e-6,airC=mix-273.15,head=head,center=center,
                    loss=losses,saltNet=salt_net,airNet=air_net.tolist(),
                    saltRe=[Re.min(),Re.max()],airLeg=x[1:].tolist(),
                    heatCenter=(z*q).sum()/q.sum(),u=overall.mean()/perim,
                    saltFilm=hs.mean(),airFilm=ha.mean(),minMetal=wall.min(),
                    minSaltWall=mins,inletWall=surface.tolist(),
                    direct=(q*direct/pre).sum()/q.sum(),heatUp=q[0].sum()/q.sum(),
                    belowCore=q[:,z<source_z].sum()/q.sum(),velocity=m/(Ns*sa*density(tm)),
                    coreVelocity=total/(Acore*density(tm)),ntu=(overall*N*dz).sum()/air/1050,
                    dutyLegs=(q.sum(axis=1)*6e-6).tolist(),contactWidth=.04,
                    axial_MW=(q.sum(axis=0)*6.e-6).reshape(8,-1).sum(axis=1).tolist())
    start=1.5 if not fan_pa else 2.25*sqrt(1+fan_pa/303)
    pair=least_squares(lambda x:evaluate(np.r_[fixed,x]),[start,start],bounds=(.25,30.))
    state=evaluate(np.r_[fixed,pair.x],True)
    assert max(abs(pair.fun))<1e-4
    return state

cases={'Gap and bridges':{},'Pressed flats':dict(flat=2000.),
       'Clearance on saddles':dict(contact=200.),'Double salt film':dict(salt_nu=7.32),
       'Weaker bridges':dict(contact=100.),'No bridges':dict(bridge=False),
       'Half air film':dict(film_area=.5),'Half film, smaller bores':dict(film_area=.5,shape=a.same_area),
       'Smaller bores':dict(shape=a.same_area),'Later air transition':dict(transition=(3000,5000)),
       'Higher crown loss':dict(crown=8.),'Lower hot temperature':dict(hot=850.),
       'Half film, higher pump loss':dict(film_area=.5,pump=100.)}

def screen(opt):
    def state(m):
        r=solve(**opt,fixed=m)
        # Compare independent heat balances and the temperature moment.
        dt=r['hot']-r['cold']
        assert abs(r['heat']*1e6-m*saltcp(r['hot']-dt/2)*dt)<.01
        assert abs(r['head']-a.g*slope*dt*(r['center']-core_z))<.001
        return r
    samples=[state(m) for m in (35,45,55,65,75,85,95,105,115,120,125,135,145,155,165,175,185,200,225,250,300,400,500)]
    roots=[]
    for x,y in zip(samples,samples[1:]):
        if x['saltNet']*y['saltNet']<0:
            m=brentq(lambda m:state(m)['saltNet'],x['salt'],y['salt'])
            root=state(m)
            assert abs(root['saltNet'])<.001
            roots.append(root)
    return dict(trial=next(s for s in samples if s['salt']==120),roots=roots,
                curve=[[r['salt'],r['head'],r['head']-r['saltNet'],r['saltNet']] for r in samples])

def run():
    out=Path(__file__).resolve().parent/'outputs/gallery-coupled'
    out.mkdir(exist_ok=True,parents=True)
    result={}
    for name,opt in cases.items():
        item=screen(opt)
        result[name]=item
        print(name, 'trial head',round(item['trial']['head'],2),'roots (kg/s, MW, bulk K, wall K)',
              [[round(float(r[k]),2) for k in ('salt','heat','cold','minSaltWall')] for r in item['roots']],flush=True)
    ref=result['Gap and bridges']['trial']
    fine=solve(n=512)
    assert abs(fine['center']-ref['center'])<.005 and abs(fine['heat']/ref['heat']-1)<.001
    (out/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    return out,result

def worksheet(out,result):
    r=result['Gap and bridges']['trial']
    b=result['Half air film']['roots'][0]
    refs=dict(Duty=r['heat'],PerUnit=r['heat']/6,FlatHeat=r['heat']*r['direct'],
              BridgeHeat=r['heat']*(1-r['direct']),Head=r['head'],Loss=sum(r['loss'].values()),
              NetHead=r['saltNet'],RequiredHeight=core_z+sum(r['loss'].values())/(a.g*slope*(r['hot']-r['cold'])),
              PerLoop=b['salt']/3,PerGenerator=b['salt']/6,HeatB=b['heat'],HeadB=b['head'],
              LossB=sum(b['loss'].values()))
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

# Gallery salt circulation and heat transfer""")
    add('¢` format = "h3" `')
    add('These balances check two cases from gallery_coupled.py. The return temperatures and effective cooling heights come from the coupled solver. Rerun it to change the flow or heat transfer assumptions.')
    add('## Trial with an imposed salt flow')
    add('Totals cover six generators. The heat capacity is the exact interval average for the linear property fit. The flat fraction comes from the parallel heat paths.')
    val('MassFlow',r['salt'],'kg/s')
    val('HotSalt',r['hot'],'K')
    val('ColdSalt',r['cold'],'K')
    val('MeanCp',saltcp((r['cold']+r['hot'])/2)/1000,'kJ/kg/K')
    val('FlatFraction',r['direct'],'')
    calc('Duty','MassFlow * MeanCp * (HotSalt - ColdSalt)','MW')
    calc('PerUnit','Duty / 6','MW')
    calc('FlatHeat','Duty * FlatFraction','MW')
    calc('BridgeHeat','Duty - FlatHeat','MW')
    add('## Can buoyancy sustain that flow?')
    add('The elevations refer to the floor. A negative head acts against the assumed flow. RequiredHeight is the effective elevation at which buoyancy would just offset the pressure losses for this trial.')
    val('Gravity',a.g,'m/s2')
    val('DensityHot',density(r['hot']),'kg/m3')
    val('DensityCold',density(r['cold']),'kg/m3')
    val('Heating',core_z,'m')
    val('Cooling',r['center'],'m')
    calc('Head','Gravity * (DensityCold - DensityHot) * (Cooling - Heating)','Pa')
    def budget(case,suffix):
        terms=[]
        for key,dp in case['loss'].items():
            name=key.capitalize()+suffix
            val(name,dp,'Pa')
            terms.append(name)
        calc('Loss'+suffix,' + '.join(terms),'Pa')
    budget(r,'')
    calc('NetHead','Head - Loss','Pa')
    calc('RequiredHeight','Heating + Loss / (Gravity * (DensityCold - DensityHot))','m')
    add('## Alternate case with half the effective air film conductance')
    add('The calculated head and pressure losses agree at this flow. This is one sensitivity case. The actual heat transfer along the tubes remains uncertain.')
    val('FlowB',b['salt'],'kg/s')
    calc('PerLoop','FlowB / 3','kg/s')
    calc('PerGenerator','FlowB / 6','kg/s')
    val('ReturnB',b['cold'],'K')
    val('CapacityB',saltcp((b['cold']+b['hot'])/2)/1000,'kJ/kg/K')
    val('DensityB',density(b['cold']),'kg/m3')
    val('CoolingB',b['center'],'m')
    calc('HeatB','FlowB * CapacityB * (HotSalt - ReturnB)','MW')
    calc('HeadB','Gravity * (DensityB - DensityHot) * (CoolingB - Heating)','Pa')
    budget(b,'B')
    (out/'audit-input.md').write_text('\n\n'.join(cells)+'\n')

if __name__=='__main__':
    worksheet(*run())
