from lower_bends import *
from html import escape
from hashlib import sha256
import scipy,sys
def show(n):
    return f'{n:.3g}'
def peak(t,k):
    return max(v[k] for v in t)
def table(t):
    return '<tr>'+''.join('<td>'+str(i)+'</td>' for i in t)+'</tr>'
summary=''
for c,label in [('bands','Floating bands'),('shared','No bands'),('guided','Fixed lateral guides'),('equal','Equal loads, separate tips')]:
    data=calc(c)
    for bank in ('left','right'):
        ts=[v for v in data if v['bank']==bank]
        summary+=table([label,'Far' if bank=='left' else 'Near']+[show(peak(ts,k)) for k in ['manifold_down_mm','arc_down_mm','arc_MPa','root_MPa']])
increment=''
for label,opts in [('Steel tubes only',dict(head=0,contents=0)),('Tubes filled with salt',dict(head=0)),('Filled tubes and filled manifold',{})]:
    t=calc('bands',**opts)
    increment+=table([label]+[show(peak(t,k)) for k in ['manifold_down_mm','arc_down_mm','arc_MPa','root_MPa']])
# Actual geometry overlaid with the linear extrapolation. This is not a contact solution.
svg='<svg viewBox="0 0 940 426" role="img" aria-label="Far salt tubes A01 and A09, before and after linear gravity extrapolation">'
for name,color in [('A01','#007575'),('A09','#bd520b')]:
    t=tube(name,'bands')
    family=[tube(k,'bands') for k in raw if int(k[1:])<=9]
    mats=[];free=[]
    for v in family:
        d=np.vstack([-v['U'][-2],v['U'][v['stations']]])
        mats.append(np.linalg.inv(d[:,2:]));free.append(d[:,:2].sum(axis=1))
    z=np.linalg.solve(sum(mats),np.r_[header*len(family),np.zeros(5)]+sum(a@b for a,b in zip(mats,free)))
    i=[v['name'] for v in family].index(name)
    u=(t['U']@np.r_[1.,1.,mats[i]@(z-free[i])]).reshape(-1,3)
    for scale,style in [(0,'stroke-dasharray="6 5" stroke-width="2"'),(1,'stroke-width="4"')]:
        xy=t['r'][:,:2]+u[:,:2]*scale
        pts=' '.join(f'{(x+940)*.414:.2f},{375-y*.414:.2f}' for x,y in xy if y<875)
        svg+=f'<polyline fill="none" stroke="{color}" {style} points="{pts}"/>'
svg+='<rect x="845" y="22" width="13" height="353" fill="#526677"/><g font-size="16" fill="#264354"><text x="718" y="17">Lower salt sheet</text><text x="115" y="253" fill="#007575">A01 · largest elbow drop</text><text x="440" y="174" fill="#bd520b">A09 · largest root moment</text><text x="455" y="411" text-anchor="middle">Dashed lines show the original centerlines. Solid lines show calculated movement at 1×.</text></g></svg>'
page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Lower salt tube bends | Gravity check</title>
<style>body{font:17px/1.54 system-ui,sans-serif;color:#1a3542;max-width:940px;margin:0 auto;padding:22px 5vw 70px}header{color:#06796f;font-size:13px;letter-spacing:.12em;font-weight:bold}h1,h2{line-height:1.14;letter-spacing:-.03em}h2{margin-top:32px}a{color:#02685e}aside{border-left:4px solid #c45818;padding:10px 20px;background:#fff6e9}svg{display:block;width:100%;background:#f5f9fa}table{border-collapse:collapse;font-variant-numeric:tabular-nums;width:100%;font-size:15px}td,th{padding:9px;text-align:right;border-bottom:1px solid #ccdbe0}td:first-child,th:first-child{text-align:left}th{background:#e5f2f2}section{overflow:auto}tr:hover{background:#f3f7f9}code{font-size:.85em;overflow-wrap:anywhere}p,li{max-width:85ch}small{color:#536b77}@media print{section,svg,li{break-inside:avoid}}</style>
<header>FAST SALT SYSTEM &nbsp; / &nbsp; TWIN TOP MANIFOLDS</header>
<h1>What carries the lower salt bends?</h1>
<p>The filled tubes dominate gravity loading. In this model the far bank relies on long horizontal runs to transfer that weight into the side sheet. Removing the upper manifold weight alone reduces the maximum root bending stress by about 4%.</p>
<aside><b>Preliminary elastic screen.</b> The computed movements exceed modeled gaps and the assumptions of the linear model. Contact, redistribution, nonlinear deformation and actual restraint could materially change the response. These results cannot establish operating deflection, allowable stress, fatigue life or acceptance.</aside>
<h2>Where the load goes</h2>
<p>The two highlighted paths are in the bank farthest from the lower salt sheet. A01 has the longest reach. A09 draws more load through the common top sheet and develops the highest bending moment at its lower attachment. The sketch shows only the lower end and omits neighboring tubes.</p>
__SVG__
<h2>Far bank under increasing dead load</h2>
<p>The five bands can move sideways with each bank. Each band enforces a common lateral displacement at its height while permitting axial slip. Each upper sheet is level, is held against lateral movement and can translate vertically. The two sheets move independently.</p>
<section><table><tr><th>Loads included</th><th>Sheet drop<br>mm</th><th>Elbow drop<br>mm</th><th>Elbow bending<br>MPa</th><th>Root bending<br>MPa</th></tr>__INCR__</table></section>
<h2>Sensitivity to restraint</h2>
<section><table><tr><th>Model</th><th>Bank</th><th>Top drop<br>mm</th><th>Elbow drop<br>mm</th><th>Elbow bending<br>MPa</th><th>Root bending<br>MPa</th></tr>__CASES__</table></section>
<p>Each column gives a separate maximum. The elbow is the curved 88° portion. The root is the first free tube section at the lower sheet. Stresses are nominal bending magnitudes. Far and near correspond to the left and right banks, respectively, in the front view.</p>
<p>The fixed-guide case sets lateral displacement to zero at all five band heights. The equal-load comparison allows different top drops with equal vertical loads and restrained top rotation and lateral movement. It omits the common sheet and bands. The other cases solve the load distribution separately for each sheet.</p>
<h2>Loads and method</h2>
<ul>
<li>All 36 distinct centerlines from the strapped Blender study. Two stagger patterns repeat equally. Each full-length manifold uses 364 rows × 9 tubes, with a 17.958 m header length. Perforated sheet 1,229 kg, half shell 655 kg, contained salt 1,489 kg. Total 3,373 kg per header or 10.1 N per tube on average. End closures, attached piping, straps and insulation are excluded.</li>
<li>Tube steel averages 16.2 kg per path and the salt 7.59 kg. Steel density 7,850 kg/m³, salt 1,640 kg/m³ in tubes and 1,611 kg/m³ at the top, gravity 9.80665 m/s². The model treats contained liquid as distributed dead load. It does not solve fluid pressure, thrust or momentum reactions.</li>
<li>Planar Euler–Bernoulli frame elements with axial strain and in-plane bending between the sheet faces. The model fixes the lower tube end. Polygon integration of the Blender sections supplies metal area, fluid area, second moment and extreme fiber distance. The load per length is g(ρₘAₘ + ρₛAₛ). Nominal bending stress is |M|c/I. At A09 the far root moment is 408 N·m, with a section modulus of about 699 mm³.</li>
<li>Uniform 316H modulus 156 GPa at a representative 550 °C, from <a href="https://www.mdpi.com/1996-1073/16/6/2898">the published 316H property table</a>. The project density and manifold basis comes from Salt manifold check – Hurmet.md. The sheet masses use the trial 30 mm sheet, 8 mm shell and 378 mm outer width.</li>
<li>The model omits pressure stresses, differential thermal growth, creep, geometric nonlinearity, weld effects, local ovalization, and stress intensification. The bands stand in for lateral coupling of the salt tubes only. They do not carry vertical load to the water tubes, air tubes or an external structure. The model omits clamp friction, actual contact, manifold tilt and piping loads.</li>
</ul>
<h2>Checks and files</h2>
<p>Reaction balance and displacement compatibility were checked. A straight fixed-guided beam under tip load and distributed load matched closed-form solutions. Changing the maximum element length from 40 to 15 mm changed peak lower bending stresses and drops by less than 0.1%. These checks test the calculation, not the assumed support conditions.</p>
<p><a href="results.csv">Per-tube results</a> · <a href="lower_bends.py">Frame solver</a> · <a href="raw.json">Section data</a> · <a href="export.py">Blender extraction</a> · <a href="validate.py">Verification</a></p>
<p>From this directory run <code>python3 lower_bends.py</code>, <code>python3 validate.py</code> and <code>python3 report.py</code>. To refresh the input first run Blender in background on the strapped <code>sg-top.blend</code> with <code>--python export.py</code>. The data columns are x and z (mm), steel and salt areas (mm²), in-plane I (mm⁴) and extreme fiber distance (mm).</p>
<small>__VERSION__</small></html>"""
(here/'index.html').write_text(page.replace('__SVG__',svg).replace('__INCR__',increment).replace('__CASES__',summary).replace('__VERSION__',f'Python {sys.version.split()[0]} · NumPy {np.__version__} · SciPy {scipy.__version__} · Blender 5.2.2 · geometry SHA-256 <code>{sha256((here/"raw.json").read_bytes()).hexdigest()}</code>'))
