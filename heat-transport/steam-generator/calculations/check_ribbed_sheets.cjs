// Regression check of the gallery geometry and trial loads. The saved sheet
// remains editable. Run from this directory with HURMET_ENGINE and TEMML_ENGINE.
const fs = require('node:fs'), path = require('node:path')
const {pathToFileURL} = require('node:url')
const hurmet = require('../../../calculations/hurmet_display.cjs').checkingEngine(require(process.env.HURMET_ENGINE))
const file = path.join(__dirname, 'Ribbed tube sheets - Hurmet.md')
const out = path.join(__dirname,'outputs','ribbed-tube-sheets')
const rows=365, p=49.2, d=24.7, b=p-d, w=12, h=50, wall=40
const length=rows*p, holeArea=rows*Math.PI*d*d/4, density=7.85e-6
const refs={Net:b,EdgeSpace:(b-w)/2,Overhead:85-31/2-h,Length:length/1000,
  HoleArea:holeArea/1e6,PlainMass:0,BaseMass:0,RibCount:6*(rows-1),RibLength:0}
// Integrate net rectangular cross sections about the pressure face and
// shift the resulting inertia to the centroid. Solve for the trial load.
function capacity(t,S){
  const a=b*t+w*h, c=(b*t*t+w*((t+h)**2-t*t))/(2*a)
  const J=(b*t**3+w*((t+h)**3-t**3))/3-a*c*c
  return S*J/Math.max(c,t+h-c)
}
for(const [name,n,qty] of [['Outer',4,2],['Center',5,1]]){
  const span=(n-1)*42+30+wall, width=span+wall
  refs[name+'Span']=span; refs[name+'Width']=width
  const area=width*length-n*holeArea
  refs[name+'Metal']=area/1e6
  refs.RibLength+=2*qty*(rows-1)*width/1000
  const moment=30*p*span**2/8
  for(const [kind,S] of [['Water',120],['Steam',80]]){
    const plain=Math.sqrt(6*moment/(S*b))
    let t=plain
    for(let j=0;j<14;j++) t-=(capacity(t,S)-moment)/((capacity(t+0.01,S)-capacity(t-0.01,S))/0.02)
    refs['Plain'+name+kind]=plain
    refs['Rib'+name+kind]=t
    refs.PlainMass+=qty*area*plain*density
    refs.BaseMass+=qty*area*t*density
  }
}
refs.SeamLength=2*refs.RibLength
refs.RibMass=refs.RibLength*1000*w*h*density
refs.CombinedMass=refs.BaseMass+refs.RibMass
refs.NetSaving=refs.PlainMass-refs.CombinedMass
refs.SavedFraction=refs.NetSaving/refs.PlainMass
refs.AddedDepth=refs.RibCenterSteam+h-refs.PlainCenterSteam
async function run(){
  const t=await import(pathToFileURL(process.env.TEMML_ENGINE).href)
  globalThis.temml=t.default.default || t.default
  let text=fs.readFileSync(file,'utf8')
  for(let i=0;i<2;i++){
    text=await hurmet.updateAndSave(text)
    for(const [name,ref] of Object.entries(refs)){
      const line=text.split('¢').find(x=>x.includes(' '+name+' = '))
      const m=line?.match(/〔([^〕]+)〕/)
      const val=Number(m?.[1].replaceAll(',','').replace('−','-'))
      if(!Number.isFinite(val)||Math.abs(val-ref)>1e-7*Math.abs(ref))
        throw Error(name+' expected '+ref+' found '+line)
    }
  }
  const saved=await hurmet.forDisplay(text)
  let html=await hurmet.hurmet2html(saved)
  if(/NaN|Error\.|<merror/.test(html+saved))throw Error('Rendering error')
  html=html.replace(/href=(["'])(?!https?:|#)/g,'href=$1../../')
  const lines=['OuterWater','CenterWater','OuterSteam','CenterSteam'].map(k=>{
    const t=refs['Plain'+k], a=refs['Rib'+k]
    return '<tr><td>'+k.replace(/(Water|Steam)/,' $1')+'</td><td>'+t.toFixed(1)+'</td><td>'+a.toFixed(1)+'</td><td>'+(t-a).toFixed(1)+'</td><td>'+(a+h).toFixed(1)+'</td></tr>'
  }).join('')
  const section=`<svg xmlns="http://www.w3.org/2000/svg" width="800" height="595" viewBox="0 0 800 595" style="max-width:100%;height:auto" font-family="Arial, sans-serif" fill="#153044" font-size="17">
  <rect width="800" height="595" fill="#f1f7f7"/>
  <text x="18" y="22" font-weight="bold">Looking along a rib across the sheet</text>
  <g transform="translate(0,73)"><g stroke="#2475ab" stroke-width="8" fill="white">
  <rect x="127.6" y="26" width="88" height="433"/><rect x="324.4" y="26" width="88" height="433"/></g>
  <path fill="#8da4b7" d="M45 465v-52h77.2v52zM221 465v-52h98v52zM417.8 465v-52H486v52z"/>
  <path fill="#10776e" d="M246 213h48v200h-48z"/>
  <ellipse cx="270" cy="73" rx="30" ry="70" fill="#e98030"/>
  <path d="M294 213H531 M294 413H531 M456 438H531 M416 117H531 M300 73H531" stroke="#6c8692" fill="none"/>
  <text x="544" y="70">Salt tube, 31 mm high</text>
  <text x="544" y="122">Water or steam tube</text>
  <text x="544" y="218">Rib, 12 × 50 mm</text>
  <text x="544" y="418">Tube-side face</text>
  <text x="544" y="443">Base plate, cropped</text>
  <text x="18" y="498">6.25 mm each side to hole edge. Weld profiles and tolerances excluded.</text>
  </g></svg>`
  const intro=`<section><h2>Thinner plate, almost the same weight</h2>
  <p>Trial dimensions in mm for the three-manifold arrangement with 40 mm walls. The base thickness excludes the rib. Overall depth includes the rib.</p>
  <div style="overflow-x:auto"><table><tr><th>Position</th><th>Plain</th><th>Ribbed base</th><th>Reduction</th><th>Overall depth</th></tr>${lines}</table></div>
  <p>Drilled plates fall from ${(refs.PlainMass/1000).toFixed(2)} to ${(refs.BaseMass/1000).toFixed(2)} tonnes. The ribs add ${(refs.RibMass/1000).toFixed(2)} tonnes. Net saving per generator before welding is ${Math.round(refs.NetSaving)} kg, or ${(100*refs.SavedFraction).toFixed(2)}%.</p>
  ${section}<p>The salt crossing shown uses the existing bundle geometry. Its underside clears the top of the proposed rib by 19.5 mm. Exact crossings need to be checked again after spreading the three banks.</p></section>`
  html=html.replace('</h1>','</h1>'+intro)
  const css='section{background:#f1f7f7;padding:8px 20px;margin:20px 0}section h2{margin-top:8px;border:0}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{padding:.42em;text-align:right;border-bottom:1px solid #c8dcde}td:first-child,th:first-child{text-align:left}th{background:#153044;color:white}body{max-width:860px;margin:35px auto;padding:0 5%;font:17px/1.53 system-ui,sans-serif;color:#153044}h1,h2{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{body{font-size:11pt}h2{break-after:avoid}p{break-inside:avoid}}'
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'section.svg'),section)
  fs.writeFileSync(path.join(out,'worksheet.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ribbed tube sheets</title><style>'+css+'</style><body>'+html+'</body></html>')
  if(process.argv.includes('--save'))fs.writeFileSync(file,saved)
  console.log('Checked twice',Object.keys(refs).length,'outputs',refs)
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
