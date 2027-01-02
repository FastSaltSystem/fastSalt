// Regression check of the gallery geometry and trial loads. The saved sheet
// remains editable. Run from this directory with HURMET_ENGINE and TEMML_ENGINE.
const fs = require('node:fs'), path = require('node:path')
const {pathToFileURL} = require('node:url')
const h = require('../../../calculations/hurmet_display.cjs').checkingEngine(require(process.env.HURMET_ENGINE))
const file = path.join(__dirname, 'Bottom tube sheets - Hurmet.md')
const out = path.join(__dirname,'outputs','bottom-tubesheets')
const pitch=49.2, hole=24.7, width=574, wall=20, L=width-wall, p=30
const clear=width-2*wall, f=(pitch-hole)/pitch, rows=365, cols=13
const area=width*rows*pitch-Math.PI*(hole/2)**2*rows*cols
const refs={
  ClearSpan:clear, Span:L, Length:rows*pitch/1000, HoleCount:rows*cols,
  RimLand:(clear-12*42-hole)/2, WebAcross:42-hole, WebAlong:pitch-hole, Fraction:f,
  TrialStress:6*(p*L**2/12)/100**2, SeamLoad:p*clear/2,
  ShellStress:p*clear/(2*wall),MetalArea:area/1e6
}
for (const [key,stress] of [['Water',120],['Steam',80]]) {
  // Equilibrium of one repeat. Dimensions in millimetres, forces in N.
  for (const [mode,span,net,div] of [['SolidFixed',L,pitch,12],
      ['Fixed',L,pitch-hole,12],['Simple',L,pitch-hole,8],['Clear',clear,pitch-hole,8]]) {
    const moment=p*pitch*span**2/div
    refs[mode+key]=Math.sqrt(6*moment/(net*stress))
  }
  refs[key+'Gap']=500-width/2-refs['Simple'+key]
  refs[key+'Mass']=area*refs['Simple'+key]*7850/1e9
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
  const mm=n=>Math.round(n)+' mm'
  const row=(label,w,s)=>'<tr><td>'+label+'</td><td>'+mm(w)+'</td><td>'+mm(s)+'</td></tr>'
  const summary=`<section><h2>Pressure bending estimates</h2>
<table><thead><tr><th>Edge and hole model</th><th>Feedwater</th><th>Steam</th></tr></thead><tbody>
${row('Fixed, solid reference',refs.SolidFixedWater,refs.SolidFixedSteam)}
${row('Fixed, net section',refs.FixedWater,refs.FixedSteam)}
${row('Free to rotate, net section',refs.SimpleWater,refs.SimpleSteam)}
</tbody></table><p>The current 100 mm sheets fall short even in the solid reference case. At the last row’s thicknesses, one pair of drilled sheets weighs about ${((refs.WaterMass+refs.SteamMass)/1000).toFixed(1)} tonnes. The steam chamber extends ${mm(-refs.SteamGap)} below floor level.</p>
<p><strong>Check the chamber walls too.</strong> At 30 MPa the 20 mm half-shell wall carries about ${Math.round(refs.ShellStress)} MPa average direct stress in this model. The comparison supports revisiting the cross section before choosing fabrication dimensions.</p></section>`
  html=html.replace('</h1>','</h1>'+summary)
  const css='section{background:#f1f7f7;padding:8px 20px;margin:20px 0}section h2{margin-top:8px;border:0}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{padding:.42em;text-align:right;border-bottom:1px solid #c8dcde}td:first-child,th:first-child{text-align:left}th{background:#153044;color:white}body{max-width:860px;margin:35px auto;padding:0 5%;font:17px/1.53 system-ui,sans-serif;color:#153044}h1,h2{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{body{font-size:11pt}h2{break-after:avoid}p{break-inside:avoid}}'
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'worksheet.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Bottom tube sheets</title><style>'+css+'</style><body>'+html+'</body></html>')
  if(process.argv.includes('--save'))fs.writeFileSync(file,saved)
  console.log('Checked twice',Object.keys(refs).length,'outputs',refs)
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
