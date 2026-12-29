from screen import *
import scipy,sys
def read(name):
    with open(here/name) as f:
        return list(csv.DictReader(f))
cases=read('cases.csv')
legs=read('legs.csv')[:28]
pts=np.loadtxt(here/'mode.csv',delimiter=',',skiprows=1)
assert cases[0]['case']=='bands' and len(cases)==10
def fmt(x):
    return f'{float(x):.3g}'
def table(rows):
    return '<table>'+''.join('<tr>'+''.join(f'<{t}>{cell}</{t}>' for cell in row)+'</tr>' for t,row in [('th',rows[0])]+[('td',r) for r in rows[1:]])+'</table>'
names=['Floating straps','Empty, same modulus','Full of water, same modulus','50% transfer','100% transfer','Independent tubes','Fixed lateral guides','Fixed guides, 100% transfer','Lowest guide only','Lowest guide, 100% transfer']
rows=[['Gravity case','Peak lower<br>bending (MPa)','Side shift<br>(mm)','Drop<br>(mm)','In-plane<br>factor','Out-of-plane<br>factor']]
for i in [0,5,8,6,1,2,3,4,9,7]:
    rows.append([names[i]]+[fmt(cases[i][k]) for k in ('max_lower_MPa','lateral_mm','down_mm','in_factor','out_factor')])
bank=[['Leg','Sheet face<br>(MPa)','Lower peak<br>(MPa)','Side shift<br>(mm)','Drop<br>(mm)','Local factor<br>with top pin']]
for leg in ['water','steam']:
    t=[r for r in legs if r['leg']==leg]
    bank.append([leg.title()]+[fmt(max(float(r[k]) for r in t)) for k in ('root_MPa','max_lower_MPa','lateral_mm','down_mm')]+[fmt(min(float(r[k]) for r in t for k in ('pinned_in','pinned_out')))])
svg=['<svg viewBox="0 0 920 407" role="img" aria-label="The whole bank can sway across the planes of the tubes, with the largest movement near the crown.">']
def path(x,y,color,width):
    pairs=' '.join(f'{a:.2f},{b:.2f}' for a,b in zip(x,y))
    svg.append(f'<polyline points="{pairs}" stroke="{color}" stroke-width="{width}" fill="none"/>')
def label(x,y,txt,size=16):
    svg.append(f'<text x="{x}" y="{y}" fill="#173a4b" font-size="{size}" text-anchor="middle">{txt}</text>')
label(225,28,'Lower legs seen from the front',19)
label(690,28,'First sway mode seen from the side',19)
for z in levels:
    y=344-z*.028
    path([557,827],[y,y],'#b7ced4',1)
for j in range(1,15):
    q=pts[pts[:,0]==j]
    for sign in [-1,1]:
        a=q[(q[:,2]<=2872.01)&(sign*q[:,1]>0)]
        path(224+a[:,1]*.199,344-a[:,2]*.099,'#b95012' if j==14 else '#3e7394',3 if j==14 else 1.6)
        if j==14:
            b=a[np.argmin(abs(a[:,2]-1160.54))]
            svg.append(f'<circle cx="{224+b[1]*.199}" cy="{344-b[2]*.099}" r="6" fill="#b95012"/>')
    path(557+q[:,5]*270,344-q[:,2]*.028,'#217b7c',1.4)
for ax in (53,148,244,339):
    svg.append(f'<rect x="{ax-5}" y="344" width="62" height="10" fill="#587481"/>')
path([557,557],[344,59],'#587481',2)
label(224,385,'Orange marks the outer path and peak bending location.',14)
label(690,385,'Normalized motion, exaggerated horizontally.',14)
label(124,53,'Water',14);label(321,53,'Steam',14)
svg.append('</svg>')
html="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Gravity and stability of the water and steam U-tubes</title>
<style>body{font:17px/1.52 system-ui,sans-serif;color:#193744;max-width:990px;margin:0 auto;padding:3vw 5vw}header{color:#07756e;font-size:13px;letter-spacing:.12em;font-weight:bold}h1,h2{line-height:1.15;letter-spacing:-.035em}h2{margin-top:30px}a{color:#066960}aside{border-left:4px solid #bb5619;padding:14px 20px;background:#fff6e9}svg{display:block;width:100%;background:#f4f9fa;margin:18px 0}table{border-collapse:collapse;font-variant-numeric:tabular-nums;width:100%;font-size:15px}td,th{padding:9px;text-align:right;border-bottom:1px solid #c1d2d6}td:first-child,th:first-child{text-align:left}th{background:#e1efef}section{overflow:auto}tr:hover{background:#f3f7f9}code{font-size:.85em;overflow-wrap:anywhere}p,li{max-width:90ch}small{color:#536b77}@media print{section,svg,li{break-inside:avoid}}</style>
<header>FAST SALT SYSTEM &nbsp; / &nbsp; TWIN TOP MANIFOLDS</header>
<h1>Water and steam U-tubes under gravity</h1>
<p>The first instability in this simplified model is sideways motion of the full water and steam bank, perpendicular to the U-tube planes. All 14 returns lean together. The lower flares look less vulnerable when the first strap elevation is held laterally.</p>
<aside><b>The floating-strap model gives a first elastic load multiplier of 0.837.</b> This falls below the modeled gravity load of 1.0. First-order displacements and stresses below are diagnostic only. The model cannot establish the operating shape or buckling resistance of the assembled generator. Real restraint from adjacent salt and air tubes and the frame could change the result substantially.</aside>
__SVG__
<h2>Where bending occurs</h2>
<section>__BANK__</section>
<p>The lower region extends from the top of each fixed sheet to the first strap, 2.872 m above it. The outer tube reaches the highest bending stress around 1.16 m above each sheet, at the start of the offset. The inner tube governs the bending at the sheet face. Each column reports its own maximum, except the last column, which gives the lowest conditional multiplier.</p>
<p>For the local comparison only, each leg is cut at the first strap, given a lateral pin with free rotation, and loaded by the axial force distribution from the full frame. A floating strap does not provide that pin. The local result cannot be used as an overall safety factor.</p>
<h2>Dependence on lateral support and load transfer</h2>
<section>__CASES__</section>
<p>The first three numerical columns describe the lower region. The final two use the full U-tubes. Multipliers scale all loads in the row together. A value below one means the linearized model reaches a buckling mode before the entire specified gravity load is applied. A larger multiplier does not establish a safety margin for the real bundle.</p>
<ul><li><b>Floating straps.</b> Each set of 14 legs shares a lateral displacement at each of the five elevations in both directions. Opposite banks move independently. Axial sliding and rotations are free. The straps provide no external reaction. Repeated rows can move together perpendicular to the U-tube plane. The model omits composite bending action from friction or attachments.</li>
<li><b>Fixed lateral guides.</b> Both lateral displacements are held at the first level only (with the upper four floating) or at all five levels, retaining vertical travel. This idealized comparison is a sensitivity check. The Blender model has no such guides.</li>
<li><b>Load transfer.</b> The baseline carries steel and water/steam only. The transfer cases apply an additional 78 or 156 N vertically per leg at the lowest strap, using the <a href="../lower-bend-gravity/index.html">salt gravity study</a> and equal shares over 5,110 U-tubes. They test hypothetical loads without crediting any added stiffness. They do not calculate friction or the load that would actually transfer.</li></ul>
<h2>Inputs and calculation</h2>
<p>Fourteen distinct centerlines from 126 Blender U-tubes. Both ends fixed at the exposed sheet faces. Round section 24 mm OD, 20 mm ID. Straight circular beam area 138 mm² and second moment 8,432 mm⁴. Use 7,850 kg/m³ steel, 9.80665 m/s² gravity, 0.30 Poisson ratio and a uniform <a href="https://www.mdpi.com/1996-1073/16/6/2898">316H modulus of 156 GPa at 550 °C</a> to compare with the salt study.</p>
<p>The project manifold flow worksheet gives endpoint densities of 764.5 kg/m³ at the feed end and 73.63 kg/m³ at the outlet. The model assigns those values to the respective half paths. Average per U-tube is 21.93 kg of steel plus 2.66 kg of contents. The dry and fully flooded cases (1,000 kg/m³) vary mass only. They are not predictions for startup or testing.</p>
<p>The solver uses linear Euler–Bernoulli frame elements with distributed dead load, bending stress |M|c/I, and a second eigenproblem for each plane using the element mean axial compression from the gravity solution. The out-of-plane calculation includes torsion. The first positive multiplier solves Kφ = λK<sub>g</sub>φ. The geometric stiffness uses only member axial forces. See <a href="https://docs.software.vt.edu/abaqusv2026/English/SIMACAEANLRefMap/simaanl-c-eigenbuckling.htm">limitations of eigenvalue buckling analysis</a>.</p>
<p>Omitted effects include internal pressure and thrust, thermal strains, creep, flow, seismic loads, contact and slip, tube imperfections, weld and elbow details, moving supports, sheet flexibility, nonlinear geometry, local wall instability, the mass of straps and load strips, and coupling to salt and air tubes. Header weight is carried separately. This analysis addresses elastic member and frame instability under gravity only.</p>
<h2>Checks and reproduction</h2>
<p>Gravity reactions balance. Both bending planes reproduce cantilever tip compliance, the fixed-free Euler result and the <a href="https://www.mdpi.com/2075-5309/11/5/211">Greenhill self-weight result</a> within 0.01%. Reducing maximum element length from 125 to 55 mm changed the checked peak quantities and multipliers by less than 0.02% with the same Blender centerlines.</p>
<p><a href="cases.csv">Case summary</a> · <a href="legs.csv">All lower legs</a> · <a href="mode.csv">First mode</a> · <a href="paths.json">Geometry</a> · <a href="screen.py">Solver</a> · <a href="validate.py">Checks</a></p>
<p>Run <code>python3 run.py</code>, <code>python3 validate.py</code> and <code>python3 report.py</code> here. To refresh the paths first, run Blender in background on the strapped sg-top.blend with <code>--python export.py</code>.</p>
<small>__VERSIONS__</small></html>"""
(here/'index.html').write_text(html.replace('__CASES__',table(rows)).replace('__BANK__',table(bank)).replace('__SVG__',''.join(svg)).replace('__VERSIONS__',f'Blender 5.2.2 · Python {sys.version.split()[0]} · NumPy {np.__version__} · SciPy {scipy.__version__}'))
