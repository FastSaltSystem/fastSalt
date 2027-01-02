from circulation import *
data=load('results.json')
u,v=data['Current'],data['Double']
lines=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Natural circulation with larger exhaust ducts

=format = "h3"

[Study, sensitivity cases and model assumptions](index.html)

The external Python solver balances three salt circuits and six representative air streams. These equations check the resulting total heat transfer and pressure drop for the middle exhaust duct. Recalculate the coupled solution after changing geometry or boundary conditions.

## Common conditions''']
refs={}
def val(k,x,unit=''):lines.append(f'={k} = {x:.15g} {unit}'.rstrip())
def calc(k,t,x,unit=''):
    lines.append(f'>{k} = {t} = %% {unit}'.rstrip())
    refs[k]=x
val('Hot',890,'K')
val('Outside',298.15,'K')
val('Length',22.85,'m')
val('Local',2.5)
val('Darcy',.02)
val('Pressure',101.325,'kPa')
val('GasConstant',287.05,'J/kg/K')
val('BaseWidth',2.02,'m')
val('BaseHeight',1.12,'m')
for tag,case,title in [('Old',u,'Original area'),('New',v,'Double area at the same aspect ratio'),
                       ('Square',data['Square'],'Square section at the original route lengths')]:
    lines.append('## '+title)
    def eq(n,t,x,unit=''):calc(tag+n,t.replace('@',tag),x,unit)
    if tag=='Square':
        val('SquareWidth',2.13,'m')
        eq('Height','SquareWidth',case['height'],'m')
    else:
        val(tag+'Ratio',case['area']/u['area'])
        eq('Width','BaseWidth * sqrt(@Ratio)',case['width'],'m')
        eq('Height','BaseHeight * sqrt(@Ratio)',case['height'],'m')
    eq('Area','@Width * @Height',case['area'],'m2')
    eq('Hydraulic','2 * @Area / (@Width + @Height)',case['dh'],'m')
    val(tag+'Middle',case['pairAir'][1],'kg/s')
    val(tag+'Mix',case['mix'][1],'K')
    eq('Density','Pressure / (GasConstant * @Mix)',rho(case['mix'][1]),'kg/m3')
    eq('Velocity','@Middle / (@Density * @Area)',case['velocity'][1],'m/s')
    eq('Loss','(Local + Darcy * Length / @Hydraulic) * @Density * @Velocity^2 / 2',case['airLoss']['duct'][1][0],'Pa')
    lines.append('Plant totals for six generators with the fans, pumps and steam duty off')
    val(tag+'Salt',case['salt'],'kg/s')
    val(tag+'Return',case['cold'],'K')
    val(tag+'Specific',cp((case['cold']+890)/2),'J/kg/K')
    eq('Duty','@Salt * @Specific * (Hot - @Return)',case['heat'],'MW')
    val(tag+'Air',case['air'],'kg/s')
    val(tag+'Outlet',case['airK'],'K')
    val(tag+'AirCp',(H(case['airK'])-H(298.15))/(case['airK']-298.15),'J/kg/K')
    eq('AirDuty','@Air * @AirCp * (@Outlet - Outside)',case['heat'],'MW')
lines.append('## Doubled rectangle compared with original across six generators')
calc('Gain','NewDuty - OldDuty',v['heat']-u['heat'],'MW')
calc('Fraction','Gain / OldDuty',v['heat']/u['heat']-1)
calc('FlowGain','NewAir - OldAir',v['air']-u['air'],'kg/s')
calc('SaltGain','NewSalt - OldSalt',v['salt']-u['salt'],'kg/s')
calc('PressureSaved','OldLoss - NewLoss',u['airLoss']['duct'][1][0]-v['airLoss']['duct'][1][0],'Pa')
(root/'source.txt').write_text('\n\n'.join(lines)+'\n')
(root/'refs.json').write_text(json.dumps(refs,indent=2))
def table(header,rows):
    return '<div><table><thead><tr>'+''.join('<th>'+x+'</th>' for x in header.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def case(label,k):
    b=data[k]
    return [label,*[f'{x:.2f}' for x in [b['area'],b['airLoss']['duct'][1][0],b['air'],b['salt'],b['heat']]],f"{b['heat']-u['heat']:+.2f}"]
def compare(rows):return table('Case|Area per duct (m²)|B duct (Pa)|Air (kg/s)|Salt (kg/s)|Heat (MW)|Gain (MW)',[case(*row) for row in rows])
def comp(label,key):
    return [label,*[f"{r['airLoss'][key][1][0]:.2f}" for r in [u,v]]]
pr=[comp(t,k) for t,k in zip(['Intake','Tube approach and entry','Tube friction','Acceleration','Tube discharge','Upper tube bundle','Exhaust duct','Flue and discharge'],u['airLoss'])]
pr.append(['Available draft',*[f"{r['airHead'][1][0]:.2f}" for r in (u,v)]])
html=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Counterflow gallery | Exhaust duct area</title>
<style>body{{color:#19364a;font:17px/1.55 system-ui;max-width:970px;margin:36px auto;padding:0 4% 45px}}h1{{font-size:clamp(29px,4vw,43px);line-height:1.15;letter-spacing:-.02em;margin:.35em 0}}h2{{font-size:23px;margin:1.6em 0 .4em}}header{{border-bottom:2px solid #207974;padding-bottom:20px}}nav{{display:flex;gap:8px 20px;flex-wrap:wrap}}a,strong{{color:#02685f}}div{{overflow:auto}}table{{border-collapse:collapse;width:100%;font-size:16px;font-variant-numeric:tabular-nums;text-align:right}}th,td{{border-bottom:1px solid #d7e4e6;padding:8px 10px}}th:first-child,td:first-child{{text-align:left}}th{{background:#1b4056;color:white}}tr:nth-child(even){{background:#f1f6f7}}section tr:nth-child(5),aside tr:nth-child(7){{background:#d8f3ee;font-weight:650}}footer{{font-size:15px}}@media print{{body,table{{font-size:10pt}}h2{{break-after:avoid}}tr{{break-inside:avoid}}}}</style>
<header><strong>FAST SALT SYSTEM &nbsp; / &nbsp; COUNTERFLOW GALLERY</strong><h1>Doubling the exhaust duct area</h1>
<p>The reference calculation gives <strong>{v['heat']:.2f} MW</strong> of natural cooling, a gain of {v['heat']-u['heat']:.2f} MW across the six generators. The size of the gain depends on how much of the resistance at the junctions falls with the duct velocity.</p>
<nav><a href="worksheet.html">Hurmet preview</a><a href="Exhaust%20duct%20area%20-%20Hurmet.md">Editable worksheet</a><a href="results.json">All 14 cases</a><a href="../counterflow-natural/index.html">Previous study</a></nav></header>
<h2>Area and diminishing returns</h2>
<p>Each of three ducts serves a pair of generators. Clear width and height increase together from 2.02 × 1.12 m to 2.86 × 1.58 m. The three 2.03 m square flues and the 45 m stack remain unchanged. Air and salt flows are plant totals. Pressure loss is for the middle duct.</p>
<section>{compare([('Original','Current'),('1.25×','125%'),('1.50×','150%'),('1.75×','175%'),('2.00×','Double'),('2.13 m square','Square'),('3.00×','Triple')])}</section>
<p>The 2.13 m square case uses the clear opening from the Blender layout. Route lengths and all other losses stay at their original values to isolate the effect of the duct section. The wider gallery and its offsets still need a separate check.</p>
<p>Increasing area from twice to three times the original adds only 0.43 MW. At double area, changing just the width gives {data['Wider']['heat']:.2f} MW and changing just the height gives {data['Taller']['heat']:.2f} MW. These are hydraulic comparisons. The clearances and new transitions have not been modeled in Blender.</p>
<h2>How much of the restriction is in the connections?</h2>
<p>The existing model combines collection, merging and turning into a loss coefficient of 2.5. In the reference case this entire allowance uses the enlarged duct velocity. The following tests retain some of that loss coefficient at the original cross section using the new flow. Wall friction always uses the enlarged section.</p>
{compare([('All fittings scale','Double'),('Half of K stays fixed','Half fixed'),('All of K stays fixed','All fixed')])}
<p>The existing flue area is 4.12 m², smaller than the enlarged 4.52 m² duct. Check the hood takeoffs, merge and flue entry before crediting the full gain. The cases illustrate sensitivity to geometry. They are not measured performance limits.</p>
<h2>Air pressure balance</h2>
<p>Along the steam-side air path of pair B, duct speed drops from {u['velocity'][1]:.2f} to {v['velocity'][1]:.2f} m/s. Most of the pressure saved goes into moving more air through the tubes.</p>
<aside>{table('Component|Current (Pa)|Double area (Pa)',pr)}</aside>
<h2>Temperatures and assumptions</h2>
{table('Temperature|Current (K)|Double area (K)',[[t,*[f'{d[k]:.1f}' for d in (u,v)]] for t,k in [('Mixed salt return','cold'),('Mixed air exhaust','airK'),('Estimated coldest salt wall','minWall')]])}
<p>Steady state with salt entering at 890 K, air at 25 °C, no wind, open bypass louvres, fully flooded salt paths, no pumping, no fans and zero steam duty. Salt wall temperature is a contact estimate. Local cold spots and transient cooling are unresolved.</p>
<p>The <a href="https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1012-92_VOL3.pdf#page=54">DOE head-loss method</a> gives Δp = (K + fL/Dₕ)ρv²/2. Each case solves three salt and six air balances together. Duct lengths are 11.85, 22.85 and 33.85 m. The Darcy factor is 0.02 and Dₕ = 2wh/(w+h). At the earlier high upper-bundle loss assumption of K = 8, enlarging the ducts increases duty from {data['Old high crown']['heat']:.2f} to {data['Double high crown']['heat']:.2f} MW.</p>
<footer>The baseline reproduces the previous coupled solution. Using 512 instead of 128 cells per leg changes the doubled-area result by less than 0.001 MW. The Hurmet sheet checks pressure losses and both energy balances. Run <code>python3 ../../../counterflow/rebuild.py --only counterflow-duct-area</code> from this folder with the project Hurmet environment. <a href="study.py">Cases</a> · <a href="circulation.py">Solver</a></footer></html>"""
(root/'index.html').write_text(html)
