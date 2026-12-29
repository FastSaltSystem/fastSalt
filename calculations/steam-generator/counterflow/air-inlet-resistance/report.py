from resistance import *
db=load('results.json')
refs={}
def write(fn,s):
    (root/fn).write_text(s,encoding='utf-8')
lines=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-29
---------------

# Bottom inlet and air tube resistance

=format = "h3"

[Read the study](index.html) for assumptions and sensitivity. This worksheet checks the pressure arithmetic at fixed air flows. The Python model supplies the equivalent slot coefficients, spread friction and temperature-weighted Darcy factors for these two cases. Recompute those coefficients when changing the geometry or flow.

## Measured geometry and inlet properties''']
def inp(name,v,unit=''):
    lines.append(f'={name} = {v:.13f}'.rstrip('0').rstrip('.')+(' '+unit if unit else ''))
def calc(name,expression,v,unit=''):
    lines.append(f'>{name} = {expression} = %%'+(' '+unit if unit else ''))
    refs[name]=float(v)
inp('Density',rho(air_in),'kg/m3')
inp('Count',1600)
inp('Bore',geo['area']*1e6,'mm2')
inp('Wetted',geo['perimeter']*1000,'mm')
inp('Length',length,'m')
inp('Bank',bank,'m')
inp('Deck',deck,'m2')
inp('Throat',geo['approach'][-1]['inside'],'m2')
calc('Hydraulic','4 * Bore / Wetted',diam*1000,'mm')
calc('Passages','Count * Bore',area,'m2')
for side,tag in [('feedwater','Feed'),('steam','Steam')]:
    w=bottom[side]['clear_widths_mm']
    for name,x in zip(('Inner','Middle','Outer'),w):inp(tag+name,x,'mm')
    calc(tag+'Area',f'Bank * ({tag}Inner + {tag}Middle + {tag}Outer)',bank*sum(w)*.001,'m2')
for key,tag,title in [('new','Low','Natural draft reference flow'),('target','High','Fan reference flow')]:
    c=cases[key]
    base=db[key]['Base']
    u,v=base['feed'],base['steam']
    lines.append('## '+title)
    lines.append('The reference flow serves six generators, each with two parallel banks. The pressure comparison uses equal bank flow.')
    def arg(n,x,unit=''):inp(tag+n,x,unit)
    def run(n,s,x,unit='Pa'):calc(tag+n,s.replace('@',tag),x,unit)
    m=u['flow']
    arg('Total',c['air'],'kg/s')
    arg('Friction',u['wall']*diam/length/q(m,area,air_in))
    arg('Spread',u['spread'],'Pa')
    for leg,d,s in [('Feed',u,'feedwater'),('Steam',v,'steam')]:
        A=bank*sum(bottom[s]['clear_widths_mm'])*.001
        arg(leg+'Factor',d['slot']/q(m,A,air_in))
    run('Mass','@Total / 12',m,'kg/s')
    run('Head','@Mass^2 / (2 * Density * Passages^2)',q(m,area,air_in))
    run('Wall','@Friction * (Length / Hydraulic) * @Head',u['wall'])
    run('Common','@Spread + @Head * (2 * (Passages / Deck)^2 + (Passages / Throat)^2 + 0.5)',u['inlet']-u['slot'])
    for leg,d in [('Feed',u),('Steam',v)]:
        run(leg+'Gap',f'@{leg}Factor * @Head * (Passages / {leg}Area)^2',d['slot'])
        run(leg+'Inlet',f'@Common + @{leg}Gap',d['inlet'])
    run('Extra','@SteamGap - @FeedGap',base['gap_delta'])
    lines.append('Extra pressure as a percentage of straight tube friction')
    run('Percent','100 * @Extra / @Wall',base['delta_pct'],'')
write('refs.json',json.dumps(refs,indent=2))
write('source.txt','\n\n'.join(lines)+'\n')
def table(head,rows):
    return '<div class="wrap"><table><thead><tr>'+''.join('<th>'+h+'</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def row(key,field):
    return [f"{db[k]['Base'][key][field]:.3g}" for k in cases]
def both(title,field,side='steam'):
    return [title,*row(side,field)]
def ratios(name,k):
    d=db[k][name]
    return f"{d['share_feed']:.2f} / {d['share_steam']:.2f}"
def summary(name):return [name,*[ratios(name,k) for k in cases]]
head=['Pressure loss per bank (Pa)','Natural draft reference','Fan reference']
balances=[both('Deck and damper','damper'),both('Feedwater side · three paths in parallel','slot','feed'),both('Steam side · three paths in parallel','slot'),both('Spread region · axial friction','spread'),both('Redistribution allowance','turn'),both('Tube mouth','mouth'),both('Feedwater side · whole inlet','inlet','feed'),both('Steam side · whole inlet','inlet'),['Difference between inlets',*[f"{db[k]['Base']['gap_delta']:.3g}" for k in cases]],both('Straight air tube friction','wall'),['Difference / straight friction',*[f"{db[k]['Base']['delta_pct']:.2f}%" for k in cases]]]
balances[-2]=['Straight air tube friction',*[f"{db[k]['Base']['steam']['wall']:,.0f}" for k in cases]]
mix=[summary(n) for n in list(scenarios)[:-1]]
mix[0][0]='Base · slot K = 1.5'
for n in ('1.5','10.0'):
    mix.append(['Isolated lanes · slot K = '+n,*[f"{100-db[k]['lanes'+n]['share_steam']:.2f} / {db[k]['lanes'+n]['share_steam']:.2f}" for k in cases]])
isolated=[]
for n in ('1.5','10.0'):
    for j,k in enumerate(cases):
        r=db[k]['lanes'+n]['relative_per_tube'][1]
        isolated.append([('Natural draft' if j==0 else 'Fan')+' · K = '+n,*[f'{x*100:.1f}%' for x in r]])
style="""body{max-width:950px;margin:32px auto;padding:0 5%;font:17px/1.52 system-ui;color:#163247;background:#fff}h1{line-height:1.17;font-size:clamp(32px,4vw,44px);margin:.4em 0}h2{font-size:23px;margin:1.6em 0 .4em}a{color:#046560}.above{font-weight:650;letter-spacing:.08em;text-transform:uppercase;color:#046560;font-size:14px}header{border-bottom:2px solid #078278;padding-bottom:1.1em}.wrap{overflow:auto}table{border-collapse:collapse;width:100%;font-size:16px;font-variant-numeric:tabular-nums}th,td{padding:7px 10px;border-bottom:1px solid #d5e0e5;text-align:right}td:first-child,th:first-child{text-align:left}th{color:#fff;background:#234c61}tr:nth-child(even){background:#f4f8f9}.main tr:nth-last-child(-n+3){font-weight:650;background:#e6f3ef}.sub{font-size:15px}nav{display:flex;flex-wrap:wrap;gap:1em}code{font-size:.9em}@media print{tr,h2{break-inside:avoid}h2{break-after:avoid}body{font-size:11pt}table{font-size:10pt}}"""
html=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bottom entry | Air resistance comparison</title><style>{style}</style>
<header><div class="above">Fast Salt System &nbsp; / &nbsp; 50-section steam generator</div>
<h1>Does the narrower steam-side inlet matter?</h1>
<p><strong>Keep the manifold spacing for this draft.</strong> The extra pressure loss on the steam side is about 0.5–0.6% of the air tube friction at the two comparison flows. Local distribution among the inner and outer rows is less certain.</p>
<nav><a href="worksheet.html">Hurmet preview</a><a href="Air%20inlet%20resistance%20-%20Hurmet.md">Editable worksheet</a><a href="results.json">Results</a><a href="resistance.py">Solver</a><a href="#basis">Assumptions</a></nav></header>
<h2>Equal airflow through each bank</h2>
<p>The previous gallery study supplies two fixed total flows across six generators, 26.95 and 83.45 kg/s. Each generator splits its flow between two banks of 1,600 passages. Here each bank carries 2.25 or 6.95 kg/s. These are test points for the new geometry. The revised natural flow, fan duty and heat removal have not been solved.</p>
<div class="main">{table(head,balances)}</div>
<p class="sub">The three gaps carry air in parallel. Each inlet total includes one side’s gap loss, the deck, spread, redistribution and tube mouth. Tube friction is the pressure drop along one 10.156 m path. The two banks also carry air in parallel.</p>
<h2>How the two banks share a fixed flow</h2>
<p>Each entry gives feedwater side / steam side as percentages. The solver adjusts bank flows until the parallel branches have equal pressure drop. It holds the temperature history equal to isolate inlet geometry. Shared intake and exhaust losses cancel in this comparison. The model omits differential buoyancy, thermal acceleration, exit losses and leakage.</p>
{table(['Case','Natural draft reference','Fan reference'],mix)}
<p>At nominal conditions the ratio of inlet areas is 2.19 to 1. The effective area per tube bank is much smaller, {area:.3f} m², and its length is {length/diam:.0f} hydraulic diameters. This explains why the much larger difference in slot area barely changes the split.</p>
<h2>Could one group of tubes still receive less air?</h2>
<p>In the isolated-lane test each gap feeds a separate group of tubes, assigned 25%, 50% and 25% of its bank from inside to outside. This artificial separation tests poor redistribution. The table shows steam-side flow per tube relative to the mean across both banks.</p>
{table(['Isolated steam-side groups','Inner','Middle','Outer'],isolated)}
<p>The group assignment is hypothetical. In a real section, the path depends on the local tube bends, edge gaps and heat pickup. The most useful next measurement would be the pressure drop from the underside of the manifolds to the tube mouths, with individual row flows measured at the same time.</p>
<h2 id="basis">Geometry and calculation</h2>
{table(['Nominal width at sheet','Feedwater','Steam'],[[k,*[str(bottom[side]['clear_widths_mm'][i])+' mm' for side in ['feedwater','steam']]] for i,k in enumerate(['Inner','Middle','Outer'])]+[['Gross area over 22.14 m','4.78 m²','2.19 m²']])}
<p>The 48-point inner profile measures {geo['area']*1e6:.1f} mm² with a {geo['perimeter']*1000:.2f} mm perimeter. D<sub>h</sub> = 4A/P = {diam*1000:.2f} mm. Drawings use gross dimensions. Air enters at 298.15 K and 101.325 kPa. The benchmark outlet temperatures are 838.2 and 868.9 K. The assumed temperature rise follows (1 − exp(−3x))/(1 − exp(−3)), where x is fractional tube length. The linear and early-heating cases vary this profile.</p>
<p>Pressure losses use the <a href="https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1012-92_VOL3.pdf#page=54">DOE head-loss method</a>. Local pressure drop equals K times the local velocity pressure, ṁ²/(2ρA²). Tube friction integrates f dx/D<sub>h</sub> times velocity pressure over 256 cells. A 1,024-cell repeat agreed within 0.01%. The inherited smooth-tube approximation blends 64/Re and (0.79 ln Re − 1.64)⁻² from Re 2,300 to 4,000. Re varies from about 3,580 to 1,760 at low flow and from 11,100 to 5,340 at high flow. The low flow crosses transition, and the dimpled profile may differ from the smooth-tube law.</p>
<p>Each 650 mm floor damper uses 12.09 m² clear area with K = 2. The three gap paths include slot-wall friction using twice the gap width as hydraulic diameter and the <a href="https://curie.pnnl.gov/sites/default/files/sandiadocs/M4SF-20PN010207-Summary-of-Progress-Modeling-Compressible-Flow-in-Microchannels.pdf#page=31">parallel plate limit 96/Re</a> for laminar flow. Straight slot lengths are 214.4 and 284.6 mm for the inner and middle paths on the two sides, and 27 mm at the outer edge. The outer path also includes one velocity head each under the shell and through the support openings. K = 1.5 per slot represents the contraction and discharge through the lower bends. K = 4 and 10 are sensitivity cases. These are estimates, with no measured coefficient for the actual crossings.</p>
<p>The axial spread estimate uses 17 measured planes from 0.8 m to the air entrances, omitting the open space outside the last tube. A hydraulic-diameter approximation uses the interior area and projected wetted perimeter. One additional velocity head at the narrow end (2.27 m² per bank) represents redistribution. Tube entry uses K = 0.5 at the cold bore. These are provisional allowances. The study does not resolve flow through individual crossings or establish an emergency cooling capacity.</p>
<p class="sub">The <a href="flows.json">previous flow cases</a>, <a href="bottom.json">bottom-entry dimensions</a> and <a href="geometry.json">extracted sections</a> are retained with the calculation. The <a href="worksheet.html">worksheet</a> checks the arithmetic using solver-derived coefficients.</p></html>"""
write('index.html',html)
