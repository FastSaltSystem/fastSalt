import json,math
from pathlib import Path
p=Path(__file__).resolve().parent
r=json.loads((p/'results.json').read_text())
w=r['parts']
h=r['cases']['centralHeavyPoint']['center']
n=r['cases']['nominal']['center']
B=r['center']
s=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
saveDate: 2026-12-30
---------------

# Steam generator supports over the air plenum

=format = "h3"

[Gravity study and cases](index.html). One generator, ten modules. The post wall, steel strength and reaction split are assumptions. Python calculates the frame response. This sheet checks selected results algebraically. Re-run the analysis after changing the geometry, support stiffness or load pattern.

## Mass carried by the girders

The Blender takeoff includes the salt headers, joints and lifting plugs. The enclosure and casing use the earlier shipping study scaled by length. The two fluids use conservative simultaneous fill assumptions. The secondary collecting pipes bear on the retained side decks.''']
refs={}
def inp(k,v,u=''):
    s.append(f'={k} = {v:.13g} {u}'.rstrip())
def calc(k,e,u,ref):
    s.append(f'>{k} = {e} = %% {u}'.rstrip())
    refs[k]=float(ref)
for a,b in [('Bank','installedMetal'),('Links','links'),('Casing','casing'),('Jacket','jacket'),('Dampers','dampers'),('Water','water')]:
    inp(a,w[b],'kg')
inp('Allowance',.05)
inp('Volume',w['saltVolume'],'m3')
inp('Density',2112.68-.5635*723.15,'kg/m3')
inp('Gravity',9.80665,'m/s2')
calc('Dry','(Bank + Links + Casing + Jacket + Dampers) * (1 + Allowance)','kg',w['dry'])
calc('Salt','Density * Volume','kg',w['salt'])
calc('Filled','Dry + Salt + Water','kg',w['gross'])
calc('Weight','Filled * Gravity','kN',w['gross']*9.80665/1000)
s.append('## Center beam section and shear\n\nAssume cool structural steel. Use the built-up web shear expression with the overall depth. The elastic stress is a separate indicator. See the report for lateral stability and post restraint.')
for k,v in [('Depth',500),('Width',382),('Flange',26),('Web',16)]:inp(k,v,'mm')
inp('Strength',250,'MPa')
inp('Factor',1.67)
calc('Inertia','(Width * Depth^3 - (Width - Web) * (Depth - 2 * Flange)^3) / 12','mm4',B['I']*1e12)
calc('Section','2 * Inertia / Depth','mm3',B['S']*1e9)
calc('ShearLimit','0.6 * Strength * Depth * Web / Factor','kN',B['Vallow']/1000)
s.append('## Responses imported from the continuous beam model\n\nThe reference case distributes 40% of the generator weight over the ten center seats. The adverse case applies 60% at the ten module centers. These forces include girder self-weight.')
inp('BaseShear',n['V']/1000,'kN')
inp('HighShear',h['V']/1000,'kN')
inp('HighMoment',h['M']/1000,'kN·m')
calc('Stress','HighMoment / Section','MPa',h['stress']/1e6)
calc('BaseRatio','BaseShear / ShearLimit','',n['shear'])
calc('HighRatio','HighShear / ShearLimit','',h['shear'])
s.append('## Square post and shoe\n\nUse the assumed effective wall, sharp corners and concentric compression. This example uses an effective length factor of 2 for sensitivity. The E3 inelastic expression applies only while Strength / EulerStress is at most 2.25. Ratios above 1 exceed the comparison value.')
inp('Size',210,'mm')
inp('Wall',16,'mm')
inp('Length',2.20,'m')
inp('Elastic',200,'GPa')
inp('Effective',2)
inp('BaseForce',h['Pbase']/1e3,'kN')
inp('ShoeWidth',384,'mm')
inp('ShoeLength',410,'mm')
a=r['posts']['16']['2']
calc('Inside','Size - 2 * Wall','mm',178)
calc('Area','Size^2 - Inside^2','mm2',a['A']*1e6)
calc('Radius','sqrt((Size^4 - Inside^4) / (12 * Area))','mm',a['r']*1e3)
fe=math.pi**2*200e9/(4.4/a['r'])**2
calc('EulerStress','pi^2 * Elastic * (Radius / (Effective * Length))^2','MPa',fe/1e6)
calc('Exponent','Strength / EulerStress','',250e6/fe)
calc('PostLimit','0.658^Exponent * Strength * Area / Factor','kN',a['P']/1e3)
calc('PostRatio','BaseForce / PostLimit','',a['ratio'])
calc('FootPressure','BaseForce / (ShoeWidth * ShoeLength)','MPa',a['pressure']/1e6)
s.append('Mean contact pressure assumes the entire plate bears uniformly. Plate bending, anchors, concrete, thermal gradients, seismic loads and piping reactions need separate checks.')
(p/'refs.json').write_text(json.dumps(refs,indent=2))
(p/'source.txt').write_text('\n\n'.join(s)+'\n')
