"""Rebuild all seven provisional pump sheets, including the hydraulic duty."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
CIRC = load_circulation()

import json
import math
from math import pi, sqrt
import argparse
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'outputs' / 'modular-pump'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--refresh', action='store_true', help='replace all seven versioned worksheets')
options = parser.parse_args()
if not __debug__:
    sys.exit('Assertions must be enabled')
subprocess.run([sys.executable, '-B', str(HERE/'study.py')], check=True)
import support as s  # runs the two archived pedestal studies into OUT

data = json.loads((OUT/'results.json').read_text())
case = data['cases']['Nominal']
Q, head = data['volume_m3s'], case['head']
pressure, rho, g = case['mean'], CIRC.density(CIRC.cold), CIRC.gravity
power = sum(x['shaft'] for x in case['loops'].values()) / 3
assert math.isclose(power, pressure*Q/CIRC.pump_efficiency)
assert math.isclose(head*rho*g, pressure*1000)
assert abs(case['total']-3117.70677) < .001
assert abs(s.results['96 added fins'][5]-66.12556) < .001
assert abs(s.results['96 fins, all adverse changes'][5]-97.95064) < .001

suffix = ' - Hurmet.md'
files = [(OUT/('Modular coolant pumps'+suffix), HERE.parent/('Modular coolant pumps'+suffix))]
links = []
header = (OUT/'source.txt').read_text().split('# Coolant pump duty')[0]


class Sheet:
    def __init__(self, key, title):
        self.key, self.title = key, title
        self.lines = [header+'# '+title, '=format = "h3"']
        self.refs = {}

    def text(self, line):
        self.lines.append(line)

    def val(self, name, x, unit=''):
        self.text(f'={name} = {x:.14g} {unit}'.rstrip())

    def eq(self, name, expr, unit, reference):
        self.text(f'>{name} = {expr} = %% {unit}'.rstrip())
        assert name not in self.refs
        self.refs[name] = float(reference)

    def save(self):
        self.text('See modular-pump/README.md for sources, assumptions and checks. Run design.py to update linked inputs and Python results.')
        folder = OUT/self.key
        folder.mkdir(exist_ok=True)
        filename = self.title+suffix
        (folder/'source.txt').write_text('\n\n'.join(self.lines)+'\n')
        (folder/'refs.json').write_text(json.dumps(self.refs, indent=2, allow_nan=False)+'\n')
        subprocess.run(['node', str(HERE/'check.cjs'), filename, '../index.html'], cwd=folder, check=True)
        files.append((folder/filename, HERE/filename))
        links.append(f'<a href="{self.key}/worksheet.html">{self.title}</a>')


def impellers():
    w = Sheet('impellers', 'Coolant pump impellers')
    v, e = w.val, w.eq
    w.text('Preliminary similarity comparison at mean modular duty. The mixed-flow reference is the one cited in the Blender model. The axial reference is a new comparison. Each candidate scales its own reference geometry at equal dimensionless flow and head coefficients.')
    v('VolumeRate', Q, 'm3/s')
    v('Head', head, 'm')
    v('ShaftPower', power, 'kW')
    for tag, q, h, d, source in [
        ('Mixed', .54, 17, 420, 'Energies 10, 191 (2017), Table 1. The published 1,944 m³/h equals 540 L/s.'),
        ('Axial', .36, 6, 300, 'Processes 12, 2369 (2024), design parameters.')]:
        w.text('## '+tag+' flow')
        w.text(source)
        v('Flow'+tag, q*1000, 'L/s')
        v('Head'+tag, h, 'm')
        v('Speed'+tag, 1450, 'rpm')
        v('Diameter'+tag, d, 'mm')
        u = sqrt(head/h)
        size = sqrt(Q/q/u)
        rpm = 1450*u/size
        e('TipRatio'+tag, f'sqrt(Head / Head{tag})', '', u)
        e('Scale'+tag, f'sqrt(VolumeRate / Flow{tag} / TipRatio{tag})', '', size)
        e('Exit'+tag, f'Diameter{tag} * Scale{tag}', 'mm', d*size)
        e('Running'+tag, f'Speed{tag} * TipRatio{tag} / Scale{tag}', 'rpm', rpm)
        e('Torque'+tag, f'ShaftPower / Running{tag}', 'kN.m', power*30/(pi*rpm))
        if tag == 'Mixed':
            v('EyeReference', 278, 'mm')
            e('Eye', 'EyeReference * ScaleMixed', 'mm', 278*size)
        assert math.isclose(q*(rpm/1450)*size**3, Q)
        assert math.isclose(h*((rpm/1450)*size)**2, head)
    w.text(f'The layout uses a 1,175 mm mixed-flow exit, 778 mm eye and {CIRC.speed_rpm:g} rpm. Hurmet treats rpm as angular speed. Both torque estimates use the same assumed efficiency. Actual performance, suction margin and rotor loads require pump curves.')
    w.text('## Flow through a stopped pump')
    w.text(f'Illustrate the earlier circulation study coefficients at an assumed tenth of running flow. Both use the {CIRC.main:g} m line bore. Neither value belongs to a particular rotor. A locked rotor and a freely turning rotor need separate loss data.')
    v('FlowFraction', .1)
    v('Bore', CIRC.main*1000, 'mm')
    v('Density', rho, 'kg/m3')
    speed = .1*Q/(pi*CIRC.main**2/4)
    e('Velocity', '4 * VolumeRate * FlowFraction / (pi * Bore^2)', 'm/s', speed)
    for key, k in [('Reference', 5), ('Higher', 100)]:
        v(key+'K', k)
        e(key+'Loss', key+'K * Density * Velocity^2 / 2', 'kPa', k*rho*speed**2/2000)
    w.save()


def shaft():
    w = Sheet('shaft', 'Coolant pump shaft')
    v, e = w.val, w.eq
    w.text('Reconstructed static comparison of the original solid section and the hollow Blender shaft. The trial 50 kN transverse force at the discharge datum uses the scale of the support study. It is independent of the bearing friction inputs. Actual impeller force and its center are unknown.')
    v('ShaftPower', power, 'kW')
    v('Speed', CIRC.speed_rpm, 'rpm')
    v('Outside', CIRC.shaft_od_mm, 'mm')
    v('Bore', CIRC.shaft_id_mm, 'mm')
    v('Overhang', 1.2, 'm')
    v('Span', .60, 'm')
    v('SideForce', 50, 'kN')
    v('Modulus', 175, 'GPa')
    torque = power*1000*30/(CIRC.speed_rpm*pi)
    moment = 50000*1.2
    solid = pi*(2*CIRC.shaft_ro)**4/64
    inertia = solid*(1-(CIRC.shaft_ri/CIRC.shaft_ro)**4)
    e('Torque', 'ShaftPower / Speed', 'kN.m', torque/1000)
    e('Moment', 'SideForce * Overhang', 'kN.m', moment/1000)
    e('SolidInertia', 'pi * Outside^4 / 64', 'cm4', solid*1e8)
    e('Inertia', 'pi * (Outside^4 - Bore^4) / 64', 'cm4', inertia*1e8)
    e('StiffnessRatio', 'Inertia / SolidInertia', '', inertia/solid)
    e('MassRatio', '1 - (Bore / Outside)^2', '', .64)
    w.text('## Static bending at the lower bearing')
    w.text('The fixed cantilever ignores rotation at the lower bearing. The two-support model allows rotation and holds both bearing centers laterally fixed. The upper reaction opposes the lower reaction. Values below give magnitudes.')
    e('UpperForce', 'Moment / Span', 'kN', 100)
    e('LowerForce', 'SideForce + UpperForce', 'kN', 150)
    fixed = 50000*1.2**3/(3*175e9*inertia)*1000
    e('FixedTip', 'SideForce * Overhang^3 / (3 * Modulus * Inertia)', 'mm', fixed)
    e('HollowTip', 'FixedTip * (1 + Span / Overhang)', 'mm', fixed*1.5)
    e('SolidTip', 'HollowTip * StiffnessRatio', 'mm', fixed*1.5*inertia/solid)
    normal = moment*CIRC.shaft_ro/inertia/1e6
    shear = torque*CIRC.shaft_ro/(2*inertia)/1e6
    e('Bending', 'Moment * Outside / (2 * Inertia)', 'MPa', normal)
    e('Torsion', 'Torque * Outside / (4 * Inertia)', 'MPa', shear)
    e('Equivalent', 'sqrt(Bending^2 + 3 * Torsion^2)', 'MPa', math.hypot(normal, sqrt(3)*shear))
    w.text('Uniform beam with an assumed elastic modulus. No axial load, bearing compliance, stress concentrations, thermal bow, fatigue or critical-speed assessment. The calculated tip motion is at the load point, not the seal.')
    w.save()
def gas():
    w = Sheet('gas', 'Coolant pump gas cushion')
    v, e = w.val, w.eq
    w.text('Static sensitivity for each graphite seal. Reconstructed from the pump model, with elevations relative to the discharge axis. The narrow annulus ends at the supply chamber, below the 938 mm supply axis and 962 mm bushing face. The whole straight interval is a geometric ceiling on travel.')
    v('Bottom', 146, 'mm')
    v('Top', 909, 'mm')
    v('Shaft', CIRC.shaft_od_mm, 'mm')
    v('Passage', 280, 'mm')
    v('Density', rho, 'kg/m3')
    v('Gravity', g, 'm/s2')
    gradient = rho*g/1000
    e('Travel', 'Top - Bottom', 'mm', 763)
    e('SweptVolume', 'pi * (Passage^2 - Shaft^2) * Travel / 4', 'L', pi/4*(.28**2-(2*CIRC.shaft_ro)**2)*763)
    e('Gradient', 'Density * Gravity', 'kPa/m', gradient)
    e('FullSpan', 'Gradient * Travel', 'kPa', .763*gradient)
    e('HalfSpan', 'FullSpan / 2', 'kPa', .763*gradient/2)
    w.text('## Fixed gas pressure during a change in duty')
    w.text('Assume the upper generator gas pressure stays fixed. Start with a centered surface. Use a rounded 70 kPa loss to suction and vary the unknown fraction of running pump differential seen at the cavity. Positive liquid pressure change raises the interface. All pressures here are differences.')
    v('PumpRise', pressure, 'kPa')
    v('SuctionLoss', 70, 'kPa')
    e('BalanceFraction', 'SuctionLoss / PumpRise', '', 70/pressure)
    for name, f in [('Quarter', .25), ('Thirty', .3), ('Third', 1/3),
                    ('Forty', .4), ('Half', .5), ('Full', 1)]:
        v('Fraction'+name, f)
        dp = f*pressure-70
        e('Change'+name, f'Fraction{name} * PumpRise - SuctionLoss', 'kPa', dp)
        e('Shift'+name, f'Change{name} / Gradient', 'm', dp/gradient)
    w.text('A shift outside ±0.382 m means the static balance would leave the narrow passage. The predicted shift then ceases to describe a physical level. Gas compressibility, vortex formation, leakage and response of the regulator are outside this calculation.')
    w.text('Sheet 6 shows PDCV-604A/B/C on the nitrogen branches below the graphite bushings. The leakage returns G-404A/B/C start above them. The liquid reference, pressure setting and response during starts and stops remain open.')
    w.save()


def cooling():
    w = Sheet('cooling', 'Coolant pump bearing cooling')
    v, e = w.val, w.eq
    a = s.solve(flow=1.5, base=1/sum(s.nom), speed=30., lift=s.length, extra=96)
    assert math.isclose(a['heat_kW'], s.results['96 added fins'][4])
    w.text(f'One pump with a 962 mm shell, 12 ribs, 96 added fins and a {CIRC.spacer_height_mm:g} mm spacer stack. The 40 °C inlet, exterior shroud and separate air passages through both seats are assumptions. The Blender model includes fins and spacers but omits the shroud and seat air paths. The temperature comparison is at the outer-ring interface.')
    w.text('## Heat entering the pedestal')
    v('HotEnd', 537, '°C')
    v('ShaftOD', CIRC.shaft_od_mm, 'mm')
    v('ShaftID', CIRC.shaft_id_mm, 'mm')
    v('Path', .30, 'm')
    v('Metal', 20, 'W/m/K')
    v('Speed', CIRC.speed_rpm, 'rpm')
    v('LowerLoad', 50, 'kN')
    v('UpperLoad', 100, 'kN')
    v('LowerFriction', .001)
    v('UpperFriction', .002)
    w.text('The Python heat balance supplies both seat temperatures and the cool face of the break. The break resistance comes from the pedestal worksheet. Changing the airflow, loads or resistances requires solving the temperatures again.')
    v('LowerSeat', a['low'], '°C')
    v('UpperSeat', a['high'], '°C')
    v('CoolFace', s.results['96 added fins'][3], '°C')
    v('Resistance', 1/sum(s.nom), 'K/W')
    e('FootHeat', '(HotEnd - CoolFace) / Resistance', 'kW', a['foot_kW'])
    e('ShaftArea', 'pi * (ShaftOD^2 - ShaftID^2) / 4', 'cm2', pi*(CIRC.shaft_ro**2-CIRC.shaft_ri**2)*1e4)
    e('ShaftHeat', 'Metal * ShaftArea * (HotEnd - LowerSeat) / Path', 'kW', a['shaft_kW'])
    for tag, force in [('Lower', 50), ('Upper', 200)]:
        e(tag+'Loss', f'{tag}Friction * {tag}Load * ShaftOD * Speed / 2', 'W', force*CIRC.shaft_ro*CIRC.speed_rpm*pi/30)
    e('Heat', 'FootHeat + ShaftHeat + LowerLoss + UpperLoss', 'kW', a['heat_kW'])
    w.text('## Motor losses are separate')
    w.text('The motor efficiency comes from the duty worksheet. Motor loss is excluded from the pedestal balance. No motor ventilation or heat split is specified.')
    v('ShaftPower', power, 'kW')
    v('MotorEfficiency', CIRC.motor_efficiency)
    e('MotorLoss', 'ShaftPower * (1 / MotorEfficiency - 1)', 'kW', case['total']/3-power)
    w.text('## Parallel air paths')
    w.text('The exterior and seat pressure losses are from cooling.py. Use the higher pressure drop across all three branches with ideal balancing and 60% total blower efficiency. Motor cooling and external duct losses are excluded.')
    v('Exterior', 1.5, 'm3/s')
    v('HolesPerSeat', 80)
    v('Hole', 16, 'mm')
    v('AirSpeed', 30, 'm/s')
    v('ExteriorDrop', a['dp']/1000, 'kPa')
    v('SeatDrop', a['loss']/1000, 'kPa')
    v('Efficiency', .6)
    e('SeatFlow', 'HolesPerSeat * pi * Hole^2 * AirSpeed / 4', 'm3/s', a['aux'])
    e('AirFlow', 'Exterior + 2 * SeatFlow', 'm3/s', 1.5+2*a['aux'])
    e('Blower', 'AirFlow * max(ExteriorDrop, SeatDrop) / Efficiency', 'kW', a['kWe'])
    w.text('## Temperature sensitivity from the Python model')
    w.text('The combined case uses higher conduction, 50 °C air, 30% weaker convection, twice the friction heat and 500 W extra at the lower seat. The 80 °C comparison is provisional. Negative differences indicate an exceedance.')
    v('Target', 80, '°C')
    v('AdverseLower', s.results['96 fins, all adverse changes'][5], '°C')
    v('AdverseUpper', s.results['96 fins, all adverse changes'][6], '°C')
    e('NominalMargin', 'Target - LowerSeat', 'K', 80-a['low'])
    e('AdverseMargin', 'Target - AdverseLower', 'K', 80-s.results['96 fins, all adverse changes'][5])
    w.text('For comparison, the original 1,072 mm shell used 12 ribs and no added fins. The following Python results give the resistance needed for the same 80 °C comparison at fixed seat elevations with 12 ribs and both seat air paths.')
    v('OriginalRequired', s.original_threshold, 'K/W')
    v('RaisedRequired', s.raised_threshold, 'K/W')
    w.save()


def pedestal():
    w = Sheet('pedestal', 'Coolant pump pedestal')
    v, e = w.val, w.eq
    w.text('Provisional thermal break and static load cases per pump. Sixteen zirconia spacers carry the raised foot. Studs and hollow guides conduct in parallel. No credit is taken for contact resistance. Insulating fill carries no load.')
    v('Count', CIRC.spacer_count)
    v('Height', CIRC.spacer_height_mm, 'mm')
    v('PadOD', CIRC.spacer_od_mm, 'mm')
    v('PadID', CIRC.spacer_id_mm, 'mm')
    v('Stud', CIRC.stud_mm, 'mm')
    v('Width', 60, 'mm')
    v('Depth', 120, 'mm')
    v('Wall', 12, 'mm')
    v('OuterRadius', 570, 'mm')
    v('InnerRadius', 266, 'mm')
    v('Ceramic', 2.7, 'W/m/K')
    v('Alloy', 17, 'W/m/K')
    v('Fill', .040, 'W/m/K')
    v('Bypass', 1, 'W/K')
    e('PadArea', 'pi * (PadOD^2 - PadID^2) / 4', 'mm2', s.pad*1e6)
    e('StudArea', 'pi * Stud^2 / 4', 'mm2', s.stud*1e6)
    e('KeyArea', 'Width * Depth - (Width - 2 * Wall) * (Depth - 2 * Wall)', 'mm2', s.key*1e6)
    e('RingArea', 'pi * (OuterRadius^2 - InnerRadius^2)', 'm2', s.ann)
    e('FreeArea', 'RingArea - Count * (PadArea + StudArea) - 4 * KeyArea', 'm2', s.ann-s.n*(s.pad+s.stud)-4*s.key)
    for i, (name, term) in enumerate([('Pads', 'Ceramic * Count * PadArea'),
                                      ('Studs', 'Alloy * Count * StudArea'),
                                      ('Guides', 'Alloy * 4 * KeyArea'),
                                      ('Packing', 'Fill * FreeArea')]):
        e(name, term+' / Height', 'W/K', s.nom[i])
    e('Resistance', '1 / (Pads + Studs + Guides + Packing + Bypass)', 'K/W', 1/sum(s.nom))
    w.text('## Extreme reactions around a rigid foot')
    w.text('Independent load envelopes for either thrust direction. Retained clamp is an assumption after thermal cycling. The support load and horizontal acceleration are illustrative.')
    v('Mass', 25000, 'kg')
    v('Gravity', CIRC.rounded_gravity, 'm/s2')
    v('LateralRatio', .30)
    v('Lever', 2.3, 'm')
    v('SideForce', 50, 'kN')
    v('SideArm', 1.02, 'm')
    v('Thrust', 100, 'kN')
    v('Radius', 512, 'mm')
    v('Clamp', 75, 'kN')
    v('ThreadArea', 353, 'mm2')
    v('PadModulus', 180, 'GPa')
    r = s.structure()
    e('Weight', 'Mass * Gravity', 'kN', s.W/1000)
    e('Moment', 'LateralRatio * Weight * Lever + SideForce * SideArm', 'kN.m', s.M/1000)
    e('Swing', '2 * Moment / (Count * Radius)', 'kN', 2*s.M/(s.n*s.r)/1000)
    e('Least', 'Clamp + (Weight - Thrust) / Count - Swing', 'kN', r[0])
    e('Most', 'Clamp + (Weight + Thrust) / Count + Swing', 'kN', r[1])
    e('Compression', 'Most / PadArea', 'MPa', r[2])
    e('Shortening', 'Compression * Height / PadModulus', 'mm', r[3])
    w.text('An alternative stud load envelope assigns the entire separating increment to the stud. This calculation does not predict the actual split of load between pad and stud.')
    e('StudStress', '(Clamp + max(Clamp - Least, 0 \'kN\')) / ThreadArea', 'MPa', r[4])
    w.text('## Guide reactions')
    w.text('Two guides share translation. Four share a trial torque of 42 kN·m. The 120 mm dimension is the depth in bending.')
    v('Torque', 42, 'kN.m')
    v('KeyRadius', 414, 'mm')
    v('Arm', 130, 'mm')
    loads = s.guide(s.P/2+s.T/(4*.414))
    e('Load', '(Weight * LateralRatio + SideForce) / 2 + Torque / (4 * KeyRadius)', 'kN', loads[0])
    e('Inside', 'Depth - 2 * Wall', 'mm', 96)
    e('Inertia', '(Width * Depth^3 - (Width - 2 * Wall) * Inside^3) / 12', 'cm4', s.I*1e8)
    e('Bending', 'Load * Arm * Depth / (2 * Inertia)', 'MPa', loads[1])
    e('Shear', 'Load / (2 * Wall * Inside)', 'MPa', loads[2])
    w.text('## Free movement and clamp sensitivity')
    w.text('The 96-fin Python result sets the temperature of the foot. Assume uniform mean temperature for the ceramic and metal pair. The stud alone and the trial spring stack give two magnitudes of preload change.')
    v('Hot', 537, '°C')
    v('Foot', s.Tc, '°C')
    v('Ambient', 20, '°C')
    v('HotExpansion', .000018, 'K-1')
    v('ColdExpansion', .000017, 'K-1')
    v('Difference', .0000041, 'K-1')
    v('StudLength', 178, 'mm')
    v('StudModulus', 180, 'GPa')
    v('Spring', 50, 'kN/mm')
    e('HotGrowth', 'Radius * HotExpansion * (Hot - Ambient)', 'mm', 512*18e-6*517)
    e('Slip', 'HotGrowth - Radius * ColdExpansion * (Foot - Ambient)', 'mm', s.dr*1000)
    e('Mismatch', 'Height * Difference * ((Hot + Foot) / 2 - Ambient)', 'mm', s.mismatch*1000)
    e('Stiffness', 'StudModulus * ThreadArea / StudLength', 'kN/mm', s.axial/1e6)
    e('RigidChange', 'Mismatch * Stiffness', 'kN', s.mismatch*s.axial/1000)
    e('SpringChange', 'Mismatch / (1 / Stiffness + 1 / Spring)', 'kN', s.mismatch/(1/s.axial+1/s.spr)/1000)
    w.text('Cover bending, higher loads and alternative guide sharing are tabulated by support.py. Local contact, creep, spring life, slip and the actual support stiffness remain unresolved.')
    w.save()


def coastdown_sheet():
    import coastdown as c
    assert math.isclose(c.P, power*1000) and math.isclose(c.Q, Q)
    w = Sheet('coastdown', 'Coolant pump coastdown')
    v, e = w.val, w.eq
    w.text('P-101 through P-103 lose motor torque together at full flow. The D-091 estimate covers the first 15 seconds with free rotation and fixed buoyancy. It does not predict time to standstill or sustained natural circulation.')
    w.text('Rotating assembly per pump. The dry inertia comes from the modeled geometry. The motor is a catalog comparison. Only half the rigidly rotating passage salt inertia is included.')
    v('DryRotor', c.dry[1], 'kg.m2')
    v('MotorRotor', c.motor_J, 'kg.m2')
    v('PassageSalt', c.wet[1], 'kg.m2')
    v('SaltShare', c.salt_share)
    e('Combined', 'DryRotor + MotorRotor + SaltShare * PassageSalt', 'kg.m2',
      c.dry[1]+c.motor_J+c.salt_share*c.wet[1])
    w.text('The solver rounds the inertia to the nearest 5 kg·m². The speed-only check assumes torque proportional to speed squared.')
    v('Rotor', c.J0, 'kg.m2')
    v('Speed', c.w*30/pi, 'rpm')
    v('ShaftPower', power, 'kW')
    e('RotorEnergy', 'Rotor * Speed^2 / 2', 'kJ', c.J0*c.w**2/2000)
    e('SimpleHalf', '2 * RotorEnergy / ShaftPower', 's', c.J0*c.w**2/c.P)
    w.text('Moving salt per circuit at the initial flow, averaged over all three circuits.')
    v('VolumeRate', Q, 'm3/s')
    v('LiquidInertance', c.inertance, 'kg/m4')
    e('LiquidEnergy', 'LiquidInertance * VolumeRate^2 / 2', 'kJ', c.inertance*Q**2/2000)
    w.text('Coupled model results imported from coastdown.py. Times refer to mean shaft speed and total salt flow. Editing inputs in Hurmet does not rerun the transient.')
    times = c.summary[0][6:10]
    for name, t in zip(('HalfSpeedTime', 'HalfFlowTime', 'QuarterFlowTime', 'FifthFlowTime'), times):
        v(name, t, 's')
    e('FlowDelay', 'HalfFlowTime - HalfSpeedTime', 's', times[1]-times[0])
    w.text('Total mass flow five seconds after the trip.')
    v('InitialFlow', CIRC.total_flow, 'kg/s')
    v('FractionAtFive', c.f(5)[1])
    e('FlowAtFive', 'InitialFlow * FractionAtFive', 'kg/s', CIRC.total_flow*c.f(5)[1])
    w.text('The assumed motor inertia and off-design pump curves need confirmation before safety analysis. The report compares eight changes to the reference case.')
    w.save()


impellers()
shaft()
gas()
cooling()
pedestal()
coastdown_sheet()
links.append('<a href="../pump-coastdown/index.html">Coastdown curves and CSVs</a>')

# Add all studies to the hydraulic review page and keep full precision CSVs local.
page = OUT/'index.html'
def temperature_row(name, label):
    _, resistance, _, _, heat, lower, upper = s.results[name]
    return (f'<tr><td>{label}</td><td>{resistance:.3f}</td><td>{heat:.2f}</td>'
            f'<td>{lower:.1f}</td><td>{upper:.1f}</td><td>{80-lower:+.1f}</td></tr>')


thermal_rows = ''.join(temperature_row(*pair) for pair in [
    ('Full zirconia annulus', 'Continuous ceramic ring, 12 ribs'),
    ('Hollow guides', 'Spacers and hollow guides, 12 ribs'),
    ('48 added fins', 'Add 48 fins'),
    ('96 added fins', 'Add 96 fins · nominal'),
    ('96 fins, high conduction at 50 °C', '96 fins, higher conduction, 50 °C air'),
    ('96 fins, all adverse changes', '96 fins, combined adverse case')])
table = f"""
<h2>Pedestal cooling per pump</h2>
<p>Air enters at 40 °C in the nominal case. All rows assume a shroud and separate air passages
in both bearing seats. The lower and upper temperatures are at the outer-ring interfaces.</p>
<div><table><tr><th>Case</th><th>K/W</th><th>Heat (kW)</th><th>Lower (°C)</th><th>Upper (°C)</th>
<th>Lower margin (K)</th></tr>{thermal_rows}</table></div>
<p>The margin is relative to a provisional 80 °C target. The combined case includes 50 °C air,
higher conduction, weaker convection, doubled friction heat and another 500 W at the lower seat.</p>
<h2>Detailed comparisons</h2>
<nav><a href="original-cooling.csv">Original shell</a><a href="thermal.csv">Raised foot</a>
<a href="reactions.csv">Pad and stud loads</a><a href="guides.csv">Guides</a>
<a href="cover.csv">Cover bending</a></nav>
"""
html = page.read_text().replace('Hurmet calculations', 'Hydraulic duty').replace(
    '<a href="../../../../steam-generator-gallery/calculations/gallery-reflow.md">Earlier estimate</a>', ' '.join(links))
html = html.replace('<h1>Salt circulation with six modular generators</h1>',
                    '<h1>Coolant pump studies · P-101 to P-103</h1>')
page.write_text(html.replace('</html>', table+'</html>'))

# Only replace published copies after every calculation has passed.
if options.refresh:
    for src, dst in files:
        shutil.copyfile(src, dst)
for src, dst in files:
    if not dst.is_file() or src.read_bytes() != dst.read_bytes():
        sys.exit(f'Review the generated worksheet against {dst}, then use --refresh if intended.')
print(f'{len(files)} saved worksheets match. Open {page}')
