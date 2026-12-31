import json,csv
from pathlib import Path
w,s=json.loads(Path('layout.json').read_text())
def view(r):
 W,L=r['width'],r['length']
 def box(x,y,b,h,f,stroke='none',props=''):
  return f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="{f}" stroke="{stroke}" stroke-width="3" {props}/>'
 def centered(b,h,f,c,props=''):return box(-b/2,-h/2,b,h,f,c,props)
 v='<svg viewBox="-495 -451 990 902" role="img" aria-label="Flange bolt pattern from beneath with projected frame overlap">'
 v+=centered(W,L,'#dae5e8','#203c54')
 v+=centered(508+2*r['t'],428.8+2*r['t'],'#83bdb8','#006359','rx="23"')
 v+=centered(528,448.8,'none','#953501','stroke-dasharray="10 5" rx="16"')
 v+=centered(508,428.8,'white','#19344f','rx="14"')
 for i in range(14):
  for j in range(9):
   v+=f'<circle cx="{35*(i-6.5)}" cy="{49.2*(j-4)}" r="12.35" fill="#ccdde2" stroke="#546e81"/>'
 for x,y in r['points']:
  v+=f'<circle cx="{x}" cy="{y}" r="60" fill="white" stroke="#274359" stroke-width="2"/><circle cx="{x}" cy="{y}" r="37" fill="#274359"/>'
 for x,b in [(-W/2,W/2-384),(r['slot']-384,W/2-r['slot']+384)]:
  v+=box(x,-L/2,b,L,'#e66c32',props='opacity="0.60"')
 return f'<section><h3>{r["tag"]} · {r["count"]} bolts</h3>'+v+f'</svg><p>{W:.1f} × {L:.1f} mm footprint<br>{r["slot"]:.1f} mm slot · {W-r["slot"]:.1f} mm too wide</p></section>'
rows=''.join('<tr>'+''.join('<td>'+('M' if i==0 else '')+v+'</td>' for i,v in enumerate(row))+'</tr>' for row in list(csv.reader(open('options.csv')))[1:])
page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Individual dome covers | Steam generator study</title>
<style>body{max-width:990px;margin:3em auto;padding:0 5%;font:17px/1.53 system-ui,sans-serif;color:#17344d}h1{font-size:2.2em;line-height:1.15}h2{margin-top:1.8em;border-top:2px solid #196862;padding-top:.7em}a,b,nav,h3{color:#08685f}nav{font-weight:bold;letter-spacing:.07em;font-size:.82em}main{display:grid;grid-template-columns:1fr 1fr;gap:2em}main section{text-align:center}svg{width:100%}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;font-size:.94em}td,th{padding:.55em;text-align:right;border-bottom:1px solid #cbd7dc}td:first-child,th:first-child{text-align:left}th{background:#203c54;color:white}tbody tr:nth-child(4){background:#e0efec}article{overflow-x:auto}small{font-size:.88em} @media(max-width:640px){main{display:block}}@media print{body{font-size:11pt;margin:0}table,main{break-inside:avoid}}</style>
<nav>STEAM GENERATOR &nbsp; / &nbsp; MAINTENANCE STUDY</nav>
<h1>Can we remove one dome at a time?</h1>
<p>Each cover exposes 126 tube ends. With separate fasteners on all four sides, the steam flange sets the length of the entire row. The ten-module rail span grows from <b>23.59 to 44.06 m</b> and both covers are too wide to lower through the existing frame.</p>
<p><a href="worksheet.html">Read the worksheet</a> · <a href="Removable%20domes%20-%20Hurmet.md">Hurmet file</a> · <a href="options.csv">Bolt comparison</a> · <a href="estimate.py">Python calculation</a></p>
<h2>Access from the air plenum</h2>
<main>"""+view(w)+view(s)+"""</main>
<p>View toward the tube sheet, with the generator length running vertically. Dark holes have 120 mm bearing footprints. The dotted line shows the assumed seal reaction. The 14 × 9 tube pattern is visible through the cover for reference. <strong style="color:#a33b09">Orange bands</strong> show where the girders obstruct a straight drop, with the center girder on the left in both views.</p>
<p>At the 575 mm center offset, each slot starts 384 mm inboard of the cover center. The <a href="../secondary-cover-fit/full-cover.md">existing girders</a> obstruct the water cover by 52.4 and 79.5 mm and the steam cover by 81.7 and 79.5 mm. A wider slot also needs handling clearance. The <a href="https://github.com/FastSaltSystem/fastSaltModels/blob/c29088c6657b6c03cd63c235c77a313741c5eabc/docs/sg-domes.md">adjoining dome study</a> already found interference at the gussets and a 22.3 mm steam crown conflict with an outrigger. Removal requires redesigned supports, separate support for the sheet, detachable branches and a clear tool and lifting path.</p>
<h2>Weight on the lifting fixture</h2>
<table><thead><tr><th>Per cover</th><th>Water</th><th>Steam</th></tr></thead><tbody>
<tr><td>Nominal crown allowance</td><td>44.4 mm</td><td>73.7 mm</td></tr>
<tr><td>Flange depth</td><td>160 mm</td><td>220 mm</td></tr>
<tr><td>Overall depth</td><td>233.4 mm</td><td>262.7 mm</td></tr>
<tr><td>Shell + additional flange</td><td>165.7 + 433.6 kg</td><td>310.3 + 705.3 kg</td></tr>
<tr><td><b>Dry mass</b></td><td><b>599 kg</b></td><td><b>1,016 kg</b></td></tr></tbody></table>
<p>At 7,850 kg/m³, the 100 covers total 80.75 tonnes per generator. This is gross cover mass. The calculation excludes the fixed sheet, bolts, gaskets, branches, reinforcement and rigging. The shell uses a 22 mm rim and 167 mm internal rise with full walls on every side. The calculation integrates rounded rectangular sections that approach ellipses toward the crown. The flange fills a rectangular blank around the shell, deducting the curved overlap and 74 mm bolt holes. Machined reliefs could change this mass considerably.</p>
<h2>How much does bolt size change the layout?</h2>
<article><table><thead><tr><th>Bolt</th><th>Water count</th><th>Steam count</th><th>Min. pad gap, mm</th><th>Water, kg</th><th>Steam, kg</th><th>Rail span, m</th></tr></thead><tbody>"""+rows+"""</tbody></table></article>
<p>Negative gap means pads overlap. M56 saves 1.50 m over M64, leaving only 5.9 mm between the closest pads. The M64 × 6 trial uses a common bolt size, with 18 bolts per water cover and 20 per steam cover. That is 190 per module and 1,900 per generator. A 117 mm <a href="https://www.bpco-group.com/media/642406447534b.pdf#page=68">tool envelope</a> is indicative only. Tightening access, thread engagement into the sheet and room for handling tools remain open.</p>
<p>With a 20 mm handling gap between adjacent flanges, the 852.2 mm steam cover gives an 872.2 mm internal repeat. Five covers and four gaps span 4.341 m. Following the <a href="https://github.com/FastSaltSystem/fastSaltModels/blob/c29088c6657b6c03cd63c235c77a313741c5eabc/docs/sg-ten.md">ten-module rail layout</a>, add a 66 mm seam per module and trim 6 mm overall. This gives 44.064 m, an increase of 20.470 m (86.8%). Zero internal gap still gives 43.264 m. A 68 mm gap for a trial 48 mm crossmember with 10 mm each side yields 45.984 m. These are single-level layout estimates. Module seams, gallery, bundle transitions, branches and structure need a new fit study.</p>
<h2>Static comparison assumptions</h2>
<p>The <a href="../manifold-shoulders/index.html">prior manifold comparison</a> supplies the 30 MPa gauge case, residual gasket load of 364 N/mm, ±10% preload scatter and trial hot stresses. Pressure over the assumed 528 × 448.8 mm seal rectangle gives 7.109 MN. Adding 0.712 MN retained gasket force and multiplying by 1.1/0.9 gives 9.559 MN at the upper end of the assembly load range. Actual <a href="https://docs.bentley.com/LiveContent/web/AutoPIPE-v2026/Help/en/Topics/Analysis/anal_flange_analysis_ASME_Section_VIII_Bolt_Load_Calculations.html">operating and seating loads</a> need separate checks with a specified seal.</p>
<p>Distribute this load uniformly around the seal perimeter. The largest tributary length sets the peak load. Corner bolts take half an interval from each adjoining edge. Five intervals by four on water and five by five on steam give 549 and 517 kN per most loaded bolt. Using <a href="https://help.solidworks.com/2024/English/SolidWorks/cworks/r_Tensile_Stress_Area_Bolt.htm">metric tensile area</a> of 2,676 mm² gives 205 and 193 MPa against assumed 220 and 200 MPa screening values. A 10% local load increase exceeds both benchmarks. Bearing pressures are 78 and 74 MPa.</p>
<p>A cantilever strip from the gasket to the bolt line governs the flange depth estimates, using 120 and 80 MPa trial stresses. The worksheet also checks shear and bending between bolts. Bolt axes lie 8 mm plus half a pad outside the nominal wall, with another 10 mm beyond the pad at the edge. These assumptions allow a comparison of space and mass only. Joint stiffness, prying, corner load distribution, thermal cycling, relaxation, creep, fatigue, thread strength and pressure-code qualification remain unresolved.</p></html>"""
Path("index.html").write_text(page)
from urllib.parse import unquote
import re
for url in re.findall('href="([^"]+)"',page):
 if url != "worksheet.html" and not url.startswith('https'):assert Path(unquote(url)).exists(),url
assert page.count('<circle ')==328
print('Checked links and 252 tube mouths plus 38 bolt positions')
