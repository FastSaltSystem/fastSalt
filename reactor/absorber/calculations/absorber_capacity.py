"""Reproduce source volume balance and screen current geometry; no transient timing fit."""

# Shared Hurmet publication style; calculation inputs retain full precision.
import sys as _hurmet_sys
from pathlib import Path as _HurmetPath
_hurmet_sys.path.insert(0, str(_HurmetPath(__file__).resolve().parents[3] / 'calculations'))
from hurmet_style import write_worksheet

from pathlib import Path
import hashlib,json,math,tomllib
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
_hurmet_sys.path.insert(0,str(HERE.parent))
import tank_dimensions
_hurmet_sys.path.insert(0,str(ROOT/'geometry/models'))
import wistr_reactor
BASIS=ROOT/'reactor/absorber/parameters.toml'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def calculate(b):
 g=b['geometry'];s=b['screen'];a=b['architecture'];grav=s['gravity_m_s2'];ps=s['surge_initial_abs_Pa']
 rho=(s['source_pressure_abs_Pa']-ps)/(grav*s['source_head_m']);k=rho*grav
 area=math.pi*g['reservoir_diameter_m']**2/4; rv=area*g['reservoir_height_m']
 mv=math.pi*g['module_tank_diameter_m']**2/4*g['module_tank_height_m']
 height=g['absorber_top_z_m']-g['absorber_bottom_z_m'];t=g['absorber_wall_m']
 width,_=tank_dimensions.dimensions(g)
 length=g['absorber_outer_radius_m']-g['absorber_inner_radius_m']
 cross=(width-2*t)*(height-2*t)  # closed roof and floor
 net=(length-2*t-g['absorber_partition_m'])*cross
 inner=(g['absorber_partition_radius_m']-g['absorber_inner_radius_m']-t-g['absorber_partition_m']/2)*cross
 assert 0<inner<net
 # Accounting comparison only. Keep injection-study charges fixed.
 ref=b['sources']['sizing']
 core=wistr_reactor.CORE['diameter']/2
 outer=g['absorber_outer_radius_m']
 secondary_start=g['absorber_partition_radius_m']+g['absorber_partition_m']/2
 assert secondary_start < outer-t and math.isclose(outer,core)
 reference=ref['secondary_length_m']*ref['width_m']*ref['height_m']
 bridge=dict(study_m3=reference,core_radius_m=core,
             clear_length_m=outer-t-secondary_start,
             within_core_m3=(outer-t-secondary_start)*cross,
             beyond_core_m3=0.0,
             extra_length_m3=(outer-t-secondary_start-ref['secondary_length_m'])*cross,
             section_change_m3=ref['secondary_length_m']*cross-reference,
             difference_m3=net-inner-reference)
 assert math.isclose(bridge['within_core_m3']+bridge['beyond_core_m3'],net-inner)
 assert math.isclose(bridge['extra_length_m3']+bridge['section_change_m3'],bridge['difference_m3'])
 assert math.isclose(reference,a['secondary_volume_m3'])
 assert math.isclose(height,g['active_height_m'])
 assert math.isclose(g['absorber_top_z_m'],g['core_top_z_m'])
 assert math.isclose(g['plenum_floor_z_m']-g['absorber_top_z_m'],wistr_reactor.LAYERS['top_reflector'])
 count=a['assemblies']
 michigan={}
 for typ,vol in [('primary',inner),('secondary',net-inner)]:
  paper=b['sources']['michigan'][typ+'_total_L']
  model=count*vol*1000
  michigan[typ]=dict(study_total_L=paper,study_per_chamber_L=paper/count,
                     model_total_L=model,difference_L=model-paper,difference_pct=100*(model/paper-1))
 # Preserve the injection study charge screen independently of geometric capacity.
 cases=[]
 bottom=g['core_bottom_z_m'];top=g['core_top_z_m']
 for typ in ('primary','secondary'):
  v=a[typ+'_volume_m3'];h=v/area;hp=g['reservoir_bottom_z_m']-bottom;hf=g['reservoir_bottom_z_m']-top
  p0=ps+k*(hp+h);vp=v;gas0=rv-v
  assert gas0>0
  pr=(p0*vp+ps*gas0)/(vp+rv)
  final=pr+k*hf
  va=0.0
  vs=(p0*v+(p0-final)*va)/(final-ps)
  closure=pr+k*hf-(ps*vs+p0*(v+va))/(vs+va)
  assert abs(closure)<1e-7
  cases.append(dict(case='source_charge',chamber=typ,volume_m3=v,upper_gas_height_m=0.0,upper_gas_volume_m3=va,salt_depth_m=h,hp_m=hp,hf_m=hf,pressure_initial_abs_Pa=p0,reservoir_initial_gas_m3=gas0,reservoir_final_abs_Pa=pr,surge_final_abs_Pa=final,pressure_vessel_m3=vp,surge_vessel_m3=vs,gas_vessels_total_m3=vp+vs,module_lower_gross_fraction=(vp+vs)/mv,closure_Pa=closure))
 source_vs=[s['source_pressure_abs_Pa']*v/(s['source_pressure_abs_Pa']/2+k*s['source_floor_above_absorber_m']-ps) for v in (a['primary_volume_m3'],a['secondary_volume_m3'])]
 return dict(michigan_comparison=michigan,clear_height_m=height-2*t,secondary_comparison=bridge,tank_length_m=length,inferred_density_kg_m3=rho,head_gradient_Pa_m=k,reservoir_gross_m3=rv,module_lower_gross_m3=mv,module_box_gross_m3=math.prod(g['module_box_dimensions_m']),absorber_tank_gross_m3=length*width*height,absorber_tank_active_gross_m3=length*width*g['active_height_m'],absorber_tank_net_active_m3=net,primary_active_m3=inner,secondary_active_m3=net-inner,required_primary_secondary_m3=a['primary_volume_m3']+a['secondary_volume_m3'],reservoir_trial_working_m3=rv*s['reservoir_working_fraction_trial'],source_surge_volumes_m3=source_vs,cases=cases)

def main():
 b=tomllib.loads(BASIS.read_text());r=calculate(b);g=b['geometry'];s=b['screen'];a=b['architecture']
 audit_path=ROOT/b['sources']['geometry']['audit']
 audit=json.loads(audit_path.read_text())
 assert audit['sha256']==b['sources']['geometry']['sha256']
 assert audit['scene'].replace('../fastSaltModels/', 'geometry/')==b['sources']['geometry']['scene'].replace('../fastSaltModels/', 'geometry/')
 objs={name:row for name,*row in audit['objects']}
 assert len(objs)==len(audit['objects'])==42
 # Preserve the prior audit for the unchanged reservoirs and modules.
 tanks_path=ROOT/g['tank_audit']
 tanks=json.loads(tanks_path.read_text())
 assert tanks['scene']=='geometry/outputs/absorber-system/WISTR-absorber-system-full.blend'
 receivers={name:row for name,*row in tanks['objects']}
 assert set(receivers)=={f'reactor.absorber_{i}.rectangular_tank' for i in range(1,7)}
 objs.update(receivers)
 width,_=tank_dimensions.dimensions(g)
 def check(name,*expected):
  assert len(objs[name])==5
  for actual,target in zip(objs[name],expected):
   assert abs(actual-target)<1e-5,(name,actual,target)
 for i in range(1,13):
  check(f'equipment.absorber_reservoir_{i}.body',g['reservoir_diameter_m'],g['reservoir_diameter_m'],
        g['reservoir_height_m'],g['reservoir_bottom_z_m'],g['reservoir_top_z_m'])
  check(f'equipment.absorber_module_{i}.salt_vessel_envelope',g['module_tank_diameter_m'],
        g['module_tank_diameter_m'],g['module_tank_height_m'])
  check(f'equipment.absorber_module_{i}.control_enclosure',*g['module_box_dimensions_m'])
 for i in range(1,7):
  check(f'reactor.absorber_{i}.rectangular_tank',r['tank_length_m'],width,
        g['absorber_top_z_m']-g['absorber_bottom_z_m'],g['absorber_bottom_z_m'],g['absorber_top_z_m'])
 assert g['absorber_bottom_z_m']==g['core_bottom_z_m']==g['observed_absorber_bottom_z_m']
 assert math.isclose(g['reservoir_bottom_z_m']+g['reservoir_height_m'],g['reservoir_top_z_m'])
 assert math.isclose(g['core_top_z_m']-g['core_bottom_z_m'],g['active_height_m'])
 assert tanks['partitions_checked']==6 and tanks['through_ports_checked']==24
 assert tanks['reflectors_checked']==12 and tanks['gas_passages_checked']==12
 assert {(o['tank'],o['chamber']) for o in tanks['chambers']}=={(i,k) for i in range(1,7) for k in ('primary','secondary')}
 for cavity in tanks['chambers']:
  assert math.isclose(cavity['volume_L'],1000*r[cavity['chamber']+'_active_m3'],abs_tol=1e-5)
 for side in ('inner','outer'):
  assert math.isclose(tanks[side+'_radius_m'],g['absorber_'+side+'_radius_m'])
 for key in ('radius','thickness'):
  assert tanks['divider_'+key+'_m']==g['absorber_partition'+('_radius' if key=='radius' else '')+'_m']
 assert math.isclose(sum(r[k+'_active_m3'] for k in ('primary','secondary')),r['absorber_tank_net_active_m3'])
 r['active_minus_reference_L']={k:round(1000*(r[k+'_active_m3']-a[k+'_volume_m3']),3) for k in ('primary','secondary')}
 # Independent source Eq 2 closure using published rounded surge sizes, within 100 Pa.
 for v,vs in zip([a['primary_volume_m3'],a['secondary_volume_m3']],[.3196,.3897]):
  err=s['source_pressure_abs_Pa']/2+r['head_gradient_Pa_m']*3-(s['surge_initial_abs_Pa']+s['source_pressure_abs_Pa']*v/vs)
  assert abs(err)<100
 r['sources']={str(p.relative_to(ROOT)):sha(p) for p in [BASIS,audit_path,tanks_path,Path(tank_dimensions.__file__),Path(wistr_reactor.__file__),Path(__file__)]}
 r['source_document_sha256']=b['sources']['document']['sha256'];r['checks']=['Measured elevations and counts agree','Two chamber volumes sum to the net active volume','Source surge volumes reproduced within published rounding','Twelve measured cavities agree with the calculated volumes','Both source-charge balances close']
 r['hurmet_checks']={}
 lines=['---------------','decimalFormat: 1,000,000.','fontSize: 12','pageSize: letter','saveDate: 2027-01-02','---------------','','# Absorber capacity and gas module screen','',"WISTR tank envelope update, 2 January 2027. Each of six stationary absorber tanks has a primary and a secondary chamber. Each chamber has its own salt reservoir inside the hot plenum and its own gas module on the catwalk. The source charges remain 158.9 L and 193.8 L. A is the inner primary chamber and B is the outer secondary chamber.",'',
 '## Reservoir location and connections','',
 f"The twelve reservoirs sit beneath the spider. Each rounded body fits inside a {g['reservoir_diameter_m']*1000:.0f} mm diameter by {g['reservoir_height_m']*1000:.0f} mm cylinder. Its bottom is at Z = {g['reservoir_bottom_z_m']:.2f} m and its top at {g['reservoir_top_z_m']:.2f} m. The bottom is {g['reservoir_bottom_z_m']-g['plenum_floor_z_m']:.2f} m above the hot plenum floor and {g['reservoir_bottom_z_m']-g['core_top_z_m']:.2f} m above the active core.",'',
 'The 50 mm OD salt line stays inside the vessel. It descends outside the tank and turns up into the chamber bottom. The low points intentionally leave space below the active core for residual salt. Two 25 mm OD gas tubes per circuit cross the spider, one from the reservoir and one from the chamber. See P&ID sheets FS-AS-001 and FS-AS-003.', '',
 '### Effect on the gas modules','',
 f"The pressure and surge volumes together exceed the {1000*r['module_lower_gross_m3']:.1f} L gross lower cylinder in both circuits under the assumptions below. The 3D model retains the existing module envelope. Internal packaging remains open.",'',
 '## Geometry and assumptions','',
 'The tank spans the active core from Z = −7.27 to −3.87 m. The top reflector extends to the plenum floor at −3.62 m. The 250 mm above the tank and the outer 300 mm are solid reflector pieces. Both roof and floor reduce the clear height. The single 1 mm partition separates the inner primary and outer secondary chambers.', '',
 'Pressures are absolute. The worksheet treats the reservoir as a bounding cylinder. The rounded ends, wall thickness, fittings, residual salt and thermal expansion reduce the space available. The gas balance retains the original assumptions of equal gas temperatures, zero heel and constant inventory in prefilled salt lines. The 3D route alone does not establish the actual line fill or temperature distribution.','',
 'Density follows from the original report’s Eq. 1. The pressure vessel volume equals the chamber charge. Initial reservoir gas pressure equals the initial surge pressure. Calculated pressures are screening results only.']
 def inp(n,v):lines.extend(['',f'¢` {n} = {v:.12g} `'])
 def out(n,expr,v):lines.extend(['',f'¢%%` {n} = {expr} = 〔{v:.12g}〕 `']);r['hurmet_checks'][n]=v
 for n,v in [('Gravity',s['gravity_m_s2']),('SourcePressure',s['source_pressure_abs_Pa']),('SurgeInitial',s['surge_initial_abs_Pa']),('SourceHead',s['source_head_m']),('PrimaryCharge',a['primary_volume_m3']),('SecondaryCharge',a['secondary_volume_m3']),('ActiveHeight',g['active_height_m']),('TankEnd',g['absorber_outer_radius_m']),('AbsorberTankWidth',width),('AbsorberTankHeight',g['absorber_top_z_m']-g['absorber_bottom_z_m']),('TankWall',g['absorber_wall_m']),('Partition',g['absorber_partition_m']),('TankStart',g['absorber_inner_radius_m']),('DividerRadius',g['absorber_partition_radius_m']),('TankDiameter',g['reservoir_diameter_m']),('TankHeight',g['reservoir_height_m']),('ReservoirBottom',g['reservoir_bottom_z_m']),('CoreBottom',g['core_bottom_z_m']),('CoreTop',g['core_top_z_m']),('AbsorberTankBottom',g['absorber_bottom_z_m']),('AbsorberTankTop',g['absorber_top_z_m'])]:inp(n,v)
 out('Density','(SourcePressure - SurgeInitial) / (Gravity SourceHead)',r['inferred_density_kg_m3'])
 out('Gradient','Density Gravity',r['head_gradient_Pa_m'])
 out('TankArea','π TankDiameter^2 / 4',math.pi*g['reservoir_diameter_m']**2/4)
 out('TankVolume','TankArea TankHeight',r['reservoir_gross_m3'])
 out('TankLitres','1000 TankVolume',1000*r['reservoir_gross_m3'])
 out('AbsorberTankLength','TankEnd - TankStart',r['tank_length_m'])
 out('AbsorberTankGrossL','1000 AbsorberTankLength AbsorberTankWidth AbsorberTankHeight',1000*r['absorber_tank_gross_m3'])
 out('AbsorberTankActiveL','1000 AbsorberTankLength AbsorberTankWidth ActiveHeight',1000*r['absorber_tank_active_gross_m3'])
 out('NetActiveL','1000 (AbsorberTankLength - 2 TankWall - Partition) (AbsorberTankWidth - 2 TankWall) (AbsorberTankHeight - 2 TankWall)',1000*r['absorber_tank_net_active_m3'])
 out('PrimaryActiveL','1000 (DividerRadius - TankStart - TankWall - Partition / 2) (AbsorberTankWidth - 2 TankWall) (AbsorberTankHeight - 2 TankWall)',1000*r['primary_active_m3'])
 out('SecondaryActiveL','NetActiveL - PrimaryActiveL',1000*r['secondary_active_m3'])
 out('ChargeTotalL','1000 (PrimaryCharge + SecondaryCharge)',1000*r['required_primary_secondary_m3'])
 out('ReservoirTrialL','0.8 TankLitres',1000*r['reservoir_trial_working_m3'])
 bridge=r['secondary_comparison']
 ref=b['sources']['sizing']
 lines+=['','### Comparison with Michigan','',
         'W10 Table 33 and W11 Table 1 give totals for six tanks. Differences below are the model volumes minus those totals. The clear volumes exclude piping, fittings and any operating allowance.']
 inp('TankCount',a['assemblies'])
 for name in ('Primary','Secondary'):
  entry=r['michigan_comparison'][name.lower()]
  inp('Michigan'+name,entry['study_total_L'])
  out(name+'TotalL','TankCount '+name+'ActiveL',entry['model_total_L'])
  out(name+'DifferenceL',name+'TotalL - Michigan'+name,entry['difference_L'])
 lines+=['','### Comparison with the earlier injection study','',
         'The Calca notes use a 1 m secondary span. The injection workbook carries the same 193.8 L in Q44. The geometric comparison leaves those source charges unchanged.']
 for name,value in [('StudySpan',ref['secondary_length_m']),('StudyWidth',ref['width_m']),('StudyHeight',ref['height_m'])]:inp(name,value)
 out('StudySecondaryL','1000 StudySpan StudyWidth StudyHeight',1000*bridge['study_m3'])
 out('SecondaryChargeDifferenceL','SecondaryActiveL - StudySecondaryL',1000*bridge['difference_m3'])
 lines+=['','The published tank has a 57.15 mm inside width and two 2 mm walls. The model uses 2 mm end and bottom walls and one 1 mm divider. The divider radius is estimated from W10 Figure 81. The clear height is 3,396 mm. The primary cavity is 0.24 L smaller than the historical charge. The secondary cavity is 3.68 L larger. Geometric capacity and reference charge are separate quantities. These geometric volumes exclude internal fittings. The 80% reservoir allowance is a sensitivity only. TankDiameter and TankHeight describe the reservoir. AbsorberTank dimensions describe the in-core tank.','','## Corrected source balance','','Eq 5 must include the hydrostatic term in its denominator. The following two cells use the original 3 m gap and a full reservoir with zero headspace.']
 for typ,v in zip(['Primary','Secondary'],r['source_surge_volumes_m3']):out('Source'+typ+'SurgeL',f'1000 SourcePressure {typ}Charge / (SourcePressure / 2 + Gradient * 3 - SurgeInitial)',v*1000)
 lines+=['','The result reproduces about 319.6 and 389.7 litres. Eq 14 has a sign inconsistency. Eq 17 gives head = hp + initial salt depth - filled height - reservoir level drop. At equal flow, velocity depends on cross-sectional area.','','## Historical charge screen at current reservoir elevations','','For each circuit, p0 is the static pressure needed to hold its chamber empty. On switching, the pressure vessel mixes with the reservoir headspace. Final reservoir pressure is (p0 Vp + ps0 Vg0)/(Vp + Vg0 + charge). With retained chamber gas volume Va, the required surge volume is [p0 charge + (p0 - final gas pressure) Va] / (final gas pressure - initial surge pressure). This follows from final hydrostatic balance and conservation of gas. The equilibrium calculation does not address carryover. Both D-071 service isolation valves are closed for this balance. It excludes shared headers and module-side dead legs.']
 for c in r['cases']:
  pref='Active'+c['chamber'].title(); src=c['chamber'].title()+'Charge'
  lines+=['',f"### {c['case'].replace('_',' ').title()} {c['chamber']}"]
  out(pref+'Volume',src,c['volume_m3'])
  out(pref+'GasVolume','0',c['upper_gas_volume_m3'])
  out(pref+'Depth',pref+'Volume / TankArea',c['salt_depth_m'])
  out(pref+'Hp','ReservoirBottom - CoreBottom',c['hp_m'])
  out(pref+'Hf','ReservoirBottom - CoreTop',c['hf_m'])
  out(pref+'P0',f'SurgeInitial + Gradient ({pref}Hp + {pref}Depth)',c['pressure_initial_abs_Pa'])
  out(pref+'Final',f'({pref}P0 {pref}Volume + SurgeInitial (TankVolume - {pref}Volume)) / ({pref}Volume + TankVolume)',c['reservoir_final_abs_Pa'])
  out(pref+'Surge',f'({pref}P0 {pref}Volume + ({pref}P0 - {pref}Final - Gradient {pref}Hf) {pref}GasVolume) / ({pref}Final + Gradient {pref}Hf - SurgeInitial)',c['surge_vessel_m3'])
  out(pref+'PressureL',f'1000 {pref}Volume',1000*c['pressure_vessel_m3'])
  out(pref+'SurgeL',f'1000 {pref}Surge',1000*c['surge_vessel_m3'])
  out(pref+'TotalL',f'1000 ({pref}Volume + {pref}Surge)',1000*c['gas_vessels_total_m3'])
  out(pref+'P0kPa',f'{pref}P0 / 1000',c['pressure_initial_abs_Pa']/1000)
 primary,secondary=r['cases']
 lines+=['','## Interpretation','',
  f"The cylinder enclosing each reservoir has a volume of {1000*r['reservoir_gross_m3']:.1f} L. At the trial allowance of 80%, {1000*r['reservoir_trial_working_m3']:.1f} L exceeds either individual source charge. Each charge has its own reservoir. Actual usable volume remains to be measured.",'',
  f"The original charges give combined ideal gas volumes of {1000*primary['gas_vessels_total_m3']:.0f} L for the primary and {1000*secondary['gas_vessels_total_m3']:.0f} L for the secondary. Both exceed the lower cylinder envelope. The model has no separate upper gas compartment.",'',
  'The original report gives 18.2 s and 22.2 s for its earlier configuration. There is no new injection-time prediction. The drawn tubes establish endpoints only. Hydraulic length, gas restrictions, line inventory and gas temperatures still require review.', '',
  '## Sources and reproduction','',
  'The engineering basis preserves the original AbsorberSaltInjectionTime.docx hash. The in-core tanks use W11 Table 1 and absorber-tanks-audit.json. The earlier absorber-plenum-audit.json supplies the unchanged reservoir and module measurements. D-078 records the relocation. The earlier absorber-geometry-audit.json records the original installation.', '',
  'General gas-law reference: [DOE Fundamentals Handbook, Thermodynamics volume 1](https://www.energy.gov/documents/doe-hdbk-1012-92vol1). Absolute pressures and temperatures are required. This does not validate the source isothermal assumption.','','Run `absorber_capacity.py` and then `check_absorber_capacity.cjs` with `HURMET_ENGINE` and `TEMML_ENGINE` set to the pinned project bundles. Python independently checks measured elevations, counts, original source rounding and final balance closure; Hurmet checks evaluation, reopening and parameter sensitivity. Generated HTML remains ignored.']
 # Preserve the team's manually maintained record when regenerating the sheet.
 worksheet=HERE/'Absorber capacity and gas modules - Hurmet.md'
 team_heading='## Michigan team input and results record'
 sources_heading='## Sources and reproduction'
 if worksheet.exists():
  previous=worksheet.read_text()
  if team_heading in previous:
   start=previous.index(team_heading)
   end=previous.index(sources_heading,start)
   lines.insert(lines.index(sources_heading),previous[start:end].rstrip()+'\n')
   # Hurmet saves the image definition after the Sources section.
   if '![1][]' in previous[start:end]:
    lines.extend(['','[1]: assets/absorber-injection-original-dimensioned.png','{.inline}'])
 write_worksheet(worksheet, '\n'.join(lines)+'\n')
 (HERE/'absorber-capacity-results.json').write_text(json.dumps(r,indent=2)+'\n')
 print(json.dumps({k:v for k,v in r.items() if k not in ('hurmet_checks','sources')},indent=2))
if __name__=='__main__':main()
