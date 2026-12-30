"""Render the coolant model and its independent layout. See README.md for workflow."""
from pathlib import Path
import argparse, csv, hashlib, html, json, re
import tomllib
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"engineering"))
from fast_salt_engineering import coolant as shared_coolant
from reportlab.pdfgen import canvas
from reportlab.lib.colors import toColor as HexColor
from reportlab.lib.pagesizes import A3, landscape
ROOT = Path(__file__).resolve().parent
INK='#173345'; MUTED='#546772'; HOT='#b7442e'; COLD='#147689'; PROP='#946200'; LINE='#274453'; LIGHT='#edf3f6'

class ModelError(ValueError):
    pass

def restore_unresolved(value, path='root'):
    """Decode our explicit unresolved_fields convention, without losing values."""
    if isinstance(value, dict):
        fields=value.pop('unresolved_fields', [])
        if not isinstance(fields,list) or any(not isinstance(k,str) for k in fields):
            raise ModelError(f'{path}: unresolved_fields must be a list of field names')
        if len(fields)!=len(set(fields)):
            raise ModelError(f'{path}: duplicate unresolved field')
        for key in fields:
            if key == 'unresolved_fields' or key in value:
                raise ModelError(f'{path}.{key}: cannot be both assigned and unresolved')
            value[key]=None
        for key,item in value.items():restore_unresolved(item, f'{path}.{key}')
    elif isinstance(value,list):
        for i,item in enumerate(value):restore_unresolved(item, f'{path}[{i}]')
    return value

def parse(text):
    try:
        return restore_unresolved(tomllib.loads(text))
    except tomllib.TOMLDecodeError as error:
        raise ModelError(f'Invalid TOML: {error}') from error

def load(path):
    path=Path(path)
    data=parse(path.read_text(encoding='utf-8'))
    if 'base_layout' in data:
        base=parse((path.parent/data['base_layout']).read_text(encoding='utf-8'))
        old={sheet['number']: sheet for sheet in base['sheets']}
        for i, sheet in enumerate(data['sheets']):
            if sheet.get('inherit'):
                if set(sheet) != {'inherit','number'}:
                    raise ModelError('Inherited sheet cannot have local edits')
                data['sheets'][i]=old[sheet['number']]
                if sheet['number']==6:
                    for e in data['sheets'][i]['elements']:
                        if e['kind']=='valve':
                            e.setdefault('style',{})['vertical']=True
    if 'shared_engineering' in data:
        source=(path.parent/data['shared_engineering']['model']).resolve()
        try:
            data=shared_coolant.merge_pid(data,shared_coolant.read(source))
        except ValueError as error:
            raise ModelError(str(error)) from error
    return data

def context(model):
    # Tags are the TOML table keys, so renaming never leaves a second tag field to update.
    return {**model, **{group: {tag: {**item, 'tag': tag} for tag, item in model[group].items()}
                       for group in ('equipment', 'boundaries', 'lines', 'instruments', 'valves', 'relief_devices')}}

TOKEN = re.compile(r'\$\{([^}:]+)(?::([^}]+))?\}')
def expand(value, ctx):
    if isinstance(value, str):
        def replace(match):
            node = ctx
            for key in match[1].split('.'):
                if not isinstance(node, dict) or key not in node:
                    raise ModelError(f'Unknown label reference: {match[1]}')
                node = node[key]
            if node is None:
                return 'TBD'
            return format(node, match[2] or '')
        return TOKEN.sub(replace, value)
    if isinstance(value, list): return [expand(x, ctx) for x in value]
    if isinstance(value, dict): return {k: expand(v, ctx) for k, v in value.items()}
    return value

def segments(line):
    start = line['from']; result = []
    for pump in line.get('via', []):
        result.append((start, pump + '.suction'))
        start = pump + '.discharge'
    return result + [(start, line['to'])]

def validate_gallery(model, generators):
    units = [str(i)+x for i in (101,102,103) for x in 'AB']
    if generators != {'SG-'+n for n in units}:
        raise ModelError('Gallery requires three pairs of generators')
    if set(model['high_level_relief']['dedicated_ports']) != {t+'.relief_high' for t in generators}:
        raise ModelError('Gallery relief ports disagree with the six generators')

    def check(tag, start, end, via=()):
        line = model['lines'][tag]
        if (line['from'], line['to'], tuple(line['via'])) != (start,end,via):
            raise ModelError(f'{tag}: incorrect gallery path')

    # The seal supply tees off ahead of H-601. Leakage has a separate B-404 port.
    seal_paths = {
        'N-600': ('B-601.gas_supply', 'J-600.inlet'),
        'N-600A': ('J-600.rooms', 'H-601.supply'),
        'N-604': ('J-600.pumps', 'H-604.inlet'),
        'G-404': ('H-404.outlet', 'B-404.pump_seal_return'),
    }
    for i, suffix in enumerate('ABC', 1):
        seal_paths['N-604'+suffix] = ('H-604.'+suffix, f'P-10{i}.seal_supply')
        seal_paths['G-404'+suffix] = (f'P-10{i}.seal_return', 'H-404.'+suffix)
        tag = 'PDCV-604'+suffix
        valve = model['valves'].get(tag, {})
        if (valve.get('line') != 'N-604'+suffix or valve.get('sheet') != 6 or
                valve.get('reference_pump') != f'P-10{i}' or 'differential_setpoint_kPa' not in valve):
            raise ModelError(f'{tag}: expected nitrogen branch and local pump reference')
    if not model['control_review'].get('seal_gas'):
        raise ModelError('Sheet 7: missing pump seal regulation')
    for tag, (start, end) in seal_paths.items():
        line = model['lines'].get(tag, {})
        if line.get('sheet') != 6 or line.get('flow_direction') != 'from_to':
            raise ModelError(f'{tag}: expected one-way service on sheet 6')
        check(tag, start, end)
    seal_ports = {port for pair in seal_paths.values() for port in pair}
    for tag, line in model['lines'].items():
        if tag not in seal_paths and seal_ports.intersection((line['from'], line['to'])):
            raise ModelError(f'{tag}: unexpected connection to pump seal service')

    for i in '123':
        h,c = '10'+i, '20'+i
        check('L-'+h, 'R-101.H'+i, 'H-'+h+'.main')
        check('L-'+c, 'H-'+c+'.main', 'R-101.C'+i, ('P-'+h,))
        for tag in ('FT-'+h, 'TT-'+h+'C'):
            if model['instruments'].get(tag,{}).get('on') != 'L-'+c:
                raise ModelError(f'{tag}: expected common return measurement')
        for x in 'AB':
            n=h+x
            if model['instruments'].get('TT-'+n+'C',{}).get('on') != 'L-'+c+x:
                raise ModelError(f'SG-{n}: temperature tap must be on its own cold outlet')
            check('L-'+n, 'H-'+h+'.'+x, 'SG-'+n+'.salt_inlet')
            check('L-'+c+x, 'SG-'+n+'.salt_outlet', 'H-'+c+'.'+x)
            check('L-'+n+'G', 'SG-'+n+'.gas_top', 'AC-'+n+'.salt')
            check('G-'+n, 'AC-'+n+'.gas', 'H-401.sg'+i+x)
            check('L-'+n+'R', 'SG-'+n+'.relief_high', 'B-501.sg'+n)
            if (model['valves']['V-'+n+'G']['line'] != 'G-'+n or
                model['relief_devices']['RD-'+n]['line'] != 'L-'+n+'R' or
                any(model['instruments'][k+'-'+n+'G']['on'] != 'AC-'+n for k in ('PT','LT'))):
                raise ModelError(f'SG-{n}: incorrect gas or relief association')
            if any(v['line']=='L-'+n+'G' for v in model['valves'].values()):
                raise ModelError(f'SG-{n}: vessel connection must stay open')
    # Sheet 4 has one column for all six valves. Never hide a difference.
    for key,state in model['operating_states'].items():
        positions={state['valves'].get('V-'+n+'G') for n in units}
        if positions not in ({'open'},{'closed'}):
            raise ModelError(f'{key}: six SG valve positions must agree for the grouped column')


def validate(model, layout):
    """Check topology, source completeness, tag use and coolant route end points."""
    def require(ok, message):
        if not ok: raise ModelError(message)
    require(model.get('schema_version') == 1 and layout.get('schema_version') == 1, 'Unsupported schema_version')
    groups = ('equipment','boundaries','lines','instruments','valves','relief_devices')
    all_tags = [tag for group in groups for tag in model[group]]
    require(len(all_tags) == len(set(all_tags)), 'Tags must be unique across groups')
    ports = set()
    for tag, item in {**model['equipment'], **model['boundaries']}.items():
        require(item.get('name'), f'{tag}: missing name')
        require(len(item['ports']) == len(set(item['ports'])), f'{tag}: duplicate ports')
        ports.update(tag + '.' + port for port in item['ports'])
    for tag, line in model['lines'].items():
        for key in ('from','to','sheet','status','bore_mm','od_mm','wall_mm','radial_insulation_mm','temperature_C'):
            require(key in line, f'{tag}: missing {key}; list unresolved quantities in unresolved_fields')
        require(line.get('flow_direction','from_to') in ('from_to','bidirectional'), f'{tag}: invalid flow_direction')
        for start, end in segments(line):
            require(start in ports and end in ports, f'{tag}: unknown endpoint {start} -> {end}')
        for pump in line.get('via', []):
            require(model['equipment'].get(pump, {}).get('type') == 'pump', f'{tag}: via must reference a pump')
        for key in ('bore_mm','od_mm','wall_mm','radial_insulation_mm'):
            value = line[key]
            require(value is None or isinstance(value, (int,float)) and value > 0, f'{tag}: {key} must be positive or explicitly unresolved')
        b,o,w = (line[k] for k in ('bore_mm','od_mm','wall_mm'))
        if None not in (b,o,w): require(abs(b+2*w-o)<1e-6, f'{tag}: bore + 2*wall must equal OD')
    for group in ('instruments','valves','relief_devices'):
        for tag,item in model[group].items():
            require(item.get('status') in ('proposed','accepted_for_concept'), f'{tag}: status must be proposed or accepted_for_concept')
    for tag, item in model['instruments'].items():
        require(item.get('type') in ('TT','PT','FT','LT'), f'{tag}: unrecognized measurement type')
        require(tag.startswith(item['type']+'-'), f'{tag}: type does not match tag')
        require(item.get('on') in model['lines'] or item.get('on') in model['equipment'], f'{tag}: unknown measured item')
        for key in ('purpose','location','status','sheet'):require(item.get(key), f'{tag}: missing {key}')
    for tag, item in model['valves'].items():
        require(item.get('line') in model['lines'], f'{tag}: unknown line')
        for key in ('purpose','status','sheet'):require(item.get(key), f'{tag}: missing {key}')
    for tag,item in model['relief_devices'].items():
        require(item['type']=='rupture_disc', f'{tag}: unsupported relief device')
        require(item['line'] in model['lines'], f'{tag}: unknown relief line')
        require(item.get('purpose') and item.get('sheet'), f'{tag}: missing purpose/sheet')
        line=model['lines'][item['line']]
        require(line['from'].endswith('.relief_high') and not line['via'], f'{tag}: relief must use a dedicated high SG port')
        require(not any(v['line']==item['line'] for v in model['valves'].values()), f'{tag}: concept does not permit an isolation valve in relief path')
        for key in ('burst_differential_pressure_Pa','specified_disc_temperature_C','minimum_flow_area_mm2','relieving_capacity_kg_s','material','discharge_backpressure_Pa'):
            require(key in item, f'{tag}: missing {key}; explicitly mark unresolved')
    generators={k for k,v in model['equipment'].items() if v['type']=='heat_exchanger'}
    if model['shared_engineering'].get('variant')=='gallery':
        validate_gallery(model, generators)
    for sg in generators:
        paths=[l for l in model['lines'].values() if l['from']==sg+'.relief_high']
        require(len(paths)==1, f'{sg}: needs exactly one dedicated relief path')
        tags=[tag for tag,l in model['lines'].items() if l['from']==sg+'.relief_high']
        require(sum(d['line']==tags[0] for d in model['relief_devices'].values())==1, f'{sg}: needs one relief device')
    # Shared building, separate process and clean-supply ports.
    for tag,source,target,direction in (
        ('G-403','B-401.gas_return','B-404.coolant_return','from_to'),
        ('G-400','H-401.preparation','B-401.coolant_gas','bidirectional'),
        ('N-603','H-601.coolant','B-401.nitrogen_makeup','from_to')):
        item=model['lines'].get(tag,{})
        require((item.get('from'),item.get('to'),item.get('flow_direction'))==
                (source,target,direction) and not item.get('via'), f'{tag}: gas interface mismatch')
    for end in ('B-401.gas_return','B-404.coolant_return'):
        require([k for k,v in model['lines'].items() if end in (v['from'],v['to'])]==['G-403'],
                f'{end}: shared coolant return port')
    ctx = context(model); seen_inst=[];seen_valves=[];seen_relief=[];seen_routes=[]
    review_sheets = [s['number'] for s in layout['sheets'] for e in s['elements']
                     if e['kind']=='control_review']
    require(review_sheets==[7], 'Sheet 7: expected one control and protection review')
    allowed = {'control_review','rect','text','line','circle','arrow','valve','instrument','pump','route','rupture_disc'}
    require([s['number'] for s in layout['sheets']] == list(range(1,len(layout['sheets'])+1)), 'Sheet numbers must be consecutive from 1')
    for sheet in layout['sheets']:
        anchors = sheet['ports']
        require(set(anchors) <= ports, f'Sheet {sheet["number"]}: unknown port anchor')
        routes = {}
        for e in sheet['elements']:
            if e['kind']=='route':routes.setdefault(e['line'],[]).append(e['args'][0])
        def on_route(point, tag):
            x,y=point
            for pts in routes.get(tag,[]):
                for (ax,ay),(bx,by) in zip(pts,pts[1:]):
                    cross=(x-ax)*(by-ay)-(y-ay)*(bx-ax)
                    if abs(cross)<1e-6 and min(ax,bx)<=x<=max(ax,bx) and min(ay,by)<=y<=max(ay,by):return True
            return False
        for e in sheet['elements']:
            require(e['kind'] in allowed, f'Unknown layout element: {e["kind"]}')
            expand(e, ctx)  # All dynamic labels must resolve before any files are written.
            kind=e['kind'];tag=e.get('tag')
            if kind=='control_review':
                control_rows(model,e)
            if kind in ('instrument','valve','rupture_disc'):
                group={'instrument':'instruments','valve':'valves','rupture_disc':'relief_devices'}[kind]
                require(tag in model[group], f'Unknown {kind}: {tag}')
                require(model[group][tag]['sheet']==sheet['number'], f'{tag}: sheet mismatch')
                {'instrument':seen_inst,'valve':seen_valves,'rupture_disc':seen_relief}[kind].append(tag)
                host=model[group][tag]['on' if kind=='instrument' else 'line']
                if host in model['lines']:
                    point=e['args'][2:4] if kind=='instrument' else e['args'][:2]
                    require(on_route(point,host), f'{tag}: symbol/tap is not on its model line {host}')
            if kind=='pump':require(model['equipment'].get(tag,{}).get('type')=='pump', f'Unknown pump: {tag}')
            if kind=='route':
                tag=e['line'];require(tag in model['lines'], f'Unknown route: {tag}')
                line=model['lines'][tag];seg=e['segment'];pairs=segments(line)
                require(line['sheet']==sheet['number'] and 0<=seg<len(pairs), f'{tag}: invalid route segment/sheet')
                start,end=pairs[seg];points=e['args'][0]
                require(start in anchors and end in anchors, f'{tag}: new endpoints need layout anchors')
                require(points[0]==anchors[start] and points[-1]==anchors[end], f'{tag}: route endpoints do not match model; update layout')
                seen_routes.append((tag,seg))
    for label,seen,expected in [('instruments',seen_inst,set(model['instruments'])),('valves',seen_valves,set(model['valves'])),('relief_devices',seen_relief,set(model['relief_devices'])),('routes',seen_routes,{(tag,i) for tag,line in model['lines'].items() for i in range(len(segments(line)))})]:
        require(len(seen)==len(set(seen)), f'Duplicate drawn {label}')
        require(set(seen)==expected, f'Missing or extra drawn {label}: {set(seen)^expected}')
    return {'equipment':len(model['equipment']), 'lines':len(model['lines']), 'instruments':len(seen_inst), 'valves':len(seen_valves), 'relief_devices':len(seen_relief), 'route_segments':len(seen_routes)}

class Drawing:
 def __init__(self,n,title,subtitle):
  self.n=n; self.svg=[]; PDF.saveState(); PDF.scale(landscape(A3)[0]/W,landscape(A3)[1]/H)
  self.rect(0,0,W,H,fill='white',stroke='white')
  self.text(35,37,'FAST SALT SYSTEM / WISTR',12,weight=True,color=MUTED)
  self.text(35,72,title,27,weight=True)
  self.text(35,99,subtitle,12,color=MUTED)
  self.line([(35,115),(1165,115)],color=INK,width=1)
 def rect(self,x,y,w,h,fill='white',stroke=INK,dash=False):
  self.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1.3"'+(' stroke-dasharray="6 4"' if dash else '')+'/>')
  PDF.setStrokeColor(HexColor(stroke));PDF.setFillColor(HexColor(fill));PDF.setLineWidth(1.3);PDF.setDash([6,4] if dash else []);PDF.rect(x,H-y-h,w,h,fill=1,stroke=1);PDF.setDash([])
 def text(self,x,y,t,size=12,color=INK,weight=False,anchor='start'):
  self.svg.append(f'<text x="{x}" y="{y}" font-family="Helvetica,Arial,sans-serif" font-size="{size}" font-weight="{"bold" if weight else "normal"}" fill="{color}" text-anchor="{anchor}">{html.escape(str(t))}</text>')
  PDF.setFillColor(HexColor(color));PDF.setFont('Helvetica-Bold' if weight else 'Helvetica',size)
  {'start':PDF.drawString,'middle':PDF.drawCentredString,'end':PDF.drawRightString}[anchor](x,H-y,str(t))
 def line(self,pts,color=LINE,width=2,dash=False):
  self.svg.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{color}" stroke-width="{width}"'+(' stroke-dasharray="5 4"' if dash else '')+'/>')
  PDF.setStrokeColor(HexColor(color));PDF.setLineWidth(width);PDF.setDash([5,4] if dash else []);p=PDF.beginPath();p.moveTo(pts[0][0],H-pts[0][1])
  for x,y in pts[1:]:p.lineTo(x,H-y)
  PDF.drawPath(p);PDF.setDash([])
 def circle(self,x,y,r,color=INK,fill='white',width=1.5):
  self.svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{color}" fill="{fill}" stroke-width="{width}"/>');PDF.setLineWidth(width);PDF.setStrokeColor(HexColor(color));PDF.setFillColor(HexColor(fill));PDF.circle(x,H-y,r,fill=1,stroke=1)
 def arrow(self,x,y,d='right',color=LINE):
  v={'right':(1,0),'left':(-1,0),'up':(0,-1),'down':(0,1)}[d];a,b=v
  self.line([(x-8*a+4*b,y-8*b-4*a),(x,y),(x-8*a-4*b,y-8*b+4*a)],color,2)
 def regulator(self,x,y,tag,port):
  # Mechanical actuator with local coolant reference and downstream gas sensing.
  self.rect(x-11,y-8,22,16,stroke='white')
  self.line([(x-11,y-7),(x+11,y+7),(x+11,y-7),(x-11,y+7),(x-11,y-7)],INK,1.6)
  self.line([(x,y),(x,y-15)],INK,1.5)
  self.circle(x,y-26,11,INK)
  self.line([(x-11,y-26),(x+11,y-26)],INK,1.4)
  self.line([(x+10,y-31),(port[0],y-31)],MUTED,1.4,True)
  self.line([(x+10,y-21),(x+33,y-21),(x+33,y)],MUTED,1.4,True)
  self.circle(x+33,y,2.2,LINE,LINE)
  self.text(x,y+23,tag,12,INK,True,'middle')
 def valve(self,x,y,tag,color=PROP,vertical=False):
  if vertical:
   self.rect(x-9,y-12,18,24,stroke='white')
   self.line([(x-7,y-10),(x+7,y+10),(x-7,y+10),(x+7,y-10),(x-7,y-10)],color,1.6)
   self.text(x+16,y+4,tag,10,color)
   return
  self.rect(x-12,y-9,24,18,stroke='white');self.line([(x-10,y-7),(x+10,y+7),(x+10,y-7),(x-10,y+7),(x-10,y-7)],color,1.6)
  self.text(x,y-16,tag,10,color,anchor='middle')
 def rupture_disc(self,x,y,tag):
  # Concept symbol: curved diaphragm between holder faces; not an isolation valve.
  self.rect(x-15,y-14,30,28,stroke='white')
  self.line([(x-12,y-14),(x-12,y+14)],INK,1.6)
  self.line([(x+12,y-14),(x+12,y+14)],INK,1.6)
  self.line([(x,y-13),(x+5,y-7),(x+7,y),(x+5,y+7),(x,y+13)],INK,1.8)
  self.text(x,y-23,tag,12,weight=True,anchor='middle')
 def inst(self,x,y,kind,num,tapx,tapy,color=PROP):
  # Dashed line denotes measurement association, not tubing or a control signal.
  self.line([(tapx,tapy),(x,y)],color,1,dash=True)
  self.circle(x,y,19,color);self.text(x,y-1,kind,10,color,True,'middle');self.text(x,y+11,num,9,color,anchor='middle')
 def pump(self,x,y,tag,reversible=False):
  self.circle(x,y,22)
  if reversible:self.text(x,y+4,'PD',11,weight=True,anchor='middle')
  else:self.line([(x+9,y-10),(x-10,y),(x+9,y+10)],INK,1.7)
  self.text(x,y+51,tag,12,weight=True,anchor='middle')
 def footer(self):
  self.line([(35,804),(1165,804)],INK,1)
  self.text(35,824,f"FS-CS-00{self.n} | Rev {DOC['revision']} | {DOC['date']} | {DOC['status']}",11,weight=True)
  self.text(1165,824,f'Sheet {self.n} / {SHEET_COUNT} | Functional schematic; not to scale',11,anchor='end')
  self.svg.insert(0,f'<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 {W} {H}" role="img"><title>WISTR coolant system sheet {self.n}</title>')
  self.svg.append('</svg>');(OUTPUT/f'FS-CS-00{self.n}.svg').write_text('\n'.join(self.svg))
  PDF.restoreState();PDF.showPage()


def register(output, name, fields, rows):
    with (output/name).open('w', newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(rows)

def write_registers(model, output):
    for group in ('instruments','valves','relief_devices'):
        fields=['tag']+list(dict.fromkeys(key for item in model[group].values() for key in item))
        register(output,group+'.csv',fields,[{'tag':tag,**{key:('TBD' if value is None else value) for key,value in item.items()}} for tag,item in model[group].items()])
    fields=['tag','service','from','via','to','bore_mm','od_mm','wall_mm','radial_insulation_mm','temperature_C','heated','flow_direction','status','sheet']
    rows=[]
    for tag,item in model['lines'].items():
        row={field:('TBD' if item.get(field) is None else item[field]) for field in fields[1:]}
        row['service']=item.get('service','coolant salt')
        row['flow_direction']=item.get('flow_direction','from_to')
        row['tag']=tag;row['via']='; '.join(item['via']);rows.append(row)
    register(output,'lines.csv',fields,rows)
    fields=['tag','name','type','gallery_id','pump_kind','reversible','status','duty_MWth',
            'mass_flow_kg_s','core_height_m','core_pressure_drop_kPa','flow_m3_s',
            'pressure_rise_pa','hydraulic_kw','shaft_kw','electrical_kw','motor_rating_kw',
            'gas_top_pressure_bar_g','suction_pressure_bar_g','discharge_pressure_bar_g','bottom_pressure_bar_g']
    register(output,'equipment.csv',fields,[{'tag':tag,**{k:item.get(k,'') for k in fields[1:]}} for tag,item in model['equipment'].items()])

def control_rows(model, layout):
    """Reference existing tags without adding instruments or assigning trip logic."""
    def tags(group, *names):
        for name in names:
            if name not in model[group]:
                raise ModelError(f'Sheet 7: unknown {group} reference {name}')
        return '  /  '.join(names)

    review = model['control_review']
    states = model['operating_states']
    order = layout['state_order']
    if len(order) != len(states) or set(order) != set(states) or set(order) != set(review['purpose']):
        raise ModelError('Sheet 7: each operating state needs exactly one purpose and row')
    if any(not text.strip() for text in review['purpose'].values()):
        raise ModelError('Sheet 7: missing operating purpose')
    monitoring = []
    suffixes = 'AB' if model['shared_engineering'].get('variant')=='gallery' else ['']
    for i in (101, 102, 103):
        monitoring.append([
            tags('equipment', f'P-{i}'),
            tags('instruments', f'FT-{i}'),
            tags('instruments', f'TT-{i}H', f'TT-{i}C'),
            tags('instruments', f'PT-{i}S', f'PT-{i}D'),
            tags('equipment', *(f'AC-{i}{x}' for x in suffixes)),
            '     '.join(tags('instruments', f'PT-{i}{x}G', f'LT-{i}{x}G') for x in suffixes)])
        if suffixes == 'AB':
            monitoring[-1].insert(3, tags('instruments', f'TT-{i}AC', f'TT-{i}BC'))
    storage = tags('instruments', 'LT-401', 'PT-402', 'TT-402')
    transfer = tags('instruments', 'TT-401', 'PT-401D')
    discs = tags('relief_devices', *model['high_level_relief']['devices'])
    if set(model['high_level_relief']['devices']) != set(model['relief_devices']):
        raise ModelError('Sheet 7: relief references disagree with sheet 5')
    purposes = [[states[k]['name'], states[k]['pump_P401'].capitalize(),
                 review['purpose'][k]] for k in order]
    return monitoring, storage, transfer, purposes, discs


def draw_control_review(d, model, layout):
    monitoring, storage, transfer, purposes, discs = control_rows(model, layout)
    review = model['control_review']

    def heading(y, name, pages, color):
        d.rect(40,y-14,6,17,color,color)
        d.text(57,y,name,16,color,True)
        d.text(1160,y,pages,12,color,True,'end')

    def table(y, widths, labels, rows, height):
        for i,row in enumerate([labels]+rows):
            x=40
            for width,text in zip(widths,row,strict=True):
                fill = '#e5edf2' if i==0 else ('#f4f7f9' if i%2 else 'white')
                d.rect(x,y,width,height,fill,'#cbd8df')
                d.text(x+10,y+height/2+4,text,12,INK,i==0)
                x+=width
            y+=height

    y=layout['monitor_y']
    heading(y,'Monitoring','Sheets 1, 2 and 3',INK)
    labels=['Leg pump','Flow','Hot / cold temperature','Pump suction / discharge',
            'Gas collection vessels','Gas pressure / salt level by vessel']
    if model['shared_engineering'].get('variant')=='gallery':
        labels=['Pump','Pair flow','Main hot / return','SG outlet temp. A / B','Suction / discharge','Gas vessels A / B',
                'Gas pressure / salt level by vessel']
    table(y+14,layout['monitor_widths'],labels,monitoring,28)
    d.text(40,y+150,'Storage tank TK-401',13,INK,True)
    d.text(197,y+150,storage+'   (level, pressure, temperature)',12)
    d.text(648,y+150,'Transfer lines',13,INK,True)
    d.text(760,y+150,transfer+'   (temperature, storage-side pressure)',12)

    y=layout['control_y']
    heading(y,'Control','Sheets 2, 3, 4 and 6',COLD)
    for dy,title,key in [(25,'Gas pressure','pressure'),(46,'Salt inventory','inventory')]:
        d.text(40,y+dy,title,13,COLD,True)
        d.text(176,y+dy,review[key],13)
    if 'seal_gas' in review:
        d.text(40,y+67,'Pump seals',13,COLD,True)
        d.text(176,y+67,review['seal_gas'],13)
        y+=21
    table(y+60,layout['state_widths'],['Operating state (sheet 4)','P-401 direction or status','Purpose'],purposes,25)
    d.text(40,y+283,'Sheet 4 lists valve positions. Transfer triggers, automatic commands and level targets remain open.',12,MUTED)

    y=layout['protection_y']
    heading(y,'Protection','Coolant sheet 5   /   Absorber sheet 5',HOT)
    d.text(40,y+26,'High-level relief',13,HOT,True)
    d.text(240,y+26,discs,13,INK,True)
    d.text(40,y+49,review['relief_interface'],13)
    d.text(40,y+70,review['open_items'],13)
    d.text(40,y+103,review['absorber_reference'],13,HOT,True)
    d.text(157,y+103,review['absorber_interface'],13)


def render(model, layout, output):
    global PDF, OUTPUT, DOC, W, H, SHEET_COUNT
    SHEET_COUNT=len(layout['sheets'])
    OUTPUT=output;DOC=model['document'];W=layout['page']['width'];H=layout['page']['height']
    output.mkdir(parents=True,exist_ok=True)
    PDF=canvas.Canvas(str(output/'WISTR-coolant-PID.pdf'),pagesize=landscape(A3),invariant=1)
    PDF.setTitle(DOC['title']+' - preliminary P&ID - '+DOC['revision']);PDF.setAuthor('Fast Salt System project')
    ctx=context(model)
    for sheet in layout['sheets']:
        d=Drawing(sheet['number'],expand(sheet['title'],ctx),expand(sheet['subtitle'],ctx))
        for raw in sheet['elements']:
            e=expand(raw,ctx);kind=e['kind'];a=e['args'];style=e.get('style',{})
            if kind=='control_review':
                draw_control_review(d,model,e)
            elif kind=='instrument':
                tag=e['tag'];kind_code,number=tag.split('-',1)
                d.inst(a[0],a[1],kind_code,number,a[2],a[3],color=PROP if model['instruments'][tag]['status']=='proposed' else INK,**style)
            elif kind=='valve' and 'reference_pump' in model['valves'][e['tag']]:
                pump=model['valves'][e['tag']]['reference_pump']
                d.regulator(*a,e['tag'],sheet['ports'][pump+'.seal_supply'])
            elif kind=='valve':d.valve(*a,e['tag'],color=PROP if model['valves'][e['tag']]['status']=='proposed' else INK,**style)
            elif kind=='rupture_disc':d.rupture_disc(*a,e['tag'])
            elif kind=='pump':d.pump(*a,e['tag'],reversible=model['equipment'][e['tag']].get('reversible',False),**style)
            elif kind=='arrow' and e.get('line'):
                d.arrow(*a,**style)
                if model['lines'][e['line']].get('flow_direction')=='bidirectional':
                    direction=a[2] if len(a)>2 else 'right'
                    vx,vy={'right':(1,0),'left':(-1,0),'up':(0,-1),'down':(0,1)}[direction]
                    reverse={'right':'left','left':'right','up':'down','down':'up'}[direction]
                    d.arrow(a[0]-20*vx,a[1]-20*vy,reverse,color=a[3] if len(a)>3 else style.get('color',LINE))
            else:getattr(d,'line' if kind=='route' else kind)(*a,**style)
        d.footer()
    PDF.save();write_registers(model,output)

def check_gallery_routes(model, path):
    """Compare the 18 salt lines with 24 centerlines from the gallery export."""
    export=json.loads(path.read_text())
    routes=export['routes']
    contacts=export['contacts']
    seen=set()
    def match(tag, key):
        line,route=model['lines'][tag],routes[key]
        for field,mm in [('bore',line['bore_mm']),('insulation',line['radial_insulation_mm']),
                         ('jacket_od',line['od_mm']+2*line['radial_insulation_mm'])]:
            if abs(route[field]*1000-mm)>1e-4:
                raise ModelError(f'{tag}: {field} disagrees with {key}')
        seen.add(key)
    for i in '123':
        pair=model['equipment']['P-10'+i]['gallery_id'][-1]
        match('L-10'+i,pair+' hot')
        for part in (' cold',' cold header',' suction'):
            match('L-20'+i,pair+part)
        for suffix in 'AB':
            unit=model['equipment']['SG-10'+i+suffix]['gallery_id']
            for prefix,service,header in [('1','hot',' hot'),('2','cold',' cold header')]:
                key=f'{unit} {service} branch'
                match('L-'+prefix+'0'+i+suffix,key)
                if pair+header not in contacts[key] or not any(
                        name.startswith(unit+' | ') for name in contacts[key]):
                    raise ModelError(f'{key}: missing header or generator contact')
    if seen!=set(routes) or export['unplanned']:
        raise ModelError('Unexpected routes or mesh contacts in gallery export')
    return len(seen)


def check_pump_routes(model, path):
    """Compare seal line ODs and end contacts with the installed Blender pumps."""
    export = json.loads(path.read_text())
    contacts = {(name, part.split('.')[0] if ' | tube' in part else part)
                for name, part in export['connections']}
    expected = {
        'N-604': ('Seal nitrogen | N-600 to row', 'coolant.pid.routes.N-600'),
        'G-404': ('Seal leakage | row to B-404', 'coolant.pid.B-404.receiving_interface'),
    }
    for i, x in enumerate('ABC', 1):
        pump = f'P-10{i}'
        if pump+' | Loop '+x not in export['pumps'] or model['equipment'][pump]['gallery_id'] != 'P-'+x:
            raise ModelError(f'{pump}: gallery assignment differs from Blender')
        expected['N-604'+x] = (pump+' | supply', 'Gas supply | tube')
        expected['G-404'+x] = (pump+' | return', 'Leakage return | tube')
    for tag, (route, target) in expected.items():
        if (route, target) not in contacts:
            raise ModelError(f'{tag}: missing Blender contact with {target}')
        if export['routes'][route]['OD_mm'] != model['lines'][tag]['od_mm']:
            raise ModelError(f'{tag}: OD disagrees with {route}')
    return len(expected)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model',type=Path,default=ROOT/'coolant-gallery.toml')
    parser.add_argument('--layout',type=Path,default=ROOT/'gallery-layout.toml')
    parser.add_argument('--output',type=Path,default=ROOT/'outputs'/'current')
    parser.add_argument('--check',action='store_true',help='Validate without writing outputs')
    parser.add_argument('--gallery-routes',type=Path,help='Check gallery bores, insulation, jacket ODs and branch joins against Blender routes.json')
    parser.add_argument('--pump-routes',type=Path,help='Check seal ODs and contacts against gallery-pumps/checks.json')
    args=parser.parse_args()
    try:
        model,layout=load(args.model),load(args.layout);counts=validate(model,layout)
        if args.gallery_routes:
            counts['gallery_routes']=check_gallery_routes(model,args.gallery_routes)
        if args.pump_routes:
            counts['pump_routes']=check_pump_routes(model,args.pump_routes)
        if not args.check:
            # Routine builds must never overwrite the named Revision A package.
            if args.output.resolve()==ROOT:raise ModelError('Use an output subdirectory; the root holds the preserved Rev A snapshot')
            render(model,layout,args.output)
            inputs=[args.model,args.layout,Path(__file__)]
            if args.gallery_routes:
                inputs.append(args.gallery_routes)
            if args.pump_routes:
                inputs.append(args.pump_routes)
            if 'base_layout' in layout:
                inputs.append(args.layout.parent/layout['base_layout'])
            (args.output/'build-manifest.json').write_text(json.dumps({'document':model['document'],'validated':counts,'shared_engineering':model.get('shared_provenance',{}),'inputs':[{'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in inputs]},indent=2)+'\n')
        print(('Validated' if args.check else 'Built')+': '+json.dumps(counts))
    except (ModelError, KeyError, TypeError) as error:
        parser.exit(1, f'P&ID validation failed: {error}\n')
if __name__=='__main__':main()
