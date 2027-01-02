// Recompute the salt circulation worksheet and compare with the Python energy and pressure balances.
const fs=require('fs'), path=require('path')
const out=path.join(__dirname,'outputs','gallery-coupled')
const engine = require(process.env.HURMET_ENGINE)
const h = require(process.env.HURMET_HELPER || '../../../calculations/hurmet_display.cjs').checkingEngine(engine)
async function check(){
  const t=await import(require('url').pathToFileURL(process.env.TEMML_ENGINE).href)
  globalThis.temml=t.default.default || t.default
  const source=fs.readFileSync(path.join(out,'audit-input.md'),'utf8')
  const refs=JSON.parse(fs.readFileSync(path.join(out,'checks.json'),'utf8'))
  const first=await h.updateAndSave(source)
  const second=await h.updateAndSave(first)
  for (const text of [first,second]) {
    for (const [name,ref] of Object.entries(refs)) {
      const line=text.split('¢').find(item=>item.includes(' '+name+' = '))
      const match=line?.match(/〔([^〕]+)〕/)
      const v=Number(match?.[1].replaceAll(',','').replace('−','-'))
      if(!Number.isFinite(v)||Math.abs(v-ref)>1e-6*Math.abs(ref)) throw Error(name+' '+line+' expected '+ref)
    }
  }
  const saved=await h.forDisplay(second)
  if(saved.includes('NaN')||saved.includes('Error.'))throw Error('Display failure')
  if (!process.argv.includes('--check')) fs.writeFileSync(path.join(__dirname,'Gallery salt circulation - Hurmet.md'),saved)
  const worksheet=await h.hurmet2html(saved)
  if(/NaN|Error\.|<merror/.test(worksheet))throw Error('Worksheet rendering failure')
  const title=worksheet.match(/<h1[^>]*>([^<]+)/)?.[1] || 'Gallery salt circulation'
  const css=`body{max-width:850px;margin:2em auto;padding:0 5%;font:17px/1.5 system-ui,sans-serif;color:#153044}h1,h2,h3{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{nav{display:none}body{font-size:11pt}h2,h3{break-after:avoid}p{break-inside:avoid}}`
  fs.writeFileSync(path.join(out,'worksheet.html'),`<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title><style>${css}</style><body><nav><a href="index.html">View the report</a></nav>${worksheet}</body></html>`)
  console.log('Hurmet verified twice',Object.keys(refs).length,'quantities')
  const md=fs.readFileSync(path.join(__dirname,'gallery-coupled.md'),'utf8')
  if(require("child_process").spawnSync("pandoc",["--version"]).status!==0)return
  let html=require('child_process').execFileSync('pandoc',['-f','gfm','-t','html5','--wrap=none'],{input:md,encoding:'utf8'})
  // Use a common MW scale and keep the numeric table accessible in print.
  const study=JSON.parse(fs.readFileSync(path.join(out,'results.json'),'utf8'))
  const series=['Gap and bridges','Half air film'].map(k=>study[k].trial.axial_MW.slice().reverse())
  let cell=0
  html=html.replace(/<table>[\s\S]*?<\/table>/,table=>table.replace(/<td[^>]*>([0-9.]+)<\/td>/g,(_,value)=>{
    const i=cell%2, v=series[i][Math.floor(cell++/2)]
    if(v.toFixed(2)!==value)throw Error('Update axial heat table')
    const color=i?'#badfd7':'#fed9ac'
    return `<td style="background:linear-gradient(to right,${color} ${(v/4.5*100).toFixed(2)}%,transparent 0)">${value}</td>`
  }))
  if(cell!==16)throw Error('Expected eight elevation bands')
  html=html.replace(/href="(?!https:)/g,'href="../../')
  html='<nav><a href="worksheet.html">View the Hurmet equations</a></nav>'+html
  const style=`body{max-width:880px;margin:3em auto;padding:0 5%;font:17px/1.55 -apple-system,system-ui,sans-serif;color:#153044}h1,h2{line-height:1.18;letter-spacing:-.02em}h2{margin-top:1.7em;border-top:2px solid #187b76;padding-top:.6em}strong,a{color:#056861}table{width:100%;font-size:95%;border-collapse:collapse;font-variant-numeric:tabular-nums}td,th{border-bottom:1px solid #c8dada;padding:.38em .52em;text-align:right}td:first-child,th:first-child{text-align:left}th{background:#17344b;color:white}tr:nth-child(even){background:#f1f6f7}img{display:block;width:100%;max-width:730px;margin:auto}li{margin:.6em 0}code{overflow-wrap:anywhere}@media print{body{font-size:11pt;margin:0}table,img{break-inside:avoid}h2{break-after:avoid}}`
  fs.writeFileSync(path.join(out,'index.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>WISTR gallery salt circulation</title><style>'+style+'</style><body>'+html+'</body></html>')
}
check().catch(err=>{console.error(err);process.exit(1)})
