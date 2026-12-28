"""Three salt circuits and a shared air intake. SI units except MW and reported Celsius."""
from dataclasses import asdict, replace
from pathlib import Path
import json
import numpy as np
from scipy.optimize import least_squares
import gallery_coupled as c
from gallery_coupled import a

HERE=Path(__file__).resolve().parent
OUT=HERE/'outputs/gallery-annex-flow'
ANNEX=c.Layout(rows=364,length=7.,base=2.1,stack=45.,clear_width=16.9572,duct_z=13.285)
OLD=c.Layout(base=1.,duct_z=13.27)
# Main centerlines in m from sg-gallery-{annex,lift}-services/routes.json (A,B,C).
MAINS=(50.184353,25.660154,49.419129)
PREVIOUS=(51.119621,26.336832,50.135481)
CASES={
    'Previous supports':(OLD,PREVIOUS,{}),
    'New gallery, 35 m':(replace(ANNEX,stack=35.),MAINS,{}),
    'Raised annex':(ANNEX,MAINS,{}),
    'Smaller bores':(ANNEX,MAINS,dict(shape=a.same_area)),
    'Higher crown loss':(ANNEX,MAINS,dict(crown=8.)),
    'Greater pump resistance':(ANNEX,MAINS,dict(pump=100.)),
    'Reduced conductance':(ANNEX,MAINS,dict(film_area=.5)),
    'Lower inlet temperature':(ANNEX,MAINS,dict(hot=850.)),
    'Warm day':(ANNEX,MAINS,dict(air_in=313.15)),
}

def balance(layout,mains,opt,n=128,guess=None):
    """One U per representative unit with two independent air banks.
    Integrate shared heat addition from the enthalpy-mixed core inlet.
    """
    hot=opt.get('hot',890.)
    tin=opt.get('air_in',298.15)
    def run(x,details=False):
        # x gives salt flow in each loop, total air flow, mixed return in K.
        flows=x[:3]
        core_dp=c.tube(sum(flows),.014,3.95,1.5,(hot+x[4])/2,c.Acore)
        loops=[]
        for m,l,y in zip(flows,mains,a.pair_y):
            r=c.solve(fixed=m*3,layout=layout,duct_length=14.35-y,main_length=l,
                      n=n,shared_air=x[3],core_loss=core_dp,**opt)
            # c.solve returns plant-equivalent totals for six identical units.
            for k in ('air','heat','salt'):r[k]/=3
            for k in ('axial_MW','dutyLegs'):r[k]=[v/3 for v in r[k]]
            # Core heating is common. Cold streams mix at the core inlet.
            # Loop-specific density returns to the mixing datum, then the
            # combined return experiences the same core pressure head.
            mix_z=c.core_z-3.40/2
            corr=a.g*c.slope*(x[4]-r['cold'])*(c.core_z-mix_z)
            r['coreVelocity']=sum(flows)/(c.Acore*c.density((hot+x[4])/2))
            r['head']+=corr
            r['saltNet']+=corr
            r['mixCorrection']=corr
            loops.append(r)
        heat=sum(r['heat'] for r in loops)
        air=sum(r['air'] for r in loops)
        salt=sum(flows)
        qmix=salt*c.saltcp((hot+x[4])/2)*(hot-x[4])/1e6
        if not details:
            return [r['saltNet'] for r in loops]+[(air-x[3])*20,(heat-qmix)*50]
        air_heat=sum(r['air']*(a.enthalpy(r['mixedK'])-a.enthalpy(tin)) for r in loops)/1e6
        assert max(abs(r['saltNet']) for r in loops)<1e-4
        assert abs(air-x[3])<1e-6 and abs(heat-qmix)<1e-6 and abs(heat-air_heat)<1e-6
        mix_air=c.brentq(lambda t:air*(a.enthalpy(t)-a.enthalpy(tin))-heat*1e6,tin,hot)
        tempdrop=hot-np.array([r['cold'] for r in loops])
        center=np.average([r['center'] for r in loops],weights=flows*tempdrop)
        return dict(layout=asdict(layout),main_lengths=mains,options=opt,salt=salt,air=air,heat=heat,
                    hot=hot,cold=x[4],airK=mix_air,tin=tin,center=center,airMW=air_heat,
                    core_dp=core_dp,minSaltWall=min(r['minSaltWall'] for r in loops),
                    axial=np.sum([r['axial_MW'] for r in loops],axis=0).tolist(),loops=loops,
                    solution=x.tolist())
    if guess is None:
        guess=[82,82,82,18,848] if layout==OLD else [140,140,140,26,hot-36]
    s=least_squares(run,guess,bounds=([25]*3+[5,675],[275]*3+[55,hot-1]),xtol=1e-9)
    assert s.success and max(abs(s.fun))<1e-4,s
    return run(s.x,True)

def study():
    OUT.mkdir(parents=True,exist_ok=True)
    results={}
    for key,args in CASES.items():
        r=results[key]=balance(*args)
        print(key,*(round(r[k],4) for k in ['salt','air','heat','cold','airK','center','minSaltWall']),flush=True)
    b=results['Raised annex']
    fine=balance(*CASES['Raised annex'],n=512,guess=b['solution'])
    for k in ['heat','air','salt']:
        assert abs(fine[k]/b[k]-1)<.001
    results['Refined']=fine
    (OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n')
    return results

def worksheet(results):
    b=results['Raised annex']
    r=b['loops'][1]
    cells=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Raised annex circulation balances''','¢` format = "h3" `']
    refs={}
    add=cells.append
    def val(name,v,u=''):
        add(f'¢` {name} = {v:.14g} {u} `')
    def calc(name,expr,u,ref):
        add(f'¢%%` {name} = {expr} = %% {u} `')
        refs[name]=ref
    add('The Python model gallery_annex_flow.py solves for the three salt flows and six pairs of air streams. This sheet checks the heat and pressure balances at that solution. Changes in geometry or operating conditions require a new solver run.')
    add('## Six generators on a common intake')
    val('Rows',ANNEX.rows)
    val('Groups',3)
    val('LegLength',ANNEX.length,'m')
    val('Deck',ANNEX.base,'m')
    val('Offset',a.z0,'m')
    val('Stack',ANNEX.stack,'m')
    calc('AirPassages','2 * Rows * Groups','',2184)
    calc('SaltPaths','3 * Rows * Groups','',3276)
    calc('HeatedBase','Deck + Offset','m',3.522)
    calc('HeatedTop','HeatedBase + LegLength','m',10.522)
    calc('HotColumn','Stack - HeatedTop','m',34.478)
    add('## Circulation summed over three circuits')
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
    add('## Comparison at the same temperatures')
    old=results['Previous supports']['heat']
    short=results['New gallery, 35 m']['heat']
    val('OldDuty',old,'MW')
    val('ShortStackDuty',short,'MW')
    calc('StackGain','AirDuty - ShortStackDuty','MW',b['heat']-short)
    calc('OverallGain','AirDuty - OldDuty','MW',b['heat']-old)
    (OUT/'audit-input.md').write_text('\n\n'.join(cells)+'\n')
    (OUT/'checks.json').write_text(json.dumps(refs,indent=2)+'\n')

if __name__=='__main__':
    worksheet(study())
