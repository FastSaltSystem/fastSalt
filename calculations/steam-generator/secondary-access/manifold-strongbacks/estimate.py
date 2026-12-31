"""D-095 alternate, N, mm, MPa. Run from its local output directory."""
from math import sqrt,pi,ceil
from pathlib import Path
import json
D=Path(__file__).resolve().parent
r=152.5; W,L,P,seat,sc=325,2234,30,364.2638173127,.10
q0=P*W/2
q=(q0+seat)*(1+sc)/(1-sc)
s=L/10
prev=json.loads((D.parent/'secondary-v-clamp/refs.json').read_text())
assert abs(q-prev['Upper'])<1e-6
def area(d):return pi*(d-.9382*6)**2/4
def up(a):return ceil(a/10)*10
refs=dict(Opening=P*W*L/1e6,Pitch=s,Line=q,High=q*s/1e6,EndLoad=q*W/2/1e6)
src="""---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# Studs and integral strongbacks

=format = "h3"

Layout comparison only. One cover per manifold. Use the accompanying report for the load path and geometry limits. The pressure projection follows the V-clamp trial. The end rows have a separate layout allowance.

=Pressure = 30 'MPa'

=Width = 325 mm

=Length = 2234 mm

=Inside = 152.5 mm

=Seal = 364.2638173127 N/mm

=Scatter = 0.1

=Count = 10

=Thread = 6 mm

=Extra = 10 mm

>Opening = Pressure * Width * Length = %% MN

>Pitch = Length / Count = %% mm

>Line = (Pressure * Width / 2 + Seal) * (1 + Scatter) / (1 - Scatter) = %% N/mm

>High = Line * Pitch = %% MN

>EndLoad = Line * Width / 2 = %% MN

All dimensions below are trial inputs. The clearance hole interrupts the full depth at the stud section. The transverse estimate uses a continuous root strip on the shell side of the holes. Each long edge gets one quarter of the annulus in the fully composite case.
"""
rows=[];spans=[];stiff=[];envelope=[]
for tag,R,E,S,B,d,b in [('Water',196.9,178000,120,220,100,240),('Steam',226.2,155000,80,200,110,260)]:
 a=area(d);stress=q*s/a
 e=R+b/2-W/2; net=b-d-10; tr=sqrt(6*q*e/S);h=up(tr)
 longitudinal=sqrt(6*q*s*s/(8*S*net))
 shear=1.5*sqrt(3)*q*s/2/net/S
 A=net*h;I=A*h*h/12;As=pi/4*(R*R-r*r);yc=(R**3-r**3)/3/As
 Is=pi*(R**4-r**4)/16-As*yc**2
 If=I+Is+As*A/(As+A)*(yc-h/2)**2
 G=E/2.6;ds=q*s*s/(8*G*A*(5/6)); db=5*q*s**4/(384*E*I)
 # Independent numerical integration of the quarter-annulus, shells only
 import numpy as np
 t=(np.arange(10000)+.5)*pi/20000
 assert abs(np.sin(t).mean()*2*(R**3-r**3)/(3*(R**2-r**2))-yc)<1e-5
 assert abs((If-I)-(pi/16*(R**4-r**4)+A*(h/2)**2-(As*yc+A*h/2)**2/(As+A)))<1e-4
 assert min(B-stress,h-longitudinal,h-shear,h-tr)>0
 refs.update({tag+k:v for k,v in dict(Area=a,Stress=stress,Net=net,Arm=e,Root=tr,Along=longitudinal,Shear=shear,Metal=As,Center=yc,Rect=I,Shell=Is,Composite=If,Slide=ds,Loose=db+ds,Built=db*I/If+ds).items()})
 rows.append([tag,f'M{d} × 6',f'{stress:.1f} / {B}',f'{b} × {h}',f'{longitudinal:.0f}',f'{shear:.0f}',f'{tr:.0f}'])
 stiff.append([tag,f'{I/1e6:.1f}',f'{If/1e6:.1f}',f'{100*(If/I-1):.1f}%',f'{(db+ds)*1000:.1f}',f'{(db*I/If+ds)*1000:.1f}',f'{ds*1000:.1f}'])
 envelope.append([tag,f'{2*(R+b):.1f}',f'{2*(R+b)-480:.1f}',f'{2*b*h*L*7.85e-6:,.0f}',f'{2*R:.1f}'])
 for n in [8,10,12,16]:
  p=L/n
  mind=sqrt(4*q*p/(pi*B))+6*.9382
  spans.append([tag,n,round(p,1),round(q*p/1e6,3),round(mind,1),round(q*p/a,1)])
 src+=f"""
## {tag}

={tag}Outer = {R} mm

={tag}Modulus = {E/1000:g} 'GPa'

={tag}Limit = {S} 'MPa'

={tag}Diameter = {d} mm

={tag}Breadth = {b} mm

={tag}Depth = {h} mm

>{tag}Area = π * ({tag}Diameter - 0.9382 * Thread)^2 / 4 = %% mm2

>{tag}Stress = High / {tag}Area = %% MPa

>{tag}Net = {tag}Breadth - {tag}Diameter - Extra = %% mm

>{tag}Arm = {tag}Outer + {tag}Breadth / 2 - Width / 2 = %% mm

>{tag}Root = sqrt(6 * Line * {tag}Arm / {tag}Limit) = %% mm

>{tag}Along = sqrt(6 * Line * Pitch^2 / (8 * {tag}Net * {tag}Limit)) = %% mm

>{tag}Shear = 1.5 * sqrt(3) * Line * Pitch / (2 * {tag}Net * {tag}Limit) = %% mm

### Composite bending and shear

>{tag}Metal = π * ({tag}Outer^2 - Inside^2) / 4 = %% mm2

>{tag}Center = ({tag}Outer^3 - Inside^3) / (3 * {tag}Metal) = %% mm

>{tag}Rect = {tag}Net * {tag}Depth^3 / 12 = %% mm4

>{tag}Shell = π * ({tag}Outer^4 - Inside^4) / 16 - {tag}Metal * {tag}Center^2 = %% mm4

>{tag}Composite = {tag}Rect + {tag}Shell + ({tag}Depth / 2 - {tag}Center)^2 / (1 / {tag}Metal + 1 / ({tag}Net * {tag}Depth)) = %% mm4

>{tag}Slide = Line * Pitch^2 * 2.6 / (8 * (5 / 6) * {tag}Modulus * {tag}Net * {tag}Depth) = %% mm

>{tag}Loose = {tag}Slide + 5 * Line * Pitch^4 / (384 * {tag}Modulus * {tag}Rect) = %% mm

>{tag}Built = {tag}Slide + 5 * Line * Pitch^4 / (384 * {tag}Modulus * {tag}Composite) = %% mm
"""
(D/'source.txt').write_text(src)
(D/'refs.json').write_text(json.dumps(refs,indent=2))
print(rows,stiff,envelope,spans)

def tab(head,data):
 return '<section><table><thead><tr>'+''.join('<th>'+c+'</th>' for c in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>' for row in data)+'</tbody></table></section>'
def plot():
 out=['<svg viewBox="0 0 960 330" role="img" aria-label="End view of the trial rails and shell. The steam cover is wider than two pitches.">']
 for i,(name,R,b,h,d) in enumerate([('Feedwater',196.9,240,230,100),('Steam',226.2,260,310,110)]):
  out.append(f'<g transform="translate({245+470*i} 0)"><text y="30" text-anchor="middle" font-size="21" font-weight="bold">{name}</text><g transform="translate(0 90) scale(0.435)">')
  out.append(f'<path d="M {-R} 0 A {R} {R} 0 0 0 {R} 0 H {r} A {r} {r} 0 0 1 {-r} 0 Z" fill="#65899b"/>')
  for sign in [-1,1]:
   out.append(f'<g transform="scale({sign} 1)"><rect x="{R}" y="0" width="{b}" height="{h}" fill="#0d736f"/><rect x="{R+(b-d)/2}" y="-55" width="{d}" height="{h+100}" fill="#dba047"/><path d="M 240 -75 V 405" stroke="#8f2a1b" stroke-width="4" stroke-dasharray="16 10"/></g>')
  out.append(f'</g><text text-anchor="middle" y="299" font-size="19">{2*(R+b):.0f} mm overall</text></g>')
 return ''.join(out)+'</svg>'
html=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Strongbacks for water and steam manifolds</title>
<style>body{{font:17px/1.55 system-ui,sans-serif;color:#163447;max-width:980px;margin:36px auto;padding:0 4%}}h1,h2{{line-height:1.18}}h2{{margin-top:1.6em}}section{{overflow:auto}}table{{width:100%;font-size:.94em;font-variant-numeric:tabular-nums;border-collapse:collapse}}td,th{{text-align:right;padding:.6em;border-bottom:1px solid #c1d1d8}}td:first-child,th:first-child{{text-align:left}}th,svg{{background:#edf4f6}}svg{{width:100%;fill:#163447;display:block}}header,a{{color:#086c69}}header{{letter-spacing:.09em;font-weight:700;font-size:.85em}}aside{{padding:.85em 1.2em;background:#fff3df;border-left:4px solid #dba047}}figure{{margin:1em 0}}figcaption{{color:#435e6e;font-size:.9em}}@media print{{body{{font-size:10pt}}table,figure{{break-inside:avoid}}}}</style>
<header>STEAM GENERATOR &nbsp; / &nbsp; LOCAL STUDY &nbsp; / &nbsp; 31 DEC 2026</header>
<h1>Can the manifold shell help spread the stud loads?</h1>
<aside><b>It helps along the row. The projecting flange still governs.</b> Direct tension needs much larger studs than the V-clamp. The first layout occupies about twice the available width. Do not carry this arrangement into the current module.</aside>
<p><a href="worksheet.html">Read the worksheet</a> · <a href="Manifold%20strongbacks%20-%20Hurmet.md">Edit in Hurmet</a> · <a href="estimate.py">Python comparison</a> · <a href="../secondary-cover-fit/section.png">Existing section</a> · <a href="../secondary-v-clamp/index.html">V-clamp</a></p>
<h2>Layout for one full cover</h2>
<p>Assume a solid, rectangular strongback on each side, integral with a thickened shell transition. Studs run vertically into an enlarged fixed tube sheet. Each long side has ten studs at {s:.1f} mm pitch. Reserve two more per short end at 162.5 mm nominal pitch, giving <b>24 per cover or 96 per five-section module</b>. End and corner placement requires separate work. Widths include two rails. Depth is measured down from the sealing plane.</p>
{tab(['Service','Trial stud','Stress / trial limit, MPa','Rail width × depth, mm','Along-row bending depth, mm','Shear depth, mm','Across-flange depth, mm'],rows)}
<figure>{plot()}<figcaption>End view at a stud. Gray represents existing shell metal, green the added rail envelope and gold the stud. Dashed lines mark the 480 mm allocation. The solid transition filling the gap between the curved wall and rail, nuts, end bars and tube sheet are omitted. A connection only along the tangent would not provide integral action.</figcaption></figure>
{tab(['Service','Trial width, mm','Excess over pitch, mm','Two gross rails, kg','Old shell width, mm'],envelope)}
<p>Gross mass uses 7,850 kg/m³, before holes, root fill, end details or added tube sheet. At the current center spacing the entire space between adjacent bare shells is only 86.2 mm on water and 27.6 mm on steam. Even two bare stud shanks exceed the respective gaps. The <a href="../secondary-cover-fit/full-cover.md">extraction constraints</a> remain.</p>
<h2>Shell stiffness and local movement</h2>
{tab(['Service','Rail I, 10⁶ mm⁴','Integral I, 10⁶ mm⁴','Gain in EI','Rail alone, µm','Integral, µm','Shear part, µm'],stiff)}
<p>Each edge gets a quarter annulus, inside radius 152.5 mm and wall thickness 44.4 mm for water or 73.7 mm for steam. Compare zero and full shell participation in longitudinal bending using a shared centroid and parallel-axis terms. The latter assumes perfect transfer and an undistorted shell, with the same modulus as the rail. The real section may distort. No stiffness is credited to the root fill, fittings or end closures.</p>
<p>The span comparison uses a simply supported strip with uniform load, 5qs⁴/(384EI) plus qs²/(8κGA), κ = 5/6, ν = 0.30. The shear term uses only net rail metal in both cases. Trial moduli are 178 and 155 GPa. These deep beams have little free span. Local bearing, three-dimensional load spreading and the response of the perforated tube sheet need a contact model. These displacements do not predict seal opening.</p>
<p>Across the flange, screen a continuous root strip for the moment from the seal line to the centered stud, with offsets of 154.4 and 193.7 mm. Its depth scale is √(6qe/S). Along the rail, subtract a stud hole 10 mm larger than nominal throughout the span. Compare bending and rectangular shear separately. The trial depths round the largest individual result up to 10 mm. The checks exclude combined stress, pressure membrane stress, curved root flexibility and stress concentrations. No separate I-section or loose bearing rail has been qualified.</p>
<h2>Stud pitch sensitivity</h2>
{tab(['Service','Studs per long side','Pitch, mm','High force, MN','Diameter at benchmark, mm','Stress at trial diameter, MPa'],spans)}
<p>The 30 MPa gauge comparison uses a 325 × 2,234 mm trial seal line, 10 mm beyond the opening. Each edge carries 4,875 N/mm plus a 364 N/mm residual seal allowance borrowed from the salt study. Applying ±10% scatter gives a high comparison load of {q:,.0f} N/mm, or {q*s/1e6:.3f} MN per interior stud. The assumed bolt share treats the closing load as fully retained with no additional service increment. The short ends have a separate hardware allowance at the same line load. Do not add the end reactions to the long-edge thrust for equilibrium. The comparison is not a tightening specification.</p>
<p>The 6 mm thread pitch is a study choice. Diameter is a continuous estimate from tensile area, before nut spacing, wrench access, tapped thread engagement or prying. A 20% increase in stud force would take the comparison stresses to {1.2*refs['WaterStress']:.0f} and {1.2*refs['SteamStress']:.0f} MPa, exceeding both benchmarks. At 325 °C and 600 °C, hot strength, differential thermal expansion and relaxation need separate verification. No code rating is implied.</p>
<h2>Basis and verification</h2>
<p><a href="../../Twin%20semicircular%20manifolds%20-%20Hurmet.md">Twin manifold assumptions</a> supply the 120 and 80 MPa metal comparisons. Bolt benchmarks of 220 and 200 MPa follow the V-clamp study using <a href="https://www.osti.gov/servlets/purl/4081838#page=22">historical Alloy 718 data, Table 9</a>. See <a href="https://help.solidworks.com/2015/english/SolidWorks/cworks/r_Tensile_Stress_Area_Bolt.htm">metric stress area</a> and <a href="https://www.sciencedirect.com/science/article/abs/pii/S0308016107000166">gasket contact analysis</a>. The local Python study checks the shell centroid by numerical integration and checks the composite inertia about a second reference axis. Hurmet independently evaluates 35 results.</p></html>"""
(D/'index.html').write_text(html)
import re,urllib.parse
for link in re.findall('href="([^"]+)"',html):
 if link != "worksheet.html" and not link.startswith("https:"):assert (D/urllib.parse.unquote(link)).is_file(),link
