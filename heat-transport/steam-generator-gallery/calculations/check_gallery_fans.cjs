// Recompute the forced air worksheet and compare with the Python energy and pressure balances.
const fs=require('fs'), path=require('path')
const out=path.join(__dirname,'outputs','gallery-fans')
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
  if (!process.argv.includes('--check')) fs.writeFileSync(path.join(__dirname,'Gallery forced air - Hurmet.md'),saved)
  const worksheet=await h.hurmet2html(saved)
  if(/NaN|Error\.|<merror/.test(worksheet))throw Error('Worksheet rendering failure')
  const title=worksheet.match(/<h1[^>]*>([^<]+)/)?.[1] || 'Gallery forced air'
  const css=`body{max-width:850px;margin:2em auto;padding:0 5%;font:17px/1.5 system-ui,sans-serif;color:#153044}h1,h2,h3{line-height:1.2}h2{border-top:2px solid #187b76;padding-top:.6em;margin-top:1.6em}a{color:#056861}.hurmet-calc{display:block;overflow-x:auto;padding:.15em 0}p:has(.hurmet-calc){margin:.42em 0}math{font-size:1.08em}@media print{nav{display:none}body{font-size:11pt}h2,h3{break-after:avoid}p{break-inside:avoid}}`
  fs.writeFileSync(path.join(out,'worksheet.html'),`<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title><style>${css}</style><body><nav><a href="index.html">View the report</a></nav>${worksheet}</body></html>`)
  console.log('Hurmet verified twice',Object.keys(refs).length,'quantities')
  const md=fs.readFileSync(path.join(__dirname,'gallery-fans.md'),'utf8')
  if(require("child_process").spawnSync("pandoc",["--version"]).status!==0)return
  let html=require('child_process').execFileSync('pandoc',['-f','gfm','-t','html5','--wrap=none'],{input:md,encoding:'utf8'})
  // Compare the published tables with the calculation on each build.
  const results=JSON.parse(fs.readFileSync(path.join(out,'results.json'),'utf8'))
  const series=[['0','200','400','500','750','limit'],['400','smaller','crown','pump','winter','cool','coldstart']]
  let table=0
  html=html.replace(/<table[\s>][\s\S]*?<\/table>/g,block=>{
    const i=table++, rows=series[i]
    let j=0
    const content=block.replace(/<tr[^>]*>([\s\S]*?)<\/tr>/g,(tr,row)=>{
      if(!row.includes('<td'))return tr
      const r=results[rows[j++]]
      const keys=i===0?['totalPa','air','salt','electric','wall','heat']:['air','wall','heat']
      let k=0
      let updated=tr.replace(/<td[^>]*>([0-9.]+)<\/td>/g,(td,v)=>{
        const key=keys[k++]
        const decimals=(v.split('.')[1]||'').length
        if(r[key].toFixed(decimals)!==v)throw Error('Stale table '+i+' '+key+' '+v+' vs '+r[key])
        if(key==='wall' && r.margin<.005)return '<td style="background:#fddcca">'+v+'</td>'
        if(key!=='heat')return td
        const fill=(100*r.heat/30).toFixed(2)
        return '<td style="background:linear-gradient(to right,#b9e4dc '+fill+'%,transparent 0)">'+v+'</td>'
      })
      if(k!==keys.length)throw Error('Unexpected column count')
      return updated
    })
    if(j!==rows.length)throw Error('Unexpected row count')
    return content
  })
  if(table!==2)throw Error('Expected two tables')
  html=html.replace(/href="(?!https:)/g,'href="../../')
  html='<nav><a href="worksheet.html">View the Hurmet equations</a></nav>'+html
  const style=`body{max-width:880px;margin:3em auto;padding:0 5%;font:17px/1.55 -apple-system,system-ui,sans-serif;color:#153044}h1,h2{line-height:1.18;letter-spacing:-.02em}h2{margin-top:1.7em;border-top:2px solid #187b76;padding-top:.6em}strong,a{color:#056861}table{width:100%;font-size:95%;border-collapse:collapse;font-variant-numeric:tabular-nums}td,th{border-bottom:1px solid #c8dada;padding:.38em .52em;text-align:right}td:first-child,th:first-child{text-align:left}th{background:#17344b;color:white}tr:nth-child(even){background:#f1f6f7}img{display:block;width:100%;max-width:730px;margin:auto}li{margin:.6em 0}code{overflow-wrap:anywhere}@media print{body{font-size:11pt;margin:0}table,img{break-inside:avoid}h2{break-after:avoid}}`
  fs.writeFileSync(path.join(out,'index.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Gallery forced air</title><style>'+style+'</style><body>'+html+'</body></html>')
}
check().catch(err=>{console.error(err);process.exit(1)})
