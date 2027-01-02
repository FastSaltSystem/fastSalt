"""Shared, unit-explicit main coolant model and projections (Python 3.11+).

No geometry, drawing coordinates or solver equations belong in this document.
The adapters derive units/aliases and simple pump arithmetic, not new sizing.
"""
from copy import deepcopy
import hashlib
import json
import math
from pathlib import Path
import tomllib

DEFAULT_STORE = Path(__file__).resolve().parents[3] / "heat-transport/coolant-storage/parameters.toml"
DEFAULT_MODEL = Path(__file__).resolve().parents[3] / 'heat-transport/coolant-circuit/parameters.toml'
CASE_UNITS = {'total_mass_flow': 'kg/s',
 'mass_flow': 'kg/s',
 'cold_density': 'kg/m3',
 'core_height': 'm',
 'core_pressure_drop': 'Pa',
 'pump_efficiency': '1',
 'motor_efficiency': '1',
 'motor_rating': 'kW',
 'hot_temperature': 'K',
 'cold_temperature': 'K',
 'gas_top_pressure': 'Pa_g',
 'reactor_bottom_pressure': 'Pa_g',
 'generator_duty': 'MW',
 'secondary_pressure': 'MPa_abs'}
STATUSES = {'provisional_assumption','inherited_basis','design_target',
            'screening_assumption','conditional_dimension','adopted_preliminary'}


def validate(model):
    def require(ok, message):
        if not ok:
            raise ValueError(message)
    require(model.get('schema_version') in (2, 3), 'Unsupported coolant schema')
    require(model['system']['active_case'] == 'normal', 'Only the normal case has view adapters')
    def quantity(item, unit):
        value = item['value']
        require(type(value) in (float,int) and math.isfinite(value) and value > 0,
                'Quantity must be finite and positive')
        require(item['unit'] == unit, f'Expected unit {unit}, got {item["unit"]}')
        require(item['source'] in model['sources'], 'Unknown quantity source')
        require(item['status'] in STATUSES and bool(item['locator']), 'Missing quantity status/locator')
    normal = model['cases']['normal']
    require(set(normal) == set(CASE_UNITS), 'Unsupported or missing normal-case quantities')
    for key,unit in CASE_UNITS.items():
        quantity(normal[key],unit)
    gallery = model['gallery']
    require(set(gallery['circuits']) == {'101','102','103'}, 'Expected three gallery circuits')
    for n,c in gallery['circuits'].items():
        require(c['pair'] == 'ABC'[int(n)-101] and c['units'] == ['SG-'+n+x for x in 'AB'],
                f'{n}: incorrect generator pair')
        require(math.isfinite(c['pump_rise_Pa']) and c['pump_rise_Pa'] > 0, f'{n}: invalid pump rise')
    for key in ('pump_efficiency','motor_efficiency'):
        require(normal[key]['value'] <= 1, 'Efficiency exceeds one')
    require(math.isclose(normal['total_mass_flow']['value'], 3*normal['mass_flow']['value'], rel_tol=1e-10), 'Total flow must equal three leg flows')
    quantity(model['cases']['wall_screening']['pressure'], 'MPa_g')
    for spec in model['specifications'].values():
        require(set(spec) == {'bore','wall','insulation'}, 'Unknown or missing pipe quantity')
        for q in spec.values():
            quantity(q,'m')
    components = model['components']; ports=set()
    for tag,c in components.items():
        require(c['parent'] == model['system']['id'], f'{tag}: unknown system parent')
        require(c['type'] in ('reactor','heat_exchanger','pump'), f'{tag}: unsupported component type')
        require(len(c['ports']) == len(set(c['ports'])), f'{tag}: duplicate port')
        ports.update(tag+'.'+port for port in c['ports'])
    for tag,c in model['connections'].items():
        require(c['specification'] in model['specifications'], f'{tag}: unknown specification')
        require(len(c['via']) == len(set(c['via'])), f'{tag}: duplicate via equipment')
        for pump in c['via']:
            require(components.get(pump,{}).get('type') == 'pump', f'{tag}: via is not a pump')
        for start,end in segments(c):
            require(start in ports and end in ports and start != end, f'{tag}: invalid connection endpoint')
    return model


def segments(connection):
    start=connection['from']; result=[]
    for pump in connection['via']:
        result.append((start,pump+'.suction'));start=pump+'.discharge'
    return result+[(start,connection['to'])]


def resolve(record):
    """Expand a raw catalog for the two view adapters without reading result files."""
    model = deepcopy(record)
    if model['schema_version'] == 3:
        if __package__:
            from .circulation import from_record
        else:  # direct command-line export
            from circulation import from_record
        inputs = from_record(model)
        specs = model['specifications']
        common = specs.pop('common')
        for spec in specs.values():
            spec.update(deepcopy(common))
        normal = model['cases']['normal']
        normal['mass_flow'] = dict(normal['total_mass_flow'], value=inputs.flow,
                                   locator='LoopMass per circuit')
    return validate(model)


def read(path=DEFAULT_MODEL):
    path=Path(path).resolve()
    model=resolve(tomllib.loads(path.read_text()))
    hub=path.parents[2]
    # A worksheet edit cannot silently become an adopted graphics/design input.
    for name,source in model['sources'].items():
        file=(hub/source['path']).resolve()
        if not file.is_relative_to(hub):
            raise ValueError(f'{name}: source must be inside project hub')
        if hashlib.sha256(file.read_bytes()).hexdigest() != source['sha256']:
            raise ValueError(f'{name}: worksheet changed; review adopted values before updating source hash')
    model['_provenance']={'model_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                          'adapter_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                          'sources':deepcopy(model['sources'])}
    return model


def value(model,key):
    return model['cases']['normal'][key]['value']


def pipe_specs(model):
    result={}
    for name,spec in model['specifications'].items():
        p={key:q['value'] for key,q in spec.items()}
        p['bare_od']=p['bore']+2*p['wall'];p['jacket_od']=p['bare_od']+2*p['insulation']
        result[name]=p
    return result


def pump_rise(model, tag=None):
    circuits = model['gallery']['circuits']
    if tag is None:
        return sum(c['pump_rise_Pa'] for c in circuits.values()) / len(circuits)
    return circuits[tag.removeprefix('P-')]['pump_rise_Pa']


def pump_inputs(model):
    names={'mass_flow_kg_s':'mass_flow','density_kg_m3':'cold_density',
           'pump_efficiency':'pump_efficiency','motor_efficiency':'motor_efficiency',
           'motor_rating_kw':'motor_rating'}
    return dict(pressure_rise_pa=pump_rise(model), **{k:value(model,v) for k,v in names.items()})


def pump_duty(model, tag=None):
    """Named pump duty, or the mean for a shared drawing envelope."""
    flow=value(model,'mass_flow')/value(model,'cold_density')
    rise=pump_rise(model,tag)
    hydraulic=flow*rise/1000
    shaft=hydraulic/value(model,'pump_efficiency')
    return dict(flow_m3_s=flow,pressure_rise_pa=rise,hydraulic_kw=hydraulic,
                shaft_kw=shaft,electrical_kw=shaft/value(model,'motor_efficiency'),
                motor_rating_kw=value(model,'motor_rating'))


def pid_projection(model):
    """Return the shared portion of the existing P&ID schema, with explicit units."""
    validate(model)
    equipment=deepcopy(model['components'])
    for c in equipment.values():
        c.pop('parent')
        if c['type']=='heat_exchanger':
            c['duty_MWth']=value(model,'generator_duty')
            c['gas_top_pressure_bar_g']=value(model,'gas_top_pressure')/1e5
        elif c['type']=='reactor':
            c['core_height_m']=value(model,'core_height')
            c['mass_flow_kg_s']=value(model,'total_mass_flow')
            c['core_pressure_drop_kPa']=value(model,'core_pressure_drop')/1000
            c['bottom_pressure_bar_g']=value(model,'reactor_bottom_pressure')/1e5
    specs=pipe_specs(model);lines={}
    for tag,c in model['connections'].items():
        service=c['specification'];spec=specs[service]
        lines[tag]={k:deepcopy(c[k]) for k in ('from','to','via','status')}
        lines[tag].update(bore_mm=1000*spec['bore'],wall_mm=1000*spec['wall'],
                          od_mm=1000*spec['bare_od'],radial_insulation_mm=1000*spec['insulation'],
                          temperature_C=round(value(model,service+'_temperature')-273.15,8),heated=None)
    basis=dict(total_mass_flow_kg_s=value(model,'total_mass_flow'),
               core_height_m=value(model,'core_height'),
               motor_MW=value(model,'motor_rating')/1000,
               screening_pressure_MPag=model['cases']['wall_screening']['pressure']['value'],
               secondary_pressure_MPaa=value(model,'secondary_pressure'))
    # Expand the three logical pairs only after resolving the common mains.
    shared = dict(equipment=equipment,lines=lines,basis=basis)
    gallery = model['gallery']
    circuits = gallery['circuits']
    eq = equipment
    density = value(model,'cold_density')
    flow = value(model,'mass_flow') / density
    bore = gallery['branch_bore_mm']
    if not 0 < bore < lines['L-101']['bore_mm'] or density <= 0:
        raise ValueError('Invalid gallery bore or density')
    gradient = density * gallery['gravity_m_s2']
    lift = gallery['discharge_z_m'] - gallery['suction_z_m']
    rises, powers = [], []
    for n, pair in sorted(circuits.items()):
        original = eq.pop('SG-'+n)
        pump = eq['P-'+n]
        pump['ports'] = pump['ports'] + gallery['pump_gas_ports']
        rise = pair['pump_rise_Pa']
        suction = pair['suction_pressure_bar_g']
        discharge = pair['discharge_pressure_bar_g']
        if not math.isclose((discharge-suction)*1e5 + gradient*lift, rise, abs_tol=.01):
            raise ValueError(f'P-{n}: port pressures and differential head disagree')
        pump.update(head_m=rise/gradient, pressure_rise_kPa=rise/1000,
                    suction_pressure_bar_g=suction, discharge_pressure_bar_g=discharge)
        pump.update(pump_duty(model,'P-'+n), gallery_id='P-'+pair['pair'])
        rises.append(rise)
        powers.append(pump['electrical_kw'])
        for j, unit in enumerate(pair['units'],1):
            alias = pair['pair']+str(j)
            eq[unit] = dict(original, name='Steam generator '+alias, gallery_id=alias,
                            mass_flow_kg_s=value(model,'mass_flow')/2)
        for service, main, end, port in [('hot','L-'+n,'to','salt_inlet'),
                                          ('cold','L-2'+n[-2:],'from','salt_outlet')]:
            header = pair[service+'_header']
            if header in eq or lines[main][end] != 'SG-'+n+'.'+port:
                raise ValueError(f'{main}: invalid gallery header or base connection')
            eq[header] = dict(type='header', name=pair['pair']+' '+service+' salt header',
                              ports=['main','A','B'], status='Paired gallery layout')
            lines[main][end] = header+'.main'
            lines[main]['status'] = 'Gallery main and header, conditional dimensions'
            for suffix, unit in zip('AB',pair['units'],strict=True):
                branch = dict(lines[main], via=[], bore_mm=bore,
                              od_mm=bore+2*lines[main]['wall_mm'],
                              status='Generator branch, conditional dimensions')
                branch[end] = unit+'.'+port
                branch['from' if end=='to' else 'to'] = header+'.'+suffix
                lines[main+suffix] = branch
    shared['basis'].update(port_lift_m=lift, flow_m3_s=flow, mean_head_m=sum(rises)/(3*gradient),
                           pump_rise_kPa=sum(rises)/3000,
                           electrical_MW=sum(powers)/3000, total_electric_MW=sum(powers)/1000,
                           shaft_MW=sum(powers)*value(model,'motor_efficiency')/3000)
    return shared


def merge_pid(view, model, storage_path=DEFAULT_STORE):
    result=deepcopy(view);shared=pid_projection(model)
    if view.get('shared_engineering',{}).get('variant') != 'gallery':
        raise ValueError('Use the six-generator modular gallery P&ID')
    if 'basis' in result:
        raise ValueError('P&ID must not override shared basis')
    result['basis']=shared['basis']
    for group in ('equipment','lines'):
        imported=set()
        for tag,item in result[group].items():
            if item.get('shared') is True:
                allowed={'shared','sheet'} if group=='lines' else {'shared'}
                if set(item)-allowed:raise ValueError(f'{tag}: local override of shared engineering data')
                if tag not in shared[group]:raise ValueError(f'{tag}: missing from shared model')
                result[group][tag]={**shared[group][tag],**{k:v for k,v in item.items() if k!='shared'}}
                imported.add(tag)
            elif tag in shared[group]:
                raise ValueError(f'{tag}: shared identity duplicated locally')
        if imported != set(shared[group]):raise ValueError(f'P&ID missing shared {group}')
    result['shared_provenance']=deepcopy(model.get('_provenance',{}))
    tank=result['equipment'].get('TK-401', {})
    if tank.pop('shared_insulation', False):
        if {'radial_insulation_mm','bare_diameter_m','bare_height_m','working_m3'} & tank.keys():
            raise ValueError('TK-401: local override of shared tank data')
        raw=Path(storage_path).read_bytes()
        storage=tomllib.loads(raw.decode())
        dimensions=storage['equipment']['TK-401']
        cap=storage['capacity_screen']
        radial=dimensions['radial_insulation_m']
        inside=dimensions['bare_diameter_m']-2*cap['radial_wall_allowance_m']
        clear=dimensions['bare_height_m']-cap['total_end_height_allowance_m']
        usable=1-cap['freeboard_fraction']-cap['heel_fraction']
        if not (inside>0 and clear>0 and 0<usable<=1):
            raise ValueError('TK-401: invalid clear dimensions or usable fraction')
        tank.update(bare_diameter_m=dimensions['bare_diameter_m'],bare_height_m=dimensions['bare_height_m'],
                    working_m3=math.pi/4*inside**2*clear*usable)
        if type(radial) not in (int,float) or not math.isfinite(radial) or radial < 0:
            raise ValueError('TK-401: expected nonnegative insulation thickness in metres')
        tank['radial_insulation_mm']=1000*radial
        result['shared_provenance']['storage_sha256']=hashlib.sha256(raw).hexdigest()
    return result


def graphics_legs(model):
    """Read leg topology from shared connections; no hard-coded pipe endpoint graph."""
    validate(model);legs=[];used=set()
    for tag,hot in model['connections'].items():
        if hot['specification']!='hot':continue
        reactor,hot_port=hot['from'].rsplit('.',1);sg,inlet=hot['to'].rsplit('.',1)
        candidates=[(t,c) for t,c in model['connections'].items()
                    if c['from']==sg+'.salt_outlet' and c['specification']=='cold']
        if len(candidates)!=1:raise ValueError(f'{tag}: graphics needs one cold return per generator')
        cold_tag,cold=candidates[0]
        if inlet!='salt_inlet' or hot['via'] or len(cold['via'])!=1 or cold['to'].split('.')[0]!=reactor:
            raise ValueError(f'{tag}: topology unsupported by current graphics adapter')
        if model['components'][reactor]['type']!='reactor' or model['components'][sg]['type']!='heat_exchanger':
            raise ValueError(f'{tag}: wrong graphics equipment type')
        legs.append(dict(reactor=reactor,generator=sg,pump=cold['via'][0],hot_line=tag,cold_line=cold_tag,
                         hot_port=hot['from'],cold_port=cold['to']))
        used.update((tag,cold_tag))
    if len(legs)!=3 or used!=set(model['connections']):
        raise ValueError('Current graphics adapter requires exactly three complete legs')
    for key in ('generator','pump','hot_port','cold_port'):
        if len({leg[key] for leg in legs})!=len(legs):raise ValueError(f'Duplicate leg {key}')
    if len({leg['reactor'] for leg in legs})!=1:raise ValueError('Multiple reactor interfaces unsupported')
    return legs


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model',type=Path,default=DEFAULT_MODEL)
    parser.add_argument('--output',type=Path,help='Optional detached engineering JSON snapshot for inspection')
    args=parser.parse_args();model=read(args.model);graphics_legs(model)
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(model,indent=2)+'\n')
    view=pid_projection(model)
    print(f"Validated {len(view['equipment'])} components and {len(view['lines'])} connections in the modular gallery. Worksheet hashes current.")
