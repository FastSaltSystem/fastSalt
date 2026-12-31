from estimate import *
import html
models=Path('.')
layout=json.loads((models/'checks.json').read_text())
assert layout['open_elbow_paths']==18 and layout['matched_water_and_steam_ends']==252
for r in chosen:
 x=layout[r['tag']]
 assert [x[k] for k in ['count','bolt_circle_mm','flange_OD_mm','rim_thickness_mm']]==[r[k] for k in ['n','pc','od','height']]
 assert abs(r['gap']-x['pad_gap_mm'])<1e-5
 assert abs(pi*(G/2)**2*P-H)<.01
 assert abs(r['ring']**2*B*r['S']/r['Y']-r['M'])<1
 assert abs((r['stress']*area(80)*r['n']-W))<.01
print('Matched Blender study and independent equilibrium checks')
def table(cols,rows):
 return '<section><table><thead><tr>'+''.join('<th>'+str(c)+'</th>' for c in cols)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(c)+'</td>' for c in row)+'</tr>' for row in rows)+'</tbody></table></section>'
def fmt(k,prec=0):return [f'{r[k]:,.{prec}f}' for r in chosen]
top=table(['Per removable cover','Feedwater','Steam'],[
 ['Trial temperature','325 °C','600 °C'],['Cover bolts','18 × M80 × 6','20 × M80 × 6'],
 ['Minimum count by area alone',*fmt('n0')],['Bolt circle, mm',*fmt('pc')],['Outside diameter, mm',*fmt('od')],
 ['Radial strip estimate, mm',*fmt('strip',1)],['Circular ring estimate, mm',*fmt('ring',1)],
 ['Modeled cover rim depth, mm',*fmt('height')],['Upper load per bolt, kN',*[round(W/r['n']/1000) for r in chosen]],
 ['Bolt tension, MPa',*fmt('stress',1)],['Average bearing, MPa',*fmt('bearing',1)],
 ['Clear gap between pads, mm',*fmt('gap',1)]])
alts=table(['Thread','Water count','Steam count','Water OD, mm','Steam OD, mm','Water rim, mm','Steam rim, mm'],
 [[f'M{a["d"]} × 6',a['n'],b['n'],a['od'],b['od'],a['height'],b['height']] for a,b in zip(cases[:7],cases[7:])])
sen=[]
for lost in [0,.1,.2]:
 high=W0/(1-lost)
 sen.append([f'{lost:.0%}',f'{high/1e6:.2f}',*[round(high/area(80)/r['n'],1) for r in chosen],*[round(sqrt((high*r['arm']+H*10)*r['Y']/B/r['S']),1) for r in chosen]])
sens=table(['Loss','High, MN','Water bolt, MPa','Steam bolt, MPa','Water ring, mm','Steam ring, mm'],sen)
m=str(models)
page=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hemispherical cover sizing</title><style>
body{{max-width:950px;margin:36px auto;padding:0 5%;font:17px/1.54 system-ui;color:#193549}}h1,h2{{line-height:1.22}}h2{{border-top:2px solid #138779;margin-top:1.6em;padding-top:.75em}}a,b{{color:#00675f}}section{{overflow:auto}}table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}}th,td{{padding:.42em .75em;text-align:right;border-bottom:1px solid #c6d4da}}th{{background:#1b374e;color:white}}th:first-child,td:first-child{{text-align:left}}tbody tr:nth-child(even){{background:#edf5f6}}img{{width:100%;display:block}}small{{color:#475d6a}}@media print{{table,img{{break-inside:avoid}}body{{font-size:11pt}}}}
</style><body><b>STEAM GENERATOR &nbsp; / &nbsp; DESIGN COMPARISON</b>
<h1>Hemispherical covers with integral elbows</h1>
<p>Among the sizes compared, M80 × 6 gives the smallest pair of outside diameters. The ring calculation drives the layout. It gives considerably more depth than a local radial strip. The sizes below are space estimates for one removable cover per service and section.</p>
<p><a href="worksheet.html">View calculation</a> · <a href="Hemispherical%20cover%20flanges%20-%20Hurmet.md">Hurmet file</a> · <a href="https://github.com/FastSaltSystem/fastSaltModels/blob/c29088c6657b6c03cd63c235c77a313741c5eabc/docs/sg-round-integral.md">Model guide</a> · <a href="sizes.csv">Sizing data</a> · <a href="estimate.py">Python</a></p>
<img src="{m}/cut.png" alt="Cross-section of the two chambers with integral elbows and outboard connections">
{top}
<h2>What governs the bolt count?</h2>
<p>The <a href="../../Twin%20semicircular%20manifolds%20-%20Hurmet.md">project comparison</a> gives 30 MPa gauge and flange stress benchmarks of 120 and 80 MPa. The <a href="../manifold-strongbacks/index.html">earlier removable cover work</a> uses bolt benchmarks of 220 and 200 MPa. These are comparison values. No material, life or code allowable has been qualified.</p>
<p>The 660 mm opening and 10 mm radial setback put the effective gasket diameter at 680 mm. The pressure thrust is 10.895 MN. I use the earlier 364 N/mm residual sealing load as a proxy, giving another 0.778 MN. This is also the assumed minimum seating load alone. The larger operating requirement governs. See <a href="https://prd-aws-docs.bentley.com/LiveContent/web/AutoPIPE-v2026/Help/en/Topics/Analysis/anal_flange_analysis_ASME_Section_VIII_Bolt_Load_Calculations.html">operating and seating loads</a>. The actual seal needs its own seating, maximum compression and hot retention limits.</p>
<p>The low retained force must reach 11.673 MN. With ±10% assembly scatter and an assumed 10% subsequent preload loss, the nominal assembly force is 14.41 MN and the high assembly case is 15.85 MN. I compare this high load to the hot benchmarks as an envelope. The model assumes complete unloading of the joint contact by pressure with no separate incremental bolt tension. Joint stiffness, thermal mismatch and relaxation require a coupled analysis. The 10% loss is a sensitivity choice.</p>
<p>The prior 24 M64 × 6 bolts give {W0/24/area(64):.1f} MPa without preload loss and {W/24/area(64):.1f} MPa with the trial loss. Using <a href="https://help.solidworks.com/2024/English/SolidWorks/cworks/r_Tensile_Stress_Area_Bolt.htm">metric thread area</a>, M80 × 6 gives {area(80):.0f} mm². I round counts up to opposing pairs for layout.</p>
<h2>Rim diameter and depth</h2>
<p>The 88 mm holes have 145 mm bearing pads. Pitch circles allow 8 mm between pads and at least 8 mm between the shell and pad. The outside edge extends at least 10 mm past each pad. Diameters round up to 10 mm. Wrench and tensioner access remain open.</p>
<p>For the trial moment I apply the high bolt load at the radius difference between bolt circle and seal. I add the full pressure thrust times 10 mm to represent transfer at the bore. This combines two load extremes for comparison. It is not a code load combination. The radial strip distributes this moment over the gasket circumference. The second model uses the <a href="https://hallaweb.jlab.org/wiki/images/d/d4/TGT-CALC-16-003.pdf#page=12">hubless ring stress equation</a> as an analogy with the 660 mm bore, giving a tangential stress of Y M / (B t²). The model takes no credit for skirt restraint. The larger depth rounds up to 10 mm for the Blender envelope.</p>
<p>The dome has a straight skirt under the flange so that the hemisphere begins below it. Junction flexibility, stress concentrations, hole ligaments, gasket face rotation, fatigue, creep, nozzle and piping reactions are unverified. The fixed tube sheets retain the prior 214.4 and 284.6 mm thicknesses for visualization. They need an independent perforated-plate and edge-restraint check. The external pipe joint is also unsized.</p>
{alts}
<h2>Preload sensitivity at the selected bolt pattern</h2>{sens}
<p>With 20% loss both bolt stress benchmarks are exceeded. A material and seal review is warranted before choosing hardware.</p>
<h2>Removal and support space</h2>
<img src="{m}/service.png" alt="The horizontal pipe ends stay in place as each elbow moves with its cover">
<p>The horizontal joint is 1,400 mm from the section center and 1,420 mm below the tube-sheet top. The separated view offsets each cover 20 mm inward and 500 mm down. The assembly spans 1,220 mm on water and 1,255 mm on steam in the drawn orientation. The original 740.9 and 770.2 mm girder slots are already smaller than the flanges. A straight drop through the existing frame is unavailable. The 1,180 mm station pitch leaves 30 mm between adjacent steam rims.</p>
<p><small>Local alternative study. The geometry checks compare the calculations against the saved Blender dimensions. They do not establish a pressure rating or a field removal procedure.</small></p></body></html>"""
Path("index.html").write_text(page)
import re
from urllib.parse import unquote
for link in re.findall('(?:href|src)="([^"]+)"',page):
 if link != "worksheet.html" and not link.startswith('http'):assert Path(unquote(link)).is_file(),link
