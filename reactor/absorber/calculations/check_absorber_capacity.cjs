const fs=require('fs'),path=require('path'),crypto=require('crypto');
const h=require('../../../calculations/hurmet_display.cjs').checkingEngine(require(process.env.HURMET_ENGINE));const temml=require(process.env.TEMML_ENGINE);
globalThis.temml=temml.default || temml;
const file=path.join(__dirname,'Absorber capacity and gas modules - Hurmet.md');
const r=JSON.parse(fs.readFileSync(path.join(__dirname,'absorber-capacity-results.json')));
function val(s,n){const m=s.match(new RegExp('¢(?:\\?\\?|%%)` '+n+' = (?:(?!`).)*?〔([^〕]+)〕','s'));if(!m)throw Error('Missing '+n);return Number(m[1].replaceAll(',',''));}
function near(a,b,n){if(!Number.isFinite(a)||Math.abs(a-b)>Math.max(1e-7,4e-6*Math.abs(b)))throw Error(`${n}: ${a} != ${b}`);}
async function calc(s){const out=await h.updateAndSave(s);const html=await h.hurmet2html(out);if(html.includes('Error.')||out.includes('NaN'))throw Error('Hurmet evaluation error');return out;}
(async()=>{
 const original=fs.readFileSync(file,'utf8'),first=await calc(original),saved=await calc(first);
 for(const [n,x] of Object.entries(r.hurmet_checks)){near(val(saved,n),n==='Gradient'||n.endsWith('P0')||n.endsWith('Final')?x/1000:x,n);near(val(saved,n),val(first,n),'reopen '+n);}
 const changed=await calc(saved.replace(/¢` TankWall = [^`]+`/,'¢` TankWall = 0.004 m `'));
 near(val(changed,'NetActiveL'),1000*(1.84-.008-.001)*(.06115-.008)*(3.4-.008),'wall sensitivity');
 const shifted=await calc(saved.replace(/¢` DividerRadius = [^`]+`/,'¢` DividerRadius = 0.89 m `'));
 for(const [n,sign] of [['PrimaryActiveL',1],['SecondaryActiveL',-1]])
  near(val(shifted,n)-val(saved,n),sign*1000*.01*.05715*3.396,'divider '+n);
 const previous=await calc(saved.replace(/¢` TankStart = [^`]+`/,'¢` TankStart = 0.100 m `'));
 near(val(previous,'SecondaryActiveL'),val(saved,'SecondaryActiveL'),'secondary unchanged with inner radius');
 near(val(saved,'PrimaryActiveL')-val(previous,'PrimaryActiveL'),1000*.04*.05715*3.396,'primary extension');
 near(val(saved,'PrimaryDifferenceL'),6*val(saved,'PrimaryActiveL')-955,'Michigan primary');
 near(val(saved,'SecondaryDifferenceL'),6*val(saved,'SecondaryActiveL')-1183,'Michigan secondary');
 near(val(saved,'StudySecondaryL'),193.8,'sizing notes');
 const elevation=Number(saved.match(/¢` ReservoirBottom = ([-.0-9]+) m/)[1]);
 const moved=await calc(saved.replace(/¢` ReservoirBottom = [^`]+`/,'¢` ReservoirBottom = '+(elevation+1)+' m `'));
 for(const p of ['ActivePrimary','ActiveSecondary'])near(val(moved,p+'P0')-val(saved,p+'P0'),r.head_gradient_Pa_m/1000,'elevation '+p);
 fs.writeFileSync(file,await h.forDisplay(saved));const out=path.join(__dirname,'outputs','absorber-capacity');fs.mkdirSync(out,{recursive:true});const body=(await h.hurmet2html(saved)).replaceAll('src="assets/', 'src="../../assets/');
 if (!body.includes('src="../../assets/absorber-injection-original-dimensioned.png"') || !body.includes('Michigan team input and results record')) throw Error('Missing team record or historical drawing');
 fs.writeFileSync(path.join(out,'absorber-capacity.html'),`<!doctype html><html lang="en"><meta charset="utf-8">
 <meta name="viewport" content="width=device-width,initial-scale=1"><title>WISTR absorber capacity and gas modules</title>
 <style>body{max-width:54rem;margin:2em auto;padding:0 1.25em;color:#173345;font:16px/1.4 system-ui,sans-serif}
 h1,h2,h3{line-height:1.15}h2{margin-top:1.6em;padding-top:.5em;border-top:1px solid #b1c9d3;color:#146778}
 p{margin:.65em 0}p:has(.hurmet-calc){margin:.27em 0;overflow:auto}img{max-width:100%;height:auto}
 table{width:100%;border-collapse:collapse}td,th{border:1px solid #ccdae1;padding:.4em;text-align:left}th{background:#eaf3f7}
 @media print{body{font-size:10pt}h2,h3{break-after:avoid}table,img{break-inside:avoid}}</style>
 <body><nav><a href="../../../design/pid/outputs/current/WISTR-absorber-PID.pdf#page=3">View the P&amp;ID elevation drawing (sheet 3)</a></nav>${body}</body></html>`);
 const review=path.resolve(__dirname,'../../../calculations/outputs/worksheet-review/01-Absorber-capacity-and-gas-modules.html');
 if (fs.existsSync(review)) {
   const prefix=fs.readFileSync(review,'utf8').split('</nav>')[0];
   if (prefix.includes('<nav>')) fs.writeFileSync(review,prefix+'</nav>'+body.replaceAll('src="../../assets/','src="../../../reactor/absorber/calculations/assets/')+'</body></html>');
 }
 const checks={passed:true,equations:Object.keys(r.hurmet_checks).length,checks:['Python numerical comparison','save and reopen','absorber tank-wall sensitivity','divider sensitivity','inner end sensitivity','Michigan totals','reservoir elevation sensitivity','historical drawing and Michigan record retained'],engine_sha256:crypto.createHash('sha256').update(fs.readFileSync(process.env.HURMET_ENGINE)).digest('hex')};
 fs.writeFileSync(path.join(__dirname,'absorber-capacity-hurmet-checks.json'),JSON.stringify(checks,null,2)+'\n');console.log(checks);
})().catch(e=>{console.error(e);process.exit(1)});
