"""Circular dome comparison. Run from this directory. Units N, mm, MPa."""
from math import pi,ceil,log10,sin,sqrt
from pathlib import Path
import json,csv
P=30;B=660;G=680;line=364.2638173127;scatter=.10;loss=.10
H=P*pi*G**2/4
seat=line*pi*G
low=H+seat
W0=low*(1+scatter)/(1-scatter)
nom=low/((1-loss)*(1-scatter)); W=nom*(1+scatter)
def area(d):return pi/4*(d-.9382*6)**2
def run(tag,d,W=W):
 S,T,wall=(120,220,44.4) if tag=='Water' else (80,200,73.7)
 n0=ceil(W/area(d)/T)
 n=2*ceil(n0/2)
 hole=d+8
 pad=5*ceil(max(1.78*d,sqrt(hole**2+4*W/n/pi/S))/5)
 pc=10*ceil(max(B+2*wall+pad+16,(pad+8)/sin(pi/n))/10)
 od=10*ceil((pc+pad+20)/10)
 gap=pc*sin(pi/n)-pad
 bearing=W/n/(pi/4*(pad**2-hole**2))
 stress=W/n/area(d)
 arm=(pc-G)/2
 M=W*arm+H*(G-B)/2
 K=od/B
 Y=(.66845+5.7169*K*K*log10(K)/(K*K-1))/(K-1)
 ring=sqrt(Y*M/B/S)
 strip=sqrt(6*M/(pi*G*S))
 height=10*ceil(max(ring,strip)/10)
 assert stress<=T and bearing<=S and gap>=8
 return {k:round(v,9) if isinstance(v,float) else v for k,v in locals().items()}
cases=[run(tag,d) for tag in ('Water','Steam') for d in (64,68,72,76,80,85,90)]
chosen=[r for r in cases if r['d']==80]
for r in chosen: print(r)
print(H,seat,W0,W,nom,W/(24*area(64)))
for r in cases:print([r[k] for k in ('tag','d','n','pad','pc','od','height')])
with open('sizes.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=cases[0]);w.writeheader();w.writerows(cases)
Path('selected.json').write_text(json.dumps(chosen,indent=2))
src=Path('../manifold-shoulders/source.txt').read_text().split('# Shoulders')[0]+'''# Circular water and steam covers

=format = "h3"

Space and load estimates for the removable rims. See the comparison for model limitations. The 10% loss is a sensitivity assumption. The seal load is borrowed from the salt study.

## Common inputs

=Pressure = 30 'MPa'

=Bore = 660 mm

=SealDiameter = 680 mm

=SealLine = 364.2638173127 N/mm

=Scatter = 0.1

=Loss = 0.1

=Diameter = 80 mm

=Thread = 6 mm

=Hole = 88 mm

=Pad = 145 mm

=OldDiameter = 64 mm

'''
refs={}
def put(k,e,u,v):
 global src
 src+='>'+k+' = '+e+' = %% '+u+'\n\n'
 refs[k]=v
put('Opening','Pressure * π * SealDiameter^2 / 4','MN',H/1e6)
put('SealLoad','π * SealDiameter * SealLine','MN',seat/1e6)
put('Retained','Opening + SealLoad','MN',low/1e6)
put('Nominal','Retained / ((1 - Loss) * (1 - Scatter))','MN',nom/1e6)
put('Upper','Nominal * (1 + Scatter)','MN',W/1e6)
put('Area','π * (Diameter - 0.9382 * Thread)^2 / 4','mm2',area(80))
put('OldStress','Upper / (24 * π * (OldDiameter - 0.9382 * Thread)^2 / 4)','MPa',W/24/area(64))
for r in chosen:
 a=r['tag']
 src+='## '+a+' dome\n\nCheck the selected count against the calculated bolt demand. Count, diameter, pitch circle and thickness are fixed layout inputs.\n\n'
 for k,key,u in [('BoltLimit','T',"'MPa'"),('RimLimit','S',"'MPa'"),('Count','n',''),('Circle','pc','mm'),('Outside','od','mm'),('Depth','height','mm')]:
  src+=('='+a+k+' = '+str(r[key])+' '+u).rstrip()+'\n\n'
 def calc(k,e,u,n):put(a+k,e.replace('@',a),u,n)
 calc('Demand','Upper / (@BoltLimit * Area)','',W/area(80)/r['T'])
 calc('Force','Upper / @Count','kN',W/r['n']/1000)
 calc('Stress','@Force / Area','MPa',r['stress'])
 calc('Bearing','4 * @Force / (π * (Pad^2 - Hole^2))','MPa',r['bearing'])
 calc('Clear','@Circle * sin(π / @Count) - Pad','mm',r['gap'])
 calc('Arm','(@Circle - SealDiameter) / 2','mm',r['arm'])
 calc('Moment','Upper * @Arm + Opening * (SealDiameter - Bore) / 2','N·m',r['M']/1000)
 calc('Ratio','@Outside / Bore','',r['od']/B)
 calc('Factor','(0.66845 + 5.7169 * @Ratio^2 * ln(@Ratio) / (ln(10) * (@Ratio^2 - 1))) / (@Ratio - 1)','',r['Y'])
 calc('Strip','sqrt(6 * @Moment / (π * SealDiameter * @RimLimit))','mm',r['strip'])
 calc('Ring','sqrt(@Factor * @Moment / (Bore * @RimLimit))','mm',r['ring'])
 calc('RimStress','@Factor * @Moment / (Bore * @Depth^2)','MPa',r['Y']*r['M']/B/r['height']**2)
Path('source.txt').write_text(src)
Path('refs.json').write_text(json.dumps(refs,indent=2))
