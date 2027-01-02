from pathlib import Path
import json,math,csv
from math import pi,sqrt,ceil,floor
z=json.loads(Path('../double-lobe/mass.json').read_text())
length=2214; gap=175; P=30; scatter=1.1/.9; groove=25.4*.2; q=350*4.44822161526/25.4
specs=[(48,5,75,94),(60,5.5,90,111),(72,6,105,129),(80,6,115,142),(90,6,130,159),(100,6,145,177),(110,6,155,189),(120,6,170,208),(125,6,180,220),(130,6,185,226),(140,6,200,243)]
def geometry(d,p,af,tool):
 hole=d+10
 ring=max(hole+10,76.2)
 mean=ring+groove
 disk=ring+2*groove+10
 seat=q*pi*mean
 credit=P*pi*mean**2/4
 area=pi*(d-.9382*p)**2/4
 step=max(disk,tool/2+af/sqrt(3))
 shift=gap-disk
 def fit(spacing,dx):
  if shift<0:return 0
  dy=max(spacing/2,sqrt(max(0,spacing**2-dx**2)))
  return floor((length-disk)/dy)+1
 straight=fit(step,0)
 zig=fit(step,shift)
 only=fit(disk,shift)
 if zig:
  pts=[((-1)**i*shift/2,(length-disk)*i/(zig-1)) for i in range(zig)]
  assert all(math.dist(u,v)>=step-1e-6 for k,u in enumerate(pts) for v in pts[k+1:])
 return dict(d=d,p=p,af=af,tool=tool,hole=hole,mean=mean,disk=disk,seat=seat,credit=credit,area=area,step=step,straight=straight,zig=zig,only=only)
rows=[]
for spec in specs:
 row=geometry(*spec)
 for i,svc in enumerate(['Water','Steam']):
  a=z[i]; f=a['center2']*a['L']; low=a['mid']*a['L']
  bolt=[220,200][i]; cap=row['area']*bolt/scatter-row['seat']
  need=ceil(f/cap); adj=ceil(f/(cap+row['credit'])); soft=ceil(low/(cap+row['credit']))
  unit=(f/adj-row['credit']+row['seat'])*scatter
  pad=sqrt(row['hole']**2+4*unit/pi/a['S'])
  row.update({svc+n:v for n,v in dict(need=need,adj=adj,soft=soft,pad=pad,unit=unit).items()})
 rows.append(row)
 print(row['d'],row['straight'],row['zig'],row['only'],[(row[s+'need'],row[s+'adj'],row[s+'soft'],round(row[s+'pad'],1)) for s in ['Water','Steam']])
 assert all(row[s+'adj']>row['zig'] for s in ['Water','Steam'])
with open('comparison.csv','w') as h:
 writer=csv.DictWriter(h,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
a=rows[-2]
src=Path('../double-lobe/source.txt').read_text().split('# Double')[0]+'''# Individually sealed center bolts

=format = "h3"

One double-lobed cover per service. Compare two load models with the physical strip left between bores. The example uses a trial M130 bolt and an external-pressure metal face seal. See the report for sizing assumptions and the full sweep. No central bolt arrangement is selected.

=Pressure = 30 'MPa'

=Field = 2214 mm

=Strip = 175 mm

=Nominal = 130 mm

=Thread = 6 mm

=Clearance = 10 mm

=Land = 5 mm

=Groove = 5.08 mm

=Scatter = 0.1

=Flats = 185 mm

=Socket = 226 mm

'''
src+=f'=Seating = {q} N/mm\n\n'
refs={}
def put(key,expr,u,val):
 global src
 src+='>'+key+' = '+expr+' = %% '+u+'\n\n'
 refs[key]=val
put('Factor','(1 + Scatter) / (1 - Scatter)','',scatter)
put('Area','π * (Nominal - 0.9382 * Thread)^2 / 4','mm2',a['area'])
put('Hole','Nominal + Clearance','mm',a['hole'])
put('Mean','Hole + 2 * Land + Groove','mm',a['mean'])
put('Footprint','Mean + Groove + 2 * Land','mm',a['disk'])
put('Traverse','Strip - Footprint','mm',gap-a['disk'])
put('Seat','π * Mean * Seating','kN',a['seat']/1e3)
put('Credit','Pressure * π * Mean^2 / 4','kN',a['credit']/1e3)
put('Step','Socket / 2 + Flats / sqrt(3)','mm',a['step'])
put('Stagger','sqrt(Step^2 - Traverse^2)','mm',sqrt(a['step']**2-(gap-a['disk'])**2))
src+='Use the smaller whole number of intervals plus one bolt. The stagger equation assumes tool clearance governs and the next bolt in the same row clears.\n\n'
put('Intervals','(Field - Footprint) / Stagger','',(length-a['disk'])/sqrt(a['step']**2-(gap-a['disk'])**2))
for i,t in enumerate(['Water','Steam']):
 src+='## '+t+'\n\nRound demand up to a whole bolt. The trial count below is the rounded result with full pressure credit.\n\n'
 f=z[i]['center2']*z[i]['L'];lo=z[i]['mid']*z[i]['L'];lim=[220,200][i]
 for k,n,u in [('Force',f/1e6,'MN'),('Lower',lo/1e6,'MN'),('Limit',lim,"'MPa'"),('Bearing',z[i]['S'],"'MPa'"),('Trial',a[t+'adj'],'')]:src+=f'={t}{k} = {n} {u}\n\n'
 cap=lim*a['area']/scatter-a['seat']
 put(t+'Capacity',t+'Limit * Area / Factor - Seat','MN',cap/1e6)
 put(t+'Gross',t+'Force / '+t+'Capacity','',f/cap)
 put(t+'Relieved',t+'Force / ('+t+'Capacity + Credit)','',f/(cap+a['credit']))
 put(t+'LowCount',t+'Lower / ('+t+'Capacity + Credit)','',lo/(cap+a['credit']))
 put(t+'BoltLoad','('+t+'Force / '+t+'Trial - Credit + Seat) * Factor','MN',a[t+'unit']/1e6)
 put(t+'Pad','sqrt(Hole^2 + 4 * '+t+'BoltLoad / (π * '+t+'Bearing))','mm',a[t+'pad'])
Path('source.txt').write_text(src)
Path('refs.json').write_text(json.dumps(refs,indent=2))

def table(header,body):
 return '<section><table><thead><tr>'+''.join(f'<th>{x}</th>' for x in header)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in line)+'</tr>' for line in body)+'</tbody></table></section>'
page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Double-lobed cover | Center bolts</title>
<style>body{max-width:1000px;margin:36px auto;padding:0 4%;color:#18354b;font:17px/1.52 system-ui,sans-serif}header{font-size:.8em;letter-spacing:.1em;font-weight:700}header,a{color:#086c69}h1,h2{line-height:1.17}h2{margin-top:1.6em}section{overflow:auto}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}td,th{text-align:right;padding:.45em;border-bottom:1px solid #c1d1d8}th:first-child,td:first-child{text-align:left}th,figure{background:#edf4f6}figure{margin:1.2em 0;padding:1em .6em}svg{display:block;width:100%}figcaption{font-size:.9em;padding:0 1em}aside{background:#fff1da;border-left:4px solid #da9729;padding:1em}tbody tr:nth-child(10){background:#fdf0dc}@media print{body{font-size:10pt}figure,table{break-inside:avoid}}</style>
<body><header>FIVE-SECTION MODULE &nbsp; / &nbsp; STEAM GENERATOR &nbsp; / &nbsp; LOCAL STUDY</header>
<h1>Individually sealed center bolts exceed the available space</h1>
<p>One feedwater cover and one steam cover each span two lobes on 480 mm centers. A central row of bolts passes through the cover into blind tapped holes in the common tube sheet. An external-pressure metal face seal surrounds each clearance hole at the joint. All counts below are additional to the 28 peripheral fasteners per cover.</p>
<p><a href="worksheet.html">Hurmet calculation</a> · <a href="Sealed%20center%20bolts%20-%20Hurmet.md">Editable worksheet</a> · <a href="comparison.csv">Full sweep</a> · <a href="check.py">Python</a> · <a href="../double-lobe/index.html">Cover and load model</a></p>
<aside><strong>M130 × 6 is the largest tested size whose face seal fits.</strong> The high reaction requires 15 water and 17 steam bolts even with full pressure relief inside every seal. Only 13 seal footprints fit. A compact socket and adjacent head need more space, leaving 10 positions before other checks.</aside>
<h2>Length needed along the center strip</h2>
<figure><svg viewBox="0 0 970 324" role="img" aria-label="M130 seal footprint and bolt row lengths compared with the available 2214 mm"><g font-size="17" fill="#18354b">"""
for i,(title,n,diam,color) in enumerate([('Available strip',1,2214,'#c4d8e1'),('Water · 15 seals',15,a['disk'],'#187873'),('Steam · 17 seals',17,a['disk'],'#b85a2e'),('10 tool positions',10,a['step'],'#4e6782')]):
 y=8+78*i
 page+=f'<text x="4" y="{y+32}">{title}</text>'
 if i==0:page+=f'<rect x="160" y="{y+4}" width="{2214*.24}" height="42" fill="{color}"/>'
 else:
  for j in range(n):
   x=160+.24*(a['disk']/2+diam*j)
   page+=f'<circle cx="{x}" cy="{y+25}" r="{.12*a["disk"]}" stroke="{color}" fill="none" stroke-width="2"/><circle cx="{x}" cy="{y+25}" r="16.8" fill="{color}"/>'
 end=2214 if i==0 else a['disk']+(n-1)*diam
 page+=f'<text x="{170+end*.24}" y="{y+31}">{end:,.0f} mm</text>'
page+="""<path d="M691.36 3V315" stroke="#18354b" stroke-width="1.8" stroke-dasharray="5,4"/></g></svg>
<figcaption>Plan view at the contact face. The dashed line ends the 2,214 mm field. Water and steam rows show seal footprints touching, before allowing for tools. The bottom row allows a socket beside its neighbor’s head. It assumes open access below the cover.</figcaption></figure>
<h2>Bolt count per double-lobed cover</h2>
<p>Demand uses the continuous plate reactions at 30 MPa gauge, 40.08 MN on feedwater and 41.60 MN on steam. The low end of each count credits the full pressure acting over every dry bolt island. The high end takes no credit. Alternative positions are geometric upper estimates for a regular alternating stagger. Only one socket is present at a time.</p>"""
page+=table(['Trial bolt','Footprint<br>mm','Water<br>needed','Steam<br>needed','Seals only<br>stagger','With tool<br>straight','With tool<br>stagger'],[[f"M{x['d']} × {x['p']}",f"{x['disk']:.1f}",f"{x['Wateradj']}–{x['Waterneed']}",f"{x['Steamadj']}–{x['Steamneed']}",x['only'],x['straight'],x['zig']] for x in rows])
page+="""<h2>How the load was counted</h2>
<p>For bolt tensile area A, trial stress S and ±10% preload scatter, assign an available load per bolt of A × S × 0.9/1.1 less the assumed seal load. Divide the earlier center reaction by that load and round up. The favorable case adds pressure times the mean seal circle area to the denominator. It assigns all pressure relief to the center row and assumes an unpressurized bolt hole. These are comparisons of required quantities. The true support load depends on deformation and seal contact. The same 220 and 200 MPa bolt stress benchmarks are inherited from the <a href="../manifold-strongbacks/index.html">earlier study</a>.</p>
<p>The <a href="https://help.solidworks.com/2024/English/SolidWorks/cworks/r_Tensile_Stress_Area_Bolt.htm">metric stress area</a> is 12,149 mm² for M130 × 6. Use a 140 mm clearance bore, 5 mm radial inside land, 5.08 mm radial groove and 5 mm radial outside land. That leaves 2.42 mm spare on each side of the footprint. The <a href="https://www.parker.com/content/dam/Parker-com/Literature/Composite-Sealing-Systems-Division/metal-seal-ehandbook/CSS-5129_Seal-Selection_ECE-Metal-C-Ring.pdf">Parker ECE catalog, C-18–19, code 13</a> gives the 3/16 inch section, minimum groove width and 350 lbf/in seating load. The trial lands and clearance are assumptions. With a mean circle of 155.08 mm, the calculated seating load is 29.9 kN and the full pressure credit is 567 kN. The seating allowance is a screening surrogate for retained seal compression. Hot seal performance is unresolved.</p>
<p>Even the earlier hinged plate reactions of 32.32 and 33.70 MN give 12 and 14 M130 bolts with full pressure credit. Neither fits the 10-position tool layout. For the continuous case, comparable mean bearing stresses of 120 and 80 MPa imply circular bearing diameters of 217 and 238 mm around the 140 mm bore at the favorable trial counts. A wider boss under the cover would require a separate load path and space check.</p>
<h2>What the clearance check includes</h2>
<p>The 175 mm face strip is the 480 mm center spacing less the 305 mm bore. Using the <a href="https://www.bpco-group.com/media/642406447534b.pdf#page=68">compact socket catalog</a> as an optimistic tool envelope gives 185 mm across flats and a 226 mm socket for M130. A socket next to a hex head needs about 220 mm center spacing. The socket is outside the cover, so its diameter alone does not establish a clash with the internal lobes. The assumed socket dimensions describe a tensioning accessory. A full tensioner or driver needs separate space.</p>
<p>For the stagger, alternate the centers across the entire spare strip width. Use the larger of half the required distance and the axial projection of the diagonal distance between neighbors. End margins allow just half a seal footprint. The M130 transverse shift of 4.84 mm saves only 0.05 mm of pitch. The smallest trial uses a 76.2 mm minimum groove ID. The CSV lists dimensions in mm, areas in mm² and loads in N. The columns need, adj and soft correspond to gross, fully credited and hinged fully credited demand.</p>
<p>The footprint comparison already fails for the main reaction case. Thread engagement, local bearing and bending, preload relaxation, creep, seal leakage, fabrication tolerances and interference with the frame or branch connections remain unchecked. The results are a layout screen only. The preferred Blender module remains unchanged.</p></body></html>"""
Path('index.html').write_text(page)
