// Check the entire gallery profile before refreshing any published worksheet.
const fs = require('fs'), path = require('path'), crypto = require('crypto')
const {pathToFileURL} = require('url')
const root = __dirname, out = path.join(root,'outputs','coolant-pressure')
const runtime = process.env.HURMET_RUNTIME || path.dirname(process.env.HURMET_ENGINE || '')
if (!process.env.HURMET_RUNTIME && !process.env.HURMET_ENGINE)
  throw Error('Set HURMET_RUNTIME to the directory with hurmet.cjs and temml.mjs')
const engine = process.env.HURMET_ENGINE || path.join(runtime,'hurmet.cjs')
const h = require('../../../calculations/hurmet_display.cjs').checkingEngine(require(engine))
const read = file => fs.readFileSync(path.join(out,file),'utf8')
const file = 'Normal coolant pressure profile - Hurmet.md'
const resultFile = 'coolant-pressure-results.json'
const results = JSON.parse(read(resultFile))
const sha = file => crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex')

function values(text) {
  const result = {}
  for (const block of text.split('¢')) {
    const match = block.match(/^%%`\s*(\w+)\s*=[^`]*?〔([^〕]+)〕/)
    if (match) result[match[1]] = Number(match[2].replaceAll(',','').replace('−','-'))
  }
  return result
}
function near(x,y,key) {
  if (!Number.isFinite(x) || !Number.isFinite(y) || Math.abs(x-y)>1e-7*Math.max(1,Math.abs(y)))
    throw Error(key+' differs: '+x+' vs '+y)
}
function change(source, key, value) {
  const re = new RegExp('¢` '+key+' = [^`]+`')
  if (!re.test(source)) throw Error('Missing input '+key)
  return source.replace(re,'¢` '+key+' = '+value+' `')
}
async function run(){
  globalThis.temml = process.env.TEMML_ENGINE ? require(process.env.TEMML_ENGINE)
    : (await import(pathToFileURL(path.join(runtime,'temml.mjs')).href)).default
  for (const [name,hash] of Object.entries(results.sources)) {
    if (sha(path.resolve(root,'../../..',name))!==hash) throw Error('Stale source '+name)
  }
  const refs = results.hurmet_checks
  let text = read(file)
  for (let pass=0; pass<2; pass++) {
    text = await h.updateAndSave(text)
    const calc = values(text)
    near(Object.keys(calc).length,Object.keys(refs).length,'result count')
    for (const [key,x] of Object.entries(refs)) near(calc[key],x,key)
  }
  const lower = values(await h.updateAndSave(change(text,'TopPressure','0.5 bar')))
  const raised = values(await h.updateAndSave(change(text,'TopZ',(results.elevations_m.TopZ+1)+' m')))
  const changed = values(await h.updateAndSave(change(text,'PumpEfficiency','0.75')))
  for (const k of 'ABC') {
    near(refs['ReturnTop'+k], results.top_pressure_kPa_g/100, 'closure '+k)
    for (const tag of ['SGOut','Suction'+k,'Discharge'+k,'ReactorIn'+k,'Bottom'+k,'ReactorOut'+k,'SGIn'+k,'ReturnTop'+k])
      near(lower[tag], refs[tag]+.5-results.top_pressure_kPa_g/100, 'bias '+tag)
    near(raised['Suction'+k],refs['Suction'+k]+refs.ColdGradient/100,'datum '+k)
    near(changed['Input'+k],refs['Input'+k]*results.pump_efficiency/.75,'power '+k)
    near(changed['Discharge'+k],refs['Discharge'+k],'fixed pressure '+k)
  }
  near(lower.TotalInput,refs.TotalInput,'fixed power')
  const display = async text => (await h.forDisplay(text)).replace(/^saveDate: .*$/m,'saveDate: '+results.date)
  const saved = await display(text)
  const page = await h.hurmet2html(saved)
  if (await display(saved)!==saved || /NaN|Error\.|<merror|\?\?/.test(saved+page)
      || !saved.includes('format = "h3"')) throw Error('Check display or save/reopen')
  const report = {passed:true,revision:results.revision,numerical_comparisons:Object.keys(refs).length,
    checks:['two high-precision passes','compact save/reopen','three circuits and three loss cases',
            'gas bias shift','crossover elevation shift','efficiency sensitivity'],engine_sha256:sha(engine)}
  const rows = Object.entries(results.cases.Nominal.circuits).map(([k,c],i) => {
    const p=c.pressures_bar_g
    const cells=[c.rise_kPa.toFixed(1),c.head_m.toFixed(2),p.Suction.toFixed(3),p.Discharge.toFixed(3),
                 c.shaft_kW.toFixed(1),c.electrical_kW.toFixed(1)]
    return '<tr><th>P-'+(101+i)+' · '+k+'</th>'+cells.map(x=>'<td>'+x+'</td>').join('')+'</tr>'
  }).join('')
  const table = '<div style="overflow:auto"><table><tr><th>Pump</th><th>Rise (kPa)</th><th>Head (m)</th><th>Suction (bar g)</th><th>Discharge (bar g)</th><th>Shaft (kW)</th><th>Input (kW)</th></tr>'+rows+'</table></div>'
  const summary = '<p><b>'+refs.TotalInput.toFixed(2)+' MW electrical</b> across three pumps. The mean bottom-plenum pressure is '+refs.MeanBottom.toFixed(2)+' bar(g) at the assumed '+results.top_pressure_kPa_g/100+' bar(g) crossover reference.</p>'
  const preview = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Coolant pressure · Modular gallery</title><style>body{max-width:850px;margin:32px auto;padding:0 5%;color:#17334c;font:17px/1.5 system-ui,sans-serif}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}td,th{padding:7px;text-align:right;border-bottom:1px solid #b7ced6}th{background:#eaf4f4}h2{border-top:2px solid #10766b;padding-top:.8em}a{color:#06645e}.hurmet-calc{display:block;overflow-x:auto;padding:.2em 0}p:has(.hurmet-calc){margin:.4em 0}</style><a href="../../../../steam-generator/calculations/installed-hydraulics/outputs/index.html">Installed pump duty and loss breakdown</a>'+page.replace('</h1>','</h1>'+summary+table)
  fs.writeFileSync(path.join(out,'coolant-pressure.html'),preview)
  fs.writeFileSync(path.join(root,file), saved)
  fs.copyFileSync(path.join(out,resultFile),path.join(root,resultFile))
  fs.writeFileSync(path.join(root,'coolant-pressure-hurmet-checks.json'),JSON.stringify(report,null,2)+'\n')
  console.log(report)
}
run().catch(error=>{console.error(error);process.exitCode=1})
