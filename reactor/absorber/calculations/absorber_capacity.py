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
BASIS=ROOT/'reactor/absorber/parameters.toml'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def calculate(b):
 g=b['geometry'];s=b['screen'];a=b['architecture'];grav=s['gravity_m_s2'];ps=s['surge_initial_abs_Pa']
 rho=(s['source_pressure_abs_Pa']-ps)/(grav*s['source_head_m']);k=rho*grav
 area=math.pi*g['reservoir_diameter_m']**2/4; rv=area*g['reservoir_height_m']
 mv=math.pi*g['module_tank_diameter_m']**2/4*g['module_tank_height_m']
 height=g['absorber_top_z_m']-g['absorber_bottom_z_m'];t=s['absorber_tank_wall_trial_m']
 net=(g['absorber_radial_length_m']-3*t)*(g['absorber_width_m']-2*t)*g['active_height_m']
 cases=[]
 for label,gas_height in [('active_band',0.0),('upper_gas_space',g['absorber_top_z_m']-g['core_top_z_m'])]:
  bottom=g['core_bottom_z_m'];top=g['core_top_z_m'];scale=1.0
  for typ,v0 in [('primary',a['primary_volume_m3']),('secondary',a['secondary_volume_m3'])]:
   v=v0*scale;h=v/area;hp=g['reservoir_bottom_z_m']-bottom;hf=g['reservoir_bottom_z_m']-top
   p0=ps+k*(hp+h);vp=v;gas0=rv-v
   assert gas0>0
   pr=(p0*vp+ps*gas0)/(vp+rv)
   final=pr+k*hf
   va=v/g['active_height_m']*gas_height
   vs=(p0*v+(p0-final)*va)/(final-ps)
   closure=pr+k*hf-(ps*vs+p0*(v+va))/(vs+va)
   assert abs(closure)<1e-7
   cases.append(dict(case=label,chamber=typ,volume_m3=v,upper_gas_height_m=gas_height,upper_gas_volume_m3=va,salt_depth_m=h,hp_m=hp,hf_m=hf,pressure_initial_abs_Pa=p0,reservoir_initial_gas_m3=gas0,reservoir_final_abs_Pa=pr,surge_final_abs_Pa=final,pressure_vessel_m3=vp,surge_vessel_m3=vs,gas_vessels_total_m3=vp+vs,module_lower_gross_fraction=(vp+vs)/mv,closure_Pa=closure))
 source_vs=[s['source_pressure_abs_Pa']*v/(s['source_pressure_abs_Pa']/2+k*s['source_floor_above_absorber_m']-ps) for v in (a['primary_volume_m3'],a['secondary_volume_m3'])]
 return dict(inferred_density_kg_m3=rho,head_gradient_Pa_m=k,reservoir_gross_m3=rv,module_lower_gross_m3=mv,module_box_gross_m3=math.prod(g['module_box_dimensions_m']),absorber_tank_gross_m3=g['absorber_radial_length_m']*g['absorber_width_m']*height,absorber_tank_active_gross_m3=g['absorber_radial_length_m']*g['absorber_width_m']*g['active_height_m'],absorber_tank_trial_net_active_m3=net,required_primary_secondary_m3=a['primary_volume_m3']+a['secondary_volume_m3'],reservoir_trial_working_m3=rv*s['reservoir_working_fraction_trial'],source_surge_volumes_m3=source_vs,cases=cases)

def main():
 b=tomllib.loads(BASIS.read_text());r=calculate(b);g=b['geometry'];s=b['screen'];a=b['architecture']
 audit_path=ROOT/b['sources']['geometry']['audit']
 audit=json.loads(audit_path.read_text())
 assert audit['sha256']==b['sources']['geometry']['sha256']
 assert audit['scene'].replace('../fastSaltModels/', 'geometry/')==b['sources']['geometry']['scene'].replace('../fastSaltModels/', 'geometry/')
 objs={name:row for name,*row in audit['objects']}
 assert len(objs)==len(audit['objects'])==42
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
  check(f'reactor.absorber_{i}.rectangular_tank',g['absorber_radial_length_m'],g['absorber_width_m'],
        g['absorber_top_z_m']-g['absorber_bottom_z_m'],g['absorber_bottom_z_m'],g['absorber_top_z_m'])
 assert g['absorber_bottom_z_m']==g['core_bottom_z_m']==g['observed_absorber_bottom_z_m']
 assert math.isclose(g['reservoir_bottom_z_m']+g['reservoir_height_m'],g['reservoir_top_z_m'])
 assert math.isclose(g['core_top_z_m']-g['core_bottom_z_m'],g['active_height_m'])
 assert r['absorber_tank_trial_net_active_m3']>r['required_primary_secondary_m3']
 # Independent source Eq 2 closure using published rounded surge sizes, within 100 Pa.
 for v,vs in zip([a['primary_volume_m3'],a['secondary_volume_m3']],[.3196,.3897]):
  err=s['source_pressure_abs_Pa']/2+r['head_gradient_Pa_m']*3-(s['surge_initial_abs_Pa']+s['source_pressure_abs_Pa']*v/vs)
  assert abs(err)<100
 r['sources']={str(p.relative_to(ROOT)):sha(p) for p in [BASIS,audit_path,Path(__file__)]}
 r['source_document_sha256']=b['sources']['document']['sha256'];r['checks']=['Measured elevations and counts agree','Current 3 mm wall capacity sensitivity exceeds source charge','Source surge volumes reproduced within published rounding','All four final gas/hydrostatic balances close']
 r['hurmet_checks']={}
 lines=['---------------','decimalFormat: 1,000,000.','fontSize: 12','pageSize: letter','saveDate: 2026-12-26','---------------','','# Absorber capacity and gas module screen','',"Revision B, 26 December 2026. Each of six stationary absorber tanks has a primary and a secondary chamber. Each chamber has its own salt reservoir inside the hot plenum and its own gas module on the catwalk. The source charges remain 158.9 L and 193.8 L. The mapping of primary and secondary to the inner and outer connections is open.",'',
 '## Reservoir location and connections','',
 f"The twelve reservoirs sit beneath the spider. Each rounded body fits inside a {g['reservoir_diameter_m']*1000:.0f} mm diameter by {g['reservoir_height_m']*1000:.0f} mm cylinder. Its bottom is at Z = {g['reservoir_bottom_z_m']:.2f} m and its top at {g['reservoir_top_z_m']:.2f} m. The bottom is {g['reservoir_bottom_z_m']-g['absorber_top_z_m']:.2f} m above the hot plenum floor and {g['reservoir_bottom_z_m']-g['core_top_z_m']:.2f} m above the active core.",'',
 'The 50 mm OD salt line stays inside the vessel. It descends outside the tank and turns up into the chamber bottom. The low points intentionally leave space below the active core for residual salt. Two 25 mm OD gas tubes per circuit cross the spider, one from the reservoir and one from the chamber. See P&ID sheets FS-AS-001 and FS-AS-003.', '',
 '### Effect on the gas modules','',
 f"The pressure and surge volumes together exceed the {1000*r['module_lower_gross_m3']:.1f} L gross lower cylinder in both circuits under the assumptions below. The 3D model retains the existing module envelope. Internal packaging remains open.",'',
 '## Geometry and assumptions','',
 'The active core spans Z = -7.27 to -3.87 m. The absorber tank starts at the active core bottom and ends at the plenum floor, Z = -3.62 m. Both cases exclude the bottom reflector. The upper gas case counts the 0.25 m above the active core as gas space. The internal partition remains undefined.', '',
 'Pressures are absolute. The worksheet treats the reservoir as a bounding cylinder. The rounded ends, wall thickness, fittings, residual salt and thermal expansion reduce the space available. The gas balance retains the original assumptions of equal gas temperatures, zero heel and constant inventory in prefilled salt lines. The 3D route alone does not establish the actual line fill or temperature distribution.','',
 'Density follows from the original report’s Eq. 1. The pressure vessel volume equals the chamber charge. Initial reservoir gas pressure equals the initial surge pressure. Calculated pressures are screening results only.']
 def inp(n,v):lines.extend(['',f'¢` {n} = {v:.12g} `'])
 def out(n,expr,v):lines.extend(['',f'¢%%` {n} = {expr} = 〔{v:.12g}〕 `']);r['hurmet_checks'][n]=v
 for n,v in [('Gravity',s['gravity_m_s2']),('SourcePressure',s['source_pressure_abs_Pa']),('SurgeInitial',s['surge_initial_abs_Pa']),('SourceHead',s['source_head_m']),('PrimaryCharge',a['primary_volume_m3']),('SecondaryCharge',a['secondary_volume_m3']),('ActiveHeight',g['active_height_m']),('AbsorberTankLength',g['absorber_radial_length_m']),('AbsorberTankWidth',g['absorber_width_m']),('AbsorberTankHeight',g['absorber_top_z_m']-g['absorber_bottom_z_m']),('WallTrial',s['absorber_tank_wall_trial_m']),('TankDiameter',g['reservoir_diameter_m']),('TankHeight',g['reservoir_height_m']),('ReservoirBottom',g['reservoir_bottom_z_m']),('CoreBottom',g['core_bottom_z_m']),('CoreTop',g['core_top_z_m']),('AbsorberTankBottom',g['absorber_bottom_z_m']),('AbsorberTankTop',g['absorber_top_z_m']),('UpperGasHeight',g['absorber_top_z_m']-g['core_top_z_m'])]:inp(n,v)
 out('Density','(SourcePressure - SurgeInitial) / (Gravity SourceHead)',r['inferred_density_kg_m3'])
 out('Gradient','Density Gravity',r['head_gradient_Pa_m'])
 out('TankArea','π TankDiameter^2 / 4',math.pi*g['reservoir_diameter_m']**2/4)
 out('TankVolume','TankArea TankHeight',r['reservoir_gross_m3'])
 out('TankLitres','1000 TankVolume',1000*r['reservoir_gross_m3'])
 out('AbsorberTankGrossL','1000 AbsorberTankLength AbsorberTankWidth AbsorberTankHeight',1000*r['absorber_tank_gross_m3'])
 out('AbsorberTankActiveL','1000 AbsorberTankLength AbsorberTankWidth ActiveHeight',1000*r['absorber_tank_active_gross_m3'])
 out('TrialNetL','1000 (AbsorberTankLength - 3 WallTrial) (AbsorberTankWidth - 2 WallTrial) ActiveHeight',1000*r['absorber_tank_trial_net_active_m3'])
 out('ChargeTotalL','1000 (PrimaryCharge + SecondaryCharge)',1000*r['required_primary_secondary_m3'])
 out('ReservoirTrialL','0.8 TankLitres',1000*r['reservoir_trial_working_m3'])
 lines+=['','The 3 mm wall/partition trial and 80% reservoir allowance are capacity sensitivities only. No metal thickness, usable fill fraction or chamber division is adopted. TankDiameter and TankHeight describe the reservoir. AbsorberTank dimensions describe the in-core tank.','','## Corrected source balance','','Eq 5 must include the hydrostatic term in its denominator. The following two cells use the original 3 m gap and a full reservoir with zero headspace.']
 for typ,v in zip(['Primary','Secondary'],r['source_surge_volumes_m3']):out('Source'+typ+'SurgeL',f'1000 SourcePressure {typ}Charge / (SourcePressure / 2 + Gradient * 3 - SurgeInitial)',v*1000)
 lines+=['','The result reproduces about 319.6 and 389.7 litres. Eq 14 has a sign inconsistency. Eq 17 gives head = hp + initial salt depth - filled height - reservoir level drop. At equal flow, velocity depends on cross-sectional area.','','## Current reservoir and elevation screen','','For each circuit, p0 is the static pressure needed to hold its chamber empty. On switching, the pressure vessel mixes with the reservoir headspace. Final reservoir pressure is (p0 Vp + ps0 Vg0)/(Vp + Vg0 + charge). With retained chamber gas volume Va, the required surge volume is [p0 charge + (p0 - final gas pressure) Va] / (final gas pressure - initial surge pressure). This follows from final hydrostatic balance and conservation of gas. The equilibrium calculation does not address carryover. Both D-071 service isolation valves are closed for this balance. It excludes shared headers and module-side dead legs.']
 for c in r['cases']:
  pref=('Active' if c['case']=='active_band' else 'Upper')+c['chamber'].title(); src=c['chamber'].title()+'Charge';full=c['case']!='active_band'
  lines+=['',f"### {c['case'].replace('_',' ').title()} {c['chamber']}"]
  out(pref+'Volume',src,c['volume_m3'])
  out(pref+'GasVolume',f'{pref}Volume / ActiveHeight * UpperGasHeight' if full else '0',c['upper_gas_volume_m3'])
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
 primary,secondary,upper_a,upper_b=r['cases']
 lines+=['','## Interpretation','',
  f"The cylinder enclosing each reservoir has a volume of {1000*r['reservoir_gross_m3']:.1f} L. At the trial allowance of 80%, {1000*r['reservoir_trial_working_m3']:.1f} L exceeds either individual source charge. Each charge has its own reservoir. Actual usable volume remains to be measured.",'',
  f"With the active band alone, the combined ideal gas volumes are {1000*primary['gas_vessels_total_m3']:.0f} L for the primary and {1000*secondary['gas_vessels_total_m3']:.0f} L for the secondary. Including the upper gas space gives {1000*upper_a['gas_vessels_total_m3']:.0f} L and {1000*upper_b['gas_vessels_total_m3']:.0f} L respectively. The upper enclosure offers {1000*r['module_box_gross_m3']:.1f} L of gross space before equipment. The lower cylinder alone falls short in all four cases.",'',
  'The original report gives 18.2 s and 22.2 s for its earlier configuration. There is no new injection-time prediction. The drawn tubes establish endpoints only. Hydraulic length, gas restrictions, line inventory and gas temperatures still require review.', '',
  '## Sources and reproduction','',
  'The engineering basis preserves the original AbsorberSaltInjectionTime.docx hash. The Blender measurements come from absorber-plenum-audit.json, scene 04 of WISTR-bottom-feed.blend, fastSaltModels revision b5812b2. D-078 records the relocation. The earlier absorber-geometry-audit.json records the original installation.', '',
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
