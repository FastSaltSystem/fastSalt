// Regression check of the gallery geometry and trial loads. The saved sheet
// remains editable. Run from this directory with HURMET_ENGINE and TEMML_ENGINE.
const fs = require('node:fs'), path = require('node:path')
const {pathToFileURL} = require('node:url')
const h = require('../../../calculations/hurmet_display.cjs').checkingEngine(require(process.env.HURMET_ENGINE))
// Keep the inputs fixed to reproduce the reviewed 7+7 arithmetic.
const file=path.join(__dirname,'Single partition - Hurmet.md')
const out=path.join(__dirname,'outputs','single-partition')
const pi=Math.PI,air=[[2,5,9,12],[3,6,8,11]]
const counts=Array.from({length:14},(_,i)=>air.reduce((n,row)=>
  n+[i,i+1].filter(x=>x>=1&&x<=13&&!row.includes(x)).length,0))
if(counts.join()!=='2,3,2,3,3,2,3,3,2,3,3,2,3,2')throw Error('Air pattern changed')
const refs={Length:17.958,Holes:5110,SaltTubes:3276,AirTubes:2912,Clear:282,
  Removed:5110*pi*.01235**2,Ligament:24.5/49.2,Load:16920,Reaction:8460,
  TrialStress:211.5,WaterWeb:70.5,SteamWeb:105.75,CommonWeb:105.75,WaterHigher:88.125,SteamHigher:132.1875}
function section(s,w){
  const r=282+w/2
  // Solve for the complete cylinder outer radius using bore stress.
  let lo=r,hi=3*r
  for(let j=0;j<64;j++){
    const m=(lo+hi)/2
    if(30*(m*m+r*r)/(m*m-r*r)>s)lo=m;else hi=m
  }
  let web=0
  const dx=w/10000
  for(let j=0;j<10000;j++)web+=dx*Math.sqrt(r*r-((j+.5)*dx-w/2)**2)
  const span=(r+hi)/2,plate=Math.sqrt(6*(30*span*span/8)/refs.Ligament/s)
  const skin=pi*(hi*hi-r*r)/2,kg=17.958*7850/1e6
  const sheet=(2*hi-14*pi*12.35**2/49.2)*plate
  return {Pitch:w+30,Radius:r,Wall:hi-r,Width:2*hi,Span:span,Plate:plate,WebArea:web,
    Flow:(pi*r*r/2-web)/1e6,SkinArea:skin,SkinMass:skin*kg,WebMass:web*kg,SheetMass:sheet*kg,
    Bank:(sheet+skin+web)*kg,Depth:plate+hi,Gap:500-plate-hi}
}
for(const [name,s,w] of [['Water',120,70.5],['Steam',80,105.75],['Common',120,105.75]]){
  const c=section(s,w)
  for(const [k,v] of Object.entries(c))refs[name+k]=v
  if(name!=='Common'){
    refs[name+'Ratio']=c.Width/(2*c.Radius)
    refs[name+'Scale']=c.Plate/c.Span
  }
}
const a=refs.WaterBank+refs.SteamBank,b=refs.CommonBank+refs.SteamBank
const sheets=refs.WaterSheetMass+refs.SteamSheetMass
const width=refs.WaterWidth+refs.SteamWidth
Object.assign(refs,{Pair:a,Matching:b,Penalty:b-a,Difference:a-48999.63,Sheets:sheets,Manifolds:a-sheets,
  PairGap:654.4-width/2,Spare:1492-width,MatchingSpare:1492-refs.CommonWidth-refs.SteamWidth})
refs.OldReaction=5310
for(const [n,s] of [['Water',120],['Steam',80]]){
  const u=5310/s,r=156,h=84.0501959451,f=198*Math.sqrt(15/s),t=r*(refs[n+'Ratio']-1)
  const outer=(r+(t+u)/2)*refs[n+'Scale'],inner=(198+u)*refs[n+'Scale']
  const steel=(r+t)**2*pi/2+2*h*(r+t)+(198+2*u)*(h+r+f)-pi*r*r/2-2*h*r-198*(r+h)
  const net=(x,k)=>(x-12.35**2*pi*k/49.2)*.017958
  const side=net(r+t+u/2,4),center=net(198+u,5)
  const mass=7.85*(steel*.017958+side*2*outer+center*inner)
  for(const [key,v] of Object.entries({OldWeb:u,Arc:t,Floor:f,SidePlate:outer,MiddlePlate:inner,OldSection:steel,
    SideNet:side,MiddleNet:center,OldMass:mass}))refs[n+key]=v
}
refs.Revised=refs.WaterOldMass+refs.SteamOldMass
refs.MassRatio=a/refs.Revised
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
  const steel='#3f5c70',blue='#186290',teal='#00776e',orange='#c55514'
  const rect=(x,y,w,h,c)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/>`
  const dot=(x,y,r,c)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`
  const center=(x,y,t,z=22,c=steel)=>label(x,y,t,z,'middle',c,600)
  const mm=v=>v.toFixed(1),ton=v=>(v/1000).toFixed(1)
  function bank(x,name,title){
    const v=k=>refs[name+k],r=v('Radius'),R=v('Width')/2,p=v('Plate'),u=v('Web'),K=.56
    const half=(radius,c)=>`<path d="M${-radius} ${p}a${radius} ${radius} 0 0 0 ${radius*2} 0Z" fill="${c}"/>`
    let g=rect(-R,0,2*R,p+0.5,steel)+half(R,steel)+half(r,'#c5e8eb')+rect(-u/2,p,u,r,steel)
    for(const k of [-1,1])for(let i=0;i<7;i++)g+=rect(k*(u/2+15+42*i)-12.35,0,24.7,p,'#ecf5fb')
    const j=143+K*p
    return center(x,58,title,28,'#14364b')+center(x,95,mm(2*R)+' mm overall width')+
      stroke(`M${x-K*R} 133v-16h${2*K*R}v16`,steel)+
      `<g transform="translate(${x},143) scale(${K})">${g}</g>`+
      center(x-96,j+48,'Center web',18)+center(x+96,j+48,mm(u)+' mm',19)+
      center(x,645,'Sheet '+mm(p)+' mm    ·    Shell '+mm(v('Wall'))+' mm',21)+
      center(x,680,'Depth '+mm(v('Depth'))+' mm    ·    '+ton(v('Bank'))+' t',22,teal)
  }
  let pattern=''
  for(let j=0;j<2;j++){
    pattern+=label(40,807+j*102,'Row '+(j?'B':'A'),21)
    for(let i=1;i<=13;i++)pattern+=dot(200+i*70,800+j*102,22,air[j].includes(i)?teal:orange)
  }
  for(let i=0;i<14;i++)pattern+=dot(235+i*70,851,25,blue)+center(235+i*70,858,counts[i],19,'white')
  const svg='<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1010" viewBox="0 0 1280 1010" font-family="Arial,sans-serif">'+
    rect(0,0,1280,1010,'white')+bank(313,'Water','Feedwater')+bank(947,'Steam','Steam')+
    stroke('M12 423H1268','#af4223',2.4,'9 7')+rect(543,403,131,38,'white')+center(608,429,'Deck level',19,'#af4223')+
    stroke('M35 715H1245','#adc3cb')+label(38,758,'Staggered rows in the straight bundle',24,'start',steel,600)+pattern+
    label(40,858,'Steam',21)+dot(52,970,11,teal)+label(73,978,'Air',21)+dot(161,970,11,orange)+label(182,978,'Salt',21)+
    dot(284,970,11,blue)+label(305,978,'Steam tube with salt neighbor count',21)+label(1228,978,'Bundle pattern is schematic',19,'end',steel)+'</svg>'
  const row=(k,t,fn)=>'<tr><td>'+t+'</td>'+['Water','Steam'].map(n=>'<td>'+fn(refs[n+k])+'</td>').join('')+'</tr>'
  const summary=`<section><h2>One generator with two semicircular banks</h2>
  <p><b>${ton(a)} t combined</b> includes ${ton(sheets)} t of drilled plates and ${ton(a-sheets)} t of curved steel and center partitions. Using a common hole pattern increases the estimate to ${ton(b)} t.</p>
  <table><tr><th>Component</th><th>Feedwater</th><th>Steam</th></tr>
  ${row('Plate','Drilled sheet (mm)',mm)}${row('Wall','Quarter shell (mm)',mm)}${row('Web','Center partition (mm)',mm)}
  ${row('SheetMass','Drilled sheet (t)',ton)}${row('SkinMass','Both quarter shells (t)',ton)}${row('WebMass','Partition (t)',ton)}${row('Bank','Total (t)',ton)}</table>
  <p>At the present elevation the two banks extend ${mm(-refs.WaterGap)} and ${mm(-refs.SteamGap)} mm below the deck. Together they exceed the space between salt sheets by ${mm(-refs.Spare)} mm before any clearance.</p></section>
  <a href="section.svg"><img style="width:100%;height:auto" src="section.svg" alt="Drilled sheets with partitions, deck interference and the two staggered rows"></a>
  <p>Both sections use the same scale and are separated for visibility. The three-passage comparison gives ${ton(refs.Revised)} t after adjusting its partition loads. Larger spans and larger shell radii account for much of the difference. These are estimates for layout comparison only.</p>`
  html=html.replace('</h1>','</h1>'+summary)
  const css='section{background:#f1f7f7;padding:8px 20px;margin:20px 0}section h2{margin-top:8px;border:0}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{padding:.42em;text-align:right;border-bottom:1px solid #c8dcde}td:first-child,th:first-child{text-align:left}th{background:#153044;color:white}body{max-width:860px;margin:35px auto;padding:0 5%;font:17px/1.53 system-ui,sans-serif;color:#153044}h1,h2{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{body{font-size:11pt}h2{break-after:avoid}p{break-inside:avoid}}'
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'section.svg'),svg)
  fs.writeFileSync(path.join(out,'worksheet.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Single partition</title><style>'+css+'</style><body>'+html+'</body></html>')
  if(process.argv.includes('--save'))fs.writeFileSync(file,saved)
  console.log('Checked twice',Object.keys(refs).length,'outputs',refs)
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
