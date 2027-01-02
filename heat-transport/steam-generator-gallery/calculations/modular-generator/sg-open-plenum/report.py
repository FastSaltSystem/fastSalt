from pathlib import Path
import json,platform,numpy,scipy
p=Path(__file__).resolve().parent
r=json.loads((p/'results.json').read_text())
part=r['parts']
cases=r['cases']
nom=cases['nominal']
adv=cases['centralHeavyPoint']['center']
extra=cases['overloadPoint']['center']
alt=r['alternate']
def table(labels,rows):
    return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+v+'</th>' for v in labels.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(v)+'</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def line(name,a):
    return [name,f"{100*a['share']:.1f}%",f"{a['M']/1000:.0f}",f"{a['stress']/1e6:.1f}",f"{a['flex']:.1%}",f"{a['shear']:.1%}",f"{a['sag']:.2f}",f"{a['R']/1000:,.0f}"]
def bar(v):
    return f'<div class="bar"><span style="width:{v/1.2*100:.2f}%;background:{"#a53726" if v>1 else "#167771"}"></span><i></i></div>'
def plot():
    items=[('Reference · 16 mm',nom['center']),('60% to center · 16 mm',adv),('Same + 10% mass · 16 mm',extra),('Same + 10% mass · 20 mm',alt)]
    return ''.join(f'<div class="entry"><b>{n}</b>{bar(c["shear"])}<strong>{c["shear"]:.1%}</strong></div>' for n,c in items)
def postrow(k,a):
    return ['Solid' if k=='105' else k+' mm']+[f'{v/1000:,.0f}' for v in [a['1']['P'],a['2']['P'],a['1']['ordinary'],a['1']['demand']]]+[f"{a['2']['ratio']:.1%}"]
headers='Girder|Share|Moment (kN·m)|Stress (MPa)|Bending use|Shear use|Sag (mm)|Post load (kN)'
html=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Open plenum • Support loads</title>
<style>
*{{box-sizing:border-box}}body{{max-width:1020px;margin:auto;padding:30px 4% 80px;font:16px/1.55 system-ui;color:#163345;background:#fcfdfd}}a{{color:#036f73}}nav{{display:flex;flex-wrap:wrap;gap:1rem;font-size:14px}}h1{{font-size:clamp(28px,4vw,40px);line-height:1.14;margin:.55em 0}}h2{{font-size:22px;margin:1.6em 0 .5em;padding-top:.7em;border-top:2px solid #216b74}}h3{{font-size:17px}}table{{width:100%;border-collapse:collapse;white-space:nowrap}}.scroll{{overflow:auto}}th,td{{font-size:14px;padding:.56em .5em;border-bottom:1px solid #d6e0e2;text-align:right;font-variant-numeric:tabular-nums}}th{{background:#e7f0f1}}th:first-child,td:first-child{{text-align:left}}small,figcaption{{color:#476373;font-size:14px}}.entry{{display:grid;grid-template-columns:13em 1fr 4em;gap:10px;align-items:center;font-size:14px;margin:.6em 0}}.bar{{height:20px;position:relative;background:#e8eff1}}.bar span{{display:block;height:100%}}i{{position:absolute;left:83.333%;border-left:2px solid #182f44;height:26px;top:-3px}}strong{{text-align:right}}.tag{{color:#12736f;font-size:13px;letter-spacing:.1em;font-weight:700;text-transform:uppercase}}figure{{margin:1.3em 0}}.lead{{font-size:18px}}@media(max-width:560px){{.entry{{grid-template-columns:10em 1fr 3.5em;font-size:12px}}}}@media print{{h2{{break-after:avoid}}table,figure{{break-inside:avoid}}body{{padding:0}}}}
</style>
<nav><a href="worksheet.html">Hurmet preview</a><a href="Open%20plenum%20supports%20-%20Hurmet.md">Editable worksheet</a><a href="results.json">Numerical results</a><a href="study.py">Python model</a></nav>
<p class="tag">WISTR &nbsp; / &nbsp; Steam generator gallery &nbsp; / &nbsp; Gravity study</p>
<h1>Supports over the air plenum</h1>
<p class="lead"><b>The study compared 500 mm deep girders.</b> The center web has little reserve if the center plinth picks up 60% of the weight. Check load sharing and lateral restraint before choosing the steel.</p>
<figure>{plot()}<figcaption>Center web shear demand divided by allowable shear. The vertical line marks 100%. The last three cases concentrate each module’s weight at its center.</figcaption></figure>
<h2>One generator on three continuous beams</h2>
<p>Six posts under each 23.50 m beam give five spans of 4.32, 4.72, 4.72, 4.72 and 4.32 m, with 0.35 m overhangs. Both outer beams have 260 mm flanges. The center has 382 mm flanges. All are 26 mm thick, with 16 mm webs. The reference post is a 210 mm square box with an assumed 16 mm effective wall.</p>
{table(headers,[line(n,nom[k]) for k,n in [('center','Center'),('feed','Feedwater'),('steam','Steam')]])}
<p>The reference weight split uses 40% on the center and 60% shared 48/52 between the outer lines. The center has 41.3% of the combined strong-axis bending stiffness. The slight bias reflects the heavier steam-side hardware. Actual bearing forces depend on frame stiffness, seat gaps, alignment and thermal movement.</p>
<p>Sag is measured from the chord between displaced supports. Peak vertical displacement is {nom['center']['drop']:.2f} mm including post compression. Maximum difference between any two beam elevations at the same station is {nom['differential']:.2f} mm. The allowable mismatch for the tube sheets remains open.</p>
<h2>Uneven bearing loads</h2>
{table(headers,[line(n,cases[k][s]) for n,k,s in [('Center heavy','centralHeavyPoint','center'),('Steam side heavy','outerHeavyPoint','steam'),('Steam, center unloaded','sideLimitPoint','steam'),('Center heavy + 10%','overloadPoint','center')]]+[line('Same, 20 mm web',alt)])}
<p>The adverse cases apply ten point loads instead of ten distributed seat loads. The 10% increase is a sensitivity on the supported mass, with girder self-weight added separately. The largest mismatch with 60% on the center is {cases['centralHeavyPoint']['differential']:.2f} mm. If the center carries no module load, it rises to {cases['sideLimitPoint']['differential']:.2f} mm. These trial distributions may miss other load peaks.</p>
<p>The original center web takes {adv['V']/1e3:.0f} kN against {r['center']['Vallow']/1e3:.0f} kN allowable. At 10% extra mass this becomes {extra['V']/1e3:.0f} kN. A 20 mm web at the same depth takes {alt['V']/1e3:.0f} kN against {alt['V']/alt['shear']/1e3:.0f} kN allowable. This option adds about 331 kg per generator. The original open-plenum model used a 16 mm web. The later braced model uses a 20 mm center web.</p>
<h2>Post and floor reactions</h2>
{table('Effective wall|Allowable K = 1 (kN)|Allowable K = 2 (kN)|Reference (kN)|60% point case (kN)|Use at K = 2',[postrow(k,v) for k,v in r['posts'].items()])}
<p>These are the largest center post loads at the shoe, including post and plate weight. The model shows solid exterior blocks. The hollow alternatives use ideal square corners and effective wall thickness. K is the effective length factor for axial buckling. K = 2 is a sensitivity, and does not establish stability of an unbraced frame.</p>
<p>With a 16 mm wall the adverse post load is {adv['Pbase']/1e6:.3f} MN, averaging {adv['pressure']/1e6:.2f} MPa over the 384 × 410 mm shoe. With 10% extra mass it reaches {extra['Pbase']/1e6:.3f} MN. The 200 mm floor object is a geometric envelope. Check actual slab support, bearing, plate bending, anchors, punching shear and load transfer to foundations. No concrete capacity is assumed.</p>
<h2>Mass estimate</h2>
{table('One generator|Mass (tonnes)',[(label,f"{part[k]/1000:,.1f}") for label,k in [('Ten modules with headers and ties','installedMetal'),('Cross frames charged to an interior unit','links'),('Insulated panels and skins','jacket'),('Casing allowance','casing'),('Damper assemblies','dampers'),('Dry, including 5% detail allowance','dry'),('Salt at cold fill density','salt'),('Water in both legs and chambers','water'),('Total on beams before girder self-weight','gross')]])}
<p>The generator imposes {part['gross']*9.80665/1e6:.2f} MN before 12.88 tonnes of beams. The weight case assumes cold fill salt and a fully flooded secondary together. Operating steam would weigh less. The steam and water collectors on the side decks, common ducts, main piping and aisle loads are outside the three-beam load. No external nozzle forces are included.</p>
<p>Volumes from the <a href="geometry.json">open-plenum Blender takeoff</a> use 7,850 kg/m³ for metal and count repeated collection instances. Unsealed upper shells use analytical rings. The common gas line is charged as a solid rod. The module is {part['module']/1000:.2f} tonnes before allowances. The earlier <a href="../counterflow-shipping/index.html">shipping estimate</a> supplied enclosure allowances scaled by 23.6/22.14. No transport frame, old extension or old inspection cover is counted.</p>
<p>Using the <a href="../../../../../../heat-transport/coolant-storage/calculations/coolant-inventory-check.md">inventory study</a> leg volume and the revised header lengths, drops and 30 tee pairs gives {part['saltVolume']:.2f} m³ of salt at 1,705 kg/m³. This estimate includes overlap at branch intersections. The earlier 72.11 m³ inventory figure uses shorter headers and 25 crossovers. Reconcile the difference before revising plant inventory. The water fill uses 20/24 mm bore/OD, 305 mm clear semicircular manifolds and 1 m³ of connection allowance.</p>
<h2>Restraint and calculation basis</h2>
<p>Use <a href="https://www.aisc.org/globalassets/aisc/publications/standards/a360-16-spec-and-commentary_june-2018.pdf">ANSI/AISC 360-16</a> chapters E3, F2 and G2 as member benchmarks. Assumptions are ambient structural steel, 250 MPa yield, 200 GPa modulus, Poisson ratio 0.30, allowable strength divisor 1.67 and moment factor 1.0. Both built-up sections meet the compactness screen. A support must restrain beam twist or compression-flange movement to count as a brace.</p>
{table('Assumed unbraced length|Center allowable moment (kN·m)|Outer allowable moment (kN·m)',[(n,round(r['center'][k]/1000),round(r['side'][k]/1000)) for n,k in [('4.72 m','Mallow'),('9.44 m','Mtwice'),('23.50 m','Mfull')]])}
<p>With only end restraint, even the reference steam beam exceeds its comparison moment. These length sensitivities are approximate for a continuous beam with top-applied loads. Verify restraint of both flanges where moment reverses, lateral bracing and frame stability. Check connections, local web bearing, hot steel properties, differential expansion, piping, seismic and applicable load combinations separately. Nuclear support qualification remains open.</p>
<p>The <a href="study.py">Python analysis</a> uses Timoshenko beam elements with post axial springs and a fixed foundation. The modeled bearing length is 2.214 m per module. Self-weight is distributed. Force balance and reaction symmetry are checked. Doubling the subdivision count changed the selected bending, sag and reaction results by less than 0.5%. For the 60% point case, rigid vertical supports give {r['rigid']['V']/1e3:.0f} kN shear versus {adv['V']/1e3:.0f} kN with the post springs.</p>
<small>Rebuild the takeoff with Blender 5.2 on WISTR-open-plenum.blend using export.py. Run study.py, report.py and worksheet.py in this folder with Python {platform.python_version()}, NumPy {numpy.__version__} and SciPy {scipy.__version__}. For the full rebuild, follow the modular-generator study guide. The worksheet imports beam actions and checks section properties, loads, stresses and post strength.</small>'''
(p/'index.html').write_text(html)
