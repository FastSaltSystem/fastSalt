"""Run after export.py on WISTR-wool-panels.blend. SI, kg, metric tonnes."""
from pathlib import Path
import math,json,collections
from math import pi
root=Path(__file__).resolve().parent
data=json.loads((root/'parts.json').read_text())
def mass(key,pattern='',exclude='!none!'):
    objects=next(v for k,v in data.items() if k.startswith(key))
    selected=[r for r in objects if pattern in r[0] and exclude not in r[0]]
    assert len(selected) and all(r[3] for r in selected),key
    return sum(r[2] for r in selected)*7850
def annulus(d,t):
    return pi*t*(d+t)
tubes='Repeat | 126'
sheets='Repeat | lower'
ext='Service end |'
end='Lower | extended'
def closure(s):
    return mass(end,s,exclude='jacket')-sum(mass(end,s+k) for k in [' | Y branch',' | taper',' | inner top elbow',' | outer top elbow'])
# Tube sheets are the drilled repeat, never the undrilled display solids.
tow=mass(tubes,'Water');tos=mass(tubes,'Salt');toa=mass(tubes,'Air')
assert math.isclose(tow+tos+toa,mass(tubes))
assert [sum(q in r[0] for r in data[next(k for k in data if k.startswith(tubes))]) for q in ('Water','Salt','Air')]==[126,144,64]
ss=mass(sheets,'holes')+mass(sheets,'tube sheet')
ws=mass(sheets)-ss
u=mass('Crown | crossover','half shell')/50
l=mass('Lower | split','Split')/50
port=pi*.325**2/4*.010*7850
# Net lower shell penetrations approximated by flat circular holes.
stub=2*annulus(.325,.015)*(1.45-1.319)*7850
cross=(mass('Crown | crossover','Crossover')+mass('Crown | gas taps'))/25
ends=mass('Lower | split','blind')
rails=(mass('Annex | generator','A1 side seat')+mass('Annex | generator','A1 sole plate')+mass('Support | openings'))/22.94
base=mass('Repeat | support')+mass('Support | braced')+mass('Salt | crown frame')+mass('Salt | rail brackets')+(mass('Salt | continuous')+mass('Center | sole','Anchor plate'))/50
seal=mass('Center | sole','Joint closure')/49
nozzles=2*(annulus(.195,.040)+annulus(.220,.060))*.20*7850
covers=closure('Feed')+closure('Steam')
assert abs(covers-249)<2
service=mass(ext)
allforks=mass(end,exclude='jacket')-covers
cases={}
for n in [5,10]:
    k=3 if n==5 else 5
    count=50//n
    length=.4428*n
    rows=collections.OrderedDict()
    rows['Water and steam U-tubes']=tow*n
    rows['Salt tubes']=tos*n
    rows['Air tubes']=toa*n
    rows['Posts, bands, gussets, bearings and rails']=base*n+seal*(n-1)+rails*(length+.8)
    rows['Four drilled water and steam sheets']=n*(ws-mass(sheets,'chamber'))
    rows['Four water and steam half shells']=n*mass(sheets,'chamber')
    rows['Four 800 mm extensions, covers and short nozzles']=service+covers+nozzles
    rows['Four drilled salt sheets']=n*ss
    rows['Four salt half shells, ends and branch stubs']=(u+l)*n+ends+(stub-2*port)*n/5
    rows['Crossovers, taps and local gas tube']=cross*k+mass('Crown | common')*n/50
    net=sum(rows.values())
    allowance=net*.05
    load=net*1.05
    width=2*1.45
    depth=length+.80+2*.068
    alt=load+1.05*(allforks-nozzles)
    cases[n]=dict(rows=rows,n=n,units=count,cross=k,net=net,allowance=allowance,dry=load,
                  frame=load*.08,gross=load*1.08,span=width,depth=depth,axial=15.05,
                  changed=(tow*.20/7.85+tos*1.04/7.85)*n*1.05,
                  alt=alt,altDepth=length+.068+3.520)
    print(n,{i:round(v,3) for i,v in cases[n].items() if i!='rows'})
    print({i:round(v) for i,v in rows.items()})
# Shared items, per generator. Two 25 mm round header walls including tapers.
d=[1,.9,.8,.65,.45]
pair=2*7850*(sum(annulus(a,.025)*2.214*m for a,m in zip(d,[1.5,2,2,2,2.5]))+sum(.5*(annulus(a,.025)-annulus(b,.025)) for a,b in zip(d,d[1:])))
drops=4*annulus(.325,.015)*7850*sum(2.11-.248-.31-a/2+.31*pi/2-.029-.131 for a in d)
collars=20*annulus(.355,.0165)*.05*7850
casing=sum(mass(k) for k in ['01 | Removable','02 | Lower casing','04 | End panels','05 | Perimeter','Lower | under','Lower | end closures'])
ins=853.2281*(.4*145+.006*7850)
shared={'Header pair':pair,'Remaining drops and collars':drops+collars,'Header pedestals':mass('Salt | header pedestals'),'Air casing and seals':casing,'Wool and facing area estimate':ins}
print(shared,sum(shared.values()))
(root/'estimate.json').write_text(json.dumps(dict(cases=cases,shared=shared),indent=2))
# Independent analytical checks use nominal plate dimensions / ideal holes.
drill=pi*.0247**2/4
plate=2*sum((.4428*b-63*drill)*t*7850 for b,t in [(.3938,.2144),(.4524,.2846)])
assert math.isclose(plate,ws-mass(sheets,'chamber'),rel_tol=.002)
assert math.isclose(ss,4*(.4428*.378-72*drill)*.03*7850,rel_tol=.002)
assert math.isclose(7850*(.193*.4146-.177*.3986)*12.889,mass('Repeat | support','Box'),rel_tol=.001)
assert all(50==n*q['units'] for n,q in cases.items())
# Compact editable worksheet. The Blender takeoff is the source for its mass inputs.
src=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Shipping modules for the 50-section steam generator

=format = "h3"

[Return to the comparison](index.html). The model uses 7850 kg/m³ for metal. The measured masses below refer to one 442.8 mm repeat unless otherwise indicated. The sheets are drilled. Their continuous display envelopes overstate mass. Each block retains four secondary extensions and eight removable secondary covers. Salt chambers terminate with eight blind ends.

## Mass by component''']
ref={}
def inp(n,v,u='kg'):
    src.append(f'={n} = {v:.12g} {u}'.strip())
def calc(n,e,v,u='kg'):
    ref[n]=v
    src.append(f'>{n} = {e} = %% {u}'.strip())
for n,v in [('WaterTubes',tow),('SaltTubes',tos),('AirTubes',toa),('PostAndSupports',base),('Joint',seal),('SecondaryFields',ws),('SaltSheets',ss),('SaltShells',u+l),('BridgeAndTap',cross),('GasPipe',mass('Crown | common')/50)]:
    inp(n,v)
inp('RailRate',rails,'kg/m')
src.append('Each independent module needs the following end hardware. The salt ports and stubs are the net change for two connections per group of five sections.')
for n,v in [('Extensions',service),('Covers',covers),('Nozzles',nozzles),('BlankEnds',ends),('SaltBranches',stub-2*port),('FullForks',allforks)]:inp(n,v)
src.append('## Shipping assumptions\n\nAllow 5% for unmodeled detail and an additional 8% for the shipping fixture. Packaging adds 0.50 m in length, 0.20 m in width and 0.35 m in height overall. Vehicle and trailer dimensions are excluded. The former vertical axis lies along the load. Keep the 2.90 m salt nozzle span vertical for the low package.')
for n,v in [('DetailFraction',.05),('FrameFraction',.08)]:inp(n,v,'')
for n,v in [('Pitch',.4428),('Extension',.8),('EndProjection',.068),('SaltSpan',2.90),('Axis',15.05),('EndPadding',.50),('SidePadding',.20),('SaddleHeight',.35)]:inp(n,v,'m')
calc('TubeMass','WaterTubes + SaltTubes + AirTubes',tow+tos+toa)
calc('FixedEnds','Extensions + Covers + Nozzles + BlankEnds',service+covers+nozzles+ends)
calc('PerSection','TubeMass + PostAndSupports + SecondaryFields + SaltSheets + SaltShells + GasPipe',tow+tos+toa+base+ws+ss+u+l+mass('Crown | common')/50)
calc('ShippingLength','Axis + EndPadding',15.55,'m')
calc('ShippingHeight','SaltSpan + SaddleHeight',3.25,'m')
for n,tag in [(5,'Five'),(10,'Ten')]:
    q=cases[n]
    src.append('## '+tag+' sections')
    inp('Rows'+tag,n,'')
    inp('Crossovers'+tag,q['cross'],'')
    calc('Bank'+tag,'Rows'+tag+' * Pitch',n*.4428,'m')
    calc('Rails'+tag,'(Bank'+tag+' + Extension) * RailRate',rails*(n*.4428+.8))
    calc('Core'+tag,'Rows'+tag+' * PerSection + Rails'+tag+' + (Rows'+tag+' - 1) * Joint',q['net']-(service+covers+nozzles+ends)-cross*q['cross']-(stub-2*port)*n/5)
    calc('Net'+tag,'Core'+tag+' + FixedEnds + Crossovers'+tag+' * BridgeAndTap + Rows'+tag+' * SaltBranches / 5',q['net'])
    calc('Dry'+tag,'Net'+tag+' * (1 + DetailFraction)',q['dry'])
    calc('Shipped'+tag,'Dry'+tag+' * (1 + FrameFraction)',q['gross'])
    calc('WithForks'+tag,'(Net'+tag+' + FullForks - Nozzles) * (1 + DetailFraction)',q['alt'])
    calc('Depth'+tag,'Bank'+tag+' + Extension + 2 * EndProjection',q['depth'],'m')
    calc('Width'+tag,'Depth'+tag+' + SidePadding',q['depth']+.2,'m')
    calc('TurnedHeight'+tag,'Depth'+tag+' + SaddleHeight',q['depth']+.35,'m')
src.append('## Common hardware shipped separately\n\nRound headers and drops use hollow walls. The air casing and insulation are common to a generator. The enclosure estimate uses the reference area of 853.23 m², 400 mm wool at 145 kg/m³ and a pair of 3 mm skins. Shared equipment will change with the final module spacing.')
for n,v in zip(['Trunks','Drops','Saddles','AirCasing','Jacket'],shared.values()):inp(n,v)
calc('SharedMass','Trunks + Drops + Saddles + AirCasing + Jacket',sum(shared.values()))
(root/'refs.json').write_text(json.dumps(ref,indent=2))
(root/'source.txt').write_text('\n\n'.join(src)+'\n')
