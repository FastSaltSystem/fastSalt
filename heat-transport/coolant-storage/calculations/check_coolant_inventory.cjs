// Recalculate the actual Hurmet worksheet; compare to independent Python arithmetic.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const dir=process.env.HURMET_RUNTIME;
const bundle=process.env.HURMET_ENGINE || path.resolve(dir,'hurmet.cjs');
const h=require('../../../calculations/hurmet_display.cjs').checkingEngine(require(bundle));
const root=__dirname,file=path.join(root,'Coolant inventory and storage capacity - Hurmet.md');
const results=JSON.parse(fs.readFileSync(path.join(root,'coolant-inventory-results.json'),'utf8'));
function val(s,n){const m=s.match(new RegExp('¢(?:\\?\\?|%%)` '+n+' = (?:(?!`).)*?〔([^〕]+)〕','s'));if(!m)throw Error('Missing '+n);return Number(m[1].replaceAll(',','').replace('−','-'));}
async function calc(s){const out=await h.updateAndSave(s);const html=await h.hurmet2html(out);if(html.includes('Error.')||out.includes('NaN')){fs.writeFileSync(path.join(root,'hurmet-error.html'),html);throw Error('Hurmet evaluation error');}return out;}
function near(a,b,name){if(!Number.isFinite(a)||Math.abs(a-b)>3e-6*Math.max(Math.abs(b),.01))throw Error(`${name}: ${a} != ${b}`);}
(async()=>{
 globalThis.temml=process.env.TEMML_ENGINE ? require(process.env.TEMML_ENGINE) :
    (await import(require('url').pathToFileURL(path.join(dir,'temml.mjs')).href)).default;
 const source=fs.readFileSync(file,'utf8'),first=await calc(source),saved=await calc(first);
 for(const [n,v] of Object.entries(results.hurmet_checks)){near(val(saved,n),v,n);near(val(first,n),val(saved,n),'reopen '+n);}
 const d=results.inputs.TankOD.value,wall=results.inputs.TankWall.value;
 const trial=d+0.5;
 const bigger=await calc(saved.replace(/TankOD = [0-9.]+ m/,'TankOD = '+trial+' m'));
 near(val(bigger,'TankWorking')/val(saved,'TankWorking'),Math.pow((trial-2*wall)/(d-2*wall),2),'Tank diameter sensitivity');
 const reference=require('../../steam-generator-gallery/calculations/modular-generator/sg-open-plenum/expected.json');
 near(val(saved,'SGVolumeEach')*(2112.68-.5635*723.15),reference.Salt,'Support study flooded salt mass');
 near(val(saved,'CrossCount'),30,'Upper bridges per bank');
 near(val(saved,'SaltLegs'),7200,'Salt legs per bank');
 const routes=require('../../coolant-pump/calculations/modular-pump/routes.json');
 const {MainBore,BranchBore,DensityIntercept,DensitySlope,InventoryMargin,HotTemperature}=results.inputs;
 const pipes=Object.entries(routes).reduce((sum,[name,route])=>
    sum+route.length*Math.PI/4*((name.endsWith(' tie')?BranchBore.value:MainBore.value)**2),0);
 near(val(saved,'HotPipeVolume')+val(saved,'ColdPipeVolume'),pipes,'All 27 physical pipe routes');
 const less=await calc(saved.replace('BridgesPerModule = 3','BridgesPerModule = 2'));
 near(val(saved,'LoopVolume')-val(less,'LoopVolume'),60*Math.PI*.1**2*1.5998,'One fewer bridge in each module');
 near(val(saved,'Generators'),6,'SG count');
 if(val(saved,'WorkingSurplus')<0)throw Error('Storage undersized');
 const warmer=await calc(saved.replace(/FillTemperature = [0-9.]+ K/,'FillTemperature = 773.15 K'));
 const scenario=results.fill_temperature_sensitivity.find(x=>x.fill_temperature_K===773.15);
 near(val(warmer,'FullDrainHot'),scenario.hot_drain_m3,'Fill temperature mass conservation');
 near(val(warmer,'NormalExpansionVolume'),scenario.normal_expansion_m3,'Expansion temperature sensitivity');
 const cooler=await calc(saved.replace(/StoreTemperature = [0-9.]+ K/,'StoreTemperature = 773.15 K'));
 const density=DensityIntercept.value-DensitySlope.value*773.15;
 near(val(cooler,'FullDrainStore'),results.hurmet_checks.ChargeMass/density,'Storage temperature sensitivity');
 near(val(cooler,'FullDrainHot'),val(saved,'FullDrainHot'),'Hot drain independent of storage temperature');
 fs.writeFileSync(file,(await h.forDisplay(saved)).replace(/^saveDate: .*$/m,'saveDate: 2027-01-01'));const preview=path.join(root,'outputs','coolant-inventory');fs.mkdirSync(preview,{recursive:true});
 const page=await h.hurmet2html(saved);
 if(/NaN|Error\.|<merror|\?\?/.test(page))throw Error('Worksheet markup error');
 const v=results.hurmet_checks;
 const rows=[['Reactor','ReactorVolume'],['Six steam generators','SGVolume'],['Pipes and vessel nozzles','PipeVolume'],['Pump cavities','PumpVolume'],['Full circuit','LoopVolume'],['Full charge at '+HotTemperature.value+' K','FullDrainHot'],['Required with '+(100*InventoryMargin.value)+'% allowance','RequiredWorking'],['Tank working volume','TankWorking'],['Remaining capacity','WorkingSurplus']];
 rows.splice(4,0,['Small services','ServiceVolume']);
 fs.writeFileSync(path.join(preview,'coolant-inventory.html'),`<!doctype html><html lang="en"><meta charset="utf-8"><title>TK-401 · Coolant inventory</title>
 <style>body{max-width:850px;margin:40px auto;padding:0 5%;color:#19354b;font:17px/1.5 system-ui,sans-serif}h2{border-top:2px solid #10766b;padding-top:1em;margin-top:1.6em}.hurmet-calc{display:block;overflow-x:auto}p:has(.hurmet-calc){margin:.42em 0}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}td{border-bottom:1px solid #ced9de;padding:6px}td+td{text-align:right}tr:nth-child(6),tr:last-child{font-weight:bold;background:#def2eb}</style>
 <body><h1>TK-401 · ${d} m diameter × ${results.inputs.TankHeight.value} m high</h1><p>D-092 tee reference · <a href="../../../../steam-generator/calculations/installed-hydraulics/outputs/index.html">Installed D-096 balance</a></p><table>${rows.map(([n,k])=>'<tr><td>'+n+'</td><td>'+(v[k]??results.inputs[k].value).toFixed(1)+' m³</td></tr>').join('')}</table>${page}</body></html>`);

 const report={passed:true,numerical_comparisons:Object.keys(results.hurmet_checks).length,checks:['Hurmet save/reopen','support mass closure','27 modular routes','crossover sensitivity','tank diameter sensitivity','fill temperature mass balance','storage temperature sensitivity'],engine_sha256:crypto.createHash('sha256').update(fs.readFileSync(bundle)).digest('hex')};
 fs.writeFileSync(path.join(root,'coolant-inventory-hurmet-checks.json'),JSON.stringify(report,null,2)+'\n');console.log(report);
})().catch(e=>{console.error(e);process.exit(1)});
