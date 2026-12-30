import json
from pathlib import Path
q=json.loads(Path('estimate.json').read_text())
a,b=q['cases'].values()
def row(n,x,y,style=''):
 return f'<tr class="{style}"><td>{n}</td><td>{x/1000:.2f}</td><td>{y/1000:.2f}</td></tr>'
lines=''.join(row(k,a['rows'][k],b['rows'][k]) for k in a['rows'])
lines+= ''.join(row(n,a[k],b[k],style) for n,k,style in [('Modeled and estimated parts','net','total'),('Unmodeled fittings and welds · 5%','allowance',''),('Module dry mass','dry','total'),('Shipping frame · 8% of dry mass','frame',''),('Framed package','gross','total')])
page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Counterflow generator • Shipping study</title>
<style>
*{box-sizing:border-box}body{background:#f1f5f6;color:#153447;font:16px/1.52 system-ui,sans-serif;margin:auto;max-width:1050px;padding:4vw 3vw}h1,h2,h3{line-height:1.16;text-wrap:balance}h1{font-size:clamp(2rem,4vw,3.2rem);margin:.35em 0}h2{font-size:1.5rem;margin:1.5em 0 .7em}section{background:white;border:1px solid #d6e1e5;padding:1.4em 1.7em;margin:1em 0;border-radius:10px}h3,section h2{margin-top:0}a{color:#006865}header{display:flex;justify-content:space-between;color:#206666;gap:12px;flex-wrap:wrap}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}td,th{padding:7px 9px;text-align:right;border-bottom:1px solid #deeaec}td:first-child,th:first-child{text-align:left}th{background:#163e51;color:white}.total{background:#dfefed;font-weight:650}small{color:#445f70}label{display:block}input{vertical-align:middle;accent-color:#08776d}output{font-weight:bold}.pair{display:grid;grid-template-columns:1fr 1fr;gap:20px}.mass{color:#03675f;font-size:2.4rem;font-weight:680}.bar{height:14px;display:flex;margin:10px 0;background:#edf3f5}.bar span{background:#157d78}.bar b{background:#e49b42}li{margin:.5em 0}details{margin-top:1.1em}summary{font-weight:650;cursor:pointer}p:last-child{margin-bottom:0}@media(max-width:660px){.pair{grid-template-columns:1fr}section{padding:.85em}td,th{padding:.4em;font-size:.88rem}}@media print{body{background:#fff;padding:0;font-size:11px}section{break-inside:avoid}input{display:none}}
</style><header><b>FAST SALT SYSTEM &nbsp; / &nbsp; STEAM GENERATORS</b><a href="worksheet.html">Open Hurmet calculation →</a></header>
<h1>Shipping a 50-section generator</h1>
<p>Compare independent modules laid horizontally, with the 10 m straight tube legs along the trailer. All eight local tube sheets and their half-round manifolds travel with the module. The external headers, casing and insulation ship separately.</p>
<section><div class="pair" id="compare"></div><div class="pair" style="margin-top:1.3em"><label>Unmodeled detail <input id="detail" type="range" min="0" max="15" value="5"> <output id="vd"></output></label><label>Shipping fixture <input id="frame" type="range" min="0" max="20" value="8"> <output id="vf"></output></label></div>
<label><input type="checkbox" id="alloys"> Compare 740H water tubes and C-276 salt tubes</label>
<label><input type="checkbox" id="fork"> Include full-size end elbows, Ys and reducers on every module</label>
<label><input type="checkbox" id="turn"> Turn the package 90° about its long axis</label>
<p><button id="reset">Reset assumptions</button> <small>Controls affect only the comparison above. All weights are metric tonnes.</small></p></section>
<section><h2>Dry mass breakdown at the starting assumptions</h2><table><tr><th>Component</th><th>Five sections (t)</th><th>Ten sections (t)</th></tr>ROWS</table>
<p>The starting point uses 7,850 kg/m³ throughout, consistent with the structural study. Closed Blender meshes supply metal volumes for the 334 tubes per section, drilled sheets, half shells, supports and end fittings. The 10 m repeat includes the ends inside the plates. Hole-area checks agree with the measured sheet masses to within 0.2%. Covers and weights are layout allowances. The 5% and 8% additions are estimates, not specified lifting margins.</p></section>
<section><h2>What determines shipping size?</h2>
<table><tr><th>Dimension</th><th>Five (m)</th><th>Ten (m)</th></tr>
<tr><td>Tube bank at 442.8 mm pitch</td><td>2.214</td><td>4.428</td></tr>
<tr><td>Bank with 800 mm extension and two 68 mm cover projections</td><td>3.150</td><td>5.364</td></tr>
<tr><td>Across the lower salt half shells</td><td>2.638</td><td>2.638</td></tr>
<tr><td>Across proposed short salt nozzles</td><td>2.900</td><td>2.900</td></tr>
<tr><td>Base to local gas tube</td><td>15.050</td><td>15.050</td></tr></table>
<p>Allow 500 mm total length, 200 mm total width and 350 mm height for supports and protection. No truck or trailer is included. The 2.90 m nozzle span assumes 131 mm of projection beyond each salt chamber. Four 200 mm long water and steam stubs remain over the extended sheets. Floor anchors are loose. A shipping fixture, lift plan and route have yet to be selected.</p>
<p>Five-section modules use three upper crossovers apiece, giving 30 per generator. Ten-section modules retain five apiece and 25 total. The shorter package needs a revised port pattern. Neither option has been checked for local port spacing, thermal motion or flow sharing. Repeating the extensions and covers end to end gives 31.50 m or 26.82 m before access gaps, compared with 22.94 m for the earlier continuous secondary chambers without covers. The later five-section layout moved the connections and removed the extensions.</p></section>
<section><h2>Separate shipments for one generator</h2><table><tr><th>Reference hardware</th><th>Tonnes</th></tr>SHARED</table><p>The original envelope gives about 166 t in common equipment before external feedwater and steam distribution, gas collector, exhaust hood, dampers, ducts and gallery structure. Do not add this weight to an individual lift. The two stepped salt trunks use 25 mm walls, the 325 mm bore drops use 15 mm walls, and casing plates use their illustrated thicknesses. Insulation uses 853 m² of outside area, 400 mm wool at 145 kg/m³ and two 3 mm metal faces. These estimates change with module spacing.</p>
<details><summary>Calculation files and material data</summary><p><a href="Steam%20generator%20shipping%20modules%20-%20Hurmet.md">Hurmet source</a> · <a href="estimate.py">Calculation script</a> · <a href="estimate.json">Mass table</a> · <a href="parts.json">Blender measurements</a> · <a href="export.py">Mesh export</a></p>
<p>The earlier insulated gallery supplies geometry. <a href="https://www.specialmetals.com/documents/technical-bulletins/inconel/inconel-alloy-740h.pdf">Special Metals 740H</a> gives 8,050 kg/m³. <a href="https://haynesintl.com/en/alloys/alloy-portfolio/corrosion-resistant-alloys/hastelloy-c-276/">Haynes C-276</a> gives 8,890 kg/m³. The alternative changes tube density only.</p></details></section>
<script>
const data=DATA, id=n=>document.getElementById(n);
function update(){
 const d=+id('detail').value,f=+id('frame').value,t=id('turn').checked,y=id('fork').checked;
 id('vd').textContent=d+'%';id('vf').textContent=f+'%';
 id('compare').innerHTML=Object.values(data).map(q=>{
 let mass=(q.net+(y?(q.alt-q.dry)/1.05:0)+(id('alloys').checked?q.changed/1.05:0))*(1+d/100)/1000, gross=mass*(1+f/100),z=y?q.altDepth:q.depth;
 let w=(t?q.span:z)+.2,h=(t?z:q.span)+.35;
 return `<div><h3>${q.n} sections · ${q.units} loads per generator</h3><div class="mass">${gross.toFixed(1)} t</div><div>Framed package · ${mass.toFixed(1)} t dry</div><div class="bar"><span style="width:${mass/2}%"></span><b style="width:${(gross-mass)/2}%"></b></div><b>15.55 × ${w.toFixed(2)} × ${h.toFixed(2)} m</b><br><small>Length × width × height, excluding trailer</small></div>`
 }).join('')
}
document.querySelectorAll('input').forEach(e=>e.oninput=update);
id('reset').onclick=()=>{id('detail').value=5;id('frame').value=8;document.querySelectorAll('[type=checkbox]').forEach(e=>e.checked=false);update()};update()
</script></html>"""
Path('index.html').write_text(page.replace('ROWS',lines).replace('SHARED',''.join(f'<tr><td>{n}</td><td>{x/1000:.1f}</td></tr>' for n,x in q['shared'].items())).replace('DATA',json.dumps(q['cases'])))
