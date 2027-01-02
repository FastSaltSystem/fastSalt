// Regression check of the gallery geometry and trial loads. The saved sheet
// remains editable. Run from this directory with HURMET_ENGINE and TEMML_ENGINE.
const fs = require('node:fs'), path = require('node:path')
const {pathToFileURL} = require('node:url')
const h = require('../../../calculations/hurmet_display.cjs').checkingEngine(require(process.env.HURMET_ENGINE))
// Check fixed project inputs. Areas in m² and bore dimensions in mm.
const file=path.join(__dirname,'Manifold flow area - Hurmet.md')
const out=path.join(__dirname,'outputs','manifold-flow-area')
const pi=Math.PI,semi=d=>pi*(d/2000)**2/2
const refs={Tubes:5110,TrialArea:semi(290),TrialLand:6.65}
for(const [n,q,density,v,existing] of [['Water',0.930885076075,764.509244639,3,.135776802911],
   ['Steam',9.66570638759,73.6283741527,25,.140885757662]]){
  const mass=q*density/6,area=mass/(density*v)
  const set=(k,val)=>{refs[n+k]=val}
  for(const [k,val] of Object.entries({Flow:q/6,Mass:mass,Minimum:area,Half:area/2,Bore:2000*Math.sqrt(area/pi),
    Velocity:q/(6*existing),Ratio:existing/area,Column:area*1e6/14,Trial:q/(12*semi(290)),Fraction:semi(290)/area}))set(k,val)
  let total=0
  for(const [key,count,width] of [['Seven',7,282],['Three',3,114],['Four',4,156]]){
    refs[key+'Width']=width
    refs[key+'Area']=semi(width)
    const flow=mass*count*365/(density*refs.Tubes)
    set(key+'Area',flow/v)
    let lo=0,hi=1000
    for(let j=0;j<60;j++){const mid=(lo+hi)/2;if(flow/semi(mid)>v)lo=mid;else hi=mid}
    set(key+'Diameter',hi)
    set(key+'Speed',flow/semi(width))
    if(count!==7)total+=2*flow
  }
  if(Math.abs(total-q/6)>1e-12||Math.abs(mass-118.61)>.01)throw Error('Flow mismatch')
}
refs.LargerArea=semi(305)
for(const n of ['Water','Steam']){
  refs[n+'Heavy']=1.1*refs[n+'Trial']
  refs[n+'Wide']=Math.sqrt(1.1)*refs[n+'SevenDiameter']
  refs[n+'Larger']=refs[n+'Heavy']*(290/305)**2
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
  const f=(x,d=2)=>x.toFixed(d)
  const rect=(x,y,w,h,c)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/>`
  let svg='<svg xmlns="http://www.w3.org/2000/svg" width="1050" height="430" viewBox="0 0 1050 430" font-family="Arial,sans-serif">'+
    rect(0,0,1050,430,'white')+label(20,37,'Clear cross section per generator',29,'start','#14364b',700)+
    label(20,75,'Total of both passages at the full-flow end, in cm². All bars use the same scale.',21)
  for(const [name,y] of [['Water',120],['Steam',282]]){
    svg+=label(20,y,name==='Water'?'Feedwater':'Steam',23,'start','#14364b',700)
    for(const [j,txt,area,c] of [[0,'Minimum',refs[name+'Minimum'],'#19796f'],[1,'Two 290 mm semicircles',2*refs.TrialArea,'#346792'],
      [2,'Single partition',refs[name+'Flow']/refs[name+'Velocity'],'#627485']]){
      const Y=y+14+j*38,w=area*4650
      svg+=label(20,Y+20,txt,20)+rect(260,Y,w,25,c)+label(271+w,Y+20,f(area*1e4,1),20,'start',c,600)
    }
  }
  svg+='</svg>'
  if (/NaN|undefined/.test(svg)) throw Error('Invalid plot')
  const row=(title,key,d=2)=>'<tr><td>'+title+'</td>'+['Water','Steam'].map(n=>'<td>'+f(refs[n+key],d)+'</td>').join('')+'</tr>'
  const summary=`<section><h2>Six generators at full duty</h2>
  <table><tr><th>Per generator</th><th>Feedwater</th><th>Steam</th></tr>
  ${row('Volume flow (m³/s)','Flow',3)}<tr><td>Target ceiling (m/s)</td><td>3</td><td>25</td></tr>
  ${row('Total minimum (m²)','Minimum',5)}${row('Minimum per equal half (m²)','Half',5)}
  ${row('Single-partition velocity (m/s)','Velocity')}</table></section>
  <a href="section.svg"><img style="width:100%;height:auto" src="section.svg" alt="Comparison of required and proposed open areas"></a>
  <h2>Two separate semicircles per service</h2><table><tr><th>Inside width and flow share</th><th>Water (m/s)</th><th>Steam (m/s)</th></tr>
  ${row('282 mm at 50%','SevenSpeed')}${row('290 mm at 50%','Trial')}${row('290 mm at 55%','Heavy')}${row('305 mm at 55%','Larger')}</table>
  <p>The steam passage needs ${f(refs.SteamSevenDiameter,1)} mm for half the flow or ${f(refs.SteamWide,1)} mm for a 55% share. The estimated widths apply to unobstructed semicircles. The 55% case is a sensitivity.</p>`
  html=html.replace('</h1>','</h1>'+summary)
  const css='section{background:#f1f7f7;padding:8px 20px;margin:20px 0}section h2{margin-top:8px;border:0}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{padding:.42em;text-align:right;border-bottom:1px solid #c8dcde}td:first-child,th:first-child{text-align:left}th{background:#153044;color:white}body{max-width:860px;margin:35px auto;padding:0 5%;font:17px/1.53 system-ui,sans-serif;color:#153044}h1,h2{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{body{font-size:11pt}h2{break-after:avoid}p{break-inside:avoid}}'
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'section.svg'),svg)
  fs.writeFileSync(path.join(out,'worksheet.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Manifold flow area</title><style>'+css+'</style><body>'+html+'</body></html>')
  if(process.argv.includes('--save'))fs.writeFileSync(file,saved)
  console.log('Checked twice',Object.keys(refs).length,'outputs',refs)
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
