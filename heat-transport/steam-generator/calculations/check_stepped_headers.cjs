// Regression check of the gallery geometry and trial loads. The saved sheet
// remains editable. Run from this directory with HURMET_ENGINE and TEMML_ENGINE.
const fs = require('node:fs'), path = require('node:path')
const {pathToFileURL} = require('node:url')
const h = require('../../../calculations/hurmet_display.cjs').checkingEngine(require(process.env.HURMET_ENGINE))
// Reference case in SI. Sum actual cylinders and frustums between tap centers.
const file=path.join(__dirname,'Stepped salt headers - Hurmet.md')
const out=path.join(__dirname,'outputs','stepped-headers')
const pi=Math.PI, A=x=>pi*x*x/4
const refs={Pitch:17.958/8,TapArea:A(.36),CompactArea:A(.396)/2,Nominal:18500/6,Higher:3700,
  Hot:3700/1611.165,Cold:3700/1656.245,Base:2*17.958*A(1)}
for(const n of ['Hot','Cold']){
  refs[n+'Tap']=refs[n]/(8*refs.TapArea)
  refs[n+'Bay']=refs[n]/(16*refs.CompactArea)
}
refs.Chambers=2*17.958*refs.CompactArea
refs.Space=(refs.Pitch-.3-.4-.18)*1000
const fine=[1000,925,875,800,700,625,500,450]
const coarse=[1000,1000,875,875,700,700,500,500]
fine.forEach((b,i)=>{
  const id='ABCDEFGH'[i], f=(8-i)/8
  refs['Min'+id]=1000*Math.sqrt(refs.Hot*f/(3*A(1)))
  refs['Bore'+id]=b
  for(const n of ['Hot','Cold'])refs[n+id]=refs[n]*f/A(b/1000)
})
for(const [tag,bores] of Object.entries({Fine:fine,Coarse:coarse})){
  const d=bores.map(x=>x/1000), pitch=refs.Pitch
  let ideal=pitch*(A(d[0])+A(d[7])), real=ideal, turns=0
  for(let i=1;i<8;i++){
    const a=A(d[i-1]), b=A(d[i])
    ideal+=2*pitch*b
    real+=2*(.3*a+.4*(a+Math.sqrt(a*b)+b)/3+(pitch-.7)*b)
    turns+=(d[i-1]-d[i])*d[i]
  }
  const reach=refs.TapArea*d.reduce((s,x)=>s+1-x,0)
  refs[tag]=ideal
  refs[tag+'Ends']=d[0]**2-d[7]**2
  refs[tag+'Turns']=turns
  refs[tag+'Added']=real-ideal
  refs[tag+'Reach']=reach
  refs[tag+'Headers']=real
  refs[tag+'Saving']=refs.Base-real-reach
  refs[tag+'Mass']=refs[tag+'Saving']*(1611.165+1656.245)/2
}
refs.ExtraSaving=refs.FineSaving-refs.CoarseSaving
refs.PlantSaving=6*refs.FineSaving
refs.PlantMass=6*refs.FineMass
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
  const scale=1016/17.958, left=92, right=1108, pitch=127
  function header(y,bores,title,accent,fill){
    let shape='', legs='', tags=''
    const points=[[left,bores[0]]]
    for(const [i,bore] of bores.entries()){
      const x=left+pitch*(i+.5), next=bores[i+1], w=.36*scale
      if(next && bore!==next)points.push([x+.3*scale,bore],[x+.7*scale,next])
      legs+='<rect x="'+(x-w/2)+'" y="'+y+'" width="'+w+'" height="75" fill="#d4dfe3" stroke="#436279" stroke-width="2"/>'
      tags+=label(x,y-42,bore,23,'middle','#243f50',600)+label(x,y+115,'T'+(i+1),20,'middle')
    }
    points.push([right,bores.at(-1)])
    const edge=(data,sign)=>data.map(([x,b])=>x+','+(y+sign*b*scale/2000)).join(' ')
    shape='<polygon points="'+edge(points,-1)+' '+edge([...points].reverse(),1)+'" fill="'+fill+'" stroke="'+accent+'" stroke-width="2.5"/>'
    return label(left,y-88,title,26,'start',accent,700)+label(right,y-88,'Clear bore (mm)',21,'end')+
      legs+'<rect x="92" y="'+(y+62)+'" width="1016" height="'+(.396*scale)+'" fill="#e9eef1" stroke="#436279" stroke-width="2"/>'+
      shape+stroke('M92 '+y+' H1108',accent,1,'10 6')+tags
  }
  const svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 635" width="1200" height="635" style="max-width:100%;height:auto" font-family="Arial,sans-serif" role="img" aria-label="Same eight 360 mm taps with seven reductions or three, from plant to blind end">'+
    '<rect width="1200" height="635" fill="white"/>'+
    label(left,40,'Plant end',22,'start','#234354',700)+label(600,40,'Hot supply →                 ← Cold return',24,'middle')+label(right,40,'Blind end',22,'end','#234354',700)+
    stroke('M92 61 H1108 M92 326 H1108','#bfd0d3')+
    header(197,fine,'Reduce after each tap','#086961','#c5eae2')+
    header(461,coarse,'Reduce after each pair','#28508a','#d2e3f7')+
    label(600,616,'17.958 m long   •   8 connections of 360 mm ID   •   Semicircular chamber below   •   Schematic spacing',20,'middle')+'</svg>'
  const row=(title,tag,b)=>'<tr><td>'+title+'</td><td>'+refs[tag+'Headers'].toFixed(2)+'</td><td>'+refs[tag+'Reach'].toFixed(2)+'</td><td>'+refs[tag+'Saving'].toFixed(2)+'</td><td>'+(refs[tag+'Mass']/1000).toFixed(1)+'</td></tr>'
  const velocities=fine.map((b,i)=>{
    const cols=[i+1,b,coarse[i]]
    for(const bores of [fine,coarse])for(const service of ['Hot','Cold'])
      cols.push((refs[service]*(8-i)/8/A(bores[i]/1000)).toFixed(3))
    return '<tr>'+cols.map(c=>'<td>'+c+'</td>').join('')+'</tr>'
  }).join('')
  const summary='<section><h2>Salt inventory per generator</h2><p>Both round headers together hold '+refs.Base.toFixed(2)+' m³ at a constant 1 m bore. The net saving includes the reducers and the additional length of the connecting pipes.</p>'+
    svg+'<table><tr><th>Per header</th><th>Both headers (m³)</th><th>Extra pipe (m³)</th><th>Saved (m³)</th><th>Saved (t)</th></tr>'+
    row('7 reducers','Fine')+row('3 reducers','Coarse')+'</table>'+
    '<p>Across six generators the seven reductions save '+refs.PlantSaving.toFixed(1)+' m³. Reducing after every pair retains '+Math.round(100*refs.CoarseSaving/refs.FineSaving)+'% of that saving with 48 fewer reducers across the plant.</p>'+
    '<h2>Mean velocities at 3,700 kg/s per generator</h2><p>Each line gives the section between the plant end and the indicated tap, starting just after the preceding reduction where present. The two headers carry salt in opposite directions. The bore columns are in mm and all velocities are in m/s.</p>'+
    '<table><tr><th>Tap</th><th>ID · 7</th><th>ID · 3</th><th>Hot · 7</th><th>Cold · 7</th><th>Hot · 3</th><th>Cold · 3</th></tr>'+velocities+'</table>'+
    '<p>The numbers 7 and 3 denote reducers per header. Equal flow through all eight connections is assumed. Check branch pressures and flow distribution before selecting bores.</p></section>'
  html=html.replace('</h1>','</h1>'+summary)
  const css='section{background:#f1f7f7;padding:8px 20px;margin:20px 0}section h2{margin-top:8px;border:0}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{padding:.42em;text-align:right;border-bottom:1px solid #c8dcde}td:first-child,th:first-child{text-align:left}th{background:#153044;color:white}body{max-width:860px;margin:35px auto;padding:0 5%;font:17px/1.53 system-ui,sans-serif;color:#153044}h1,h2{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{body{font-size:11pt}h2{break-after:avoid}p{break-inside:avoid}}'
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'section.svg'),svg)
  fs.writeFileSync(path.join(out,'worksheet.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Stepped salt headers</title><style>'+css+'</style><body>'+html+'</body></html>')
  if(process.argv.includes('--save'))fs.writeFileSync(file,saved)
  console.log('Checked twice',Object.keys(refs).length,'outputs',refs)
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
