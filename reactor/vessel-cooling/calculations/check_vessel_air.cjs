// Recompute the air-path worksheet and compare with the Python energy and pressure balances.
const fs=require('fs'), path=require('path')
const out=path.join(__dirname,'outputs','vessel-air')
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
      const v=Number(match?.[1].replaceAll(',',''))
      if(!Number.isFinite(v)||Math.abs(v-ref)>1e-6*ref) throw Error(name+' '+line+' expected '+ref)
    }
  }
  const saved=await h.forDisplay(second)
  if(saved.includes('NaN')||saved.includes('Error.'))throw Error('Display failure')
  fs.writeFileSync(path.join(__dirname,'Vessel air cooling - Hurmet.md'),saved)
  const worksheet=await h.hurmet2html(saved)
  if(/NaN|Error\.|<merror/.test(worksheet))throw Error('Worksheet rendering failure')
  const title=worksheet.match(/<h1[^>]*>([^<]+)/)?.[1] || 'Vessel air cooling'
  const css=`body{max-width:850px;margin:2em auto;padding:0 5%;font:17px/1.5 system-ui,sans-serif;color:#153044}h1,h2,h3{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{nav{display:none}body{font-size:11pt}h2,h3{break-after:avoid}p{break-inside:avoid}}`
  fs.writeFileSync(path.join(out,'worksheet.html'),`<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title><style>${css}</style><body><nav><a href="index.html">View the report</a></nav>${worksheet}</body></html>`)
  console.log('Hurmet verified twice',Object.keys(refs).length,'quantities')
  const md=fs.readFileSync(path.join(__dirname,'vessel-air-check.md'),'utf8')
  const models=process.env.MODELS_ROOT || path.resolve(__dirname,'../../../geometry')
  if(require("child_process").spawnSync("pandoc",["--version"]).status!==0)return
  let html=require('child_process').execFileSync('pandoc',['-f','gfm','-t','html5','--wrap=none'],{input:md,encoding:'utf8'})
  html=html.replace(/href="(?!https:)/g,'href="../../')
  // Keep the report portable when the local renders are available.
  html=html.replace(/<img [^>]*src="((?:\.\.\/){3}geometry\/outputs\/([^"]+\.png))"[^>]*>/g,
    (tag,src,file)=>{
      const picture=path.join(models,'outputs',file)
      return fs.existsSync(picture) ? tag.replace(src,'data:image/png;base64,'+fs.readFileSync(picture).toString('base64')) : ''
    })
  html='<nav><a href="worksheet.html">View the Hurmet equations</a></nav>'+html
  const style=`body{max-width:880px;margin:3em auto;padding:0 5%;font:17px/1.55 -apple-system,system-ui,sans-serif;color:#153044}h1,h2{line-height:1.18;letter-spacing:-.02em}h2{margin-top:1.7em;border-top:2px solid #187b76;padding-top:.6em}strong,a{color:#056861}table{width:100%;font-size:95%;border-collapse:collapse;font-variant-numeric:tabular-nums}td,th{border-bottom:1px solid #c8dada;padding:.38em .52em;text-align:right}td:first-child,th:first-child{text-align:left}th{background:#17344b;color:white}tr:nth-child(even){background:#f1f6f7}img{display:block;width:100%;max-width:730px;margin:auto}li{margin:.6em 0}code{overflow-wrap:anywhere}@media print{body{font-size:11pt;margin:0}table,img{break-inside:avoid}h2{break-after:avoid}}`
  fs.writeFileSync(path.join(out,'index.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>WISTR vessel air cooling</title><style>'+style+'</style><body>'+html+'</body></html>')
}
check().catch(err=>{console.error(err);process.exit(1)})
