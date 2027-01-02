"""Raised annex with stationary fans. SI with thermal duties in MW."""
from pathlib import Path
import json
from unittest.mock import patch

from gallery_annex_flow import ANNEX, MAINS, balance, a, c
from gallery_pumped import coupled

OUT = Path(__file__).resolve().parent / 'outputs/gallery-louvres'
# Dimensions from build_gallery_fans.py and the seven damper faces in scene 31.
WIDTH, HEIGHT = ANNEX.clear_width, 2.27
BAY, LOW, JAMB = 1.526, 1.03, .07
FREE = .50
OLD = WIDTH * HEIGHT
# Two half end mullions and three internal mullions in build_gallery_air.py
OLD_CLEAR = (WIDTH - 4*.12) * HEIGHT
FULL = (WIDTH - 3*BAY - 8*JAMB) * HEIGHT
SHORT = 3*(BAY - 2*JAMB)*LOW
NEW = FULL + SHORT
GROSS = OLD - 3*BAY*(HEIGHT-LOW)
LARGE = (WIDTH/3 - BAY - 2*JAMB)*HEIGHT
assert abs(NEW - sum((w-2*JAMB)*h for w,h in
        [(2.8132,HEIGHT),(4.1264,HEIGHT),(4.1264,HEIGHT),(1.3132,HEIGHT)] + [(BAY,LOW)]*3)) < 1e-6
CASES = {'original': OLD, 'gross': GROSS, 'oldClear': OLD_CLEAR,
         'open': NEW, 'upperOnly': FULL, 'oneClosed': NEW-LARGE,
         'half': NEW/2, 'doubleLoss': NEW}

def solve(area, pumped=False, n=128, loss=2.):
    # Only resize the inlet term. The solver applies the annex width ratio
    # to all three common losses, so remove it from this one input first.
    free = FREE*area
    with patch.object(a, 'intake', free*12.48/WIDTH*(2/loss)**.5):
        r = coupled(.30,0.,n) if pumped else balance(ANNEX,MAINS,{},n)
    assert abs(a.intake*WIDTH/12.48 - FREE*OLD)<1e-8
    r['net'] = r['heat']-r.get('shaftMW',0.)
    r['free'] = free
    r['velocity'] = r['air']/a.rho(r['tin'])/free
    r['inletPa'] = .5*loss*a.rho(r['tin'])*r['velocity']**2
    rest = r['air']**2/a.rho(r['tin'])*((WIDTH*1.14)**-2+(WIDTH*2.30)**-2)
    for loop in r['loops']:
        assert abs(loop['common']-r['inletPa']-rest)<1e-4
        assert max(map(abs,loop['airNet']))<.001
    assert abs(r['heat']-r['airMW'])<1.e-6
    return r

def study():
    OUT.mkdir(parents=True,exist_ok=True)
    results={}
    for key,area in CASES.items():
        results[key]=solve(area, loss=4. if key=='doubleLoss' else 2.)
    for key in ('original','oldClear','open'):
        results[key+'P']=solve(CASES[key],True)
    results['fine']=solve(NEW,n=512)
    for k,r in results.items():
        print(k,*(round(r[j],6) for j in ('free','inletPa','velocity','air','salt','heat','net','cold','airK')),
              round(r['loops'][1]['airDrive'][0],3),flush=True)
    assert abs(results['fine']['heat']-results['open']['heat'])<.001
    (OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n')
    return results

def worksheet(results):
    cells=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Natural draft through the fan bypass''','¢` format = "h3" `']
    refs={}
    add=cells.append
    def val(name,v,u=''):
        add(f'¢` {name} = {v:.14g} {u} `')
    def calc(name,expr,u,ref):
        add(f'¢%%` {name} = {expr} = %% {u} `')
        refs[name]=ref
    add('This preliminary check uses the seven bypass bays in the Blender fan study. All bypass dampers are assumed open. The stopped fans pass no air. The Python solver supplies the coupled flow and temperatures for each case.')
    add('## Louvre geometry')
    val('Width',WIDTH,'m')
    val('Height',HEIGHT,'m')
    val('FanBay',BAY,'m')
    val('LowHeight',LOW,'m')
    val('Jamb',JAMB*1000,'mm')
    val('FreeFraction',FREE)
    calc('PriorFree','Width * Height * FreeFraction','m2',OLD*FREE)
    calc('TallFace','(Width - 3 * FanBay - 8 * Jamb) * Height','m2',FULL)
    calc('LowFace','3 * (FanBay - 2 * Jamb) * LowHeight','m2',SHORT)
    calc('OpenFree','(TallFace + LowFace) * FreeFraction','m2',NEW*FREE)
    calc('AreaReduction','100 * (1 - OpenFree / PriorFree)','',100*(1-NEW/OLD))
    add('Area reduction is in percent relative to the earlier calculation. It included no separate allowance for the original mullions.')
    add('## Air and heat balances with all pumps and fans stopped')
    val('Density',a.rho(298.15),'kg/m3')
    val('LossFactor',2)
    val('Outside',298.15,'K')
    val('HotSalt',890,'K')
    for tag,key in [('Prior','original'),('Open','open')]:
        r=results[key]
        add('### '+('Original intake' if tag=='Prior' else 'Seven open bypass bays'))
        def valcase(name,v,u):val(tag+name,v,u)
        def eq(name,expr,u,v):calc(tag+name,expr.replace('@',tag),u,v)
        valcase('Air',r['air'],'kg/s')
        valcase('Salt',r['salt'],'kg/s')
        valcase('Return',r['cold'],'K')
        valcase('Exhaust',r['airK'],'K')
        valcase('SaltCp',c.saltcp((r['cold']+r['hot'])/2)/1000,'kJ/kg/K')
        valcase('AirCp',(a.enthalpy(r['airK'])-a.enthalpy(r['tin']))/(r['airK']-r['tin'])/1000,'kJ/kg/K')
        eq('Velocity','@Air / (Density * @Free)','m/s',r['velocity'])
        eq('Loss','LossFactor * Density * @Velocity^2 / 2','Pa',r['inletPa'])
        eq('SaltDuty','@Salt * @SaltCp * (HotSalt - @Return)','MW',r['heat'])
        eq('AirDuty','@Air * @AirCp * (@Exhaust - Outside)','MW',r['airMW'])
    add('## Change across all six generators')
    calc('ExtraLoss','OpenLoss - PriorLoss','Pa',results['open']['inletPa']-results['original']['inletPa'])
    calc('LostHeat','PriorAirDuty - OpenAirDuty','kW',1000*(results['original']['heat']-results['open']['heat']))
    add('## Draft balance for the middle pair, rising salt leg')
    l=results['open']['loops'][1]
    val('SharedPassages',l['common']-results['open']['inletPa'],'Pa')
    for name,k in [('Friction','airFriction'),('LocalLoss','airLocal')]:
        val(name,l[k][0],'Pa')
    val('Duct',l['duct'],'Pa')
    val('Flue',l['flue'],'Pa')
    calc('RequiredDraft','OpenLoss + SharedPassages + Friction + LocalLoss + Duct + Flue','Pa',l['airDrive'][0])
    add('## Fans stopped with salt pumped at 30% of nominal flow')
    for tag,key in [('Prior','originalP'),('Open','openP')]:
        r=results[key]
        val(tag+'Gross',r['heat'],'MW')
        val(tag+'Shaft',1000*r['shaftMW'],'kW')
        calc(tag+'Net',tag+'Gross - '+tag+'Shaft','MW',r['net'])
    calc('PumpedReduction','PriorNet - OpenNet','kW',1000*(results['originalP']['net']-results['openP']['net']))
    (OUT/'audit-input.md').write_text('\n\n'.join(cells)+'\n')
    (OUT/'checks.json').write_text(json.dumps(refs,indent=2)+'\n')

if __name__=='__main__':
    worksheet(study())
