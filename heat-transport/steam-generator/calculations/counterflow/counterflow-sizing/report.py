from study import *
import platform,scipy,html
def table(header,rows):
 return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+s+'</th>' for s in header.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def profileplot():
 x=lambda y:72+677*y/v['X'][-1]
 y=lambda t:301-(t-550)*.77
 z='<svg viewBox="0 0 798 361" role="img" aria-label="Salt and water temperatures along the two active legs. The salt flows right to left."><g font-size="14" fill="#345168">'
 for temp in [560,650,740,830,890]:
  z+=f'<path d="M72 {y(temp)}H749" stroke="#cbdbe1"/><text x="61" y="{y(temp)+5}" text-anchor="end">{temp}</text>'
 z+='<path d="M410.5 23V303" stroke="#68828a" stroke-dasharray="4 4"/><text x="72" y="17">K</text><text x="408" y="17" text-anchor="middle">Top turn</text>'
 for points,color in [(v['S'],'#bb4b11'),(v['T'],'#00689a')]:
  z+=f'<polyline stroke="{color}" stroke-width="3.5" fill="none" points="'+' '.join(f'{x(a):.2f},{y(b):.2f}' for a,b in zip(v['X'],points))+'"/>'
 for i,label in enumerate(['Feedwater inlet','9.61 m','Steam outlet']):
  z+=f'<text x="{72+338.5*i}" y="323" text-anchor="{["start","middle","end"][i]}">{label}</text>'
 return z+'<text x="411" y="349" text-anchor="middle">Active distance along the water tube (m)</text><text x="135" y="64" fill="#a83d0b">← Salt</text><text x="480" y="221" fill="#00689a">Water and steam →</text></g></svg>'
def heatrow(x):
 r,l,u,h,weak,flux=x
 return [f'{r}',f'{l:.2f}',f'{u:,}',f'{h:.2f}',f'{weak:.2f}',f'{flux:.1f}']
def tube_cost(leg):
 a=inventory(leg)
 return [f'{leg:.0f} m']+[f'{x/1000:.1f}' for x in a[:3]]+[f'{a[-1]:.1f}',f'{6*a[-1]:.0f}']
def area(leg):
 return 2*leg*4*ns*arc*pi/180*.012
def contacts():
 from collections import Counter
 neighbors=[]
 for pat in 'AB':
  slot=[round((np.array(p)[np.argmax(np.array(p)[:,3]),0]-122.3)/24.6) for k,p in data['salt'].items() if k[0]==pat]
  neighbors.append(np.bincount(slot+[j+1 for j in slot]))
 a,b=neighbors
 return Counter(list(a)+list(b)+list(a+b)*7)
assert contacts()=={1:20,2:50,3:56}
assert sum(k*m for k,m in contacts().items())*50==4*ns
highpoint=4.845+hall['crown_above_deck']-7-2.3014+.034+7+hall['hoist_to_duct']
assert abs(highpoint-19.56)<.001
# Offsets measured from the 7 m repeat. Plate underside is 0.630 m below sheet.
s=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Counterflow steam generator · 250 MW</title>
<style>
body{{max-width:940px;margin:3em auto;padding:0 5%;color:#173349;font:17px/1.5 system-ui,sans-serif}}
header{{color:#046c65;letter-spacing:.1em;font-size:.78em;font-weight:700}}h1,h2,h3{{line-height:1.18;letter-spacing:-.02em}}h1{{font-size:clamp(29px,4vw,44px);margin:.35em 0}}h2{{margin:1.7em 0 .65em;border-top:2px solid #188378;padding-top:.7em}}h3{{color:#376076}}a{{color:#00655e;text-underline-offset:3px}}.scroll{{overflow:auto}}table{{width:100%;border-collapse:collapse;font-size:.93em;font-variant-numeric:tabular-nums}}td,th{{text-align:right;padding:9px 10px;border-bottom:1px solid #d5e0e6;white-space:nowrap}}th{{background:#19394d;color:white;font-size:.92em}}tr:nth-child(even){{background:#f2f7f8}}td:first-child,th:first-child{{text-align:left}}aside{{border-left:4px solid #c75b23;padding:12px 20px;background:#fdf4ec;margin:18px 0}}svg{{max-width:830px;width:100%;display:block;margin:20px auto}}summary{{cursor:pointer;color:#02645d;font-weight:600}}details{{margin:1.2em 0}}small,footer{{color:#486578}}footer{{margin:3em 0}}@media print{{body{{font-size:11pt;margin:0}}h2,h3{{break-after:avoid}}table,svg,aside{{break-inside:avoid}}}}
</style><body>
<header>FAST SALT SYSTEM &nbsp; / &nbsp; STEAM GENERATOR STUDY &nbsp; / &nbsp; FULL LOAD</header>
<h1>Six counterflow generators at 250 MW each</h1>
<p>For the next layout, try <b>50 identical sections, a 22.14 m tube bank and two 10 m active legs</b> per generator. Reserve space to extend the active legs to 12 m while the contact geometry is being settled. These dimensions leave the existing six-unit, three-pump arrangement intact.</p>
<p><a href="worksheet.html">View Hurmet calculations</a> &nbsp;·&nbsp; <a href="Counterflow%20sizing%20-%20Hurmet.md">Editable worksheet</a> &nbsp;·&nbsp; <a href="profiles.csv">Temperature data</a> &nbsp;·&nbsp; <a href="https://github.com/FastSaltSystem/fastSaltModels/blob/145d7ba/docs/sg-repeat.md">Existing 7 m model</a></p>
<aside>The biggest uncertainty is how much of each saddle actually conducts heat. A major hydraulic restriction in the current drawing is the bank of twelve 146 mm crossover bores. At equal flow they carry {orig:.2f} m/s. Twenty-five 200 mm bores bring the mean to {Vc/25/circle(.20):.2f} m/s.</aside>
<h2>Full-load balance</h2>
{table('Quantity|One generator|Six generators',[
['Thermal duty','250 MW','1,500 MW'],['Salt flow, 890 → 810 K',f'{ms:,.1f} kg/s','18,500 kg/s'],['Water flow, 560 → 830 K at 24 MPa',f'{mw:.2f} kg/s',f'{6*mw:.1f} kg/s'],['Required conductance, Σ ΔQ/ΔTₗₘ',f'{v["UA"]:.3f} MW/K',f'{6*v["UA"]:.3f} MW/K'],['Water U-tubes, 24 mm OD × 20 mm ID','6,300','37,800'],['Formed salt tubes, both banks','7,200','43,200'],['Straight air passages','3,200','19,200'],['Center supports','50','300']])}
<p>Water rises on the feedwater side and returns down the steam side. Hot salt enters beside the steam outlet, rises, crosses over, then descends to the cold salt outlet. Each salt bank has 3,600 parallel tubes. The two banks carry the same total flow in series.</p>
<p>The salt property fit gives {cold:.2f} K at the outlet for exactly 250 MW. Rounding to 810 K gives {ms*80*cp(850)/1e6:.2f} MW per unit. Water gains {w(830,H)-w(560,H):,.1f} kJ/kg. Both flows refer to the generator before the reheat split.</p>
{profileplot()}
<p>The temperature plot uses the calculated {v["leg"]:.2f} m active legs. At the top turn, water reaches {v["Tw"]:.1f} K and salt reaches {v["Ts"]:.1f} K. The feedwater leg takes {v["heel"]:.1f} MW and the steam leg takes {250-v["heel"]:.1f} MW. Equal lengths transfer unequal amounts of heat. The minimum bulk temperature difference is 60 K at the steam outlet.</p>
<h2>How much tube length is needed?</h2>
<p>With the as-drawn 364 rows and two 7 m legs, the reference calculation gives <b>{out[0]:.0f} MW</b> at the same inlet states and flows, with water leaving at {out[1]:.0f} K and salt at {out[2]:.0f} K. That is about {6*out[0]:,.0f} MW across six. This is a fixed-inlet comparison. The coupled plant would settle at different conditions.</p>
{table('Salt rows|Bank, m|U-tubes|Leg, m|Leg at lower contact, m|Water flux, kg/(m²·s)',[heatrow(x) for x in options])}
<p>The two leg columns use contact conductances of 3,700 and 2,000 W/(m²·K). Each eight-row section contains nine rows of 14 water tubes. Increasing the bank to 400 rows eliminates the half section, keeps the flow through the lower ovals under 3 m/s at the higher branch flow and adds 1.97 m to the current 20.17 m study. Preserving 7 m active legs would take about 35 m of bank at the reference contact assumption.</p>
<h3>Why the Michigan State length changes</h3>
<p>The original MSU comparison credited three 60° contacts per water tube. Four potential contacts per salt tube in this layout give 288 per section, or 2.29 per water tube. Of the 126 U-tubes in a section, 20 have one salt neighbor per leg, 50 have two and 56 have three. The calculation averages them. The one-contact tubes deserve a separate outlet-temperature and flow check.</p>
<p>The curved portion before the modeled tip blends covers about {arc:.1f}°. Using this angle gives an effective contact width of {v["width"]:.1f} mm per water tube and {area(10):,.0f} m² across both 10 m legs. The Blender profile includes a 0.23 mm display gap between the round tube and its matching arc. The calculation assumes the gap closes over that arc under load. The model alone cannot establish this.</p>
{table('Contact or film case|Arc|Contact, W/(m²·K)|364 rows, m/leg|400 rows, m/leg',[[a,f'{b:.0f}°',f'{c:,}',f'{d:.2f}',f'{e:.2f}'] for a,b,c,d,e in results])}
<p>At {arc:.1f}° the calculated minimum effective contact conductance for a 10 m leg is about {crit:,.0f} W/(m²·K). The spare length is {10-v["leg"]:.2f} m at 3,700 W/(m²·K). A 12 m envelope covers the tabulated reference and individual sensitivities, with little room in the combined case. A 30° arc together with 2,000 W/(m²·K) would require {evaluate(n,angle=30,hc=2000)["leg"]:.2f} m. The range is a sensitivity study.</p>
<h2>Salt connections and pressure loss</h2>
<p>Apply the project 3 m/s target to cross-sectional means. Nominal flows use local densities. The high case assigns 60% of a 6,167 kg/s circuit to one generator and uses the lowest salt density, 1,611 kg/m³. Flow is divided evenly between parallel connections in both cases.</p>
{table('Top crossovers|Bore, mm|Nominal, m/s|High, m/s',[[str(a),f'{b:.0f}',f'{c:.2f}',f'{d:.2f}'] for a,b,c,d in choice])}
<p>One 200 mm crossover every two modules gives 885.6 mm pitch, 25 high points and 25 gas taps per unit. The high case requires at least {1000*np.sqrt(high/(25*3)*4/pi):.1f} mm clear bore. A 290 mm opening for twelve bridges would take much more of the 362 mm upper chamber width. Pressure reinforcement and clearance at each cut need review. The gas system itself has not been sized.</p>
{table('Salt section|Paths|Area each, mm²|Nominal, m/s|High, m/s',[[a,f'{b:,}',f'{c:,.0f}',f'{d:.2f}',f'{e:.2f}'] for a,b,c,d,e in flows])}
<p>Use ten 325 mm connections on each lower chamber, one per five modules, at 2.214 m pitch. The 358 mm clear lower semicircle has little space around a 325 mm port. For each lower header, reduce after every second takeoff. A half bay carries half the flow of an evenly centered connection. The table below starts at the plant end.</p>
{table('Header ID, mm|Remaining flow|Nominal, m/s|High, m/s',[[f'{a*1000:.0f}',f'{b:.0%}',f'{c:.2f}',f'{d:.2f}'] for a,b,c,d in stepped])}
<p>At nominal flow through the 10 m layout, the two formed legs cost about {formed:.1f} kPa, nonheated tube runs {fr.mean():.1f} kPa, tube fittings {kends:.1f} kPa and one crossover path {bridge(25,.2,3):.1f} kPa. <b>Subtotal {losses[1]:.0f} kPa</b>, or {losses[0]:.0f}–{losses[2]:.0f} kPa with assumed local loss coefficients halved or doubled. This excludes distribution and collection in the chambers, external drops, reducers, plant piping and static head. The tube runs alone span {fr.min():.1f}–{fr.max():.1f} kPa outside the active legs at equal flow. Check distribution before revising the pump estimate.</p>
<h3>Feedwater and steam</h3>
<p>Retain two 305 mm clear semicircular chambers per service and the 0.8 m end extensions. At equal flow their peak mean speeds are {water[0][1]:.2f} m/s for feedwater and {water[1][1]:.1f} m/s for steam, within the 3 and 25 m/s assumptions. The paired 195 mm and 220 mm entry bores give {water[0][3]:.2f} and {water[1][3]:.1f} m/s. Tube velocities rise from {water[0][2]:.3f} to {water[1][2]:.3f} m/s. These are flow areas only. The pressure boundary, tube walls, tube sheets and branch reinforcement remain open.</p>
<h2>Space and material allowance</h2>
{table('Dimension|10 m legs|12 m allowance',[
['Bank / extended chamber length','22.14 / 22.94 m','22.14 / 22.94 m'],['Bare lower body width','2.64 m','2.64 m'],['Crossover crown above deck','14.74 m','16.74 m'],['Top of gas hardware above deck','16.68 m','18.68 m'],['Clear to existing hoist at gas hardware','2.88 m','0.88 m']])}
<p>Body width excludes service headers. Carry the previous 4.25 m bare header envelope and 5.5 m spacing as initial reservations. Preserving the gallery end allowances would lengthen the building from 30.18 to <b>34.36 m</b> at the existing 39 m width. The 0.65 m sheet reference used in the gallery places the underside of the 0.63 m support stack 20 mm above deck. Resolve the base seating in CAD.</p>
<p>The existing hoist underside is {highpoint:.2f} m above the deck. Keeping a 5 m clearance above the gas hardware alone calls for an additional 2.12 m at 10 m active height, or 4.12 m at 12 m. Relocating the collector to the side may save headroom. The exhaust hood, ducts, support spans, lift paths and platform openings still need a layout check.</p>
{table('Active leg|Salt tube, km|Water tube, km|Air tube, km|Internal salt, m³|Six internals, m³',[tube_cost(10),tube_cost(12)])}
<p>These are tube centerline lengths from the modeled profiles with longer straight runs. Add stock for penetrations, joining and trim. The 10 m salt inventory includes {inventory(10)[3]:.1f} m³ in the tubes and sheet bores, {inventory(10)[4]:.1f} m³ in four semicircular chambers and {inventory(10)[5]:.2f} m³ in the bridges. The internal figures exclude external connections.</p>
<p>Using the previous branch elevations as a proxy gives another {header_volume:.1f} m³ in two stepped headers and about {drop_volume:.1f} m³ in twenty drops. That brings the 10 m option to approximately <b>{inventory(10)[-1]+header_volume+drop_volume:.1f} m³ per unit, or {6*(inventory(10)[-1]+header_volume+drop_volume):.0f} m³ for all six</b>. The header estimate uses a 300 mm land and 400 mm reducer after alternate takeoffs. The drop estimate uses a 310 mm bend radius. Junctions, gas risers and exact branch routing are unresolved.</p>
<aside><b>Check TK-401 before fixing the layout.</b> The <a href="../../../../../../heat-transport/coolant-storage/calculations/coolant-inventory-check.md">older inventory study</a> allowed 622 m³ working acceptance. Combining the six new units with its 179 m³ reactor allowance already gives about {6*(inventory(10)[-1]+header_volume+drop_volume)+179.2:.0f} m³ before main piping, pumps, salt expansion and inventory allowance. These are mixed geometry revisions, so a fresh whole-loop inventory is needed.</aside>
<details open><summary>Calculation basis and checks</summary>
<p>The steady 24 MPa calculation uses 540 temperature intervals and the Michigan State property data. The water enthalpy increment sets local duty. Salt temperature follows the integrated heat capacity. Each segment uses a logarithmic mean temperature difference. The calculation locates the turn where required upward and downward active lengths are equal. Normal Watts–Chou upflow and downflow use different buoyancy factors. The salt film uses Gnielinski and a hydraulic diameter of {4000*sa/sp:.2f} mm. Air heat transfer and heat in bends are omitted.</p>
<p>Using 2 mm nominal conduction thickness per wall and the MSU 740H and C-276 comparison, the contributions to a {v["leg"]:.2f} m leg are {v["parts"][0]:.2f} m from the water film, {v["parts"][1]:.2f} m from the salt film, {v["parts"][2]:.2f} m from the metal and {v["parts"][3]:.2f} m from contact. The C-276 conductivity is extrapolated above 500 °C. The circumferential fin model rescales free arcs with contact width. The water film calculation assumes each parallel tube sees the mean mass flow. The 34° arc comes from the two blend boundaries of the idealized saddle. Surface condition, preload, creep, differential expansion and deposits could change the effective contact substantially.</p>
<p>The original round-tube, upward-only 500 MW case gives {2*evaluate(legacy=True)["leg"]:.3f} m against 16.17 m in the MSU final report, page 23. Halving the water temperature step changes the revised active height by {1000*abs(evaluate(n,step=.25)["leg"]-v["leg"]):.2f} mm. These arithmetic checks do not validate heat transfer at the new low mass flux. Valve positions, gas removal, transients, flow stability, stress and emergency cooling are outside this study.</p>
<p>Tube friction uses the local smooth Darcy factor and area from the exported cross sections, interpolating hydraulic diameter across transitions. The two tube ends together use K = 3 based on round speed and K = 2 based on oval speed, following the prior screening convention. The bridge has assumed K = 3. The hydraulic estimate scales the reference axial profile to 10 m.</p></details>
<footer><h3>Sources and working files</h3>
<p>Michigan State University, ME 481 Team 10, final report pp. 21–26 and <i>November PR5.xlsx</i>, sheet 9. <a href="water.csv">Property table and workbook hash</a> · <a href="../../../WISTR%20Steam%20Generator%20%20Best-Estimate%20Equations.md">Earlier MSU equations</a> · <a href="../../../../../steam-generator-gallery/calculations/gallery-reflow.md">Plant flow basis</a> · <a href="https://doi.org/10.1115/1.4055345">Watts–Chou equations 35–39</a> · <a href="https://www-pub.iaea.org/MTCD/Publications/PDF/TE-1869web.pdf">IAEA heat transfer review</a> · <a href="https://publications.anl.gov/anlpubs/2020/01/158044.pdf">740H</a> · <a href="https://haynesintl.com/en/alloys/alloy-portfolio/corrosion-resistant-alloys/hastelloy-c-276/">C-276</a>.</p>
<p>Calculation repository 0fbdb0c, repeat study now in fastSaltModels 145d7ba. <a href="model.json">Repeat geometry</a> · <a href="inputs.json">Tube paths</a> · <a href="gallery.json">Earlier gallery</a> · <a href="previous.json">Earlier manifolds</a> · <a href="sensitivity.csv">Cases</a> · <a href="options.csv">Sizes</a> · <a href="velocity.csv">Velocities</a>.</p>
<p>Run <code>python3 study.py</code>, <code>python3 verify.py</code> and <code>python3 report.py</code> here with Python {platform.python_version()}, NumPy {np.__version__} and SciPy {scipy.__version__}. <a href="thermal.py">Thermal model</a> · <a href="study.py">Flow and geometry</a> · <a href="verify.py">Checks</a> · <a href="report.py">Report</a>. To check the Hurmet summary run <code>python3 ../../../counterflow/rebuild.py --only counterflow-sizing</code> with HURMET_RUNTIME pointing to the local Hurmet and Temml bundles. The worksheet independently evaluates flows, areas and dimensions using exported thermal results.</p></footer></body></html>'''
(root/'index.html').write_text(s)
