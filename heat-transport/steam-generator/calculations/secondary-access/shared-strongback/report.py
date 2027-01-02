import json,math
from pathlib import Path
water,steam=json.loads(Path('data.json').read_text())
ink='#18354b'
def sketch(row):
 g=row
 a=g['a']
 w=g['w']
 h=g['h']
 d=g['depth']
 B=g['B']
 T=g['T']
 r=g['r']
 R=g['R']
 c=g['c']
 y=h+d
 A=g['af']
 H=g['hole']/2
 D=g['d']/2
 elements=[]
 def box(x,z,b,t,color):
  elements.append(f'<rect x="{x}" y="{z}" width="{b}" height="{t}" fill="{color}"/>')
 def text(x,z,content,color=ink):
  elements.append(f'<text x="{x}" y="{z}" font-size="34" fill="{color}" text-anchor="middle">{content}</text>')
 box(-a-w/2,-T,2*a+w,T,'#b5ccd7')
 text(0,-T-43,g['tag']+'  ·  '+str(round(w+2*a,1))+' mm across both covers')
 for side in [-1,1]:
  u=side*a
  elements.append(f'<path d="M{u-R},0 A{R},{R} 0 0 0 {u+R},0 H{u+r} A{r},{r} 0 0 1 {u-r},0 Z" fill="#34566c"/>')
  box(min(side*c,u-side*r),0,g['x']-r,h,'#548a94')
  box(min(u+side*r,u+side*w/2),0,w/2-r,g['grip'],'#548a94')
  for pos in [u-162.5,u+162.5]:box(pos-8,-6,16,12,'#bd3926')
  rail=u+side*(R+g['od']/2+15)
  box(rail-g['od']/2,-110,g['od'],g['grip']+.8*g['od']+122,'#cc8926')
  box(rail-g['flat']/2,g['grip'],g['flat'],g['od']*.8,'#9d661e')
  box(min(side*H,side*B/2),h,B/2-H,d,'#087168')
 box(-D,-150,2*D,y+150+.8*g['d']+12,'#cc8926')
 box(-A/2,y,A,.8*g['d'],'#9d661e')
 text(-435,h+d*.67,'Shared beam')
 elements.append(f'<path d="M-306,{h+d*.67-9} H{-B/2+20}" stroke="{ink}" stroke-width="4"/>')
 text(435,y+59,'M'+str(g['d'])+' stud')
 elements.append(f'<path d="M301,{y+49} H{A/2-12}" stroke="{ink}" stroke-width="4"/>')
 return '<svg viewBox="-850 -420 1700 1320" role="img" aria-label="Cross section of '+g['tag']+' manifold pair">'+''.join(elements)+'</svg>'
page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Shared center strongback | Manifold study</title>
<style>body{max-width:1080px;margin:36px auto;padding:0 4%;color:#18354b;font:17px/1.5 system-ui,sans-serif}header{font-size:.8em;letter-spacing:.11em;font-weight:700}header,a{color:#086c69}h1,h2{line-height:1.17}h2{margin-top:1.6em}section{overflow:auto}table{width:100%;border-collapse:collapse;font-size:.94em;font-variant-numeric:tabular-nums}td,th{text-align:right;padding:.58em;border-bottom:1px solid #c1d1d8}th:first-child,td:first-child{text-align:left}th,figure{background:#edf4f6}figure{margin:1.2em 0;display:flex;flex-wrap:wrap;padding:1.2em .6em .8em}svg{display:block;width:50%}figcaption{font-size:.88em;padding:0 1em}aside{background:#fff1da;border-left:4px solid #da9729;padding:1em} @media(max-width:740px){svg{width:100%}}@media print{body{font-size:10pt}figure,table{break-inside:avoid}}</style>
<body><header>STEAM GENERATOR &nbsp; / &nbsp; FIVE-SECTION MODULE &nbsp; / &nbsp; LOCAL STUDY</header>
<h1>Sharing the center strongback saves little width and adds weight</h1>
<p>Two adjacent covers share a longitudinal beam under their inner shoulders. Studs anchored in the fixed tube sheet pull the beam up against both shoulders. Each cover keeps its own seal and outer rail. The feedwater and steam pairs remain separate.</p>
<p><a href="worksheet.html">Read the Hurmet worksheet</a> · <a href="Shared%20strongback%20-%20Hurmet.md">Edit in Hurmet</a> · <a href="estimate.py">Calculation</a> · <a href="../manifold-shoulders/index.html">Four-rail comparison</a> · <a href="../secondary-cover-fit/section.png">Existing support section</a></p>
<aside><strong>Keep the independent shoulders as the lighter full-cover concept.</strong> Across all four covers, sharing saves 26 studs but adds an estimated 2.81 tonnes before local tube-sheet thickening. Even the lighter beam sensitivity adds about 1.53 tonnes. Neither concept fits the current frame.</aside>
<h2>Width and stud arrangement</h2>
<section><table><tr><th>Pair</th><th>Four rails<br>mm</th><th>Shared<br>mm</th><th>Saved<br>mm</th><th>New centers<br>mm</th><th>Beam width × depth<br>mm</th><th>Center studs</th></tr>
<tr><td>Water</td><td>1,448</td><td>1,388</td><td>60 (4.1%)</td><td>664</td><td>330 × 300</td><td>7 × M160×6</td></tr>
<tr><td>Steam</td><td>1,625</td><td>1,575</td><td>50 (3.1%)</td><td>762</td><td>400 × 480</td><td>7 × M170×6</td></tr></table></section>
<figure>"""+sketch(water)+sketch(steam)+"""<figcaption>End views through the center studs at the same scale. Outer fasteners are projected onto this section. Green marks the shared beam, blue the two cover shoulders, gold the fasteners and red the two seals per section. The fixed sheet is shown at its baseline thickness. The nut bearing footprints, tubes, branches and supporting structure are omitted.</figcaption></figure>
<p>Each beam is 2,234 mm long. Its clearance hole is 10 mm larger than the stud. Leave 10 mm from the hole to each shoulder, center the bearing strip 10 mm beyond the shell radius and extend the beam 10 mm past each contact. Water and steam contact widths are 60 and 90 mm. Shoulder depths of 140 and 210 mm cover the estimated root bending and shear. The pair width equals the new center spacing plus the width of one previous cover. The original two independent rails touch at the comparison limit, with no installation gap.</p>
<p>Each outside row retains ten M100×6 water or M110×6 steam studs. Allow two per short end as before. This gives 35 studs per pair, down from 48. Removing the shared beam releases the inside edges of both covers, so servicing a single cover affects its neighbor.</p>
<h2>Loads and clearances</h2>
<p>The <a href="../manifold-shoulders/index.html">previous comparison</a> used 30 MPa gauge over a 325 × 2,234 mm seal projection with 364 N/mm residual compression and ±10% preload scatter. This gives 6.404 kN/mm per edge at the high end. With seven equal bays, the two inner edges together require 4.087 MN per stud at 319.1 mm pitch. The assumed equal split neglects prying and differential movement.</p>
<section><table><tr><th>Pair</th><th>Tensile area<br>mm²</th><th>Stud stress / trial limit<br>MPa</th><th>Bearing OD<br>mm</th><th>Mean contact<br>MPa</th><th>Socket to next nut<br>mm</th></tr>
<tr><td>Water</td><td>18,716</td><td>218 / 220</td><td>290</td><td>94</td><td>27</td></tr><tr><td>Steam</td><td>21,220</td><td>193 / 200</td><td>315</td><td>78</td><td>13</td></tr></table></section>
<p>The <a href="https://help.solidworks.com/2024/English/SolidWorks/cworks/r_Tensile_Stress_Area_Bolt.htm">thread stress area</a> uses 6 mm pitch. The earlier 325 and 600 °C comparisons used <a href="https://www.osti.gov/servlets/purl/4081838#page=22">historical Alloy 718 benchmarks</a>. An additional 10% center load exceeds both values. The trial sizes have little reserve. No code allowable or retained seal pressure has been established.</p>
<p>Seven stations accommodate larger tools than the old 223.4 mm pitch. Water uses <a href="https://www.adfastcomponents.com/standard/din/din-934/">230 mm flats</a> and a <a href="https://www.geniustoolsusa.com/media/catalogue/GT-19_LoRes.pdf#page=104">318 mm socket envelope</a>. Steam assumes 240 mm flats and a 336 mm socket. Gaps allow for the adjacent nut corner. A raised 315 mm bearing pad could overlap the neighboring steam socket envelope by 6 mm. Both require a tooling study.</p>
<p>The new center spacings exceed the existing 480 mm by 184 and 282 mm. From the sheet top down to the nut bottom, the stacks occupy about 782 and 1,111 mm. Both cross the 525 mm outrigger elevation at support stations. The steam stack extends 321 mm below the 790 mm base datum. These are section comparisons only. No new Blender interference test was performed.</p>
<h2>What sets the beam depth?</h2>
<section><table><tr><th>Depth required, mm</th><th>Along row<br>bending</th><th>Along row<br>shear</th><th>Across beam<br>bending</th><th>Across beam<br>shear</th><th>Selected</th></tr>
<tr><td>Water</td><td>226</td><td>277</td><td>293</td><td>297</td><td>300</td></tr><tr><td>Steam</td><td>236</td><td>302</td><td>400</td><td>477</td><td>480</td></tr></table></section>
<p>Along the row, use a simply supported span with both edge loads and the net width through the stud hole. Across the beam, take each half as a cantilever from the stud axis to the shoulder centroid. The resisting strip width is one pitch less a full hole diameter. Rectangular section stresses are 6M/(bt²) and 1.5V/(bt), checked separately against 120 or 80 MPa in bending and that value divided by √3 in shear. The removable beam receives no stiffness credit from the shells. This deliberately simple model omits three-dimensional load spreading under the nut.</p>
<h2>Comparable mass per pair</h2>
<section><table><tr><th>Component, kg</th><th>Water<br>previous</th><th>Water<br>shared</th><th>Steam<br>previous</th><th>Steam<br>shared</th></tr>"""
for label,func in [('Two curved shells',lambda z:(z['shell'],z['shell'])),('Full-width sheet',lambda z:(z['oldsheet'],z['newsheet'])),('Outside rails',lambda z:(z['t'],z['t'])),('Inner shoulders',lambda z:(z['t'],z['ml'])),('Common beam',lambda z:(0,z['m'])),('Long-side studs and nuts',lambda z:(z['before'],z['after'])),('<strong>Subtotal</strong>',lambda z:(z['old']+z['before'],z['new']+z['after'])),('Optional bridge addition',lambda z:(0,z['extra']))]:
 page+='<tr><td>'+label+'</td>'+''.join(f'<td>{v:,.0f}</td>' for v in (*func(water),*func(steam)))+'</tr>'
page+="""</table></section>
<p>Each pair uses a rectangular tube sheet extended across its footprint, 214.4 or 284.6 mm thick with 630 holes of 24.7 mm. Count the 305 mm bore half shells once, subtract overlap with the shoulders and deduct the long-side clearance holes. Steel density is 7,850 kg/m³ throughout. Stud weight includes the nominal shank across the grip, a hex nut 0.8 diameters tall and two exposed threads. Embedded stud metal replaces steel in the sheet. Short ends, nozzles, seals, bearing pad additions, supports and local reinforcement are excluded from both subtotals.</p>
<p><strong>Lighter beam case.</strong> Giving the entire pitch credit for transverse load spreading reduces beam depths to 280 and 310 mm. Including shorter studs, the pair penalties are still about 0.60 and 0.93 tonnes, respectively. This is a sensitivity check.</p>
<p><strong>Fixed bridge case.</strong> If the fixed sheet also carries the center load as a strip spanning the inner seal lines, the trial local thicknesses rise to 350 and 500 mm. A solid buildup over that width adds 0.81 and 1.65 tonnes. The total penalty then approaches 5.27 tonnes per module. Local thread engagement, sheet flexibility, substrate stress, nut seating, preload losses, creep, thermal gradients and joint rotation remain unresolved.</p>
</body></html>"""
Path('index.html').write_text(page)
