from circulation import *
import platform,scipy
db=load('results.json')
v=db['Reference']
refs={}
def write(fn,s): (root/fn).write_text(s,encoding='utf-8')
s=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Counterflow steam generators • natural circulation

=format = "h3"

[Steady-state study and assumptions](index.html)

The Python solver supplies circuit flows, temperatures, effective elevations and losses. This worksheet checks the balances. Rerun the solver for a changed geometry or thermal condition.

## Geometry and boundary conditions''']
def val(name,x,unit=''):s.append(f'={name} = {x:.15g} {unit}'.rstrip())
def calc(name,expression,x,unit=''):
    s.append(f'>{name} = {expression} = %% {unit}'.rstrip())
    refs[name]=float(x)
val('Deck',2.1,'m')
val('Offset',.65,'m')
val('Entry',2.372,'m')
val('Leg',10,'m')
calc('Bottom','Deck + Offset + Entry',z0,'m')
calc('Top','Bottom + Leg',z0+L,'m')
val('Stack',45,'m')
val('Bore',A*1e6,'mm2')
val('Rim',P*1000,'mm')
calc('Hydraulic','4 * Bore / Rim',D*1000,'mm')
calc('AirArea','1600 * Bore',N*A,'m2')
calc('SaltArea','3600 * Bore',Ns*A,'m2')
s.append('## Three circuits with two generators each')
for name,key,total in [('Salt','loop','salt'),('Air','pairAir','air')]:
    for i,x in zip('ABC',v[key]):val(name+i,x,'kg/s')
    calc(name+'Total',' + '.join(name+i for i in 'ABC'),v[total],'kg/s')
    calc(name+'Unit',name+'Total / 6',v[total]/6,'kg/s')
val('Nominal',18500,'kg/s')
calc('Fraction','SaltTotal / Nominal',v['salt']/18500)
s.append('## Independent checks of heat transfer')
for name,field in [('Hot','hot'),('ReturnTemp','cold'),('Ambient','tin'),('Exhaust','airK')]:val(name,v[field],'K')
val('Intercept',1437.88,'J/kg/K')
val('Slope',.5,'J/kg/K2')
calc('SaltCp','Intercept - Slope * (Hot + ReturnTemp) / 2',cp((v['hot']+v['cold'])/2),'J/kg/K')
calc('SaltDrop','Hot - ReturnTemp',v['hot']-v['cold'],'K')
calc('SaltDuty','SaltTotal * SaltCp * SaltDrop',v['heat'],'MW')
val('MeanAirCp',(H(v['airK'])-H(v['tin']))/(v['airK']-v['tin']),'J/kg/K')
calc('AirDuty','AirTotal * MeanAirCp * (Exhaust - Ambient)',v['heat'],'MW')
calc('UnitDuty','AirDuty / 6',v['heat']/6,'MW')
val('Previous',old['heat'],'MW')
calc('Gain','SaltDuty - Previous',v['heat']-old['heat'],'MW')
s.append('## Salt pressure balance in circuit B')
val('Cooling',v['centers'][1],'m')
val('Heating',3.53,'m')
val('Mixing',1.83,'m')
val('Gravity',g,'m/s2')
val('PairReturn',v['coldK'][1],'K')
val('DensitySlope',.5635,'kg/m3/K')
calc('HeadSalt','Gravity * DensitySlope * ((Hot - PairReturn) * (Cooling - Heating) + (ReturnTemp - PairReturn) * (Heating - Mixing))',v['saltHead'][1],'Pa')
for k,x in v['saltLoss'].items():val(k.capitalize(),x[1],'Pa')
calc('SaltResistance',' + '.join(k.capitalize() for k in v['saltLoss']),v['saltHead'][1],'Pa')
s.append('## Air pressure balance in circuit B')
s.append('The air on the steam side rises alongside the hot salt. The Python solver integrates density over the heated passage and the hot column up to the stack lip.')
val('Draft',v['airHead'][1][0],'Pa')
for k,x in v['airLoss'].items():val('Air'+k.capitalize(),x[1][0],'Pa')
calc('AirResistance',' + '.join('Air'+k.capitalize() for k in v['airLoss']),v['airHead'][1][0],'Pa')
s.append('## Local wall temperature screen')
val('Wall',v['minWall'],'K')
val('Screen',675,'K')
calc('Difference','Wall - Screen',v['minWall']-675,'K')
s.append('This is an approximate contact temperature. Local cold spots, cooldown and loss of liquid continuity are unresolved.')
write('source.txt','\n\n'.join(s)+'\n')
write('refs.json',json.dumps(refs,indent=2))
def table(head,rows):
    return '<div class="wrap"><table><thead><tr>'+''.join('<th>'+h+'</th>' for h in head.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def r(x):return f'{x:.2f}'
def delta(k):
    return f"{100*(v[k]/old[k]-1):+.1f}%" if k in ('salt','air','heat') else f"{v[k]-old[k]:+.2f}"
compare=[[nm,r(old[k]),r(v[k]),delta(k)] for k,nm in zip(('heat','salt','air','cold','airK','center'),('Heat to air (MW)','Salt (kg/s)','Air (kg/s)','Salt return (K)','Mixed exhaust (K)','Effective cooling elevation (m)'))]
pair=[[k]+[r(v[field][i]) for field in ('loop','pairAir','crossK','coldK','pairHeat')] for i,k in enumerate('ABC')]
sens={'Reference':'Reference','Higher slot loss':'Slot K rises from 1.5 to 10','Higher crown loss':'Upper bundle K rises from 2 to 8','Higher tube friction':'30% more air tube friction','Half air film':'Half the air film conductance','Later transition':'Air transition at Re 3,000–5,000','Weaker interfaces':'Flat / bridge contacts at 50 / 100 W/(m² K)','No wall bridges':'Heat crosses the flats alone','Sizing contact':'Bridge contacts at 3,700 W/(m² K)','Earlier bridge width':'60° bridge contact instead of 34°','Higher pump loss':'Stopped pump K rises from 5 to 100','Double manifold losses':'Twice the header, drop and crossover loss','Warm ambient':'Ambient air at 40 °C','Lower salt temperature':'Hot salt at 850 K','Lower salt and pump restriction':'850 K salt and stopped pump K of 100','Combined adverse':'Combined restrictions*'}
sen=[[label]+[r(db[k][i]) for i in ('salt','air','heat','minWall')] for k,label in sens.items()]
saltlabels=['Core','Formed salt legs','Tube ends and transitions','Top crossover','Headers, chambers and drops','Piping and nozzles','Stopped pump']
airlabels=['Shared intake','Bottom approach and air tube mouth','Air tube friction','Acceleration','Tube discharge','Upper bundle','Exhaust duct','Flue and exit']
salt=[[k,r(x[1])] for k,x in zip(saltlabels,v['saltLoss'].values())]+[['Available head',r(v['saltHead'][1])]]
air=[[k,r(x[1][0]),r(x[1][1])] for k,x in zip(airlabels,v['airLoss'].values())]+[['Available draft',*[r(i) for i in v['airHead'][1]]]]
bar=''.join(f'<div class="bar"><span>{z0+j*1.25:.2f}–{z0+(j+1)*1.25:.2f} m</span><div><b style="width:{v["axial"][j]/max(v["axial"])*100:.2f}%"></b></div><strong>{v["axial"][j]:.2f} MW</strong></div>' for j in reversed(range(8)))
html=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Counterflow steam generators | Natural circulation</title>
<style>
body{{margin:35px auto 80px;max-width:960px;padding:0 4%;color:#183043;font:17px/1.52 system-ui,sans-serif}}
h1{{font-size:clamp(30px,4vw,45px);line-height:1.12;letter-spacing:-.025em;margin:.3em 0}} h2{{font-size:24px;margin:1.5em 0 .4em}}a{{color:#06665f}} header{{border-bottom:2px solid #08766c;padding-bottom:18px}}header div{{color:#0b756e;text-transform:uppercase;font-weight:700;font-size:14px;letter-spacing:.09em}}
nav{{display:flex;flex-wrap:wrap;gap:6px 20px}}.wrap{{overflow-x:auto}}table{{border-collapse:collapse;text-align:right;width:100%;font-size:16px;font-variant-numeric:tabular-nums}}th,td{{padding:7px 10px;border-bottom:1px solid #d7e3e6}}th{{color:white;background:#203f53}}th:first-child,td:first-child{{text-align:left}}tr:nth-child(even){{background:#f1f6f7}}.first tbody tr:first-child,.both tbody tr:last-child{{background:#dcf2eb;font-weight:700}}.bar{{display:grid;grid-template-columns:8em 1fr 5em;gap:12px;align-items:center;font-size:16px;margin:5px 0;font-variant-numeric:tabular-nums}}.bar strong{{text-align:right}}.bar div{{background:#edf4f5}}b{{background:#10776e;height:16px;display:block}}.both{{display:grid;gap:18px;grid-template-columns:1fr 1.2fr}}small,footer{{font-size:15px}}code{{overflow-wrap:anywhere}}@media(max-width:750px){{.both{{display:block}}.both .wrap{{margin-top:15px}}}} @media print{{body,table{{font-size:10pt}}tr,.bar{{break-inside:avoid}}h2{{break-after:avoid}}}}
</style>
<header><div>Fast Salt System &nbsp; / &nbsp; Steam generator study</div>
<h1>Natural circulation in the counterflow gallery</h1>
<p><strong>{v['heat']:.2f} MW across six generators</strong> with the salt pumps and air fans stopped, steam duty zero and the bypass louvres open. Salt enters at 890 K and outdoor air at 25 °C. This is a steady operating point with the inlet temperature held fixed.</p>
<nav><a href="worksheet.html">Hurmet preview</a><a href="Counterflow%20natural%20circulation%20-%20Hurmet.md">Editable worksheet</a><a href="#variation">Sensitivity</a><a href="results.json">Results</a><a href="circulation.py">Python solver</a></nav></header>
<h2>Comparison with the previous gallery</h2>
<div class="first">{table('All six generators|Previous 7 m|New 10 m|Change',compare)}</div>
<p>The mean generator carries {v['salt']/6:.1f} kg/s of salt and {v['air']/6:.2f} kg/s of air and transfers {v['heat']/6:.2f} MW. Total salt flow is {v['salt']/185:.2f}% of 18,500 kg/s. More salt circulates, so the temperature drop falls from {890-old['cold']:.1f} to {890-v['cold']:.1f} K even as heat transfer increases.</p>
<p>The active passages now begin at 5.12 m above grade, up from 3.52 m. The effective cooling height above the 3.53 m heating center rises from 1.79 to 4.01 m. The generator has 3,200 air tubes, up from 2,184. The taller tubes add friction, but the larger parallel flow area permits more air through the same 45 m stack. Several geometry and loss assumptions changed together.</p>
<h2>Three circuits, two generators each</h2>
{table('Pair|Salt kg/s|Air kg/s|Crossover K|Return K|Heat MW',pair)}
<p>Hot salt rises on the steam side, crosses at the top and descends on the feedwater side. Separate air streams rise in both banks. The steam side receives {100*sum(row[0] for row in v['bankAir'])/sum(map(sum,v['bankAir'])):.2f}% of the air. The common core mixes salt returns and the three flues share the air intake.</p>
<h2>Where the heat enters the air</h2>
<p>The bottom 2.5 m of the active legs accounts for {100*sum(v['axial'][:2])/v['heat']:.1f}% of the heat. Each bar covers 1.25 m of height above grade and includes all six generators.</p>{bar}
<h2>What uses the driving pressure?</h2>
<p>These balances follow one path in circuit B. The two air banks operate in parallel. Each column closes against its own available pressure before rounding.</p>
<div class="both">{table('Salt path|Pa',salt)}{table('Air path|Steam Pa|Feedwater Pa',air)}</div>
<p>The tube field and exhaust duct use most of the available air draft. The upper turn through the crossover and hood assembly is an estimated loss. Measuring that loss would be more useful than changing the inlet spacing on the strength of this model.</p>
<h2 id="variation">Sensitivity to uncertain inputs</h2>
<div class="first">{table('Input change|Salt kg/s|Air kg/s|Heat MW|Min. wall K',sen)}</div>
<p><small>* Combined case uses half the air film conductance, 30% more air tube friction, twice the manifold losses and K values of 10 at the inlet slots, 8 at the upper bundle and 100 at the stopped pump. The cases test assumptions. They do not establish upper or lower limits.</small></p>
<p>The lowest estimated salt-facing contact temperature in the reference case is {v['minWall']:.0f} K at the feedwater-side air entrance. The project workbook uses 675 K for screening. The contact calculation averages heat paths and leaves out local starvation, cold spots in the bends, casing leakage, heat loss outside the active span and cooldown. It cannot establish freeze protection or transient decay heat removal.</p>
<h2>Calculation basis</h2>
<p>Following the <a href="https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1012-92_VOL3.pdf#page=59">DOE natural circulation and head-loss treatment</a>, the solver balances the integrated density head with wall friction and local losses. It solves three salt and six air flow rates simultaneously, assuming two identical generators per pair, equal distribution within a bank, fully flooded liquid paths, no wind and 101.325 kPa ambient. The core has 24,576 passages of 14 mm bore and 3.95 m length. The active heating interval is 1.83 to 5.23 m. Salt and air properties follow <a href="../../../../../steam-generator-gallery/calculations/gallery-coupled.md">the earlier coupled model</a>.</p>
<p>Each of 50 repeated sections supplies 72 salt and 32 air passages per bank. The formed bores have area {A*1e6:.1f} mm² and hydraulic diameter {D*1000:.2f} mm. Heat exchange covers 10 m. The extra 156 mm at the air exit adds friction and head. The <a href="../air-inlet-resistance/index.html">inlet calculation</a> resolves three parallel gaps on each side. Seven bypass louvres give 15.56 m² free area. The three paired ducts use 2.02 × 1.12 m clear sections and K of 2.5 plus friction. Air exit, acceleration and upper turns are separate.</p>
<p>Salt passes through 25 crossovers of 200 mm bore, ten 325 mm connections on each side, stepped headers and 1 m branches. End friction averages the 18 exported salt profiles outside the active legs. The mean end length is {endlen:.2f} m per leg. The main pipe lengths are approximate. The two branch offsets total {connection:.2f} m. Equivalent local coefficients include 3 for each crossover, 2 for each drop and 3 combined for the two branch offsets. Distributed takeoffs use a flow-weighted loss. Stopped pump and manifold coefficients remain unmeasured.</p>
<p>Air Reynolds numbers span {min(v['ReAir']):,.0f}–{max(v['ReAir']):,.0f} in the active tubes. Air friction and heat transfer blend laminar and turbulent expressions from 2,300 to 4,000. Formed salt passages span Re {min(v['ReSalt']):.0f}–{max(v['ReSalt']):.0f}, using 64/Re and Nu of 3.66. Two 20 mm strips with gap conductance 100 W/(m² K) and four paths through adjacent steel tube walls feed the air film. The <a href="../counterflow-sizing/index.html">modeled 34° saddle</a> sets the contact width. The assumed contact conductance is 2,000 W/(m² K) and steel conductivity is 19 W/(m K). The steam side carries no net duty.</p>
<h2>Checks and files</h2>
<p>Each side closes its heat balance within 1 W. Repeating with 512 cells per leg in place of 128 changes heat by {abs(v['heat']-db['Finer mesh']['heat'])*1000:.3f} kW. This checks numerical convergence. Tube geometry, transfer coefficients and pump resistance still need physical validation.</p>
<footer>Local working study based on <a href="../../../../../steam-generator-gallery/calculations/gallery-reflow.md">gallery reflow</a> and the 50-section bottom-entry model. Base calculations at fastSalt 0fbdb0c. Model sources at fastSaltModels 145d7ba. The saved inputs capture the dimensions used here. Use Python {platform.python_version()}, NumPy {np.__version__}, SciPy {scipy.__version__} and Node 24 with the project Hurmet runtime. Run <code>python3 ../../../counterflow/rebuild.py --only counterflow-natural</code> from this folder. The worksheet checks solver outputs.<br><a href="gallery.json">Gallery</a> · <a href="inputs.json">Tube profiles</a> · <a href="geometry.json">Air geometry</a> · <a href="resistance.py">Inlet solver</a> · <a href="prior.json">Previous point and revised mains</a></footer></html>"""
write('index.html',html)
