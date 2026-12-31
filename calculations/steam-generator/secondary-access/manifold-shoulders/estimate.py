"""Local study of the two longitudinal rails of one cover. N, MPa, mm."""
from pathlib import Path
from math import sqrt,pi,ceil,acos
from scipy.integrate import quad
import json
D=Path(__file__).resolve().parent
prev=D.parent/'manifold-strongbacks'
old=json.loads((prev/'refs.json').read_text())
fit=json.loads((D/'fit.json').read_text())
assert len(fit)==4
r,L,s,q,rho=152.5,2234,old['Pitch'],old['Line'],7.85e-6
assert abs(q-(30*325/2+364.2638173127)*1.1/.9)<1e-7
refs={k:old[k] for k in ('Opening','Pitch','High','Line','EndLoad')}
src=(prev/'source.txt').read_text().split('All dimensions below')[0].replace('Studs and integral strongbacks','Shoulders under the manifold studs').replace('The end rows have a separate layout allowance.','Mass includes the two long sides of one cover. The end rows are excluded.')
src+="""
=Gap = 10 mm

=Rim = 10 mm

=Density = 7850 kg/m3

Depth is a selected trial rounded to the next 10 mm. Check it against all three depth estimates after editing. The shell overlap is calculated from a circular segment measured outboard of the bore tangent.
"""
rows=[];masses=[];sweep=[];sections=[];props=[]
for tag,R,d,b0,h0,S,pad,af,tool,E,h in [('Water',196.9,100,240,230,120,180,145,205,178000,200),('Steam',226.2,110,260,310,80,200,155,215,155000,260)]:
 hole=d+10
 H=sqrt(R*R-r*r)
 seg=(R*R*acos(r/R)-r*H)/2
 assert abs(seg-quad(lambda y:sqrt(R*R-y*y)-r,0,H)[0])<1e-6
 x0=R+b0/2;edge=pad/2+10
 def mass(b,h):return 2*L*rho*((b-pi*hole**2/4/s)*h-seg)
 def trial(gap):
  x=R+hole/2+gap;outer=x+edge; b=outer-r; e=x-162.5
  net=b-hole
  root=sqrt(6*q*e/S)
  shear=(1.5*sqrt(3)*q*s/2/S+seg)/net
  along=sqrt(6*q*s*s/(8*S*net))
  t=10*ceil(max(root,shear,along)/10)
  assert t>H and net*t>seg
  return x,outer,b,e,net,root,shear,along,t,mass(b,t)
 for g in (0,5,10,15,20,30):
  xx,X,bb,ee,nn,tr,ts,tb,hh,m=trial(g)
  sweep.append([tag,g,round(xx,1),round(2*X,1),hh,round(m)])
 x,X,b,e,net,root,shear,along,t,m=trial(10)
 assert t==h and abs(x0-162.5-old[tag+'Arm'])<1e-6
 initial=mass(R+b0-r,h0)
 bearing=q*s/(pi*(pad**2-hole**2)/4)
 assert bearing<S and x-tool/2>sqrt(max(0,R*R-h*h)) and s>tool/2+af/sqrt(3)
 rows.append([tag,round(x0,1),round(x,1),round(x0-x,1),round(X-R,1),round(2*X,1),round(2*(R+b0),1)])
 masses.append([tag,round(initial),round(m),round(initial-m),f'{(1-m/initial)*100:.1f}%',round(2*b0*h0*L*rho)])
 sections.append([tag,round(b,1),round(root,1),round(shear,1),round(along,1),h,round(bearing,1)])
 # geometric union: net solid rectangle outside bore tangent and inboard sliver of shell
 netarea=net*h
 extra=lambda y:max(0,min(r,sqrt(max(0,R*R-y*y)))-sqrt(max(0,r*r-y*y)))
 def moment(k):return net*h**(k+1)/(k+1)+quad(lambda y:extra(y)*y**k,0,R,points=[r,H])[0]
 aa=moment(0); yc=moment(1)/aa; I=moment(2)-aa*yc**2
 assert abs(aa-(netarea+pi*(R*R-r*r)/4-seg))<1e-4
 def delta(I):return 5*q*s**4/(384*E*I)+q*s*s*2.6/(8*E*(5/6)*(netarea-seg))
 props.append([tag,round(I/1e6,1),round(delta(net*h**3/12)*1000,1),round(delta(I)*1000,1),round(old[tag+'Built']*1000,1),round(s-tool/2-af/sqrt(3),1)])
 vals=dict(Hole=hole,Axis=x,Move=x0-x,Arm=e,Breadth=b,Overall=2*X,Segment=seg,Root=root,Shear=shear,Along=along,Seat=bearing,Before=initial,After=m,Less=initial-m)
 refs.update({tag+k:v for k,v in vals.items()})
 src+=f"""
## {tag}

={tag}Radius = {R} mm

={tag}Diameter = {d} mm

={tag}Pad = {pad} mm

={tag}PriorWidth = {b0} mm

={tag}PriorDepth = {h0} mm

={tag}Depth = {h} mm

={tag}Limit = {S} 'MPa'

>{tag}Hole = {tag}Diameter + Extra = %% mm

>{tag}Axis = {tag}Radius + Gap + {tag}Hole / 2 = %% mm

>{tag}Move = {tag}Radius + {tag}PriorWidth / 2 - {tag}Axis = %% mm

>{tag}Arm = {tag}Axis - Width / 2 = %% mm

>{tag}Breadth = {tag}Axis + {tag}Pad / 2 + Rim - Inside = %% mm

>{tag}Overall = 2 * (Inside + {tag}Breadth) = %% mm

>{tag}Segment = ({tag}Radius^2 * acos(Inside / {tag}Radius) - Inside * sqrt({tag}Radius^2 - Inside^2)) / 2 = %% mm2

>{tag}Root = sqrt(6 * Line * {tag}Arm / {tag}Limit) = %% mm

>{tag}Shear = (1.5 * sqrt(3) * High / (2 * {tag}Limit) + {tag}Segment) / ({tag}Breadth - {tag}Hole) = %% mm

>{tag}Along = sqrt(6 * Line * Pitch^2 / (8 * ({tag}Breadth - {tag}Hole) * {tag}Limit)) = %% mm

>{tag}Seat = 4 * High / (π * ({tag}Pad^2 - {tag}Hole^2)) = %% MPa

>{tag}Before = 2 * Length * Density * (({tag}Radius + {tag}PriorWidth - Inside - π * {tag}Hole^2 / (4 * Pitch)) * {tag}PriorDepth - {tag}Segment) = %% kg

>{tag}After = 2 * Length * Density * (({tag}Breadth - π * {tag}Hole^2 / (4 * Pitch)) * {tag}Depth - {tag}Segment) = %% kg

>{tag}Less = {tag}Before - {tag}After = %% kg
"""
(D/'source.txt').write_text(src)
(D/'refs.json').write_text(json.dumps(refs,indent=2))
print(rows,masses,sections,props)

def table(head,data):
 return '<section><table><thead><tr>'+''.join('<th>'+c+'</th>' for c in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>' for row in data)+'</tbody></table></section>'
def section():
 out=['<svg viewBox="0 0 1100 478" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Comparison of water and steam shoulders at the stud row"><rect width="1100" height="478" fill="#f1f6fa"/>']
 for i,(name,R,d,b0,h0,pad,af,tool,h,nh) in enumerate([('Feedwater',196.9,100,240,230,180,145,205,200,80),('Steam',226.2,110,260,310,200,155,215,260,88)]):
  x=R+(d+10)/2+10;X=x+pad/2+10
  out.append(f'<g transform="translate({275+550*i} 0)" text-anchor="middle" font-family="Arial" fill="#153347"><text y="38" font-size="24" font-weight="bold">{name}</text><text y="68" font-size="19">Stud moves inward by {R+b0/2-x:.0f} mm</text><g transform="translate(0 145) scale(0.52)">')
  for sign in (1,-1):
   out.append(f'<g transform="scale({sign} 1)"><rect x="{r}" y="0" width="{X-r}" height="{h}" fill="#147675"/><path d="M {r} 0 L {R} 0 A {R} {R} 0 0 1 0 {R} L 0 {r} A {r} {r} 0 0 0 {r} 0" fill="#94afc3"/><rect x="{x-(d+10)/2}" width="{d+10}" height="{h}" fill="white"/><rect x="{x-d/2}" y="-45" width="{d}" height="{h+nh+90}" fill="#bd7a26"/><rect x="{x-pad/2}" y="{h}" width="{pad}" height="15" fill="#4c6072"/><rect x="{x-af/2}" y="{h+15}" width="{af}" height="{nh}" fill="#334758"/><path d="M {r} 0 H {R+b0} V {h0} H {r}" fill="none" stroke="#965122" stroke-width="4" stroke-dasharray="11 7"/><path d="M {R+b0/2} -44 V 0" stroke="#965122" stroke-width="4" stroke-dasharray="8 5"/></g>')
  out.append(f'</g><text y="401" font-size="20" font-weight="bold">{2*X:.0f} mm overall • {h} mm deep</text></g>')
 for x,c,t in [(76,'#94afc3','Shell'),(236,'#147675','Added shoulder'),(475,'#bd7a26','Stud'),(603,'#334758','Nut and pad'),(801,'#965122','Prior outline (dashed)')]:
  out.append(f'<rect x="{x}" y="431" width="22" height="22" fill="{c}"/><text x="{x+32}" y="449" font-family="Arial" font-size="19" fill="#153347">{t}</text>')
 return ''.join(out)+'</svg>'
(D/'shoulders.svg').write_text(section())
for name,v in fit.items():
 assert sum('Frame' in clashes for side in v.values() for clashes in side['socket'].values())==20
 for item,n in [('nut',2 if name.startswith('Steam') else 0),('socket',2)]:
  assert sum(name+' | integral vertical tee' in c for side in v.values() for c in side[item].values())==n
html=f"""<!DOCTYPE html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Shouldered strongbacks</title>
<style>body{{font:17px/1.5 system-ui,sans-serif;max-width:1000px;margin:36px auto;padding:0 4%;color:#153347}}header,a{{color:#086763}}header{{font-size:.82em;font-weight:bold;letter-spacing:.09em}}h1,h2{{line-height:1.2}}h2{{margin-top:1.5em}}aside{{background:#fff2dc;border-left:4px solid #cd8826;padding:1em}}section{{overflow:auto}}table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;text-align:right}}td,th{{padding:.6em;border-bottom:1px solid #cbdbe3}}th{{font-size:.9em;background:#edf4f7}}th:first-child,td:first-child{{text-align:left}}figure{{margin:1em 0}}figcaption{{font-size:.89em}}@media print{{body{{font-size:10pt}}section,figure{{break-inside:avoid}}}}</style>
<header>FIVE-SECTION MODULE &nbsp; / &nbsp; LOCAL FEASIBILITY STUDY &nbsp; / &nbsp; 31 DEC 2026</header>
<h1>Moving the studs toward the manifold shell</h1>
<aside><b>About 4.01 tonnes less rail steel per module.</b> A continuous shoulder can carry the nut farther inboard. The four rails on each service still need more room than the current frame provides. The approved design is unchanged.</aside>
<p><a href="worksheet.html">Read calculations</a> · <a href="Shouldered%20strongbacks%20-%20Hurmet.md">Hurmet file</a> · <a href="../manifold-strongbacks/index.html">Earlier design</a> · <a href="fit.json">Blender intersections</a> · <a href="estimate.py">Python</a></p>
<figure>{section()}<figcaption>Section at a stud station, to common scale. Bearing pad thickness and stud projection are illustrative. The drawing omits end restraints, tube sheet and branch fittings. A dashed tick above each old rail marks the previous stud axis.</figcaption></figure>
<h2>How close can it go?</h2>
<p>Measure from the manifold centerline. A 110 or 120 mm clearance hole can just touch the 196.9 or 226.2 mm outside radius at a stud axis of 251.9 or 286.2 mm. This is the geometric limit for leaving the existing wall untouched. Add 10 mm of metal at the closest point for this trial. The hole edge distance is provisional. The shoulder extends beneath the stud to a flat seat with a 10 mm outside margin.</p>
{table(['Service','Old axis mm','Trial axis mm','Inward mm','Projection past shell mm','New width mm','Old width mm'],rows)}
<p>Keep M100 × 6 water and M110 × 6 steam, 223.4 mm pitch, ten studs along each side. Two studs per short end remain a layout allowance. No new work on the ends is implied. The projected pressure area and 1.431 MN high stud force from the previous 30 MPa comparison are unchanged. The transverse lever arms fall to 99.4 and 133.7 mm.</p>
<h2>Depth and bearing</h2>
{table(['Service','Width from bore tangent mm','Transverse bending mm','Shear mm','Longitudinal bending mm','Trial depth mm','Pad mean MPa'],sections)}
<p>The shoulder occupies the region from the bore tangent to the outside edge, less the curved shell already there. The root, shear and bending columns estimate the minimum depths for three individual checks. Round the largest up to 10 mm. The shear screen conservatively excludes all curved shell metal. The 180 and 200 mm bearing circles assume load spreading over an annulus around the clearance hole. Pad thickness, local indentation, bending, fillets, fatigue, creep, stress concentrations, tapping depth and sealing remain open. These are cold dimensions, not a pressure rating.</p>
<h2>Added metal per manifold</h2>
{table(['Service','Old matched kg','New matched kg','Saved kg','Reduction','Old gross kg'],masses)}
<p>The old estimate only counted rectangular rail blanks. The matched comparison fills from the bore tangent to the outer edge of both the old and new profiles, subtracts the area already in the curved shell and deducts all 20 long-side holes. Length 2,234 mm and density 7,850 kg/m³. Excludes the original shell, end rails, pads, nuts, studs, root detailing and changes to the tube sheet and frame. There are two covers per service.</p>
<h2>Movement between studs</h2>
{table(['Service','Integral I, 10⁶ mm⁴','New rail alone µm','New integral µm','Earlier study µm','Socket to next nut mm'],props)}
<p>The composite option integrates the union of the new net rail and its quarter shell without counting the overlap twice. Both new columns use shear deformation on the added steel alone. The earlier rectangular blank study used a different root profile. The lighter rails flex more, so the seal cannot be assumed to retain its original compression. These beam displacements are not measured joint gaps.</p>
<h2>Clearance sensitivity</h2>
{table(['Service','Hole to shell mm','Axis mm','Overall mm','Depth mm','Added kg'],sweep)}
<p>The first row per service is a tangent limit only. The ranking changes in steps as depth rounds up. The lightest entry is not a verified minimum. A shorter arm can be offset by less shear area.</p>
<h2>What stops installation?</h2>
<p>Blender mesh tests on <a href="https://github.com/FastSaltSystem/fastSaltModels/tree/90db52498aded8e79af6af9212cc1f122d20e68b/baselines/sg-lower-covers-2026-12-31">the D-095 baseline</a> found frame intersections for the full cylindrical socket envelopes at all 80 long-side positions. On each cover its own outlet or inlet branch crosses two socket envelopes. Both steam covers also have two nut-envelope conflicts apiece with their own branch. The paired shells at 480 mm pitch overlap the proposed shoulders. The check excludes the original tube sheet, compares each trial independently against existing meshes, and uses a solid shoulder envelope for external clashes. The actual socket shank can be narrower. See <a href="fit.py">Blender test</a>.</p>
<p>The <a href="https://www.adfastcomponents.com/standard/din/din-934/">nut envelopes</a> use 145 and 155 mm across flats and 80 and 88 mm height. The <a href="https://yaretools.com/en/shop/impact-tools/impact-sockets/2-1-2-6-point-impact-socket-long/">catalog sockets</a> use 205 × 248 and 215 × 255 mm cylindrical envelopes starting at the shoulder face. No driver, extension, tensioner or removal path has been cleared. A tool envelope is not a tooling recommendation.</p>"""
(D/'index.html').write_text(html)
import re,urllib.parse
for x in re.findall('href="([^"]+)"',html):
 if x != "worksheet.html" and not x.startswith('https:'):assert (D/urllib.parse.unquote(x)).is_file(),x
