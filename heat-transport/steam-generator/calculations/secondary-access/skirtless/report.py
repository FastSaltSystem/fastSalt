from coupled import *
rows=json.loads(Path("result.json").read_text())
def select(a,k=50,g=.3,ref='base',mesh=None):
 return [r for r in rows if r['tag']==a and r['ref']==ref and r['stiffness']==k and r['gap']==g and (mesh==None or r['m']==mesh)]
nom=low/.81
W=high
def area(d):return At
src=Path('../manifold-shoulders/source.txt').read_text().split('# Shoulders')[0]+'''# Skirtless hemispherical covers

=format = "h3"

The dimensions and ring reactions below come from coupled.py. Run check.py and report.py to change geometry or stiffness. This sheet checks load balance and reference stress ratios independently. See the comparison for model limitations. The 10% loss is a sensitivity assumption. The seal load is borrowed from the salt study.

## Common inputs

=Pressure = 30 'MPa'

=Bore = 660 mm

=SealDiameter = 680 mm

=SealLine = 364.2638173127 N/mm

=Scatter = 0.1

=Loss = 0.1

=Diameter = 80 mm

=Thread = 6 mm

=Hole = 88 mm

=Pad = 145 mm



'''
refs={}
def put(k,e,u,v):
 global src
 src+='>'+k+' = '+e+' = %% '+u+'\n\n'
 refs[k]=v
put('Opening','Pressure * π * SealDiameter^2 / 4','MN',H/1e6)
put('SealLoad','π * SealDiameter * SealLine','MN',seat/1e6)
put('Retained','Opening + SealLoad','MN',low/1e6)
put('Nominal','Retained / ((1 - Loss) * (1 - Scatter))','MN',nom/1e6)
put('Upper','Nominal * (1 + Scatter)','MN',W/1e6)
put('Area','π * (Diameter - 0.9382 * Thread)^2 / 4','mm2',area(80))
for a in DATA:
 E,S,T,w,C,F,n=DATA[a]
 rs=select(a);r=rs[1]
 src+='## '+a+' side\n\nReference stresses and elastic results for 0.30 mm initial clearance and 50 MN/mm gasket stiffness. The section stresses are maxima across assembly and both pressure cases. Reactions below are for the low preload pressure case.\n\n'
 for name,v,u in [('Count',n,''),('Sheet',r['sheet'],'mm'),('Rim',r['flange'],'mm'),('Wall',r['wall'],'mm'),('MetalReference',S,"'MPa'"),('BoltReference',T,"'MPa'"),('Force',r['bolt'],"'MN'"),('Land',r['metal'],"'MN'"),('SheetStress',max(i['tubemax'] for i in rs),"'MPa'"),('RimStress',max(i['rim'] for i in rs),"'MPa'"),('DomeStress',max(i['shell'] for i in rs),"'MPa'")]:
  src+=('='+a+name+' = '+str(v)+' '+u).rstrip()+'\n\n'
 def calc(k,e,u,v):put(a+k,e.replace('@',a),u,v)
 calc('Stack','@Sheet + @Rim','mm',r['sheet']+r['flange'])
 calc('Seat','@Force - Opening - @Land','MN',r['contact'])
 calc('BoltStress','Upper / (@Count * Area)','MPa',W/n/At)
 calc('SheetRatio','@SheetStress / @MetalReference','',max(i['tubemax'] for i in rs)/S)
 calc('RimRatio','@RimStress / @MetalReference','',max(i['rim'] for i in rs)/S)
 calc('DomeRatio','@DomeStress / @MetalReference','',max(i['shell'] for i in rs)/S)
Path('source.txt').write_text(src)
Path('refs.json').write_text(json.dumps(refs,indent=2))

page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Skirtless hemispherical covers</title>
<style>body{max-width:960px;margin:36px auto;padding:0 4%;font:17px/1.5 system-ui;color:#173348}h1,h2{line-height:1.16}h2{margin-top:1.7em;border-top:2px solid #257078;padding-top:.5em}a{color:#036c71}img{width:100%}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;font-size:.92em}th,td{padding:6px 9px;border-bottom:1px solid #cfdae2;text-align:right}td:first-child,th:first-child{text-align:left}th{background:#ebf3f6}div{overflow:auto}small,figcaption{color:#526675}b{color:#a03d13}summary{cursor:pointer}details{margin:18px 0}</style>
<p>Steam generator &nbsp; / &nbsp; Circular bundle study &nbsp; / &nbsp; 30 MPa</p>
<h1>Skirtless hemispherical covers</h1>
<p><strong>Both trial flanges are thinner than their tube sheets.</strong> Eliminating each straight skirt lets the curved wall carry the load directly into the flange. The thicker circular tube sheets offset much of the space saved. The 660 mm bore and the horizontal pipe disconnects stay in place.</p>
<a href="section.png"><img alt="Water and steam joint section" src="section.png"></a><figcaption>Water at left, steam at right. Blue-gray sections show the tube sheets, gold sections show the removable covers. The cutaway omits fasteners. The simulation closes each crown where the actual elbow attaches.</figcaption>
<p><a href="worksheet.html">Hurmet force checks</a> · <a href="Skirtless dome joint - Hurmet.md">Worksheet source</a> · <a href="result.json">Case results</a> · <a href="https://github.com/FastSaltSystem/fastSaltModels/blob/c29088c6657b6c03cd63c235c77a313741c5eabc/docs/sg-skirtless.md">Blender views</a></p>
<h2>Dimensions for layout</h2>"""
def table(header,lines):
 global page
 page+='<div><table><tr>'+''.join('<th>'+h+'</th>' for h in header.split('|'))+'</tr>'
 for line in lines: page+='<tr>'+''.join('<td>'+str(c)+'</td>' for c in line)+'</tr>'
 page+='</table></div>'
table('Service|Tube sheet|Cover flange|Dome wall|Flange OD|M80 × 6 bolts|Bolt circle',[[a,*[str(select(a)[0][k])+' mm' for k in ['sheet','flange','wall']],str(2*D[5])+' mm',D[6],str(2*D[4])+' mm'] for a,D in DATA.items()])
page+="""<p>The previous water and steam flange estimates were 320 and 420 mm. The previous 214.4 and 284.6 mm sheets came from another manifold geometry. Neither earlier dimension pair was verified for this circular joint. The selected stacks measure 650 and 900 mm. The nominal spherical crowns lie 840 and 1,055 mm below the tube-sheet tops, respectively.</p>
<p>The search varied sheet and rim in 10 mm increments and tested several dome walls. At the baseline seal assumptions the shortest combined stacks in the coarse grid were 390 + 210 mm with a 90 mm wall and 510 + 260 mm with a 150 mm wall. These lie close to the stress or seal targets. Larger trial dimensions allow room to study sensitivity. No steam combination in this grid met all comparison targets at all three stiffnesses.</p>
<h2>What carries the load</h2><p>At 30 MPa the effective 680 mm seal diameter gives 10.90 MN separating force per cover. The 0.778 MN residual seal target is borrowed from the salt study. With ±10% assembly scatter and an assumed 10% loss, the high assembly force is 15.85 MN. The low and high retained preloads are 11.67 and 14.27 MN. Bolt extension changes the force once pressure acts.</p>"""
table('Service|Case|Thrust, MN|Bolt total, MN|Metal contact, MN|Seal, MN|Tilt, mrad',[[a,r['case'],f"{(0 if r['case']=='assembly' else H/1e6):.3f}",*[f"{r[k]:.3f}" for k in ['bolt','metal','contact','rotation']]] for a in DATA for r in select(a)])
page+='<h2>Baseline stress estimates</h2><p>Maximum across the three load cases, in MPa. The assumed whole-gasket stiffness is 50 MN/mm and the free seal projects 0.30 mm above the outer contact land. The references are project comparison values only.</p>'
def worst(rs,k):return max(r[k] for r in rs)
table('Service|Sheet field|Solid edge|Rim|Dome|Metal reference|Bolts|Bolt reference',[[a,*[round(worst(select(a),k),1) for k in ('field','edge','rim','shell')],D[1],round(worst(select(a),'boltMPa'),1),D[2]] for a,D in DATA.items()])
page+="""<p>Keeping the old 44.4 and 73.7 mm walls at the new sheet and rim thicknesses gives about 198 and 128 MPa in the domes. With thicker walls, the controlling water dome section is near the shoulder, and the steam maximum occurs near the modeled closed crown. The actual steam nozzle interrupts this region. A local model of the opening and elbow is especially important.</p>
<h2>How much the seal matters</h2><p>Clearance is the initial face gap outside the uncompressed seal. Each row combines the highest stresses and lowest residual seal force for the service. A zero or negative predicted reaction means loss of compression, so those stresses are omitted. Red values exceed the stress reference or fall below the seal target. The extra digits distinguish close cases.</p>"""
def fmt(x,bad=False):
 v=f'{x:.2f}'
 return '<b>'+v+'</b>' if bad else v
lines=[]
for a,D in DATA.items():
 for g,k in [(0,50),(.2,50),(.25,50),(.30,20),(.30,50),(.30,100),(.5,50),(1,50)]:
  rs=select(a,k,g)
  line=[a,f'{g:.2f}',k]
  if all(r['valid'] for r in rs):
   c=min(r['contact'] for r in rs)
   line+=[fmt(worst(rs,j),worst(rs,j)>D[1]) for j in ['tubemax','rim','shell']]+[fmt(worst(rs,'boltMPa'),worst(rs,'boltMPa')>D[2]),fmt(c,c<seat/1e6)]
  else:line+=['—']*4+['<b>Unloaded</b>']
  lines.append(line)
table('Service|Gap, mm|MN/mm|Sheet, MPa|Rim, MPa|Dome, MPa|Bolt, MPa|Seal, MN',lines)
page+="""<p>Obtain the gasket loading and unloading curve at service temperature, its permissible compression and the metal stop tolerance before refining thicknesses. The ring model cannot demonstrate local leak tightness. <a href="https://www.sciencedirect.com/science/article/pii/S0308016107000166">Background on gasket stiffness and flange rotation</a>.</p>
<h2>Calculation basis and limitations</h2>
<p>Both halves use linear elastic, four-node axisymmetric solid elements with full integration. The dome starts at the seal plane. Its outer profile is the union of the thick sphere and the flange. Internal pressure acts to the effective seal radius on both halves. Axial springs model the bolt group using a tensile area of 4,344 mm² per bolt, grip plus 80 mm elastic length and a smeared 145 mm wide annular bearing band. A single axial spring spans the 330–350 mm seal radii. Eight independent concentric bands carry compressive reactions outside the seal. Rotation is the relative axial displacement change across the 20 mm gasket width divided by that width.</p>
<p>Water at 325 °C and steam at 600 °C use nominal elastic moduli of 178 and 155 GPa respectively, also applied to their bolts. Poisson ratio is 0.30. The same reference values are used for the assembly comparison. The perforated field inside 314 mm radius uses 45% of full modulus. The field stress estimate divides the equivalent-plate result by the 10.3/35 minimum ligament fraction. Changing stiffness from 30% to 60% moves the steam sheet estimate from about 81 to 74 MPa. No tube support is credited. The pressure acts over the full projected field. This approximation requires checking against the actual hole pattern, tube loads and joints. <a href="https://www.asme.org/codes-standards/find-codes-standards/criteria-for-shell-and-tube-heat-exchangers-according-to-part-uhx-of-asme-section-viii-division-1">ASME PTB-7 gives background on tube-sheet methods</a>.</p>
<p>Reported stresses use von Mises values of linearly distributed membrane plus bending tensors through thickness, on axial cuts of the sheet and rim and radial cuts of the sphere. These omit local peaks, discrete bolt holes, fillets, welds, nozzle and piping loads, differential thermal expansion, creep, fatigue and thermal cycling. The geometry and reference stresses are for comparison. No pressure rating or code qualification is established.</p>
<details><summary>Mesh and contact checks</summary>"""
table('Service|Mesh, mm|Elements|Sheet, MPa|Rim, MPa|Dome, MPa|Seal, MN',[[a,m,rs[0]['ne'],*[round(worst(rs,k),2) for k in ('tubemax','rim','shell')],round(min(r['contact'] for r in rs),3)] for a in DATA for m in (9,6,4,3) for rs in [select(a,50,.3,'base' if m==3 else 'mesh',m)]])
page+="""<p>At 4 mm mesh, increasing the contact discretization from eight to 32 bands changes the water minimum seal force from 1.60 to 1.57 MN. Steam stays near 2.24 MN. Mesh agreement only checks the chosen idealization.</p></details>
<p><a href="coupled.py">Elastic model</a> · <a href="sweep.py">Load cases</a> · <a href="gridcheck.py">Grid search</a> · <a href="gridcheck.txt">Grid summary</a> · <a href="check.py">Selected cases</a> · <a href="bandcheck.py">Contact refinement</a> · <a href="report.py">Report generator</a></p>
<small>Run gridcheck.py, check.py, bandcheck.py and report.py in this directory using Python with NumPy and SciPy. Redirect gridcheck.py output to gridcheck.txt. The section image comes from the archived comparison. Run the modular-generator worksheet.cjs utility on the resulting source and references for the Hurmet check.</small></html>"""
Path('index.html').write_text(page)
