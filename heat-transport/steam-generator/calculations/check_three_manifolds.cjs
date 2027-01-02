// Regression check of the gallery geometry and trial loads. The saved sheet
// remains editable. Run from this directory with HURMET_ENGINE and TEMML_ENGINE.
const fs = require('node:fs'), path = require('node:path')
const {pathToFileURL} = require('node:url')
const h = require('../../../calculations/hurmet_display.cjs').checkingEngine(require(process.env.HURMET_ENGINE))
const file = path.join(__dirname, 'Three manifolds - Hurmet.md')
const out = path.join(__dirname,'outputs','three-manifolds')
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
const across=42, land=refs.RimLand
const section = (n,t) => {
  const opening=(n-1)*across+hole+2*land, b=opening+2*t, span=b-t
  const metal=(b*rows*pitch-n*rows*Math.PI*(hole/2)**2)/1e6
  const thickness=(s,k)=>Math.sqrt(6*(p*pitch*span**2/k)/((pitch-hole)*s))
  const water=thickness(120,8), steam=thickness(80,8)
  return {opening,b,span,metal,water,steam,fw:thickness(120,12),fs:thickness(80,12),
          mass:(water+steam)*metal*7.85,stress:p*opening/(2*t)}
}
const o=section(4,20), c=section(5,20), ot=section(4,40), ct=section(5,40)
const old=refs.WaterMass+refs.SteamMass, pair=2*o.mass+c.mass, thick=2*ot.mass+ct.mass
const ratio=(2*o.opening**2+c.opening**2)/clear**2
Object.assign(refs,{
  SplitCenterGap:654.4-2*o.b-c.b,ThickCenterGap:654.4-2*ot.b-ct.b,ThickPlanSpace:1492-2*(2*ot.b+ct.b),
  CenterCount:5,OuterOpening:o.opening,CenterOpening:c.opening,OuterSpan:o.span,CenterSpan:c.span,
  OuterWidth:o.b,CenterWidth:c.b,BankWidth:2*o.b+c.b,BoundaryPitch:(o.b-3*across),
  ExtraWidth:2*o.b+c.b-width,OuterWater:o.water,CenterWater:c.water,OuterSteam:o.steam,CenterSteam:c.steam,
  FixedOuterWater:o.fw,FixedCenterWater:c.fw,FixedOuterSteam:o.fs,FixedCenterSteam:c.fs,
  OuterMetal:o.metal,CenterMetal:c.metal,
  NewWaterMass:(2*o.water*o.metal+c.water*c.metal)*7.85,
  NewSteamMass:(2*o.steam*o.metal+c.steam*c.metal)*7.85,
  OldPair:old,NewPair:pair,SavedFraction:1-pair/old,SixSaved:6*(old-pair),
  CommonStockMass:(2*o.metal+c.metal)*(c.water+c.steam)*7.85,
  OldArea:Math.PI*(clear/1000)**2/8,SplitArea:ratio*Math.PI*(clear/1000)**2/8,AreaFraction:ratio,
  SpeedMultiple:1/ratio,OuterDirect:o.stress,CenterDirect:c.stress,
  ThickWidth:2*ot.b+ct.b,ThickDirect:ct.stress,ThickOuterWater:ot.water,ThickCenterWater:ct.water,
  ThickOuterSteam:ot.steam,ThickCenterSteam:ct.steam,AddedArea:ct.metal-c.metal,
  ThickOuterMass:ot.mass,ThickCenterMass:ct.mass,ThickTotal:thick,ThickSaving:1-thick/old
})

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
  const mm=n=>Math.round(n)+' mm', tonnes=n=>(n/1000).toFixed(1)+' t'
  const tableRow=(label,a,b,m,w)=>`<tr><td>${label}</td><td>${a}</td><td>${b}</td><td>${tonnes(m)}</td><td>${mm(w)}</td></tr>`
  const cell=(a,b)=>Math.round(a)+' / '+Math.round(b)+' mm'
  function diagram(banks,y,caption,color){
    const W=banks.reduce((sum,a)=>sum+a.b,0)
    let left=400-W/2
    const line=banks.map(a=>{
      const center=left+a.b/2, start=center-a.opening/2
      const holes=Array.from({length:a.n},(_,i)=>`<rect x="${start+land+i*across}" y="${y}" width="${hole}" height="30" fill="#f1f7f7"/>`).join('')
      const g=`<path fill="${color}" d="M${left} ${y+30} a${a.b/2} ${a.b/2} 0 0 0 ${a.b} 0Z"/>
      <path fill="#f1f7f7" d="M${start} ${y+30} a${a.opening/2} ${a.opening/2} 0 0 0 ${a.opening} 0Z"/>
      <rect x="${left}" y="${y}" width="${a.b}" height="30" fill="#405669"/>${holes}
      <rect x="${left}" y="${y}" width="${a.b}" height="30" fill="none" stroke="white" stroke-width="1"/>
      <text x="${center}" y="${y+68}" text-anchor="middle">${a.opening} mm</text>`
      left+=a.b
      return g
    }).join('')
    return `<text x="25" y="${y-16}" font-weight="600">${caption}</text><text x="775" y="${y-16}" text-anchor="end">${W} mm overall</text>${line}`
  }
  const banks=(a,b)=>[{...a,n:4},{...b,n:5},{...a,n:4}]
  const summary=`<section><h2>What changes with three channels on each side?</h2>
<p>Keep all 13 columns and split them into banks of four, five and four. The two middle boundaries need room for adjacent walls. For the same internal pressure and stress assumptions, narrower chambers shorten the unsupported span.</p>
<div style="overflow-x:auto"><table><thead><tr><th>Chamber walls</th><th>Water sheet</th><th>Steam sheet</th><th>Sheets per unit</th><th>Bank width</th></tr></thead><tbody>
${tableRow('Original 20 mm',mm(refs.SimpleWater),mm(refs.SimpleSteam),old,width)}
${tableRow('Split 20 mm',cell(o.water,c.water),cell(o.steam,c.steam),pair,refs.BankWidth)}
${tableRow('Split 40 mm',cell(ot.water,ct.water),cell(ot.steam,ct.steam),thick,refs.ThickWidth)}
</tbody></table></div>
<p>Each split entry shows <strong>outer / center</strong> sheet thickness. The mass includes all six drilled sheets for one generator. It excludes shells, supports and common piping. These are simple-support estimates at 30 MPa differential.</p>
<p><strong>Wall stress matters.</strong> Average direct stress in the five-column shell falls from ${c.stress.toFixed(1)} MPa at 20 mm to ${ct.stress.toFixed(1)} MPa at 40 mm. The trial stress limits are 120 MPa for water and 80 MPa for steam. Joint bending and thermal stresses remain open.</p>
<svg viewBox="0 0 800 865" role="img" aria-label="Original and three-channel sections showing relative widths and holes" style="width:100%;display:block;fill:#153044;font:19px system-ui">
${diagram([{...section(13,20),n:13}],50,'One chamber per service','#426681')}
${diagram(banks(o,c),431,'Three chambers with 20 mm walls','#10796f')}
${diagram(banks(ot,ct),665,'Three chambers with 40 mm walls','#a3602a')}
</svg>
<p>Chamber widths, walls and hole positions are to scale. Plate thickness is schematic. Labels inside the channels give clear diameters. Adjacent shells touch in this minimum-width comparison.</p>
<p>The three openings together retain ${(100*ratio).toFixed(1)}% of the original flow area. At unchanged total volumetric flow, mean end velocity would be ${(1/ratio).toFixed(2)} times the original. With the 40 mm shell trial, the two banks together span 1,500 mm before any gap. The salt sheets are 1,492 mm apart in plan. The two banks would overlap by 95.6 mm at their existing centerlines.</p></section>`
  html=html.replace('</h1>','</h1>'+summary)
  const diagramSource=summary.match(/<svg[\s\S]*?<\/svg>/)[0]
  const css='section{background:#f1f7f7;padding:8px 20px;margin:20px 0}section h2{margin-top:8px;border:0}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{padding:.42em;text-align:right;border-bottom:1px solid #c8dcde}td:first-child,th:first-child{text-align:left}th{background:#153044;color:white}body{max-width:860px;margin:35px auto;padding:0 5%;font:17px/1.53 system-ui,sans-serif;color:#153044}h1,h2{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{body{font-size:11pt}h2{break-after:avoid}p{break-inside:avoid}}'
  fs.mkdirSync(out,{recursive:true})
  fs.writeFileSync(path.join(out,'sections.svg'),diagramSource.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" width="800" height="865" ').replace('system-ui">','Arial"><rect width="800" height="865" fill="#f1f7f7"/>'))
  fs.writeFileSync(path.join(out,'worksheet.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Three manifolds</title><style>'+css+'</style><body>'+html+'</body></html>')
  if(process.argv.includes('--save'))fs.writeFileSync(file,saved)
  console.log('Checked twice',Object.keys(refs).length,'outputs',refs)
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
