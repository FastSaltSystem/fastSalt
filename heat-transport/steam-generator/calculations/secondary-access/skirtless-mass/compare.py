from pathlib import Path
import json,csv,math
from math import pi
parts=json.loads(Path('parts.json').read_text())
rho=7850.
services=['Water','Steam']
types=['welded','round','access']
names=dict(welded='Welded',round='Skirtless',access='Welded with extra ports')
groups=['Sheet','Chamber','Fasteners','Connection']
net={k:{s:dict.fromkeys(groups,0.) for s in services} for k in types}
gross=dict.fromkeys(types,0.)
checks=[]
for p in parts:
 kind=p['model'];group=p['group'][:2];name=p['name']
 assert p['nonmanifold']==0 and p['volume_m3']>0
 s='Steam' if 'Steam' in name else 'Water'
 assert s=='Steam' or 'Feed' in name or 'Water' in name
 j=services.index(s)
 mult=5 if kind=='round' else 1
 m=mult*rho*p['volume_m3'];gross[kind]+=m
 if group in ['01','07']:
  item='Sheet'
  if kind=='round':
   ideal=pi/4*([1.08,1.15][j]**2-126*.0247**2-[18,20][j]*.088**2)*[.420,.570][j]*rho*mult
  else:ideal=([.3938,.4524][j]*.4428-63*pi/4*.0247**2)*[.2144,.2846][j]*rho
  assert abs(m/ideal-1)<.002,(m,ideal)
  checks.append((kind,name,m,ideal))
 elif group in ['02','04','Ac','12','08']:item='Chamber'
 elif group=='09':item='Fasteners'
 else:
  assert group in ['03','10','11']
  item='Connection'
  if group=='03':assert abs(p['xmax']-1.45)<1e-5
  if 'Fixed line' in name:
   assert abs(p['xmax']-1.675)<1e-5 and abs(p['xmin']-1.445)<1e-5
   m*=.005/.230
 net[kind][s][item]+=m
 p.update(service=s,category=item,repeat=mult,module_net_kg=m)
assert [sum(1 for p in parts if p['model']==k) for k in types]==[40,16,56]
assert len(checks)==42
def total(k,s=None,item=None):
 return sum(m for a in services if not s or a==s for b,m in net[k][a].items() if not item or b==item)
m0,m1,m2=[total(k) for k in types]
diff=m1-m0
def mass(k,tag,s=None):
 return sum(p['module_net_kg'] for p in parts if p['model']==k and tag in p['name'] and (not s or s==p['service']))
for k in types:print(k,net[k],total(k),gross[k],*[total(k,s) for s in services])
print('ratio',m1/m0,'delta',diff,'port addition',m2-m0,'sheet share',(total('round',item='Sheet')-total('welded',item='Sheet'))/diff)
print('sheet difference', max(abs(m/ideal-1) for _,_,m,ideal in checks))
print('covers',*[total('round',s,'Chamber')/5 for s in services])
print('fasteners',total('round',item='Fasteners'),mass('round','branch bolts'))
with open('parts.csv','w') as fd:
 w=csv.DictWriter(fd,fieldnames=parts[0].keys());w.writeheader();w.writerows(parts)
Path('results.json').write_text(json.dumps(dict(density_kg_m3=rho,net_kg_per_module=net,as_drawn_kg_per_module=gross,ratio=m1/m0,delta_kg_per_module=diff,checks_kg=checks),indent=1))
