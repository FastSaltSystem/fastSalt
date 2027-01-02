// Regression check of the gallery geometry and trial loads. The saved sheet
// remains editable. Run from this directory with HURMET_ENGINE and TEMML_ENGINE.
const fs = require('node:fs'), path = require('node:path')
const {pathToFileURL} = require('node:url')
const h = require('../../../calculations/hurmet_display.cjs').checkingEngine(require(process.env.HURMET_ENGINE))
// Fixed 305 mm reference case. Independent check in N, mm and MPa.
const file=path.join(__dirname,'Twin semicircular manifolds - Hurmet.md')
const out=path.join(__dirname,'outputs','twin-manifolds')
const pi=Math.PI, r=152.5, length=17958, density=7.85e-6, pitch=49.2
const refs={Radius:r,Field:17.958,Length:18.758,Holes:2555,Tubes:5110,Land:14.15,Void:2555*pi*.01235**2,
  Fraction:24.5/pitch,Area:pi*.305**2/8,WaterSpeed:.155147512679/(pi*.1525**2),
  SteamSpeed:1.61095106460/(pi*.1525**2),EndForce:30*pi*r*r/2000}
function check(s,gauge,wall,port,od){
  // Solve at the stress limit and check beam stresses over one pitch.
  let lo=r,hi=r*3
  for(let j=0;j<70;j++){
    const mid=(lo+hi)/2
    if(30+60*r*r/(mid*mid-r*r)>s)lo=mid;else hi=mid
  }
  const t=hi-r,span=hi+r,w=2*hi
  function thick(div){
    const moment=30*pitch*span*span/div
    return Math.sqrt(6*moment/(s*24.5))
  }
  const width=305+2*wall, end=800, full=length+end
  const skinArea=pi*(r+wall/2)*wall, net=width*full-2555*pi*12.35**2-pi*(port/2)**2
  const skin=full*skinArea*density,sheet=net*gauge*density
  const hole=pi*(port/2)**2
  function trial(width,d){
    const moment=30*span**2*width/8
    return Math.sqrt(6*moment/((width-d)*s))
  }
  return {Wall:t,TrialWidth:w,Width:width,Direct:4575/t,Span:span,Plate:thick(8),Fixed:thick(12),
    SkinArea:skinArea,Net:net/1e6,Skin:skin,Sheet:sheet,Unit:skin+sheet,Pair:2*(skin+sheet),
    Depth:r+wall+gauge,Gap:650-r-wall-gauge,PortArea:hole,SideLand:r-port/2,FootLand:(width-od)/2,
    EndLand:400-port/2,FirstLand:424.6-port/2-12.35,Thrust:30*hole/1000,
    Solid:trial(end,0),Wide:trial(end,port),Narrow:trial(span,port),
    Base:((width*pitch-7*pi*12.35**2)*gauge+skinArea*pitch)*365*density,
    AddedSheet:width*gauge*end*density,AddedShell:skinArea*end*density,Drilled:hole*gauge*density,
    Prior:((w*pitch-7*pi*12.35**2)*thick(8)+pi*(r+t/2)*t*pitch)*365*density,
    ExtraTen:10*(width*end-hole)*density}
}
const water=check(120,214.4,44.4,195,275),steam=check(80,284.6,73.7,220,340)
for(const [service,c] of [['Water',water],['Steam',steam]])
  for(const [key,val] of Object.entries(c))refs[service+key]=val
const both=k=>2*(water[k]+steam[k])
const gain=both('AddedSheet')+both('AddedShell')-both('Drilled')
const total=both('Base')+gain
Object.assign(refs,{Prior:both('Prior'),BaseTotal:both('Base'),PlateGain:both('AddedSheet'),
  ShellGain:both('AddedShell'),BoreLoss:both('Drilled'),Shells:both('Skin'),Sheets:both('Sheet'),
  Total:total,Gain:gain,Gallery:6*total,GalleryGain:6*gain,PercentGain:100*gain/both('Base'),
  ExtraTen:both('ExtraTen'),WaterGapBetween:86.2,SteamGapBetween:27.6,BetweenBanks:86.9,
  WaterEdge:98.1,SteamEdge:68.8})
// Integrate vertical chord thickness over a circular port in the old shell.
// Substituting x = a sin(theta) removes the square-root endpoints.
function previousCut(a,R){
  const n=2048,dt=pi/(2*n)
  let volume=0
  for(let i=0;i<n;i++){
    const theta=(i+.5)*dt,x=a*Math.sin(theta)
    const depth=Math.sqrt(R*R-x*x)-Math.sqrt(r*r-x*x)
    volume+=4*depth*(a*Math.cos(theta))**2*dt
  }
  return volume
}
const restored=2*density*(previousCut(97.5,196.9)+previousCut(110,226.2))
const oldModel=refs.BaseTotal-restored
Object.assign(refs,{Restored:restored,OldModel:oldModel,ModelGain:total-oldModel,
  ModelPercent:100*(total-oldModel)/oldModel,SixGain:6*(total-oldModel)})
// Optionally compare with the neighboring Blender model's generated check record.
if(process.env.SG_DETAIL_CHECKS){
  const model=JSON.parse(fs.readFileSync(process.env.SG_DETAIL_CHECKS,'utf8'))
  if(model.branch_entry!=='top'||model.secondary_extension_mm!==800||model.branch_outboard_mm!==400||
    Math.abs(model.secondary_length_mm-18758)>.001||model.full_length_mm!==length||
    model.floor_raise_mm!==650||model.water_positions!==5110||model.turbine_bores_mm.Feed[2]!==195||
    model.turbine_bores_mm.Steam[2]!==220)throw Error('Check model geometry against worksheet')
  for(const [side,R,d,t] of [[-1,196.9,214.4,44.4],[1,226.2,284.6,73.7]]){
    for(const [i,row] of model.bottom_sections_mm[side].entries())
      if(row.join()!=[[255,735][i],R,d,t].join())throw Error('Unexpected model section')
  }
}
async function run(){
  const t=await import(pathToFileURL(process.env.TEMML_ENGINE).href)
  globalThis.temml=t.default.default || t.default
  let text=fs.readFileSync(file,'utf8')
  for(let i=0;i<2;i++){
    text=await h.updateAndSave(text)
    if((text.match(/〔/g)||[]).length!==Object.keys(refs).length)throw Error('Result count mismatch')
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
  const f=x=>x.toFixed(1),ton=x=>f(x/1000),steel='#3f5d73',body='#66859b',ink='#16354a',accent='#006c66'
  const rect=(x,y,w,h,c)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/>`
  const title=(x,y,t,z=23,c=ink)=>label(x,y,t,z,'middle',c,600)
  const arc=(r,y,c)=>`<path d="M${-r} ${y}a${r} ${r} 0 0 0 ${2*r} 0Z" fill="${c}"/>`
  const scale=.57
  function pair(x,c,name,color){
    let g=''
    for(const sign of [-1,1]){
      g+=`<g transform="translate(${x+sign*(scale*c.Width/2+4)},178) scale(${scale})">`
      g+=arc(c.Width/2,(c.Depth-c.Width/2),steel)+arc(r,(c.Depth-c.Width/2),color)+rect(-c.Width/2,0,c.Width,(c.Depth-c.Width/2),body)
      for(let i=-3;i<=3;i++)g+=rect(i*42-12.35,0,24.7,(c.Depth-c.Width/2),'#f6fafb')
      g+=title(0,(c.Depth-c.Width/2)+66,'305 mm',31)+title(0,(c.Depth-c.Width/2)+99,'inside',25)+'</g>'
    }
    const side=scale*c.Width+4
    return title(x,58,name,31)+title(x,106,f(c.Width)+' mm per sheet',23,steel)+
      stroke(`M${x-side} 160v-26H${x+side}v26`,steel,2)+g+
      title(x,589,'Sheet '+f(c.Depth-c.Width/2)+' mm   ·   Shell '+f((c.Width-305)/2)+' mm',22)+
      title(x,623,'Depth '+f(c.Depth)+' mm   ·   Pair '+ton(c.Pair)+' t',22,accent)
  }
  const svg='<svg xmlns="http://www.w3.org/2000/svg" width="1360" height="715" viewBox="0 0 1360 715" font-family="Arial,sans-serif">'+
    rect(0,0,1360,715,'white')+pair(323,water,'Feedwater','#bcdee9')+pair(1015,steam,'Steam','#c7eae3')+
    stroke('M25 548.5 H1335','#b3421f',2.5,'9 7')+rect(594,532,135,31,'white')+title(661,554,'Deck level',20,'#973416')+
    stroke('M35 645H1325','#acc2d1')+
    label(40,674,'Section through the tube field. Gaps between sheets are schematic. The top ports are beyond this section.',20)+
    label(40,703,'The 650 mm deck datum leaves '+f(water.Gap)+' mm below the feedwater shells and '+f(steam.Gap)+' mm below the steam shells.',20)+'</svg>'
  const row=(what,k,fmt=f)=>'<tr><td>'+what+'</td><td>'+fmt(water[k])+'</td><td>'+fmt(steam[k])+'</td></tr>'
  const summary=`<section><h2>Top entry through four extended sheets</h2>
  <p><b>${(total/1000).toFixed(2)} t per generator</b> · ${(refs.Gallery/1000).toFixed(2)} t for six. The modeled sheets and shells gain ${(refs.ModelGain/1000).toFixed(2)} t per generator (${f(refs.ModelPercent)}%) over the previous underside arrangement.</p>
  <p>The 800 mm extensions add ${f(refs.PlateGain)} kg of plate and ${f(refs.ShellGain)} kg of curved shell. The four top bores remove ${f(refs.BoreLoss)} kg. The continuous shells restore ${f(restored)} kg at the old underside openings. At the same thicknesses the previous model weighed ${(oldModel/1000).toFixed(2)} t per unit.</p>
  <table><tr><th>Per manifold unless indicated</th><th>Feedwater</th><th>Steam</th></tr>
  <tr><td>Modeled sheet thickness (mm)</td><td>214.4</td><td>284.6</td></tr>
  <tr><td>Modeled shell wall (mm)</td><td>44.4</td><td>73.7</td></tr>
  <tr><td>Top bore (mm)</td><td>195</td><td>220</td></tr>
  ${row('Inside land each side (mm)','SideLand')}${row('Deck clearance (mm)','Gap')}
  ${row('Sheet (kg)','Sheet')}${row('Half shell (kg)','Skin')}${row('Pair of assemblies (kg)','Pair')}</table>
  <p>Local thickness remains open. The two assumed load-sharing widths below give different estimates on either side of the modeled plate thickness. Neither accounts for the joint or nozzle loads.</p>
  <table><tr><th>Sheet sensitivity</th><th>Feedwater</th><th>Steam</th></tr>
  ${row('Drilled tube field (mm)','Plate')}${row('Port sharing the full extension (mm)','Wide')}${row('Port sharing one span (mm)','Narrow')}${row('Extra 10 mm per extension (kg)','ExtraTen')}</table>
  <p>Increasing all four extensions by 10 mm would add ${f(refs.ExtraTen)} kg per generator. Fittings, reinforcement, covers and supports are excluded from the base estimate.</p></section>
  <a href="section.svg"><img src="section.svg" style="width:100%;height:auto" alt="Four tube field sections on a common 650 mm platform datum"></a>`
  if(/NaN|undefined/.test(svg+summary))throw Error('Invalid visual output')
  html=html.replace('</h1>','</h1>'+summary)
  const css='section{background:#f1f7f7;padding:8px 20px;margin:20px 0}section h2{margin-top:8px;border:0}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{padding:.42em;text-align:right;border-bottom:1px solid #c8dcde}td:first-child,th:first-child{text-align:left}th{background:#153044;color:white}body{max-width:860px;margin:35px auto;padding:0 5%;font:17px/1.53 system-ui,sans-serif;color:#153044}h1,h2{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{body{font-size:11pt}h2{break-after:avoid}p{break-inside:avoid}}'
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'section.svg'),svg)
  fs.writeFileSync(path.join(out,'worksheet.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Twin semicircular manifolds</title><style>'+css+'</style><body>'+html+'</body></html>')
  fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(refs,null,2)+'\n')
  if(process.argv.includes('--save'))fs.writeFileSync(file,saved)
  console.log('Checked twice',Object.keys(refs).length,'outputs',refs)
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
