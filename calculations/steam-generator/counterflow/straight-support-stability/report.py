from study import *
import sys,scipy
rows=list(csv.DictReader((here/'results.csv').open()))
s={r['name']:r for r in rows}
gaps=json.loads((here/'gap.json').read_text())
def table(title,lines):
    return '<table><thead><tr>'+''.join('<th>'+v+'</th>' for v in title.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>' for row in lines)+'</tbody></table>'
def buck(names):
    return table('Restraint or sensitivity|Across banks|Along generator',[[lab,*[f"{float(s[n][k]):.3g} ×" for k in ['fx','fy']]] for n,lab in names])
def disp(name,vals,color):
    y=np.arange(5)*47+34
    points=' '.join(f'{105+160*d},{i}' for d,i in zip(vals,y))
    return f'<polyline stroke="{color}" points="{points}" stroke-width="2.5" fill="none"/>'+''.join(f'<circle cx="{105+160*d}" cy="{i}" r="4" fill="{color}"/>' for d,i in zip(vals,y))
def plot():
    a=gaps[0]['states'][0]
    marks=''.join(f'<path d="M105 {i}H409" stroke="#dee6e9"/><text x="88" y="{i+5}" text-anchor="end">{v:.3f} m</text>' for i,v in zip(np.arange(5)*47+34,((levels+602)/1000)[::-1]))
    labels=''.join(f'<text x="{105+160*x}" y="250" text-anchor="middle">{x:.1f}</text>' for x in [0,.5,1,1.5])
    return f'''<svg viewBox="0 0 475 290" role="img" aria-label="Longitudinal displacement at each strap. Only the top strap reaches the box."><g font-size="13" fill="#294251">{marks}{labels}
    <text x="245" y="277" text-anchor="middle">Motion along generator (mm)</text>
    {disp('Box',a['box_mm'][::-1],'#286290')}{disp('Bundle',a['y_mm'][::-1],'#bf5a20')}{disp('Contact',np.array(a['box_mm'][::-1])+1.5,'#468774')}
    <text x="361" y="27">Contact</text></g></svg>'''
ks=[]
for last in (False,True):
    ks.extend([[('End' if last else 'Standard'),f'{(h+602)/1000:.3f} m',*[f'{1/compliance(last,k)[j,j]:,.1f}' for k in (1,2)]] for j,h in enumerate(levels)])
with (here/'stiffness.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['section','height_above_base','across_N_per_mm','along_N_per_mm']);w.writerows(ks)
report=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Steam generator | Support stiffness and tube stability</title>
<style>
*{{box-sizing:border-box}}body{{margin:auto;padding:30px 5vw 60px;max-width:1130px;font:16px/1.53 system-ui;color:#193849}}h1,h2,h3{{line-height:1.17;letter-spacing:-.025em}}h1{{font-size:clamp(28px,4.6vw,43px);margin:8px 0 20px}}h2{{margin:30px 0 12px;border-top:1px solid #bad1d6;padding-top:18px}}small,a{{color:#126a63}}a{{text-underline-offset:3px}}section{{display:grid;grid-template-columns:1fr 1fr;gap:28px}}table{{border-collapse:collapse;width:100%;font-size:14px;font-variant-numeric:tabular-nums}}th,td{{padding:8px 7px;text-align:right;border-bottom:1px solid #d4e1e3}}th{{background:#eaf3f3}}td:first-child,th:first-child{{text-align:left}}header{{padding:16px 20px;border-left:4px solid #147268;background:#eef7f6}}svg{{width:100%;display:block}}.key{{font-weight:600;font-size:14px}}p{{margin:.65em 0}}@media(max-width:780px){{section{{display:block}}}}@media print{{table,section{{break-inside:avoid}}}}
</style>
<small>FAST SALT SYSTEM &nbsp; / &nbsp; STEAM GENERATOR &nbsp; / &nbsp; EXPLORATORY GRAVITY STUDY</small>
<h1>Straight steel supports and tube buckling</h1>
<header><strong>The boxes appear stiff enough to arrest collective sway once contact develops.</strong> With 1.5 mm clearance the tubes can begin to bow before a guide touches. The most important uncertainty is how the bands, bearing strips and upper headers restrain motion along the generator.</header>
<section><div><h2>Box stiffness</h2>
<p>Each row gives the force in N to move a strap level 1 mm when loaded there alone. The five points share a single cantilever.</p>
{table('Section|From base|Across (N/mm)|Along (N/mm)',ks[:5]+ks[-1:])}
<p>The 45 standard sections are 193 × 414.6 × 8 mm. The final section is 193 × 217.8 × 8 mm. At the 9.899 m free end of the standard box, stiffness falls to 31.0 and 102 N/mm. <a href="stiffness.csv">All elevations</a></p></div>
<div><h2>Gravity load multipliers</h2><p>These separate elastic cases scale the reference weight to the first predicted instability. A factor below one flags a mode before full gravity load.</p>
{buck([('Open','All gaps open'),('Lowest only','Lowest guide engaged'),('Highest only','Highest guide engaged'),('Five contacts','All five engaged'),('Rigid guides','Five ideal rigid guides'),('End open','End section, open'),('End engaged','End section, five engaged')])}
<p>Each engaged case assumes bilateral contact from the outset. These values are neither code margins nor the actual load history. In the five-contact case the critical longitudinal mode shifts to the lower salt legs near 1.35 m above the sheet.</p></div></section>
<h2>What the clearance changes</h2>
<section><div><p class="key"><span style="color:#286290">Box</span> &nbsp; <span style="color:#bf5a20">Band</span> &nbsp; <span style="color:#468774">Box + 1.5 mm</span></p>{plot()}</div>
<div><p>At one gravity load the reduced model finds a deflected equilibrium along the generator with only the highest band touching. Either direction is possible by symmetry. At the standard top band, 1.53 mm of motion consists of 1.50 mm of clearance and 0.030 mm of box movement. The corresponding end section moves 1.57 mm including 0.074 mm box movement. These are band displacements, not peak tube deflections.</p>
<p>For the standard pair the effective top restraint needs about 2.28 N/mm in this one-contact tangent model to offset the negative sway stiffness. The box alone gives 117 N/mm. The strip, local box face, connections and foundation all contribute compliance in series. A 10 N/mm local spring at each station increases the estimated top movement to 1.97 mm and brings the next band into contact.</p>
<p>Across the banks, asymmetric fluid weights seat the second and third levels in a first-order static check. The highest box station moves about 0.53 mm across the banks. The two directions use different load paths.</p></div></section>
<h2>Which assumptions govern?</h2>
{buck([('Held headers, open','Upper headers laterally fixed, gaps open'),('Free rotations','Header rotations released, five guides'),('Half support EI','Half box bending stiffness, five guides'),('Low torsion','35% salt torsional constant, five guides'),('Twice header load','Double the header gravity load, five guides'),('1 N/mm per contact','Five engaged interfaces, 1 N/mm each'),('10 N/mm per contact','Five engaged interfaces, 10 N/mm each'),('Water alone','Water U-tubes alone, open'),('Water guided','Water U-tubes alone, five guides'),('Salt alone','Salt tubes and headers alone, open'),('Salt guided','Salt tubes and headers alone, five guides')])}
<p>Holding the top headers laterally changes the open-gap result substantially. The crossover pipes connect the headers to each other. They provide no demonstrated restraint against collective translation. The model gives no credit for external restraints or friction. In the separate family checks, air tubes and hardware are excluded.</p>
<h2>Model and verification</h2>
<p>Geometry from the revised straight-support Blender study, scene 38. The 80 mm outward sheet shifts are included. The exported centerlines use mm and sampled outer and inner profiles. One standard pair has 126 water U-tubes (24 mm OD, 20 mm ID), 144 salt paths and 64 air tubes. The final pair has five water rows and four salt rows. Equivalent repeated paths share strap translations in both directions with independent axial motion and rotations. This reduction represents synchronized sway and can miss individual tube modes and differential motion.</p>
<p>Assume a rigid weld and base, an effective fixed plane 602 mm below the water sheet, and uniform <a href="https://www.mdpi.com/1996-1073/16/6/2898">316H elastic modulus of 156 GPa at 550 °C</a>, Poisson ratio 0.30. Each rectangular cantilever uses I = (hb³ − (h−2t)(b−2t)³)/12 for travel along width b. Standard inertias are 64.2 and 212 million mm⁴. Point stiffness is 3EI/L³. Cross-compliance between heights a ≤ b is a²(3b−a)/(6EI). The inverse of the active compliance matrix supplies coupled guide stiffness. Box self-weight and local plate deformation are excluded from this lateral spring model.</p>
<p>Steel density 7,850 kg/m³. Fluid densities in kg/m³ are 765 for feedwater, 73.6 for steam, 1,640 for tube salt and 1,611 for upper salt. The standard pair carries approximately 7.51 t, including 3.10 t of filled water U-tubes, 3.55 t of salt tubes with salt and allocated upper manifolds and bridges, and 0.859 t of air tubes and bands. Air tubes and strap hardware are treated as weight distributed to the water legs at five levels, without credit for their bending stiffness. Header loads are shared by salt tube count. Closed ends, weld mass and nozzles are omitted.</p>
<p>Elastic beam elements have fixed lower ends. The upper salt ends share a level translation per header with rotations held unless varied. The two header sides can move separately. Pressure thrust, thermal expansion, seismic response, creep, local buckling and detailed shell and strap behavior are excluded. Salt torsion uses the polar inertia as an optimistic approximation. Gravity reactions determine axial force for the geometric stiffness. The eigenproblem uses bending geometric stiffness in each plane separately. A separate five-coordinate tangent calculation at one gravity load condenses the internal degrees of freedom and checks all combinations of open and one-sided contact. It includes transverse seating before longitudinal contact. It does not trace a nonlinear postbuckling path or predict dynamic impact.</p>
<p>The solver reproduces fixed-free Euler and distributed self-weight column benchmarks and independently checks the flexibility matrix. Refining the long-element limit from 180 to 65 mm changes the selected factors by less than 0.01%. Numerical agreement only checks the implementation. See the <a href="https://docs.software.vt.edu/abaqusv2025/English/SIMACAEANLRefMap/simaanl-c-eigenbuckling.htm">Abaqus buckling guidance</a> on limitations of linear modes.</p>
<p><strong>Next check</strong> Model actual strap tension, bearing-strip flexure, unilateral contact and initial crookedness with the thermal expansion and stiffness of the upper headers and base. Include independent tube motion before relying on the guides.</p>
<p><a href="results.csv">Cases</a> · <a href="gap.json">Gap solutions</a> · <a href="inputs.json">Geometry</a> · <a href="export.py">Blender extraction</a> · <a href="study.py">Beam model</a> · <a href="run.py">Run cases</a> · <a href="validate.py">Tests</a> · <a href="checks.txt">Check results</a> · <a href="report.py">Report</a></p>
<small>Run run.py, validate.py and report.py with Python {sys.version.split()[0]}, NumPy {np.__version__} and SciPy {scipy.__version__}. Local exploratory results. No plant design changes.</small></html>'''
(here/'index.html').write_text(report)
