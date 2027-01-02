// Regression check of the gallery geometry and trial loads. The saved sheet
// remains editable. Run from this directory with HURMET_ENGINE and TEMML_ENGINE.
const fs = require('node:fs'), path = require('node:path')
const {pathToFileURL} = require('node:url')
const h = require('../../../calculations/hurmet_display.cjs').checkingEngine(require(process.env.HURMET_ENGINE))
// Regression values for the 40 mm trial. Solve area closure by bisection,
// independently of the expression in the worksheet. Lengths here are mm.
const file=path.join(__dirname,'Manifold depth - Hurmet.md')
const out=path.join(__dirname,'outputs','manifold-depth')
const pi=Math.PI, w=40, original=534, widths=[236,278,236]
const openings=widths.map(x=>x-2*w)
const sum=values=>values.reduce((a,b)=>a+b,0)
const half=b=>pi*(b/2)**2/2
const target=half(original)
const shallow=sum(openings.map(half))
const area=(b,d)=>half(b)+b*(d-b/2)
function solve(bs,goal){
  let lo=Math.max(...bs)/2,hi=original
  for(let i=0;i<60;i++){
    const d=(lo+hi)/2
    if(sum(bs.map(b=>area(b,d)))<goal)lo=d
    else hi=d
  }
  return hi
}
const D=solve(openings,target),H=openings.map(x=>D-x/2)
const bank=sum(widths), combined=sum(openings.map(b=>area(b,D)))
const extra=sum(H)*w*2*17958*7850/1e9
const refs={BankWidth:bank,Goal:target/1e6,ShallowArea:shallow/1e6,SquareSum:sum(openings.map(x=>x*x)),
  Depth:D,OutsideDepth:D+w,Combined:combined/1e6,AreaRatio:combined/target,ColumnCount:13,
  OriginalHydraulic:4*target/(original*(1+pi/2)),WaterGap:500-146.042-D-w,SteamGap:500-178.864-D-w,
  BetweenBanks:654.4-bank,SpareWidth:1492-2*bank,AddedWaterSide:extra,AddedBoth:extra*2,ExtraVolume:(combined-shallow)*17958/1e9}
for(const [i,key,n] of [[0,'Outer',4],[1,'Center',5]]){
  const b=openings[i],r=b/2,y=H[i],a=area(b,D)
  for(const [k,value] of Object.entries({Bore:b,Straight:y,Area:a/1e6,SpeedRatio:target*n/(13*a),
    Hydraulic:4*a/(pi*r+2*y+b),Bend:(30*y*y/12)/(w*w/6),Direct:30*r/w}))refs[key+k]=value
  refs['Exact'+key]=solve([b],target*n/13)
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
  const arc=(x,y,b,ext)=>`M${x} ${y}v${ext}a${b/2} ${b/2} 0 0 0 ${b} 0v-${ext}`
  const dimension=(x,y,xx,yy,t)=>{
    const v=x===xx
    return stroke(`M${x} ${y}L${xx} ${yy}M${x-6} ${y-6}l12 12 M${xx-6} ${yy-6}l12 12`,'#526a7a')+
      `<g transform="translate(${(x+xx)/2},${(y+yy)/2}) rotate(${v?-90:0})">`+label(0,-8,t,18,'middle','#25485e',600)+'</g>'
  }
  const section=(top,deep)=>{
    let left=97, g=''
    for(const [i,b] of openings.entries()){
      const B=widths[i], x=left+w, center=left+B/2, ext=deep?H[i]:0
      const inside=arc(x,top,b,ext),outside=arc(left,top,B,ext)
      g+=`<path d="${outside}Z" fill="#547084" stroke="white" stroke-width="1.2"/>
        <path d="${inside}Z" fill="${deep?'#c1e8e2':'#e1e9ee'}"/>
        <rect x="${left}" y="${top-33}" width="${B}" height="33" fill="#213e51" stroke="white"/>`
      for(let q=0;q<(i===1?5:4);q++){
        g+=`<rect x="${x+2.65+42*q}" y="${top-33}" width="24.7" height="33" fill="white"/>`
      }
      g+=label(center,top+36,b+' mm',18,'middle','#1c4f54',600)
      if(deep){
        g+=stroke(arc(x,top,b,0),'#639792',1.6,'6 5')+
          stroke(`M${x} ${top+ext}h${b}`,'#30837d',1.2,'5 5')+
          label(center,top+ext+41,Math.round(ext)+' mm',18,'middle','#155a58',600)+
          label(center,top+ext+61,'straight',15,'middle','#155a58')
      }else g+=label(center,top+B/2+26,B+' mm plate',17,'middle')
      left+=B
    }
    return g
  }
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="990" height="941" viewBox="0 0 990 941" style="max-width:100%;height:auto" font-family="Arial, sans-serif" fill="#17354b">
   <rect width="990" height="941" fill="#f7fafb"/>`+
   label(38,42,'FEEDWATER OR STEAM    /    END SECTION',16,'start','#116e69',700)+
   label(38,86,'The same three plates with deeper chambers',32,'start','#163449',700)+
   label(38,129,'Semicircular chambers',21,'start','#17354b',600)+label(950,129,'0.0345 m² total',21,'end','#17354b',600)+
   section(201,false)+stroke('M38 395H952','#b6cbcf')+
   label(38,439,'Straight sides with semicircular bottoms',21,'start','#17354b',600)+label(950,439,'0.1120 m² total',21,'end','#116e69',600)+
   section(510,true)+
   stroke(`M847 510H942 M729 ${510+D}H890 M729 ${510+D+w}H942`,'#7b8c98',1)+
   dimension(880,510,880,510+D,'238 mm inside')+dimension(932,510,932,510+D+w,'278 mm outside')+
   dimension(97,830,847,830,'750 mm overall per bank')+
   label(38,873,'Dashed arcs show the previous internal profile. Horizontal dashed lines mark the start of each bend.',18)+
   label(38,904,'40 mm walls. Tube-sheet thickness is schematic. Assembly gaps, end caps and insulation are omitted.',18)+'</svg>'
  const summary=`<section><h2>Area recovered at a common internal depth of ${D.toFixed(1)} mm</h2>
  <p>The depth runs from the underside of each tube sheet to the lowest inside surface. The plate widths and the 4–5–4 column arrangement stay unchanged. This restores the reference area independently on each side.</p>
  ${svg}
  <p><strong>Pressure is the limiting issue.</strong> The fixed-end bending screen gives ${Math.round(refs.OuterBend)} MPa for the outer channels and ${Math.round(refs.CenterBend)} MPa for the center. Both exceed the previous trial limits for both services. Do not adopt the 40 mm straight walls on the basis of area alone.</p>
  <p>The extension adds ${(refs.AddedBoth/1000).toFixed(1)} tonnes of steel per generator. The lowest steam chamber has ${Math.round(refs.SteamGap)} mm of floor clearance before insulation or supports. The existing plan overlap remains unresolved.</p></section>`
  html=html.replace('</h1>','</h1>'+summary)
  const css='section{background:#f1f7f7;padding:8px 20px;margin:20px 0}section h2{margin-top:8px;border:0}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{padding:.42em;text-align:right;border-bottom:1px solid #c8dcde}td:first-child,th:first-child{text-align:left}th{background:#153044;color:white}body{max-width:860px;margin:35px auto;padding:0 5%;font:17px/1.53 system-ui,sans-serif;color:#153044}h1,h2{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{body{font-size:11pt}h2{break-after:avoid}p{break-inside:avoid}}'
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'section.svg'),svg)
  fs.writeFileSync(path.join(out,'worksheet.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Manifold depth</title><style>'+css+'</style><body>'+html+'</body></html>')
  if(process.argv.includes('--save'))fs.writeFileSync(file,saved)
  console.log('Checked twice',Object.keys(refs).length,'outputs',refs)
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
