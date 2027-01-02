"""Reproduce the D-094 trial load and thread comparison, including Hurmet inputs."""
from pathlib import Path
from math import pi,sqrt,isclose
import json,re
from screen import calc
import sys
# This study runs both from its source folder and an isolated working directory.
hub = next(p for p in Path(__file__).resolve().parents if (p/'heat-transport/steam-generator/parameters.toml').is_file())
sys.path.insert(0, str(hub/'design/engineering'))
from fast_salt_engineering import steam_generator, circulation
GEN = steam_generator.load()
CIRC = circulation.load()
f=GEN.cover

D=Path(__file__).resolve().parent
OUT=D.parents[1]/'outputs/upper-threads'
OUT.mkdir(exist_ok=True, parents=True)
g=json.loads((D/'geometry.json').read_text())
assert g['cover_size_mm']==[f.width_mm,f.length_mm,f.thickness_mm] and g['seal_free_mm']==f.seal_free_mm
assert (g['stud'],g['studs_per_cover'],g['embed_envelope_mm'],g['blind_envelope_mm'],g['stationary_rim_mm'])==(f'M{f.thread_mm}',2*(f.per_long_edge+f.extra_per_end),f.engagement_mm,f.blind_depth_mm,f.rim_mm)
rho=float(re.search(r'CrossDensity = ([.\d]+)',(D.parents[1]/'counterflow/Counterflow sizing - Hurmet.md').read_text()).group(1))
T=(CIRC.density_intercept-rho)/CIRC.density_slope-273.15
assert round(T)==592
n,side,end,nom,highstress,_,_,combined=calc(f.thread_mm,f.per_long_edge-1,f.extra_per_end+1,x=(f.width_mm-GEN.salt.shell_od_mm)/2-f.edge_distance_mm)
P=.1*197*max(side,end)/1000
F=1.1*nom+P
assert n==64 and isclose(F,combined*.192) and isclose(nom*1.1,highstress*.192)
pitch=2.5
def area_per_mm(d,delta):
    return pi*d*(.5+delta/(sqrt(3)*pitch))
rim=area_per_mm(17.623,17.623-16.600)
stud=area_per_mm(15.744,16.164-15.744)
assert isclose(rim,40.76205,abs_tol=1e-5) and round(F,1)==64.3
def row(cells):return '<tr>'+''.join(f'<td>{v}</td>' for v in cells)+'</tr>'
rows=''
for L in (7.5,30,31,33.5,36):
    a=rim*L
    rows+=row([f'{L:g}',f'{L/pitch:g}',f'{a:,.0f}',f'{F*1000/a:.1f}',f'{F*1000/(stud*L):.1f}',f'{.6*62*a/1000:.1f}'])
cases=''
for time,smt in [('1,000',102),('10,000',91),('30,000',75),('100,000',62),('300,000',51)]:
    tau=.6*smt
    cases+=row([time,f'{tau:.1f}',f'{tau*rim*36/1000:.1f}',f'{tau*rim*31/1000:.1f}',f'{1000*F/(tau*rim):.1f}'])
assert round(.6*62*rim*36/1000,1)==54.6
assert round(1000*F/(.6*62*rim),1)==42.4
page=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Upper salt manifold | Tapped rim check</title>
<style>
body{{font:17px/1.52 system-ui;color:#163145;max-width:990px;margin:3em auto;padding:0 4% 4em}}
h1,h2{{line-height:1.2}} h2{{margin-top:1.8em;font-size:1.3em}}header,a{{color:#006957}}
header{{letter-spacing:.07em;font-size:.84em;font-weight:700}}aside{{padding:1em 1.2em;background:#fff2dd;border-left:4px solid #be611d}}
section{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;font-size:.92em}}
td,th{{text-align:right;padding:.52em .7em;border-bottom:1px solid #c4d4dd}}th{{background:#164057;color:white}}
th:first-child,td:first-child{{text-align:left}}tr:nth-child(even){{background:#eef6f7}}
.controls{{background:#e8f4f1;padding:1em;display:flex;flex-wrap:wrap;gap:1em}}label,output{{font-weight:600}}
output{{width:100%}}select,input{{display:block;font:inherit;max-width:13em}}small{{color:#486173}}
</style>
<header>FAST SALT SYSTEM &nbsp; / &nbsp; STEAM GENERATOR &nbsp; / &nbsp; D-094</header>
<h1>Can the 55 mm rim hold an M18 stud?</h1>
<aside><b>Keep 36 mm for layout. Hot service remains open.</b> With 36 mm of fully formed threads, the estimated average rim shear is {F*1000/(36*rim):.1f} MPa at {F:.1f} kN. The 600 °C comparison value falls from 61.2 MPa at 1,000 h to 37.2 MPa at 100,000 h. The full load is assumed sustained for this comparison.</aside>
<p>The <a href="https://github.com/FastSaltSystem/fastSaltModels/blob/ed8ed3d5b41a1b80fe2ddf4e38979708a0aeace8/docs/sg-removable.md">Blender model guide</a> reserves 36 mm of insertion in a 43 mm blind envelope. The 7 mm tip gap and 12 mm floor are geometric. Specify the minimum overlap of fully formed threads after chamfers, runout, drill point and tolerances. Two pitches lost would leave 31 mm. Inspect the actual tap and stud drawing before assigning credit.</p>
<p><a href="worksheet.html">Open the Hurmet calculation</a></p>
<h2>What the joint must carry</h2>
<p>The <a href="../../modular-generator/upper-covers/README.md">64-stud study</a> uses the 3/16-inch spring-energized C-ring with a 30% shape allowance, 85.4 mm controlling pitch, outer-edge reaction and ±10% preload scatter. The assembly estimate is <b>{nom:.1f} kN</b> per stud, rising to {1.1*nom:.1f} kN at the high end. Adding the full tributary pressure force of {P:.2f} kN at 1 bar gauge gives <b>{F:.1f} kN</b>. This represents {combined:.0f} MPa on the 192 mm² stud tensile area. Hot differential expansion, compliance and relaxation can change this force in either direction.</p>
<p>The <a href="../../counterflow/Counterflow%20sizing%20-%20Hurmet.md">crossover density</a> gives {T:.1f} °C salt using the <a href="../../counterflow/counterflow-sizing/thermal.py">project density relation</a>. Assume a 316H fixed rim at 600 °C. The actual metal temperature and stud specification are open. Alloy 718 in the seal description applies to the seal.</p>
<h2>Effective engagement and average shear</h2>
<section><table><tr><th>Full threads<br>mm</th><th>Pitches</th><th>Rim area<br>mm²</th><th>Rim shear<br>MPa</th><th>Stud thread<br>shear, MPa</th><th>Rim comparison<br>kN at 100,000 h</th></tr>{rows}</table></section>
<p>The first few threads carry much of the initial load. Subsequent threads permit redistribution as the leading threads deform. <a href="https://ntrs.nasa.gov/api/citations/20050180634/downloads/20050180634.pdf#page=15">NASA thread load distribution</a> explains why that initial concentration cannot establish the total capacity. Three pitches would require an average rim shear of {F*1000/(7.5*rim):.0f} MPa. The 600 °C Type 316 yield reference of 114 MPa gives approximately {114/sqrt(3):.1f} MPa in pure shear by von Mises. Even at 36 mm the average cannot resolve local yielding.</p>
<h2>Sensitivity to time at 600 °C</h2>
<section><table><tr><th>Exposure<br>hours</th><th>0.6 S<sub>mt</sub><br>MPa</th><th>36 mm<br>kN</th><th>31 mm<br>kN</th><th>Full length for {F:.1f} kN<br>mm</th></tr>{cases}</table></section>
<p>For an intentionally stringent comparison, treat the whole assumed hot force as sustained primary shear. Pressure alone contributes {P*1000/(36*rim):.2f} MPa on the 36 mm rim threads. Preload can relax. Its classification and redistribution need an actual joint analysis. These illustrative durations are independent cases and give no prediction of failure time. The 42.4 mm result at 100,000 h leaves only 0.6 mm in the existing blind envelope for all other features.</p>
<h2>Try a different retained load</h2>
<div class="controls"><label>Full overlap, mm<input id="length" type="number" min="1" max="43" step="0.5" value="36"></label>
<label>Hot preload / high assembly<input type="range" id="ratio" min="0" max="130" step="1" value="100"><span id="pct"></span></label>
<label>Exposure at 600 °C<select id="stress"><option value="102">1,000 h</option><option value="91">10,000 h</option><option value="75">30,000 h</option><option value="62" selected>100,000 h</option><option value="51">300,000 h</option></select></label>
<output id="result"></output></div>
<p>Reduced preload may also unload the seal. Confirm the minimum residual clamp force from the shaped seal’s unloading curve and hot joint stiffness. This comparison gives no credit for a lower preload unless sealing can be demonstrated.</p>
<h2>Method and limits</h2>
<p>For effective length L and pitch p = 2.5 mm, use A = π d L [0.5 + Δ/(√3 p)] and average shear F/A. The rim uses d = 17.623 mm and Δ = d − 16.600 mm. The stud uses d = 15.744 mm and Δ = 16.164 mm − d. See <a href="https://ntrs.nasa.gov/api/citations/19900012727/downloads/19900012727.pdf#page=41">NASA TM-100395</a> and <a href="https://media.bossard.com/global-en/-/media/bossard-group/website/documents/technical-resources/en/f_079_en.pdf#page=2">Bossard ISO thread limits</a>. The 6g/6H dimensions are a trial assumption. The table covers normal M18 engagement of 10–30 mm. Confirm limits for the longer fit, coatings and thermal mismatch.</p>
<p>Reference only — <a href="https://www.asme.org/codes-standards/find-codes-standards/bpvc-iii-5-bpvc-section-iii-rules-construction-nuclear-facility-components-division-5-high-temperature-reactors/2023/print-book">ASME BPVC III.5 (2023)</a>, HBB-3227.2 and Tables HBB-I-14.3B and HBB-I-14.5. This combines a geometric area estimate and an average primary shear benchmark. Check applicability, local maximum shear, rim dilation, thermal cycling, creep, stud allowable stresses and bolting requirements including HBB-3230 separately. D-094 selects the layout only.</p>
<script>
const get=id=>document.getElementById(id);
function update(){{
 let l=Number(get("length").value), r=Number(get("ratio").value), tau=.6*Number(get("stress").value);
 get("pct").textContent=r+"%";
 let load={P}+{1.1*nom}*r/100, area={rim}*l;
 get("result").textContent=l>0&&l<=43 ? "Stud force "+load.toFixed(1)+" kN · Rim shear "+(1000*load/area).toFixed(1)+" MPa · Comparison "+tau.toFixed(1)+" MPa · Load ratio "+(1000*load/area/tau).toFixed(2) : "Enter a positive overlap up to 43 mm.";
}}
document.addEventListener('input',update);update()
</script></html>"""
(OUT/'index.html').write_text(page)
print('Checked',T,nom,F,rim,stud)

worksheet = """---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
saveDate: 2026-12-31
---------------

# Upper salt cover studs

=format = "h3"

D-094. One five-section module has two covers with 64 retained M18 studs each. This comparison uses the most heavily loaded pitch and assumes full retention of the high assembly preload.

## Load per stud

The trial seating load includes a 30% allowance for ring shape. The lever ratio assumes an outer edge reaction. The pressure input is gauge pressure.

=SeatLine = {seat:.13g} N/mm

=Spacing = {space:.13g} mm

=Lever = 42 mm

=Arm = 25.5 mm

=Scatter = 0.1

=Pressure = 1 bar

=HalfWidth = 197 mm

>Nominal = SeatLine * Spacing * Lever / (Arm * (1 - Scatter)) = %% kN

>Opening = Pressure * HalfWidth * Spacing = %% kN

>HighLoad = Nominal * (1 + Scatter) + Opening = %% kN

## Blind hole and assumed overlap

The floor and tip space are nominal. The shear estimate credits the full insertion length. Losing two pitches illustrates the sensitivity to incomplete threads.

=Thickness = 55 mm

=Depth = 43 mm

=Insertion = 36 mm

=Pitch = 2.5 mm

>FloorStock = Thickness - Depth = %% mm

>TipGap = Depth - Insertion = %% mm

>Reduced = Insertion - 2 * Pitch = %% mm

## Average thread shear

Trial diameters for the tapped rim. The average hides the load concentration at the first engaged threads.

=Major = 17.623 mm

=Inner = 16.600 mm

>PerLength = π * Major * (0.5 + (Major - Inner) / (sqrt(3) * Pitch)) = %% mm

>RimArea = PerLength * Insertion = %% mm2

>RimShear = HighLoad / RimArea = %% MPa

>ReducedShear = HighLoad / (PerLength * Reduced) = %% MPa

## Time sensitivity

Assume a 316H rim at 600 °C and 100,000 h exposure. Treating the entire retained force as sustained primary shear is a sensitivity case. Effective overlap, creep redistribution, seal retention and the stud material remain open.

=ReferenceStress = 62 MPa

>Benchmark = 0.6 * ReferenceStress = %% MPa

>ComparisonLength = HighLoad / (PerLength * Benchmark) = %% mm
""".format(seat=1600*4.4482216152605/25.4*1.3,space=max(side,end))
refs=dict(Nominal=nom, Opening=P, HighLoad=F,
          FloorStock=g['clearance_mm']['blind_bottom_stock'],
          TipGap=g['clearance_mm']['tip_to_hole_bottom'], Reduced=36-2*pitch,
          PerLength=rim, RimArea=rim*36, RimShear=1000*F/(rim*36),
          ReducedShear=1000*F/(rim*31), Benchmark=.6*62,
          ComparisonLength=1000*F/(rim*.6*62))
(OUT/'source.txt').write_text(worksheet)
(OUT/'refs.json').write_text(json.dumps(refs,indent=2))
