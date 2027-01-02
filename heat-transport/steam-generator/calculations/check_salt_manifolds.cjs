// Regression check of the gallery geometry and trial loads. The saved sheet
// remains editable. Run from this directory with HURMET_ENGINE and TEMML_ENGINE.
const fs = require('node:fs'), path = require('node:path')
const {pathToFileURL} = require('node:url')
const h = require('../../../calculations/hurmet_display.cjs').checkingEngine(require(process.env.HURMET_ENGINE))
// Reference mesh dimensions in mm. Recompute the integral area in horizontal bands.
const file=path.join(__dirname,'Salt manifold check - Hurmet.md')
const out=path.join(__dirname,'outputs','salt-manifolds')
const pi=Math.PI,area=(124*535+(124+624)*1250/2+624*1050)/1e6
const model=path.resolve(__dirname,'../../../geometry/outputs/sg-detail/checks.json')
const half=pi*.396**2/8
if(fs.existsSync(model)){
  const m=JSON.parse(fs.readFileSync(model))
  if(Math.abs(m.integral_clear_area_m2-area)>1e-7||Math.abs(m.salt_half_area_m2-half)>1e-7||
    m.salt_paths!==3276||m.salt_taps_per_side!==8||m.tap_bore_mm!==360||m.pitch_mm[1]!==49.2||
    m.available_pitch_mm!==2685.1)throw Error('Update inputs after geometry change')
}
const metal=17.958*.426-3276*pi*.01235**2
const refs={Normal:18500/6,Higher:3700,Ratio:1.2,Header:pi/4,Compact:half,TapTotal:8*pi*.18**2,
  Ends:3276*pi*.01**2,Ovals:3276*pi*.0055*.0135,Fraction:24.5/49.2,CompactSpan:411,Metal:metal,Mass:metal*.03*7850,
  BackThreshold:1000*50*(25**2/6)/(2835**2/12),SaltVolume:area*35.916}
for(const [n,d] of [['Hot',1611.165],['Cold',1656.245]]){
  refs[n+'Density']=d
  refs[n+'Flow']=refs.Normal/d
  refs[n+'Minimum']=refs.Normal/(d*3)
  refs[n+'HighMinimum']=refs.Higher/(d*3)
  for(const [k,a] of Object.entries({Integral:area,Branch:refs.Header,Compact:half,Takeoff:refs.TapTotal,Bay:half*16,Ends:refs.Ends,Ovals:refs.Ovals})){
    refs[n+k]=refs.Normal/(d*a);refs[n+k+'High']=refs.Higher/(d*a)
  }
}
for(const [n,l] of [['Integral',401],['Compact',411],['Full',426]]){
  for(const [m,c] of [['Simple',8],['Fixed',12]]){
    const moment=49.2*l*l/c
    const stress=moment/(24.5*30**2/6)
    refs[n+(c===8?'Bend':'FixedStress')]=stress
    refs[n+m]=Math.sqrt(6*moment/(24.5*50))
    refs[n+'Lower'+m]=Math.sqrt(6*.25*moment/(24.5*50))
  }
}
async function run(){
  const t=await import(pathToFileURL(process.env.TEMML_ENGINE).href)
  globalThis.temml=t.default.default || t.default
  let text=fs.readFileSync(file,'utf8')
  for(let i=0;i<2;i++){
    text=await h.updateAndSave(text)
    for(const [name,ref] of Object.entries(refs)){
      const line=text.split('¢').find(x=>x.includes(' '+name+' = '))
      const m=line?.match(/〔([^〕]+)〕/)
      const val=Number(m?.[1].replaceAll(',','').replace('−','-'))
      if(!Number.isFinite(val)||Math.abs(val-ref)>1e-7*Math.abs(ref))
        throw Error(name+' expected '+ref+' found '+line)
    }
  }
  const saved=await h.forDisplay(text)
  let html=await h.hurmet2html(saved)
  if(/NaN|Error\.|<merror/.test(html+saved))throw Error('Rendering error')
  html=html.replace(/href=(["'])(?!https?:|#)/g,'href=$1../../')
  const label=(x,y,t,z=19,anchor='start',color='#17354b',wt=400)=>
    `<text x="${x}" y="${y}" font-size="${z}" text-anchor="${anchor}" fill="${color}" font-weight="${wt}">${t}</text>`
  const stroke=(p,c,thick=1.5,dash='none')=>`<path d="${p}" fill="none" stroke="${c}" stroke-width="${thick}" stroke-dasharray="${dash}"/>`
  const mm=v=>v.toFixed(1),speed=v=>v.toFixed(2)
  const rect=(x,y,w,h,c)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/>`
  let svg='<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="340" viewBox="0 0 1080 340" font-family="Arial,sans-serif">'+rect(0,0,1080,340,'white')+
    label(20,43,'Tube-sheet thickness at 1 MPa differential',30,'start','#17354b',700)+
    label(20,79,'Net steel thickness in mm under two support assumptions. The current model uses 30 mm.',21)
  for(const [i,key,title] of [[0,'Integral','Integral, 401 mm'],[1,'Compact','Compact, 411 mm'],[2,'Full','Full height, 426 mm']]){
    const y=132+i*69
    svg+=label(20,y+5,title,21)
    for(const [k,dy,c] of [['Fixed',-22,'#02766c'],['Simple',4,'#315988']]){
      const t=refs[key+k]
      svg+=rect(264,y+dy,t*9,20,c)+label(272+t*9,y+dy+17,mm(t),19)
    }
  }
  svg+=stroke('M534 97V305','#cf5524',3,'6 4')+label(535,329,'30 mm',18,'middle','#b63e0d',700)+
    label(702,328,'Fixed edges',19,'start','#02766c',700)+label(854,328,'Simple supports',19,'start','#315988',700)+'</svg>'
  const row=(key,t)=>'<tr><td>'+t+'</td>'+['Hot','Cold'].flatMap(n=>['','High'].map(h=>'<td>'+speed(refs[n+key+h])+'</td>')).join('')+'</tr>'
  const summary=`<section><h2>Mean velocity in m/s</h2>
  <p>At full duty one generator receives ${refs.HotFlow.toFixed(3)} m³/s of hot salt. At 3 m/s this requires ${refs.HotMinimum.toFixed(3)} m² of longitudinal flow area. The 60% case means one generator takes 60% of the flow in its two-generator circuit.</p>
  <table><tr><th>Location</th><th>Hot 50%</th><th>Hot 60%</th><th>Cold 50%</th><th>Cold 60%</th></tr>
  ${row('Branch','1 m branch')}${row('Integral','Integral chamber')}${row('Compact','Compact, one end')}${row('Takeoff','Eight 360 mm taps')}${row('Bay','Compact, half bay')}${row('Ends','Round tube ends')}${row('Ovals','Oval crossings')}</table>
  <p>The tall chamber has enough gross area. The compact half shell relies on distributed connections. Neither case establishes flow uniformity. The oval hot passage is at the target in the higher-flow case.</p></section>
  <a href="section.svg"><img style="width:100%;height:auto" src="section.svg" alt="Sheet estimates at 1 MPa"></a>
  <p>The 30 mm sheets fall short at the provisional 1 MPa differential. The separate 25 mm back wall of the tall chamber also needs a support assessment. Confirm the pressure basis and the restraint before assigning thicknesses.</p>`
  if(/NaN|undefined/.test(svg+summary))throw Error('Invalid preview')
  html=html.replace('</h1>','</h1>'+summary)
  const css='section{background:#f1f7f7;padding:8px 20px;margin:20px 0}section h2{margin-top:8px;border:0}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{padding:.42em;text-align:right;border-bottom:1px solid #c8dcde}td:first-child,th:first-child{text-align:left}th{background:#153044;color:white}body{max-width:860px;margin:35px auto;padding:0 5%;font:17px/1.53 system-ui,sans-serif;color:#153044}h1,h2{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{body{font-size:11pt}h2{break-after:avoid}p{break-inside:avoid}}'
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'section.svg'),svg)
  fs.writeFileSync(path.join(out,'worksheet.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Salt manifold check</title><style>'+css+'</style><body>'+html+'</body></html>')
  if(process.argv.includes('--save'))fs.writeFileSync(file,saved)
  console.log('Checked twice',Object.keys(refs).length,'outputs',refs)
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
