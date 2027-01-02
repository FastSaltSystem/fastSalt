// Regression check of the gallery geometry and trial loads. The saved sheet
// remains editable. Run from this directory with HURMET_ENGINE and TEMML_ENGINE.
const fs = require('node:fs'), path = require('node:path')
const {pathToFileURL} = require('node:url')
const h = require('../../../calculations/hurmet_display.cjs').checkingEngine(require(process.env.HURMET_ENGINE))
// Fixed regression case. Solve the two equal-area profiles independently.
const file=path.join(__dirname,'Shared manifolds - Hurmet.md')
const out=path.join(__dirname,'outputs','shared-manifolds')
const pi=Math.PI,r=156,b=198,u=40,w=40,L=17958,A=pi*267**2/2,kg=L*7850/1e9
const sum=arr=>arr.reduce((a,v)=>a+v,0)
function solve(area){
  let lo=0,hi=534
  for(let i=0;i<65;i++){let x=(lo+hi)/2;if(area(x)<A)lo=x;else hi=x}
  return hi
}
const old=[r,b,r],D=solve(x=>sum(old.map(k=>k*(x-k/2)+pi*k*k/8)))
const area=(a,h)=>2*(a*h+pi*a*a/4)+b*(h+a)
const R=solve(x=>area(x,0)),H=solve(x=>area(r,x)),d=H+r
// Shell steel by outer area minus bore areas, including partition footprints.
const metal=(a,h,t)=>2*(a+t)*h+pi*(a+t)**2/2+(b+2*u)*(a+h+t)-area(a,h)
const oldMetal=sum(old.map(k=>(k+2*w)*(D-k/2)+pi*(k+2*w)**2/8))-A
const section=metal(r,H,w),wide=metal(R,0,w)
const net=(x,n)=>x*L-365*n*pi*12.35**2
const refs={Length:L/1000,Goal:A/1e6,Clear:510,ArcOnly:area(r,0)/1e6,Coverage:area(r,0)/A,
  Straight:H,Depth:d,SideArea:(A-b*d)/2e6,MiddleArea:b*d/1e6,TotalArea:A/1e6,
  SideShare:(A-b*d)/(2*A),MiddleShare:b*d/A,WideRadius:R,OldDepth:D,OldWidth:750,
  Width:670,WideWidth:670+2*(R-r),OldSection:oldMetal,FloorWidth:278,Section:section,
  WideSection:wide,OldShells:2*kg*oldMetal,Shells:2*kg*section,WideShells:2*kg*wide,
  MeanTie:30*510/160,WebBendingRatio:d*d/3200,SideBend:15*H*H/1600,FloorBend:15*b*b/1600,
  ArcReference:30*(1+2*r*r/((r+w)**2-r*r)),Ligament:24.5/49.2,SideNet:net(216,4)/1e6,CenterNet:net(238,5)/1e6,
  OldSideNet:net(236,4)/1e6,OldCenterNet:net(278,5)/1e6}
let oldSheets=0
for(const [service,s] of [['Water',120],['Steam',80]]){
  const arc=Math.sqrt(r*r+60*r*r/(s-30))-r,floor=b*Math.sqrt(15/s),t=Math.max(arc,floor)
  const scale=Math.sqrt(22.5/(s*refs.Ligament)),inner=238*scale,outer=196*scale,o=(176+t/2)*scale
  const plate=(x,y,z)=>7850e-9*(2*net(x,4)*z+net(y,5)*inner)
  oldSheets+=plate(236,278,outer)
  for(const [key,value] of Object.entries({Arc:arc,Floor:floor,Skin:t,Width:590+2*t,
    Section:metal(r,H,t),Mass:kg*metal(r,H,t),Scale:scale,Outer:outer,Inner:inner,
    Sheet:plate(216,238,outer),NewOuter:o,NewSheet:plate(176+t,238,o),Gap:500-Math.max(o,inner)-d-t}))
    refs[service+key]=value
}
const both=refs.WaterWidth+refs.SteamWidth
Object.assign(refs,{OldSheets:oldSheets,OldTotal:refs.OldShells+oldSheets,TrialTotal:refs.Shells+refs.WaterSheet+refs.SteamSheet,
  NewShells:refs.WaterMass+refs.SteamMass,NewTotal:refs.WaterMass+refs.SteamMass+refs.WaterNewSheet+refs.SteamNewSheet,
  TrialGap:-15.6,NewGap:654.4-both/2,SpaceLeft:1492-both})
for(const n of ['Water','Steam']){
  const a=refs[n+'Arc'],f=refs[n+'Floor'],o=(176+a/2)*refs[n+'Scale']
  refs[n+'StepWidth']=590+2*a
  refs[n+'StepShell']=kg*(metal(r,H,a)+278*(f-a))
  refs[n+'StepOuter']=o
  refs[n+'StepSheet']=7850e-9*(2*net(176+a,4)*o+net(238,5)*refs[n+'Inner'])
}
refs.StepShells=refs.WaterStepShell+refs.SteamStepShell
refs.StepTotal=refs.StepShells+refs.WaterStepSheet+refs.SteamStepSheet
refs.StepGap=654.4-(refs.WaterStepWidth+refs.SteamStepWidth)/2
refs.StepSpace=1492-refs.WaterStepWidth-refs.SteamStepWidth
for(const [n,limit] of [['Water',120],['Steam',80]]){
  refs[n+'Difference']=2*limit*(u/d)**2
  refs[n+'Web']=u*Math.sqrt(30/refs[n+'Difference'])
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
  const steel='#435c70',fill='#c0e8e7',mid='#9ed0e3',accent='#0b736f'
  const rect=(x,y,a,h,c)=>`<rect x="${x}" y="${y}" width="${a}" height="${h}" fill="${c}"/>`
  // Draw from the tube sheet down to the floor. All contours share one scale.
  const cap=(x,a,h,c)=>`<path d="M${x} 0v${h}a${a} ${a} 0 0 0 ${2*a} 0V0Z" fill="${c}"/>`
  const bank=(a,h,t,f)=>{
    const q=a+t,j=278
    let shape=cap(-139-q,q,h,steel)+cap(139-q,q,h,steel)
    shape+=rect(-139,0,j,h+a+f,steel)
    for(const side of [1,-1])shape+=`<g transform="scale(${side},1)"><path d="M139 0 h${a} v${h}a${a} ${a} 0 0 1 -${a} ${a}Z" fill="${fill}"/></g>`
    shape+=rect(-99,0,b,h+a,mid)
    return shape
  }
  let original='',left=-375
  for(const k of old){
    const x=left+w+k/2
    original+=cap(x-w-k/2,w+k/2,D-k/2,steel)+cap(x-k/2,k/2,D-k/2,k===b?mid:fill)
    left+=k+2*w
  }
  const show=(y,title,txt,shape,width,deep,lines)=>{
    let v=label(26,y+6,title,23,'start','#14364b',700)+label(26,y+36,txt,18,'start',accent,600)
    lines.forEach((s,i)=>{v+=label(26,y+77+i*27,s,18)})
    v+=`<g transform="translate(756,${y+3}) scale(.72)">`+shape+rect(-width/2,-10,width,10,'#172e3e')+'</g>'
    const start=756-width*.36,end=756+width*.36
    v+=stroke(`M${start} ${y-12}v-12H${end}v12`,'#587387')
    v+=label(756,y-32,width.toFixed(1)+' mm',19,'middle',steel,600)
    v+=label(1112,y+85,'Depth',17,'middle',steel)+label(1112,y+111,deep.toFixed(1),20,'middle',steel,600)
    return v
  }
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 1280" width="1180" height="1280" font-family="Arial,sans-serif">`+
    rect(0,0,1180,1280,'#fff')+label(24,40,'Three parallel manifolds per service',31,'start','#153044',700)+
    label(24,75,'Sections at equal scale  ·  Dimensions in mm  ·  Internal area 0.112 m² per bank  ·  Tube sheet shown as a line',20)+
    show(157,'Separate shells','40 mm throughout',original,750,D+w,['Six vertical walls per bank','Clear spans of 156, 198 and 156','Straight sides with semicircular bases'])+
    show(435,'Shared partitions','40 mm throughout',bank(r,H,w,w),670,d+w,['Two shared walls replace four.','Each side runs straight for 84 mm','before a quarter turn of radius 156.'])+
    show(720,'Feedwater sensitivity','45.4 mm sides and 70.0 mm floor',bank(r,H,refs.WaterArc,refs.WaterFloor),refs.WaterStepWidth,d+refs.WaterFloor,['Same internal profile','Both partitions remain 40 mm thick.','The floor thickens below the webs.'])+
    show(1010,'Steam sensitivity','75.4 mm sides and 85.7 mm floor',bank(r,H,refs.SteamArc,refs.SteamFloor),refs.SteamStepWidth,d+refs.SteamFloor,['Same internal profile','Both partitions remain 40 mm thick.','Joint transitions are omitted.'])+
    '</svg>'
  const tonnes=v=>(v/1000).toFixed(1)
  const row=(name,x,y,z,total)=>`<tr><td>${name}</td><td>${Math.round(x)} / ${Math.round(y)}</td><td>${tonnes(z)}</td><td>${tonnes(total-z)}</td><td><b>${tonnes(total)}</b></td></tr>`
  const summary=`<section><h2>Weight and fit per steam generator</h2>
  <p>Sharing two walls saves 80 mm per bank at the same gauge. The flat center floor has the largest isolated thickness estimate. Thickening it locally saves ${tonnes(refs.NewTotal-refs.StepTotal)} t compared with using the floor gauge all around.</p>
  <table><thead><tr><th>Section</th><th>Water / steam width (mm)</th><th>Shells (t)</th><th>Sheets (t)</th><th>Total (t)</th></tr></thead><tbody>
  ${row('Separate, 40 mm',750,750,refs.OldShells,refs.OldTotal)}
  ${row('Shared, 40 mm',670,670,refs.Shells,refs.TrialTotal)}
  ${row('Shared, local thickening',refs.WaterStepWidth,refs.SteamStepWidth,refs.StepShells,refs.StepTotal)}
  ${row('Shared, uniform shell',refs.WaterWidth,refs.SteamWidth,refs.NewShells,refs.NewTotal)}</tbody></table>
  <p>Both 40 mm cases exceed the trial stresses. The heavier cases illustrate sensitivity to wall thickness. All cases need a coupled pressure analysis.</p></section>
  <a href="section.svg"><img style="width:100%;height:auto" src="section.svg" alt="Manifold sections and outside dimensions"></a>
  <p>With locally thickened floors the two banks overlap by ${(-refs.StepGap).toFixed(1)} mm at the existing centers. Moving them apart leaves ${refs.StepSpace.toFixed(1)} mm total for all horizontal gaps. The steam floor extends ${(-refs.SteamGap).toFixed(1)} mm below the deck.</p>`
  html=html.replace('</h1>','</h1>'+summary)
  const css='section{background:#f1f7f7;padding:8px 20px;margin:20px 0}section h2{margin-top:8px;border:0}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{padding:.42em;text-align:right;border-bottom:1px solid #c8dcde}td:first-child,th:first-child{text-align:left}th{background:#153044;color:white}body{max-width:860px;margin:35px auto;padding:0 5%;font:17px/1.53 system-ui,sans-serif;color:#153044}h1,h2{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{body{font-size:11pt}h2{break-after:avoid}p{break-inside:avoid}}'
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'section.svg'),svg)
  fs.writeFileSync(path.join(out,'worksheet.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Shared manifolds</title><style>'+css+'</style><body>'+html+'</body></html>')
  if(process.argv.includes('--save'))fs.writeFileSync(file,saved)
  console.log('Checked twice',Object.keys(refs).length,'outputs',refs)
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
