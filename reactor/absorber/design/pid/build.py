"""Expand the absorber TOML pattern and draw its functional P&ID and review sheets."""
from pathlib import Path
import importlib.util, json,tomllib,hashlib,csv
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A3,landscape
ROOT=Path(__file__).resolve().parent
HUB=ROOT.parents[3]
spec=importlib.util.spec_from_file_location('coolant_drawing',HUB/'design/pids/coolant-system/build.py');base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
INK=base.INK;MUTED=base.MUTED;PROP=base.PROP;GAS='#24768a';SALT='#a75330';RETURN='#795687';MAINT='#9E2875'

def load():
 m=tomllib.loads((ROOT/'absorber-system.toml').read_text());l=tomllib.loads((ROOT/'layout.toml').read_text())
 b=tomllib.loads((ROOT/m['engineering']).read_text());r=json.loads((HUB/'reactor/absorber/calculations/absorber-capacity-results.json').read_text())
 assert m['schema_version']==l['schema_version']==1
 assert len(m['assemblies'])==6 and m['chambers']==['A','B']
 ports={k+'.'+p for k,e in m['equipment'].items() for p in e['ports']}
 assert set(l['sheet1']['boxes'])==set(m['equipment'])
 assert set(l['sheet1']['routes'])==set(m['lines'])
 for k,e in m['lines'].items():
  assert e['from'] in ports and e['to'] in ports,k
  assert len(l['sheet1']['routes'][k])>=2
 ctrl=m['controls']
 for k,e in m['instruments'].items():
  if k==ctrl['switch']:
   assert e['kind']=='TSH' and e['acts_on']==ctrl['target']=='XV' and 'on' not in e
  else:assert e['on'] in m['equipment'],k
 assert set(ctrl['commands'])==set(m['states']) and ctrl['power_loss_position']=='inject'
 assert set(ctrl['monitoring'])==set(m['instruments'])-{ctrl['switch']}
 assert l['sheet5']['example']=='701A'
 assert m['states']['inject']['connections']==['P-R','A-S']
 assert m['states']['remove']['connections']==['P-A','R-S']
 assert not m['states']['hold']['connections']
 g=b['geometry']
 assert r['sources']['reactor/absorber/parameters.toml']==hashlib.sha256((ROOT/m['engineering']).read_bytes()).hexdigest()
 assert m['lines']['salt']['od_m']==g['salt_tube_od_m']
 assert m['lines']['salt']['from']=='RS.salt_bottom' and m['lines']['salt']['to']=='AT.salt_bottom'
 assert {k for k,v in m['lines'].items() if v.get('crosses_spider')}=={'absorber_gas','reservoir_gas','maintenance'}
 for key in ('salt','absorber_gas','reservoir_gas','maintenance'):
  e=m['lines'][key]
  route=l['sheet1']['routes'][key]
  x=l['sheet1']['spider_x']
  assert sum(min(a[0],z[0])<x<=max(a[0],z[0]) for a,z in zip(route,route[1:]))==int(e['crosses_spider'])
  if key.endswith('_gas'): assert e['od_m']==g['gas_tube_od_m']
  if e['crosses_spider']:
   px,py,pw,ph=l['sheet1']['plug']
   assert px<x<px+pw
   assert any(a[0]<px and z[0]>px+pw and py<a[1]==z[1]<py+ph for a,z in zip(route,route[1:]))
 sheet=l['sheet1']
 rs=sheet['boxes']['RS'];mp=sheet['boxes']['MP'];path=sheet['routes']['maintenance']
 assert rs[0]<path[0][0]<rs[0]+rs[2] and path[0][1]==rs[1]+rs[3]
 assert path[0]!=sheet['routes']['salt'][0]
 assert 'maintenance_bottom' not in m['equipment']['AT']['ports']
 vx,vy=sheet['maintenance_valve']
 assert sheet['spider_x']<vx<mp[0] and path[-2][0]<vx and path[-2][1]==vy
 assert path[-1]==[mp[0],mp[1]+mp[3]/2] and path[-1][1]==vy
 for endpoint,point in zip(('from','to'),(l['sheet1']['routes']['salt'][0],l['sheet1']['routes']['salt'][-1])):
  box=l['sheet1']['boxes'][m['lines']['salt'][endpoint].split('.')[0]]
  assert point==[box[0]+box[2]/2,box[1]+box[3]]
 records=[]
 for n in m['assemblies']:
  for chamber in m['chambers']:
   suffix=str(n)+chamber
   for kind,items in [('equipment',m['equipment']),('line',m['lines']),('instrument',m['instruments'])]:
    for key,item in items.items():
     tag=key+'-'+suffix
     if kind=='line':tag={'salt':'L-SALT','maintenance':'L-M','absorber_gas':'G-A','reservoir_gas':'G-R','pressure_gas':'G-P','surge_gas':'G-S','compressor_in':'G-CI','compressor_out':'G-CO'}[key]+'-'+suffix
     if kind=='instrument':tag={'PT_P':'PT-'+suffix+'P','PT_S':'PT-'+suffix+'S','LT_R':'LT-'+suffix+'R','LT_A':'LT-'+suffix+'A','TT_R':'TT-'+suffix+'R','TSH':'TSH-'+suffix}[key]
     row={'tag':tag,'kind':kind,'assembly':n-700,'chamber':'primary' if chamber=='A' else 'secondary',**{k:v for k,v in item.items() if k!='kind'},'measurement_kind':item.get('kind','')}
     for field in ('from','to'):
      if field in row:
       typ,port=row[field].split('.');row[field]=typ+'-'+suffix+'.'+port
     if 'on' in row:row['on']+='-'+suffix
     if 'acts_on' in row:
      row['acts_on']+='-'+suffix
      row['proposed_action']=ctrl['trip_action']
     if kind=='equipment' and key==ctrl['target']:
      row['proposed_power_loss_position']=ctrl['power_loss_position']
     records.append(row)
   valve={k:v.format(circuit=suffix) for k,v in m['maintenance_valve'].items()}
   records.append(dict(kind='valve',assembly=n-700,chamber='primary' if chamber=='A' else 'secondary',**valve))
 assert len({x['tag'] for x in records})==len(records)==264
 circuits=[str(n)+c for n in m['assemblies'] for c in m['chambers']]
 for tag,item in m['service_equipment'].items():
  record={'tag':tag,'kind':'equipment',**item}
  if item.get('branch_ports'):record['ports']=item['ports']+circuits
  records.append(record)
 for tag,item in m['service_lines'].items():records.append({'tag':tag,'kind':'line',**item})
 for circuit in circuits:
  for group,kind in [('service_branches','line'),('service_valves','valve')]:
   for item in m[group].values():
    records.append({'kind':kind,**{k:(v.format(circuit=circuit) if isinstance(v,str) else v) for k,v in item.items()}})
 assert len({x['tag'] for x in records})==len(records)==330
 all_ports={e['tag']+'.'+q for e in records if e['kind']=='equipment' for q in e['ports']}
 lines={e['tag']:e for e in records if e['kind']=='line'}
 for line in lines.values():assert line['from'] in all_ports and line['to'] in all_ports,line
 for valve in (e for e in records if e['kind']=='valve'):assert valve['line'] in lines,valve
 index={row['tag']:row for row in records}
 for circuit in circuits:
  sw=index[ctrl['switch']+'-'+circuit]
  target=index[ctrl['target']+'-'+circuit]
  assert sw['acts_on']==target['tag'] and target['proposed_power_loss_position']=='inject'
  assert sw['measurement_kind']=='TSH' and index['TT-'+circuit+'R']['on']=='RS-'+circuit
  maintenance=lines['L-M-'+circuit]
  assert maintenance['from']==f'RS-{circuit}.maintenance_bottom'
  assert maintenance['to']==f'MP-{circuit}.salt' and maintenance['flow']=='bidirectional'
  endpoints={maintenance['from'],maintenance['to']}
  assert [line for line in lines.values() if endpoints.intersection((line['from'],line['to']))]==[maintenance]
  assert [v['tag'] for v in records if v.get('line')==maintenance['tag']]==[f'V-{circuit}M']
  assert lines['N-'+circuit]['from']=='H-700N.'+circuit
  assert lines['N-'+circuit]['to']=='SV-'+circuit+'.makeup'
  assert lines['G-'+circuit]['from']=='SV-'+circuit+'.service_return'
  assert lines['G-'+circuit]['to']=='H-700R.'+circuit
 assert lines['G-700']['to']=='B-700T.inlet'
 assert not any(e['to'].startswith(('H-700N.','B-700N.')) and e['tag']!='N-700' for e in lines.values())
 return m,l,b,r,records
class Drawing(base.Drawing):
 def footer(self):
  self.line([(35,804),(1165,804)],INK,1)
  self.text(35,824,f'FS-AS-00{self.n} | Rev {REVISION} | {DATE} | Functional discussion draft',11,weight=True)
  self.text(1165,824,f'Sheet {self.n} / 5 | Not to scale',11,anchor='end')
  self.svg.insert(0,f'<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 1200 848" role="img"><title>WISTR absorber system sheet {self.n}</title>');self.svg.append('</svg>')
  (OUT/f'FS-AS-00{self.n}.svg').write_text('\n'.join(self.svg));base.PDF.restoreState();base.PDF.showPage()
 def texts(self,x,y,lines,size=13,step=21,color=INK):
  for i,line in enumerate(lines):self.text(x,y+i*step,line,size,color)
 def table(self,x,y,widths,headers,rows,rowheight=31,size=12):
  for i,row in enumerate([headers]+rows):
   xx=x
   for w,v in zip(widths,row):
    self.rect(xx,y+i*rowheight,w,rowheight,fill='#e5edf2' if i==0 else ('#f4f7f9' if i%2 else 'white'),stroke='#ced8df')
    self.text(xx+9,y+i*rowheight+rowheight*.66,str(v),size,weight=i==0);xx+=w

def draw_services(m,l):
 q=l['sheet4'];d=Drawing(4,q['title'],q['subtitle'])
 d.text(45,145,'SV service ports shown; one module per absorber chamber. All sizes and charging pressures remain unresolved.',12)
 xs=[q['module_first_x']+q['module_spacing']*i for i in range(12)]
 circuits=[str(n)+c for n in m['assemblies'] for c in m['chambers']]
 ny=q['charge_header_y'];ry=q['discharge_header_y'];y=q['module_y']
 # Gaps at clean-header crossings distinguish the discharge branches from junctions.
 for x,c in zip(xs,circuits):
  a=x-18;b=x+18
  d.line([(a,y+70),(a,ny)],GAS,1.8)
  d.line([(b,y+70),(b,ny-5)],RETURN,1.8);d.line([(b,ny+5),(b,ry)],RETURN,1.8)
  d.rect(x-33,y,66,70,fill='#f4f7f9')
  d.text(x,y+25,'SV-'+c,10,weight=True,anchor='middle');d.text(x,y+45,'Module',10,anchor='middle');d.text(x,y+61,c,10,anchor='middle')
  for xx,yy,tag,col in [(a,310,'V-'+c+'N',GAS),(b,290,'V-'+c+'R',RETURN)]:
   d.rect(xx-9,yy-11,18,22,fill='white',stroke='white')
   d.line([(xx-7,yy-9),(xx+7,yy-9),(xx-7,yy+9),(xx+7,yy+9),(xx-7,yy-9)],col,1.5)
   d.text(xx+4,yy+27,tag,8,col)
  d.arrow(a,360,'up',GAS);d.line([(a-7,356),(a+7,356)],GAS,1.5);d.text(a+5,384,'NRV-'+c,8,GAS)
  d.arrow(b,470,'down',RETURN)
  d.text(a+3,427,'N-'+c,9,GAS,anchor='middle');d.text(b,545,'G-'+c,9,RETURN,anchor='middle')
 d.line([(q['charge_header_ends'][0],ny),(q['charge_header_ends'][1],ny)],GAS,2.5)
 d.line([(q['discharge_header_ends'][0],ry),(q['discharge_header_ends'][1],ry)],RETURN,2.5)
 for x in xs:d.circle(x-18,ny,3,GAS,GAS);d.circle(x+18,ry,3,RETURN,RETURN)
 d.text(1160,ny+13,'H-700N',11,GAS,weight=True,anchor='end');d.text(1128,575,'H-700R',11,RETURN,weight=True,anchor='end')
 d.line(q['charge_source_route'],GAS,2.3);d.line(q['discharge_receiving_route'],RETURN,2.3)
 d.arrow(45,455,'up',GAS);d.arrow(930,600,'down',RETURN)
 d.text(230,575,'N-700',11,GAS);d.text(1000,575,'G-700',11,RETURN)
 d.rect(*q['nitrogen_box'],fill='#edf6f8',stroke=GAS);d.rect(*q['treatment_box'],fill='#f3eff7',stroke=RETURN)
 d.texts(85,633,['B-700N  Nitrogen charging supply','From B-602 distribution in gas-treatment area','Supply isolation / conditioning: details pending'],11,20)
 d.texts(815,633,['B-700T  Gas-treatment inlet','Service discharge enters before treatment','Treatment capacity and backpressure: pending'],11,20)
 d.texts(420,630,['Separate lines run between the','gas-treatment area and modules.','No direct atmospheric discharge shown.'],12,21)
 d.texts(45,720,[
 'Normal duty: both module service isolation valves closed. Charge: N open / R closed. Discharge: N closed / R open.',
 'These are intended connection states, not procedures. Valve actuation, fail positions, sequencing and pressure limits are unresolved.',
 'NRV symbols reserve charging-branch nonreturn functions; device selection and backflow-protection design remain open.',
 'Surge-vessel service ports are provisional. Servicing other isolated gas spaces and module-side dead-leg volumes need review.'
 ],12,21)
 d.footer()


def draw_controls(m,l,records):
 q=l['sheet5']
 ctrl=m['controls']
 d=Drawing(5,q['title'],q['subtitle'])
 index={row['tag']:row for row in records}
 example=q['example']
 switch=index[ctrl['switch']+'-'+example]
 valve=index[switch['acts_on']]
 normal,trip=q['row_y']
 hot=base.HOT
 position=valve['proposed_power_loss_position'].title()
 d.text(40,145,'COMMANDS AND TRIP RESPONSE',14,weight=True)
 d.text(1160,145,'Proposed functions only. Wiring and actuator design remain open.',12,MUTED,anchor='end')
 # Parallel functional paths leading to the same XV. Neither represents tubing.
 for y,color,title,note,action in [
    (normal,INK,ctrl['supervisory'],ctrl['scope'],'   /   '.join(a.title() for a in ctrl['commands'])),
    (trip,hot,switch['tag'],switch['name'],switch['proposed_action'])]:
  d.rect(40,y-36,303,72,fill='white',stroke=color)
  d.text(191.5,y-5,title,17,color,True,'middle')
  d.text(191.5,y+18,note,13,color,anchor='middle')
  d.line([(343,y),(751,y)],color,2,dash=y==trip)
  d.arrow(751,y,'right',color)
  d.text(547,y-13,action,15,color,True,'middle')
 d.text(547,trip+22,'Sensing point and setpoint to be selected',12,MUTED,anchor='middle')
 d.rect(752,normal-36,408,trip-normal+72,fill='#f4f7f9')
 d.text(956,normal-5,valve['tag'],18,INK,True,'middle')
 d.text(956,normal+19,valve['name'],14,INK,anchor='middle')
 d.line([(781,259),(1131,259)],'#becdd5',1)
 d.text(956,trip-24,'On loss of valve power',14,hot,True,'middle')
 d.text(956,trip+1,position+' (add absorber)',17,hot,True,'middle')
 d.text(956,trip+23,'Proposed scram response',12,MUTED,anchor='middle')
 d.text(40,396,'SWITCH AND VALVE ASSIGNMENTS',14,weight=True)
 d.text(40,420,'A = primary chamber     /     B = secondary chamber',12,MUTED)
 rows=[]
 for i,n in enumerate(m['assemblies'],1):
  row=[i]
  for suffix in m['chambers']:
   sw=index[ctrl['switch']+'-'+str(n)+suffix]
   row.extend([sw['tag'],sw['acts_on']])
  rows.append(row)
 d.table(40,436,q['table_widths'],['Tank','A switch','A valve','B switch','B valve'],rows,37,13)
 d.text(705,396,'MONITORING AND MAINTENANCE',14,weight=True)
 d.texts(705,423,[
  'PT instruments monitor pressure in both gas vessels.',
  'LT instruments monitor reservoir and chamber levels.',
  'TT-'+example+'R monitors reservoir temperature separately.',
  ctrl['feedback'],ctrl['maintenance']],13,23)
 d.line([(705,540),(1160,540)],'#becdd5',1)
 d.text(705,568,'OPEN FOR REVIEW',14,weight=True)
 for j,item in enumerate(ctrl['review']):
  d.circle(710,592+26*j,2.4,MUTED,MUTED)
  d.text(722,597+26*j,item,13)
 d.line([(40,721),(1160,721)],INK,1)
 d.text(40,747,'The switch acts on the gas-routing valve for its own chamber. The salt maintenance valves on sheet 2 are separate.',13,weight=True)
 d.text(40,773,'The twelve assignments identify individual circuits. Their independence and the resulting absorber delivery require separate verification.',13,MUTED)
 d.footer()


def render():
 global OUT,REVISION,DATE
 m,l,b,r,records=load();OUT=ROOT/'outputs/current';OUT.mkdir(parents=True,exist_ok=True)
 REVISION=m['revision'];DATE=m['date']
 base.W=1200;base.H=848;base.PDF=canvas.Canvas(str(OUT/'WISTR-absorber-PID.pdf'),pagesize=landscape(A3),invariant=1)
 base.PDF.setTitle('WISTR absorber system preliminary P&ID and capacity review')
 d=Drawing(1,l['sheet1']['title'],l['sheet1']['subtitle'])
 d.rect(*l['sheet1']['vessel'],fill='#fffaf5',stroke=SALT,dash=True)
 d.text(51,149,'INSIDE THE VESSEL',12,SALT,True)
 d.text(95,397,'HOT PLENUM',12,SALT,True)
 d.line([(47,410),(376,410)],MUTED,1,True)
 d.text(95,436,'CORE',12,INK,True)
 d.rect(*l['sheet1']['plug'],fill='#e0eaef',stroke=GAS)
 d.rect(396,334,45,27,fill='white',stroke='white')
 d.text(418,345,'Spider',10,GAS,True,'middle')
 d.text(418,357,'plug',10,GAS,True,'middle')
 # The maintenance connection sits outside the gas module.
 d.rect(445,135,690,395,fill='#f4f7f9',stroke='#f4f7f9')
 d.rect(670,528,465,117,fill='#f4f7f9',stroke='#f4f7f9')
 d.line([(445,135),(1135,135),(1135,645),(670,645),(670,530),(445,530),(445,135)],MUTED,1.3,True)
 d.text(465,156,'CATWALK MODULE-701A  /  pressure and surge vessels',13,weight=True)
 for key,pts in l['sheet1']['routes'].items():
  if key=='absorber_gas':
   # Break G-A where it crosses the separate reservoir maintenance tube.
   cross=l['sheet1']['routes']['maintenance'][2][0]
   assert pts[-2][0]<cross<pts[-1][0] and pts[-2][1]==pts[-1][1]
   d.line(pts[:-1]+[(cross-6,pts[-1][1])],GAS,2)
   d.line([(cross+6,pts[-1][1]),pts[-1]],GAS,2)
  else:
   d.line(pts,{'salt':SALT,'maintenance':MAINT}.get(key,GAS),2.8 if key in ('salt','maintenance') else 2)
 vx,vy=l['sheet1']['maintenance_valve']
 d.valve(vx,vy,m['maintenance_valve']['tag'].format(circuit='701A'),color=MAINT)
 d.text(vx,vy+24,'Normally closed',11,MAINT,anchor='middle')
 d.text(316,344,'L-M-701A',11,MAINT,True,'middle')
 d.text(550,620,'Major maintenance only',13,MAINT,True,'middle')
 d.text(550,640,'Individual reservoir fill / drain',12,INK,anchor='middle')
 for key,(x,y,w,h) in l['sheet1']['boxes'].items():
  if key=='MP':
   d.line([(x,y),(x,y+h)],MAINT,2)
   d.line([(x+w,y),(x+w,y+h)],MAINT,2)
   d.text(x+w/2,y-6,'MP-701A',11,MAINT,True,'middle')
   d.text(x+w/2,y+h+14,'Port',11,MAINT,anchor='middle')
  elif key=='C':
   d.circle(x+w/2,y+h/2,26);d.text(x+w/2,y+h/2+5,'C',17,weight=True,anchor='middle');d.line([(1080,350),(1080,364)],GAS,2);d.line([(1080,416),(1080,430)],GAS,2);d.text(1035,394,'C-701A',12,weight=True,anchor='end')
  else:
   d.rect(x,y,w,h,fill='white',stroke=SALT if key in ('AT','RS') else INK)
   d.text(x+w/2,y+26,key+'-701A',15,weight=True,anchor='middle')
   names={'AT':['Primary chamber','core-bottom salt feed','top gas return'],'RS':['Hot-plenum reservoir','beneath the spider'],'PV':['Pressure gas'],'SV':['Surge gas'],'XV':['Gas-routing block','3 positions (sheet 2)']}
   for j,t in enumerate(names[key]):d.text(x+w/2,y+51+j*21,t,12,anchor='middle')
 for tag,x,y in [('R',478,390),('A',478,430),('P',617,390),('S',617,430)]:d.text(x,y+4,tag,12,GAS,True,'middle')
 d.text(55,685,'L-SALT-701A   50 mm OD   /   reversible',12,SALT)
 d.text(77,350,'To tank underside',11,SALT)
 d.arrow(70,550,'down',SALT);d.arrow(205,642,'up',SALT)
 d.text(302,142,'G-R-701A',10,GAS);d.text(305,424,'G-A-701A',10,GAS)
 d.text(646,380,'G-P-701A',10,GAS);d.text(646,454,'G-S-701A',10,GAS)
 d.arrow(1080,470,'up',GAS);d.arrow(1020,235,'left',GAS)
 d.text(1067,500,'G-CI-701A',10,GAS,anchor='end');d.text(1037,222,'G-CO-701A',10,GAS,anchor='middle')
 d.text(1035,582,'Gas recovery',11,GAS,anchor='middle')
 d.inst(335,270,'LT','701AR',290,270,color=PROP);d.inst(335,200,'TT','701AR',290,200,color=PROP)
 d.inst(335,545,'LT','701AA',290,545,color=PROP)
 d.inst(760,183,'PT','701AP',820,190,color=PROP);d.inst(760,605,'PT','701AS',820,590,color=PROP)
 controls=m['controls']
 cx,cy=l['sheet1']['trip_switch']
 xv=l['sheet1']['boxes'][controls['target']]
 assert xv[0]<cx<xv[0]+xv[2] and cy+24<xv[1]
 d.circle(cx,cy,24,base.HOT)
 d.text(cx,cy-1,controls['switch'],12,base.HOT,True,'middle')
 d.text(cx,cy+13,l['sheet5']['example'],11,base.HOT,anchor='middle')
 d.text(cx,cy-35,'High-temperature trip',13,base.HOT,True,'middle')
 d.text(cx+35,cy-3,'Sensing point',11,MUTED)
 d.text(cx+35,cy+12,'to be selected',11,MUTED)
 d.line([(cx,cy+24),(cx,xv[1])],base.HOT,2,True)
 d.arrow(cx,xv[1],'down',base.HOT)
 d.text(cx+12,294,controls['trip_action'],12,base.HOT,True)
 d.text(cx+12,313,'See sheet 5',11,base.HOT)
 d.text(474,495,'On loss of valve power',12,base.HOT)
 d.text(474,514,controls['power_loss_position'].title()+' (proposed scram)',12,base.HOT,True)
 # Separate service ports on the surge vessel; provisional internal module connection.
 for key,colour in [('charge',GAS),('discharge',RETURN)]:d.line(l['sheet1']['services'][key],colour,2)
 d.valve(*l['sheet1']['services']['charge_valve'],'V-701AN',color=GAS)
 d.valve(*l['sheet1']['services']['discharge_valve'],'V-701AR',color=RETURN)
 d.arrow(780,660,'right',GAS);d.line([(784,652),(784,668)],GAS,1.5);d.text(780,642,'NRV-701A',9,GAS,anchor='middle')
 d.text(700,682,'N-701A from H-700N (sheet 4)',10,GAS)
 d.text(1105,708,'G-701A to H-700R (sheet 4)',10,RETURN,anchor='end')
 d.arrow(1085,690,'right',RETURN)
 d.texts(45,729,[
 'Each plug carries four gas tubes and two separate salt maintenance lines. The 50 mm OD transfer lines remain inside the vessel.',
 'Arrows on L-SALT show injection. Recovery reverses flow. The low point below the chamber is intentional. Amber instruments are proposals.',
 'Magenta identifies the separate reservoir maintenance connection. The gap at the gas line crossing indicates no connection.',
 'The red dashed arrow shows the proposed trip function. TT-701AR measures reservoir temperature separately.'
 ],12,17)
 d.footer()
 d=Drawing(2,'Circuit repetition and operating functions','A = primary (inner chamber)     B = secondary (outer chamber)')
 d.text(40,145,'GAS ROUTING FUNCTION',14,weight=True)
 d.table(40,160,[140,235,745],['Position','Connected ports','Intended effect'],[
 ['Remove','P-A and R-S','Pressure on absorber; salt returns to reservoir; reservoir gas enters surge vessel'],
 ['Hold','All four blocked (proposed)','Powered hold. See sheet 5 for the proposed response to loss of valve power.'],
 ['Inject','P-R and A-S','Pressure on reservoir; displaced absorber gas enters surge vessel']],34,12)
 d.text(40,325,'INDIVIDUAL SALT MAINTENANCE CONNECTIONS',14,weight=True)
 rows=[]
 for n in m['assemblies']:
  for suffix in m['chambers']:
   c=str(n)+suffix
   rows.append([n-700,'Primary' if suffix=='A' else 'Secondary',f'RS-{c}',f'L-M-{c}',f'V-{c}M',f'MP-{c}'])
 d.table(40,340,[105,155,200,225,215,220],
         ['Tank','Chamber','Reservoir bottom','Maintenance line','External valve','Connection port'],rows,26,12)
 d.texts(40,701,[
 'Each reservoir has its own fill and drain connection for major maintenance. No salt manifold connects the twelve ports.',
 'The valve is shown normally closed. Line size, heat tracing, hardware and the remote connection method remain open.',
 'Each suffix also identifies the RS, PV, SV, C and XV equipment on sheet 1. The gas service headers on sheet 4 are separate.',
 'One reservoir and one catwalk module serve each chamber. The gas routing positions above do not operate the maintenance valves.'
 ],12,23)
 d.footer()
 g=b['geometry']
 d=Drawing(3,'Reservoir elevation and module capacity','D-121 absorber tanks   /   Volumes exclude maintenance lines. Elevations use the installation datum.')

 d.text(45,149,'VERTICAL GEOMETRY',14,weight=True)
 # Elevation labels follow the same inputs as the worksheet.
 d.rect(45,173,447,194,fill='#fffaf5',stroke=SALT,dash=True)
 d.text(61,195,'HOT PLENUM',11,SALT,True)
 d.line([(66,208),(460,208)],INK,4)
 d.text(241,275,f"{1000*g['reservoir_diameter_m']:.0f} mm diameter x {1000*g['reservoir_height_m']:.0f} mm high",12,MUTED)
 d.text(454,196,'Spider',11,INK,True,'end')
 d.rect(100,230,108,74,fill='#f3e1d7',stroke=SALT)
 d.text(154,257,'Reservoir',12,INK,True,'middle')
 d.text(154,280,f"{1000*r['reservoir_gross_m3']:.1f} L",12,anchor='middle')
 d.rect(100,367,108,18,fill='#d4d9de')
 d.text(154,380,'Top reflector',10,INK,True,'middle')
 d.rect(100,385,108,230,fill='#d6e5e6',stroke=GAS)
 for yy,label,key in [(230,'Reservoir top','reservoir_top_z_m'),(304,'Reservoir bottom','reservoir_bottom_z_m'),(367,'Plenum floor','plenum_floor_z_m'),(385,'Tank / core top','absorber_top_z_m'),(615,'Chamber / core bottom','core_bottom_z_m')]:
  y={367:355,385:402}.get(yy,yy)
  d.line([(208,yy),(223,y),(236,y)],MUTED,1)
  d.text(244,y+4,f"{label}   {g[key]:.2f} m",12)
 d.line([(154,304),(154,325),(70,325),(70,644),(154,644),(154,615)],SALT,2.6)
 d.text(156,484,'Active core',12,INK,True,'middle')
 d.text(156,506,f"{g['active_height_m']:.2f} m",12,anchor='middle')
 d.text(245,466,'RESERVOIR BOTTOM ABOVE',11,MUTED,True)
 for j,(label,key) in enumerate([('Plenum floor','plenum_floor_z_m'),('Tank / core top','absorber_top_z_m'),('Core bottom','core_bottom_z_m')]):
  d.text(245,491+j*25,label,12)
  d.text(453,491+j*25,f"{g['reservoir_bottom_z_m']-g[key]:.2f} m",12,INK,True,'end')
 d.text(173,648,'Intentional low point below core',11,SALT)
 d.text(530,149,'VOLUMES PER ASSEMBLY / CIRCUIT',14,weight=True)
 d.table(530,165,[330,270],['Item','Volume'],[
 ['Absorber tank (both chambers)',f"{1000*r['absorber_tank_gross_m3']:.1f} L gross"],['A inner / B outer clear volume',f"{1000*r['primary_active_m3']:.1f} L / {1000*r['secondary_active_m3']:.1f} L"],['Injection study charges A / B',f"{1000*b['architecture']['primary_volume_m3']:.1f} L / {1000*b['architecture']['secondary_volume_m3']:.1f} L"],['2 mm walls, 1 mm partition',f"{1000*r['absorber_tank_net_active_m3']:.1f} L active capacity"],['Each hot-plenum reservoir',f"{1000*r['reservoir_gross_m3']:.1f} L bounding cylinder"],['Each module lower cylinder',f"{1000*r['module_lower_gross_m3']:.1f} L gross"]],29,12)
 d.text(530,403,'GAS VOLUMES WITH INJECTION STUDY CHARGES',14,weight=True)
 d.table(530,420,[180,140,140,140],['Case','Pressure vessel','Surge vessel','Total'],[
 [c['chamber'].title(),f"{1000*c['pressure_vessel_m3']:.1f} L",f"{1000*c['surge_vessel_m3']:.1f} L",f"{1000*c['gas_vessels_total_m3']:.1f} L"] for c in r['cases']],29,12)
 d.texts(530,536,['Both totals exceed the lower cylinder alone. Internal fit remains open.',
 'The top 250 mm and outer 300 mm are solid reflector pieces.',
 'The gas lines enter the tank through two holes in the top strip.',
 'These gas estimates retain the earlier charges for comparison.'],12,20)
 d.texts(45,686,[
 'Gas-space estimates use equal-temperature isothermal balances, source-derived density, zero heel and prefilled salt lines.',
 'The clear volumes exclude walls, the divider and reflectors. Salt in the low points is treated as fixed line inventory.',
 'No updated injection time: viscosity, hydraulic length, gas restrictions and required shutdown time remain unresolved.',
 'Source: AbsorberSaltInjectionTime.docx, pp. 1-6. See the editable Hurmet worksheet for equations, assumptions and checks.',
 f"Six tanks, A / B: {r['michigan_comparison']['primary']['model_total_L']:,.2f} / {r['michigan_comparison']['secondary']['model_total_L']:,.2f} L clear. Michigan W11 Table 1 reports {b['sources']['michigan']['primary_total_L']} / {b['sources']['michigan']['secondary_total_L']:,} L of absorber salt."
 ],12,20)
 d.footer();draw_services(m,l);draw_controls(m,l,records);base.PDF.save()
 (OUT/'expanded-model.json').write_text(json.dumps(records,indent=2)+'\n')
 with (OUT/'register.csv').open('w') as f:
  fields=['tag','kind','assembly','chamber','name','location','service','route','crosses_spider','od_m','from','to','on','line','type','normal_state','status','measurement_kind','acts_on','proposed_action','proposed_power_loss_position'];w=csv.DictWriter(f,fields,extrasaction='ignore');w.writeheader();w.writerows(records)
 counts={kind:sum(row['kind']==kind for row in records) for kind in ('equipment','line','instrument','valve')}
 maintenance_count=sum(row['kind']=='valve' and row['line'].startswith('L-M-') for row in records)
 assert counts==dict(equipment=88,line=122,instrument=72,valve=48) and maintenance_count==12
 checks={'passed':True,'sheets':5,'temperature_switches':sum(e.get('measurement_kind')=='TSH' for e in records),'circuits':12,'equipment':counts['equipment'],'lines':counts['line'],'instruments':counts['instrument'],'service_valves':counts['valve']-maintenance_count,'maintenance_valves':maintenance_count,'checks':['Two gas tubes and one dedicated maintenance line per circuit cross the spider plug','Twelve distinct reservoir-bottom service lines each have one external valve and one unshared port','The 50 mm transfer line remains inside the vessel','Current calculation basis hash','Unique expanded tags','All line endpoints name declared ports','Every template line has a drawn route','Instrument associations resolve to declared equipment','Each high-temperature switch targets its circuit XV and remains distinct from the reservoir TT','Inject and remove states retain documented endpoint pairing','All 12 modules have separate charge and discharge branches','Discharge terminates at treatment inlet','No discharge edge enters clean nitrogen header','All 36 service valve reservations reference valid lines'],
 'sources':{str(p.relative_to(HUB)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [ROOT/'absorber-system.toml',ROOT/'layout.toml',ROOT/m['engineering'],Path(__file__),HUB/'design/pids/coolant-system/build.py',HUB/'reactor/absorber/calculations/absorber-capacity-results.json']}}
 (OUT/'checks.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks,indent=2))
if __name__=='__main__':render()
