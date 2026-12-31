"""Concept comparison, one steam or water manifold. N, mm, MPa."""
from pathlib import Path
from math import pi,tan,radians,sqrt,ceil
import json
D=Path(__file__).resolve().parent
p,W,L,seal,mu,scatter,coverage,A,h=30,325,2234,364.2638173127,.10,.10,.95,817,40
t=tan(radians(5))
def wedge(f): return (t+f)/(1-f*t)
q=p*W/2+seal
high=q*(1+scatter)/(1-scatter)
nom=q*wedge(mu)/(1-scatter)
refs=dict(Taper=t,Ratio=wedge(mu),Opening=p*W*L/1e6,Edge=q,Upper=high,Pull=nom,JawLine=high/coverage)
src="""---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
saveDate: 2026-12-31
---------------

# V-clamp comparison for one full manifold

=format = "h3"

This is a cold layout estimate. The candidate does not fit D-095. Use the report for the limits of the calculation. The 305 × 2,214 mm clear opening has a trial seal centerline 10 mm outside it. Angle is measured from the joint plane on each face.

=Pressure = 30 'MPa'

=Width = 325 mm

=Length = 2234 mm

=Angle = 5

=Friction = 0.10

=Scatter = 0.10

=Seat = 364.2638173127 N/mm

=Coverage = 0.95

=Clearance = 10 mm

=Hole = 40 mm

=Area = 817 mm2

## Long edge loads

Angle is in degrees. Ratio is the inward force per row divided by the joint closing force during sliding. Two equal bolt rows act on a symmetrical wedge.

>Taper = tan(Angle * π / 180) = %%

>Ratio = (Taper + Friction) / (1 - Friction * Taper) = %%

>Opening = Pressure * Width * Length = %% MN

>Edge = Pressure * Width / 2 + Seat = %% N/mm

>Upper = Edge * (1 + Scatter) / (1 - Scatter) = %% N/mm

>Pull = Edge * Ratio / (1 - Scatter) = %% N/mm

>JawLine = Upper / Coverage = %% N/mm

## Trial sections

The web expression combines axial stress and bending at a rectangular net section. Jaw bending and peak transverse shear are screened separately. The short ends use the same trial loading per length to reserve space for end clamps. This is not an end plate calculation.
"""
def table(head,rows):
 return '<table><thead><tr>'+''.join('<th>'+s+'</th>' for s in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(s)+'</td>' for s in row)+'</tr>' for row in rows)+'</tbody></table>'
results=[]; sens=[];dims=[]
for tag,S,B,b,n,outer in [('Water',120,220,60,16,393.8),('Steam',80,200,90,18,452.4)]:
 s=L/n; e=b/2+10; j=high/coverage
 assert n>=ceil(nom*L*(1+scatter)/(B*A))
 jb=sqrt(6*j*e/S); js=1.5*sqrt(3)*j/S
 def back(step):
  g=high/(coverage-h/step)
  return (4*g+sqrt(16*g*g+24*S*g*e))/(2*S)
 def up(x): return 10*ceil(x/10)
 ts,te=back(s),back(W/3)
 for step in (s,W/3):
  a=back(step);assert abs(high/(coverage-h/step)*(4/a+6*e/a**2)-S)<1e-6
 count=4*(n+3)
 vals=dict(Pitch=s,Total=count,Bolt=nom*s/1000,Peak=nom*s*(1+scatter)/A,Arm=e,Bearing=j/b,Bend=jb,Shear=js,Web=ts,EndWeb=te)
 refs.update({tag+k:v for k,v in vals.items()})
 src+=f"""
### {tag}

={tag}Limit = {S} 'MPa'

={tag}Land = {b} mm

={tag}Pairs = {n}

>{tag}Pitch = Length / {tag}Pairs = %% mm

>{tag}Total = 4 * ({tag}Pairs + 3) = %%

>{tag}Bolt = Pull * {tag}Pitch = %% kN

>{tag}Peak = (1 + Scatter) * Pull * {tag}Pitch / Area = %% MPa

>{tag}Arm = Clearance + {tag}Land / 2 = %% mm

>{tag}Bearing = JawLine / {tag}Land = %% MPa

>{tag}Bend = sqrt(6 * JawLine * {tag}Arm / {tag}Limit) = %% mm

>{tag}Shear = 1.5 * sqrt(3) * JawLine / {tag}Limit = %% mm
"""
 for name,step in [('Web',tag+'Pitch'),('EndWeb','(Width / 3)')]:
  K=tag+name+'Scale'
  src+=f"""
>{K} = Upper / ((Coverage - Hole / {step}) * {tag}Limit) = %% mm

>{tag}{name} = 2 * {K} + sqrt(4 * {K}^2 + 6 * {K} * {tag}Arm) = %% mm
"""
 results.append([tag,n,3,count,f'{s:.1f}',f'{nom*s/1000:.1f}',f'{vals["Peak"]:.0f}',B])
 dims.append([tag,b,up(max(jb,js)),up(ts),up(te),up(ts)+b+10,f'{outer+2*up(ts):.0f}'])
 for f in (0,.05,.10,.15,.20):
  a=nom*s*wedge(f)/wedge(mu)
  sens.append([tag,f'{f:.2f}',f'{1/(2*wedge(f)):.2f}',f'{a/1000:.1f}',f'{a*(1+scatter)/A:.0f}',f'{100*wedge(mu)/wedge(f):.0f}%'])
(D/'source.txt').write_text(src)
(D/'refs.json').write_text(json.dumps(refs,indent=2))
print(results,dims,sens[2:4],sens[7:9])

# Deliberately favorable gross-section thought experiment.
ideal=4*(p*305/2)/240
assert abs(ideal-76.25)<1e-6 and 2*ideal>86.2
assert abs(q*wedge(mu)*2 * (1/(2*wedge(mu)))-q)<1e-6
assert abs(2*(16*2+3*2)*2+2*(18*2+3*2)*2-320)<1e-6
page=f"""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>5° manifold clamps · Feasibility comparison</title>
<style>body{{font:17px/1.55 -apple-system,system-ui,sans-serif;color:#193448;margin:2.2em auto;max-width:960px;padding:0 4%}}h1,h2{{line-height:1.18}}h2{{margin-top:1.6em}}a{{color:#056867}}b{{color:#15384d}}header{{letter-spacing:.1em;color:#146563;font-size:.82em;font-weight:bold}}section{{overflow:auto}}table{{width:100%;font-size:.92em;border-collapse:collapse;font-variant-numeric:tabular-nums}}td,th{{text-align:right;padding:.58em .8em;border-bottom:1px solid #cadadc}}td:first-child,th:first-child{{text-align:left}}th{{background:#eaf2f5}}aside{{background:#fff3df;border-left:4px solid #c08133;padding:1em}}img{{width:100%}}@media print{{body{{font-size:11pt}}table,img{{break-inside:avoid}}}}</style>
<header>STEAM GENERATOR &nbsp; / &nbsp; LOCAL DESIGN STUDY &nbsp; / &nbsp; 31 DEC 2026</header>
<h1>Can a 5° V-clamp fit the water and steam manifolds?</h1>
<aside><b>The present module has too little space.</b> The taper reduces the force needed to pull the jaws inward. Each jaw still transmits the full closing force on its side. Even an optimistic estimate for two opposing clamp backs takes 153 mm, against 86.2 mm between feedwater shells and 27.6 mm between steam shells.</aside>
<p><a href="worksheet.html">Read the calculation</a> &nbsp; · &nbsp; <a href="V-clamp%20comparison%20-%20Hurmet.md">Editable Hurmet</a> &nbsp; · &nbsp; <a href="../secondary-cover-fit/section.png">Existing support section</a> &nbsp; · &nbsp; <a href="estimate.py">Python source</a></p>
<img src="../secondary-cover-fit/clamps/rows.png" alt="Three alternatives for bolt engagement. This comparison uses the two rows at right.">
<h2>One cover, two rows of horizontal draw bolts</h2>
<p>For each short segment, one row threads into the tube sheet and the other into the cover. Each station has two aligned bolts. Counts below include both long sides and both short ends. Jacking screws are excluded. All rows use M36 × 4 as a comparison, with 817 mm² tensile area. The 325 °C water and 600 °C steam temperatures and 30 MPa gauge pressure come from the <a href="../../Twin%20semicircular%20manifolds%20-%20Hurmet.md">earlier manifold comparison</a>.</p>
<section>{table(['Service','Pairs per long side','Pairs per end','Bolts per cover','Side pitch mm','Nominal kN/bolt','High MPa','Trial limit MPa'],results)}</section>
<p>Two covers per service give <b>320 draw bolts per module</b>. The counts reserve three pairs across each end using the long-edge load per length as a placeholder. One possible grouping is two pairs per long-side segment and one group per short end, or 18 water and 20 steam segments per cover. Projected segment lengths at 95% coverage are 265 and 236 mm respectively, and 309 mm across an end. Actual corner geometry, fastener withdrawal and interference between end and side clamps are unresolved.</p>
<h2>Why the clamp is so large</h2>
<p>The clear opening gives 20.26 MN of pressure thrust. A trial seal centerline 10 mm outside the opening raises the projected load to {p*W*L/1e6:.2f} MN. For a middle strip the required closing force per edge is 30 × 325 / 2 + 364 = {q:,.0f} N/mm. The residual seal compression is an illustrative allowance based on the <a href="../../modular-generator/upper-covers/README.md">upper salt cover study</a>. No steam or water seal has been selected. The strip assigns pressure to the long edges. End hardware is a separate layout allowance.</p>
<section>{table(['Service','Contact width mm','Jaw thickness mm','Back at side mm','Back at end mm','Side depth mm','Min. outside width mm'],dims)}</section>
<p>Numbers rounded up to 10 mm. The back is the solid spine joining the jaws, measured radially. Side depth adds contact width and 10 mm of throat clearance. The outside width counts only the present shell and two backs, excluding the clearance, shoulder extension, heads and tools. Jaw thickness applies to each jaw. The overall height also needs the vertical space between shoulders, which is unresolved.</p>
<p>Take a unit strip of clamp. The bearing and jaw checks use the high closing force divided by 95% coverage. Jaw thickness is the greater of the rectangular cantilever bending and transverse shear comparisons, using a shear benchmark of S/√3. For a back of thickness t with the resultant e beyond its inside face, the eccentric tension estimate is <b>σ = g/t + 6g(t/2 + e)/t²</b>. Here e is half the contact width plus 10 mm. The net line load g divides the high closing load by 0.95 − 40 mm/pitch for one bolt clearance hole per row at that section. We used the project shell stress assumptions of 120 and 80 MPa for comparison. This first-order beam model omits curved-beam effects, stress concentrations, horizontal reaction moments and three-dimensional load spreading.</p>
<p><b>Optimistic check.</b> With no holes, no contact offset beyond the inside face, no seal allowance or scatter, continuous coverage and a hypothetical 240 MPa clamp benchmark, t = 4 × 4,575 / 240 = {ideal:.2f} mm per back. Two backs still exceed either gap. This compares this external clamp shape only.</p>
<h2>How friction changes the result</h2>
<p>During inward sliding each row must supply a fraction tan(5° + atan μ) of the closing force. The high and low preload cases use ±10% at a fixed friction coefficient. The table varies friction separately. The last column holds the nominal pull constant and shows closing force relative to the nominal μ = 0.10 case.</p>
<section>{table(['Service','Friction','Advantage','Pull needed kN/bolt','High MPa','Closure at fixed pull'],sens)}</section>
<p>The feedwater and steam bolt benchmarks of 220 and 200 MPa are rounded study values informed by <a href="https://www.osti.gov/servlets/purl/4081838#page=22">historical Alloy 718 data, Table 9</a>. They are not current code allowables. See <a href="https://www.krea.tr/marketing/insights/technical/metric-thread-dimensions/">metric stress areas</a> and <a href="https://journals.sagepub.com/doi/10.1243/095440604322900381">experimental V-clamp research</a>.</p>
<aside>The estimate screens assembly effort and nominal metal sections only. It provides no installation preload or pressure rating. Retained seal load, thread pullout, hot relaxation, pressure cycling, thermal displacement, removal screws, mechanical retention and service clearances remain unverified. The baseline and installed models are unchanged.</aside></html>"""
(D/'index.html').write_text(page)
import re,urllib.parse
for path in re.findall('(?:href|src)="([^"]+)"',page):
 if path != "worksheet.html" and not path.startswith("https:"):assert (D/urllib.parse.unquote(path)).is_file(),path
