const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url')
const dir=process.env.HURMET_RUNTIME
if (!dir) throw Error('Set HURMET_RUNTIME to the directory containing hurmet.cjs and temml.mjs')
const engine=require(path.resolve(dir,'hurmet.cjs'))
const h=require('../../../../calculations/hurmet_display.cjs').checkingEngine(engine)
const file=process.argv[2]
const src=fs.readFileSync('source.txt','utf8').split('\n')
 .map(line => /^[=>]/.test(line) ? '¢` '+line.slice(1)+' `' : line).join('\n')
async function run(){
 globalThis.temml=(await import(pathToFileURL(path.join(dir,'temml.mjs')).href)).default
 const refs=JSON.parse(fs.readFileSync('refs.json'))
 let text=src
 for(let n=0;n<2;n++){
  text=await h.updateAndSave(text)
  for(const [name,val] of Object.entries(refs)){
   let line=text.split('¢').find(s=>s.includes(' '+name+' = '))
   const r=line?.match(/〔([^〕]+)〕/)
   const x=Number(r?.[1].replaceAll(',','').replace('−','-'))
   if(!Number.isFinite(x)||Math.abs(x-val)>1e-6*Math.abs(val))throw Error(name+' expected '+val+' got '+line+' from '+text.slice(0,260))
  }
 }
 // Keep the study date stable when the runtime serializes a new save date.
 const dated = text => text.replace(/^saveDate: .*$/m,'saveDate: '+(process.argv[3] || '2026-12-30'))
 const saved=dated(await h.forDisplay(text))
 if(dated(await h.forDisplay(saved)) !== saved) throw Error('Display round trip changed the worksheet')
 let page=await h.hurmet2html(saved)
 if(/NaN|Error\.|<merror|\?\?/.test(page+saved))throw Error('Check math markup')
 fs.writeFileSync(file,saved)
 fs.writeFileSync('worksheet.html','<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+file.replace(' - Hurmet.md','')+'</title><style>body{max-width:810px;margin:32px auto;padding:0 5%;color:#17334c;font:17px/1.5 system-ui,sans-serif}a{color:#06645e}h2{border-top:2px solid #10766b;padding-top:1em;margin-top:1.6em}.hurmet-calc{display:block;overflow-x:auto;padding:.22em 0}p:has(.hurmet-calc){margin:.42em 0}</style><body><a href="index.html">← Calculation report</a>'+page+'</body></html>')
 console.log('Hurmet checked twice',Object.keys(refs).length,'results')
}
run().catch(e=>{console.error(e);process.exitCode=1})
