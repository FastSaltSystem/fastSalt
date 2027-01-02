"""Modular gallery, normal steam operation. Internal units m, kg, s, K, kPa, kW."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
from fast_salt_engineering import steam_generator
CIRC = load_circulation()
GEN = steam_generator.load()
BANK, CROSS, HEADER, REF = GEN.bundle, GEN.crossover, GEN.header, GEN.reference

import json
import math
import shutil
import subprocess
import numpy as np

HERE=Path(__file__).resolve().parent
SG=HERE.parent
CF=SG.parents[2]/'heat-transport/steam-generator/calculations/counterflow'
OUT=globals().get('STUDY_OUTPUT', SG/'outputs'/'modular-pump')
OUT.mkdir(parents=True,exist_ok=True)
for name in ('study.py','thermal.py','gallery.json','previous.json','model.json','water.csv'):
    shutil.copyfile(CF/'counterflow-sizing'/name,OUT/('sizing.py' if name=='study.py' else name))
shutil.copyfile(CF/'straight-support-stability'/'inputs.json',OUT/'inputs.json')
sys.path[:0]=[str(OUT),str(SG.parents[2]/'heat-transport/steam-generator-gallery/calculations')]
import sizing as s
import gallery_reflow as prev

routes=json.loads((HERE/'routes.json').read_text())
# Physical radial runs from the inner walls to the gallery end faces.
# Compare with the independently extracted TK-401 inventory on each rebuild.
inventory=json.loads((SG.parents[2]/'heat-transport/coolant-storage/calculations/coolant-inventory-results.json').read_text())
dims=inventory['inputs']
nozzle_length=2*dims['EndRadius']['value']-dims['HotRadius']['value']-dims['LowerRadius']['value']
assert abs(nozzle_length-5.44836)<.0001
assert abs(dims['NozzleBore']['value']-1.33)<1e-8
assert inventory['hurmet_checks']['CrossCount']==CROSS.count
for key,route in routes.items():
    assert inventory['routes'][key]['length_m']==route['length']
# Preserve the historical comparison when current inputs change. Reproduce with
# gallery_reflow.normal(SNAPSHOT[0], 1., *SNAPSHOT[1:]) at fastSalt d5777c9.
previous_mw = 2.3244537154069507
previous_tube_loss_kpa = 59.28622265104846
assert abs(s.losses[1]-87.37)<.01 and s.ns==BANK.parallel
g=CIRC.gravity
flow=CIRC.flow
m=flow/GEN.per_loop
hot,cold=CIRC.hot,CIRC.cold
cross=s.t
rho=prev.c.density
Q=flow/rho(cold)
ep,em=prev.PUMP_EFF,prev.MOTOR_EFF
assert m==s.ms and abs(s.cold-cold)<.06
# Existing nominal counterflow profile rescaled to 10 m in each leg.
# X increases opposite to salt flow, from cold end to hot end.
zbase=round(GEN.gallery.bank_z_m-GEN.gallery.grade_z_m+BANK.active_start_mm/1000,9)
z=zbase+BANK.active_leg_m*(1-np.abs(1-s.v['X']/s.v['leg']))
zmean=np.average((z[1:]+z[:-1])/2,weights=np.diff(s.v['S']))
lift=g*(rho(cold)-rho(hot))*(zmean-prev.c.core_z)/1000
assert zbase<zmean<zbase+BANK.active_leg_m and lift>0

def loss(q,t,d,L=0,K=0,area=None):
    return prev.c.tube(q,d,L,K,t,area)/1000

def external(k):
    def route(n):return routes[k+n]
    result=loss(flow,hot,CIRC.main,route(' hot supply')['length'])
    result+=loss(flow,cold,CIRC.main,route(' suction')['length']+route(' cold')['length'])
    result+=loss(flow,CIRC.mean,CIRC.main,K=CIRC.main_k)
    # Collector portions carrying both branches are charged once at pump flow.
    # Individual branches contribute in proportion to their share of pump flow.
    for side,t,datum in [('hot',hot,route(' hot supply')['ends'][1][1]),
                         ('cold',cold,route(' suction')['ends'][0][1])]:
        branch=[route(j+' '+side+' tie')['ends'][1][1] for j in '12']
        span=sorted([datum]+branch)
        assert abs(span[-1]-span[0]+.30-route(' '+side+' collector')['length'])<1e-4
        for a,b in zip(span,span[1:]):
            n=sum(min(x,datum)<(a+b)/2<max(x,datum) for x in branch)
            result+=n/2*loss(m*n,t,CIRC.main,b-a)
    return result

def tie(k,scale):
    return sum(loss(m,t,CIRC.branch,routes[k+j+' '+side+' tie']['length'],CIRC.branch_k*scale)/2
               for side,t in [('hot',hot),('cold',cold)] for j in '12')

def header(t,scale):
    # Flow-weighted dissipation. Each reducer is centered between groups of two.
    total=0.
    for f,d,length,prior in steam_generator.header_segments(GEN):
        if prior is not None:
            total+=f*(loss(m*f,t,prior,GEN.header.land_m)
                      +loss(m*f,t,(prior+d)/2,GEN.header.reducer_m,.15*scale))
        total+=f*loss(m*f,t,d,length,.10*scale)
    return total

def chamber(d,n,t,scale):
    # Distributed half-bay friction from the counterflow circulation study.
    dh=math.pi*d/(math.pi+2)
    return loss(m/(2*n),t,dh,BANK.active_m/(6*n),scale,s.circle(d)/2)

def study(scale=1.,branch=1.,upper=REF.crossover_k,lower=REF.drop_k,count=CROSS.count):
    common=dict(core=loss(flow*3,CIRC.mean,.014,3.95,1.5,prev.c.Acore),
                nozzles=loss(flow,CIRC.mean,1.33,nozzle_length,1.5))
    bank=dict(formed=s.formed,ends=s.fr.mean(),fittings=s.kends*scale,
              crossover=loss(m/count,cross,CROSS.bore_m,REF.cross_m,upper*scale),
              headers=sum(header(t,scale) for t in (hot,cold)),
              drops=sum(loss(m/BANK.modules,t,HEADER.drop_m,REF.drop_m,lower*scale) for t in (hot,cold)),
              chambers=sum(chamber(GEN.salt.lower_m,BANK.modules,t,scale) for t in (hot,cold))+2*chamber(GEN.salt.upper_m,count,cross,scale))
    loops={}
    for k in 'ABC':
        mains=external(k)
        branches=tie(k,branch)
        rise=sum(common.values())+sum(bank.values())+mains+branches-lift
        hydraulic=rise*Q
        loops[k]=dict(mains=mains,branches=branches,rise=rise,head=rise*1000/(g*rho(cold)),
                      hydraulic=hydraulic,shaft=hydraulic/ep,electric=hydraulic/ep/em)
    total=sum(o['electric'] for o in loops.values())
    average=sum(o['rise'] for o in loops.values())/3
    assert abs(total-average*3*Q/ep/em)<1e-7
    return dict(bank=bank,common=common,loops=loops,total=total,mean=average,
                head=average*1000/(rho(cold)*g),sg=sum(bank.values()))

cases={'Nominal':study(),'Half':study(.5,.5),'Double':study(2,2),
       'Fewer':study(count=25),'LowTees':study(upper=1.5,lower=1.),
       'HighTees':study(upper=6.,lower=4.)}
a=cases['Nominal']
assert cases['Half']['total']<a['total']<cases['Double']['total']
assert a['total']<cases['Fewer']['total']
print('Flow (m3/s), center (m), buoyancy (kPa)', Q, zmean, lift)
for name, row in cases.items():
    print(f"{name}: {row['mean']:.3f} kPa, {row['head']:.3f} m, {row['total']:.3f} kW")
(OUT/'results.json').write_text(json.dumps(dict(cases=cases,buoyancy_kPa=lift,
    cooling_m=zmean,volume_m3s=Q,previous_kW=1000*previous_mw),indent=2)+'\n')

# Reproduce the pressure and power balance independently in Hurmet.
sheet=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Coolant pump duty with modular counterflow generators''','=format = "h3"']
refs={}
def val(name,x,unit=''):
    sheet.append(f'={name} = {x:.14g} {unit}'.rstrip())
def eq(name,expr,unit,ref):
    sheet.append(f'>{name} = {expr} = %% {unit}'.rstrip())
    refs[name]=float(ref)
add=sheet.append
add('Preliminary estimate for normal steam production with three circulation pumps, two parallel generators per pump and ten parallel modules per generator. The indicated pressures are differences. The Python model supplies fixed losses at this flow. Rerun it for a change in flow or geometry.')
add('## Flow and pump inlet')
val('PlantFlow',CIRC.total_flow,'kg/s')
val('HotTemp',hot,'K')
val('ColdTemp',cold,'K')
val('ColdDensity',rho(cold),'kg/m3')
val('HotDensity',rho(hot),'kg/m3')
val('Gravity',g,'m/s2')
val('PumpEfficiency',ep)
val('MotorEfficiency',em)
eq('LoopMass','PlantFlow / 3','kg/s',flow)
eq('VolumeRate','LoopMass / ColdDensity','m3/s',Q)
eq('BankMass','LoopMass / 2','kg/s',m)
eq('ModuleMass','BankMass / 10','kg/s',m/BANK.modules)
add('## One generator path')
add('The formed legs, nonheated tube runs and tube fittings come from the 10 m counterflow sizing study. The stepped headers and semicircular chambers use flow-weighted friction and provisional local losses. The header value includes the supply and return sides.')
for name,key in [('Formed','formed'),('TubeEnds','ends'),('TubeFittings','fittings'),('Headers','headers'),('Chambers','chambers')]:
    val(name,a['bank'][key],'kPa')
eq('Tubes','Formed + TubeEnds + TubeFittings','kPa',s.formed+s.fr.mean()+s.kends)
add('### Two upper tees per crossover')
add('The provisional combined loss coefficient includes the two turns and their transitions. The 30 crossovers share flow equally.')
def darcy(q,t,d):
    return (.79*math.log(q/s.circle(d)*d/prev.c.viscosity(t))-1.64)**-2
val('CrossCount',CROSS.count)
val('CrossBore',CROSS.bore_mm,'mm')
val('CrossLength',REF.cross_m,'m')
val('CrossDensity',rho(cross),'kg/m3')
val('CrossDarcy',darcy(m/CROSS.count,cross,CROSS.bore_m))
val('CrossK',REF.crossover_k)
eq('CrossSpeed','4 * BankMass / (CrossCount * pi * CrossBore^2 * CrossDensity)','m/s',m/CROSS.count/s.circle(CROSS.bore_m)/rho(cross))
eq('CrossLoss','(CrossK + CrossDarcy * CrossLength / CrossBore) * CrossDensity * CrossSpeed^2 / 2','kPa',a['bank']['crossover'])
add('### Lower connections')
add('Each module has one hot and one cold 325 mm connection. The assumed coefficient applies to each connection separately.')
val('DropBore',HEADER.drop_id_mm,'mm')
val('DropLength',REF.drop_m,'m')
val('DropK',REF.drop_k)
for key,t in [('Hot',hot),('Cold',cold)]:
    val(key+'Darcy',darcy(m/BANK.modules,t,HEADER.drop_m))
    eq(key+'Speed',f'4 * ModuleMass / (pi * DropBore^2 * {key}Density)','m/s',m/BANK.modules/s.circle(HEADER.drop_m)/rho(t))
    eq(key+'Drop',f'(DropK + {key}Darcy * DropLength / DropBore) * {key}Density * {key}Speed^2 / 2','kPa',loss(m/BANK.modules,t,HEADER.drop_m,REF.drop_m,REF.drop_k))
eq('GeneratorLoss','Tubes + Headers + Chambers + CrossLoss + HotDrop + ColdDrop','kPa',a['sg'])
add('## Closed loop pressure balance')
add('The effective cooling elevation uses the salt temperature profile along the two legs. Only the density difference contributes a net static pressure in the filled loop.')
val('Heating',prev.c.core_z,'m')
val('Cooling',zmean,'m')
eq('Buoyancy','Gravity * (ColdDensity - HotDensity) * (Cooling - Heating)','kPa',lift)
val('CoreLoss',a['common']['core'],'kPa')
add('The two vessel nozzles total 5.448 m per circuit at 1.33 m bore, from the inner walls to the 6.24 m gallery connection radius. The pump duty and storage worksheets share this length.')
val('Nozzles',a['common']['nozzles'],'kPa')
val('BranchLoss',a['loops']['A']['branches'],'kPa')
eq('Shared','CoreLoss + Nozzles + BranchLoss + GeneratorLoss - Buoyancy','kPa',a['loops']['A']['rise']-a['loops']['A']['mains'])
for i,(k,o) in enumerate(a['loops'].items(),101):
    add(f'## P-{i} · circuit {k}')
    val('Mains'+k,o['mains'],'kPa')
    eq('Rise'+k,'Shared + Mains'+k,'kPa',o['rise'])
    eq('Head'+k,f'Rise{k} / (ColdDensity * Gravity)','m',o['head'])
    eq('Hydraulic'+k,f'Rise{k} * VolumeRate','kW',o['hydraulic'])
    eq('Shaft'+k,f'Hydraulic{k} / PumpEfficiency','kW',o['shaft'])
    eq('Input'+k,f'Shaft{k} / MotorEfficiency','kW',o['electric'])
add('## Three pumps in service')
eq('MeanRise','(RiseA + RiseB + RiseC) / 3','kPa',a['mean'])
eq('MeanHead','MeanRise / (Gravity * ColdDensity)','m',a['head'])
eq('TotalShaft','ShaftA + ShaftB + ShaftC','MW',a['total']*em/1000)
eq('TotalInput','InputA + InputB + InputC','MW',a['total']/1000)
val('Previous',previous_mw,'MW')
eq('Added','TotalInput - Previous','MW',a['total']/1000-previous_mw)
add('## Sensitivity to local losses')
add('Half and double cases scale the local coefficients in the generators and their 1 m branches, keeping the core and common mains fixed. The values below describe scenarios at the same flow and efficiencies. They are not motor ratings or statistical bounds.')
for k in ('Half','Double'):
    row=cases[k]
    val(k+'Rise',row['mean'],'kPa')
    eq(k+'Head',f'{k}Rise / (Gravity * ColdDensity)','m',row['head'])
    eq(k+'Input',f'3 * {k}Rise * VolumeRate / (PumpEfficiency * MotorEfficiency)','MW',row['total']/1000)
add('Sources include the gallery reflow model, the counterflow sizing study and Blender routes from fastSaltModels 64fcd9f. See modular-pump/README.md for the coefficient assumptions and reproduction instructions.')
(OUT/'source.txt').write_text('\n\n'.join(sheet)+'\n')
(OUT/'refs.json').write_text(json.dumps(refs,indent=2)+'\n')

title='Modular coolant pumps - Hurmet.md'
subprocess.run(['node',str(HERE/'check.cjs'),title],cwd=OUT,check=True)
if '--refresh' in sys.argv:
    shutil.copyfile(OUT/title,SG/title)

# Short review page. All numerical values come from this run.
prior=previous_mw*1000
labels=['Formed legs','Nonheated tube runs','Tube fittings','Upper crossover','Stepped headers',
        'Lower connections','Chambers']
bankrows=''.join(f'<tr><td>{name}</td><td>{val:.2f}</td></tr>' for name,val in zip(labels,a['bank'].values()))
rows=''.join(f'<tr><td>P-{i} · {k}</td>'+''.join(f'<td>{o[x]:.2f}</td>' for x in
    ('rise','head','hydraulic','shaft','electric'))+'</tr>' for i,(k,o) in enumerate(a['loops'].items(),101))
def sens(keys):
    return ''.join(f'<tr><td>{label}</td><td>{cases[k]["mean"]:.1f}</td><td>{cases[k]["head"]:.2f}</td><td>{cases[k]["total"]/1000:.3f}</td></tr>'
        for label,k in keys)
sensrows=sens([('Half local losses','Half'),('Half tee losses only','LowTees'),('Reference','Nominal'),
               ('Double tee losses only','HighTees'),('Double local losses','Double')])
o=a['loops']['A']
avgmains=np.mean([v['mains'] for v in a['loops'].values()])
page=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Coolant pumps · Modular gallery</title><style>
body{{max-width:940px;padding:0 5%;margin:2em auto;color:#17334c;font:17px/1.5 system-ui,sans-serif}}
h1,h2{{line-height:1.15}}h2{{font-size:1.28em;border-top:2px solid #10766b;padding-top:.8em;margin-top:1.7em}}
a,strong{{color:#07695f}}nav{{display:flex;gap:1.3em;flex-wrap:wrap}}table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}}
td,th{{text-align:right;padding:.38em .55em;border-bottom:1px solid #d1dee3}}
td:first-child,th:first-child{{text-align:left}}th,tfoot{{background:#eaf4f4;font-weight:600}}
div{{overflow-x:auto}}.grid{{display:grid;grid-template-columns:1fr 1fr;gap:2em}}
@media(max-width:720px){{.grid{{display:block}}body{{font-size:15px}}}}
@media print{{nav{{display:none}}body{{font-size:11pt}}table{{break-inside:avoid}}}}</style>
<nav><a href="worksheet.html">Hurmet calculations</a><a href="results.json">Numerical results</a>
<a href="../../../../steam-generator-gallery/calculations/gallery-reflow.md">Earlier estimate</a></nav>
<h1>Salt circulation with six modular generators</h1>
<p>Normal steam production · {CIRC.total_flow:,} kg/s total · {hot:g} K supply · {cold:g} K return</p>
<p><strong>Each pump delivers {Q:.2f} m³/s at about {a['head']:.1f} m of salt head.</strong>
Together they draw {a['total']/1000:.2f} MW, up {a['total']/prior*100-100:.1f}% from {prior/1000:.2f} MW.
Each serves two generators in parallel. The calculation assumes equal flow at each split, {ep:.0%} pump efficiency and {em:.0%} motor efficiency.</p>
<div><table><thead><tr><th>Loop</th><th>Rise (kPa)</th><th>Head (m)</th><th>Hydraulic (kW)</th><th>Shaft (kW)</th><th>Input (kW)</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p>The circuits differ by less than 1 kPa. The figures describe running duty. Selection still requires pump and motor curves, suction conditions and off-design checks.</p>
<section class="grid"><article><h2>One generator path</h2>
<table><tr><th>Component</th><th>kPa</th></tr>{bankrows}<tfoot><tr><td>Generator</td><td>{a['sg']:.2f}</td></tr></tfoot></table></article>
<article><h2>Mean circuit balance</h2><table><tr><th>Component</th><th>kPa</th></tr>
<tr><td>Generator</td><td>{a['sg']:.2f}</td></tr><tr><td>Core</td><td>{a['common']['core']:.2f}</td></tr>
<tr><td>Vessel nozzles</td><td>{a['common']['nozzles']:.2f}</td></tr><tr><td>Branch pair</td><td>{o['branches']:.2f}</td></tr>
<tr><td>Mains and collectors</td><td>{avgmains:.2f}</td></tr><tr><td>Buoyancy credit</td><td>−{lift:.2f}</td></tr>
<tfoot><tr><td>Pump rise</td><td>{a['mean']:.2f}</td></tr></tfoot></table></article></section>
<h2>Why the estimate increased</h2><p>The former estimate assigned {previous_tube_loss_kpa:.1f} kPa to the tube legs and ends. The new tubes, fittings and crossover account for {sum(list(a['bank'].values())[:4]):.1f} kPa.
The stepped headers, lower connections and chambers add {sum(list(a['bank'].values())[4:]):.1f} kPa. The change includes more detailed accounting as well as new geometry.</p>
<h2>How much the fittings matter</h2><div><table><tr><th>Assumption</th><th>Mean kPa</th><th>Head (m)</th><th>Total MW</th></tr>{sensrows}</table></div>
<p>Local coefficients in the generators and {CIRC.branch:g} m branches vary together in the outer cases. The tee cases vary only the combined crossover and lower connection coefficients. They are sensitivity checks, not confidence limits. Module flow sharing and actual tee losses remain unresolved.</p>
<p>Model 64fcd9f · 10 m legs · ten modules per generator · 30 crossovers · 20 lower connections.
<a href="https://datatool.pumps.org/fluid-flow-iii/fr-loss-water">Fitting loss method</a> ·
<a href="https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf">Pump power method</a></p></html>"""
if 'STUDY_OUTPUT' in globals():
    page = page.replace('<a href="../../../../steam-generator-gallery/calculations/gallery-reflow.md">Earlier estimate</a>',
                        '<a href="../coolant-pressure.html">Station pressures</a>')
(OUT/'index.html').write_text(page)
