const fs=require('fs'),path=require('path');
const hp=process.env.HURMET_ENGINE;
if(!hp)throw Error('Set HURMET_ENGINE to the official Hurmet bundle');
const h=require('../../../../calculations/hurmet_display.cjs').checkingEngine(require(hp));
const sibling=name=>path.join(path.dirname(hp),name);
const temml=require(process.env.TEMML_ENGINE || sibling(fs.existsSync(sibling('temml.cjs'))?'temml.cjs':'temml.mjs'));
globalThis.temml=temml.default || temml;
const p=process.argv[2] || path.join(__dirname,'..','Molten-salt coolant insulation - Hurmet.md');
function result(s,n){const m=s.match(new RegExp('¢(?:\\?\\?|%%)` '+n+' = (?:(?!`).)*?〔([^〕]+)〕','s'));if(!m)throw Error('Missing '+n);return Number(m[1].replaceAll(',',''));}
async function check(s){const out=await h.updateAndSave(s);const html=await h.hurmet2html(out);if(html.includes('Error.'))throw Error('Hurmet calculation error');return out;}
(async()=>{
 const source=fs.readFileSync(p,'utf8');const normal=await check(source);const roundtrip=await check(normal);
 require('child_process').execFileSync(process.env.PYTHON || 'python3',
   [path.join(__dirname, 'verify_salt_insulation.py'), '-'], {input:normal, encoding:'utf8'});
 const out=path.join(__dirname,'..','outputs','molten-salt-insulation');
 fs.mkdirSync(out,{recursive:true});
 fs.writeFileSync(path.join(out, 'molten-salt-insulation.html'), await h.hurmet2html(normal));
 const names=[...source.matchAll(/¢(?:\?\?|%%)` (\w+) =/g)].map(m=>m[1]);
 for(const n of names)if(result(normal,n)!==result(roundtrip,n))throw Error('Roundtrip changed '+n);
 for(const [oldval,newval] of [ ['Ambient = 313.15','Ambient = 323.15'], ['Conductivity = 0.09','Conductivity = 0.11'], ['Emissivity = 0.2','Emissivity = 0.1'] ]){
  if(!source.includes(oldval))throw Error('Missing input '+oldval);
  const changed=await check(source.replace(oldval,newval));
  if(result(changed,'HotThickness')<=result(normal,'HotThickness'))throw Error('Sensitivity failed '+oldval);
  console.log(newval+': hot-leg thickness '+result(changed,'HotThickness')+' mm');
 }
 const bad=await h.hurmet2html(source.replace('Ambient = 313.15','Ambient = 340'));
 if(!bad.includes('Error.'))throw Error('Invalid target/ambient not rejected');
 console.log(names.length+' results round-trip unchanged; three sensitivities and invalid-input guard passed.');
})();
