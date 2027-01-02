---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-26
---------------

# Absorber capacity and gas module screen

¢` format = "h3" `

Revision B, 26 December 2026. Each of six stationary absorber tanks has a
primary and a secondary chamber. Each chamber has its own salt reservoir inside
the hot plenum and its own gas module on the catwalk. The source charges remain
158.9 L and 193.8 L. The mapping of primary and secondary to the inner and
outer connections is open.

## Reservoir location and connections

The twelve reservoirs sit beneath the spider. Each rounded body fits inside a
680 mm diameter by 890 mm cylinder. Its bottom is at Z = -3.00 m and its top at
-2.11 m. The bottom is 0.62 m above the hot plenum floor and 0.87 m above the
active core.

The 50 mm OD salt line stays inside the vessel. It descends outside the tank and
turns up into the chamber bottom. The low points intentionally leave space
below the active core for residual salt. Two 25 mm OD gas tubes per circuit
cross the spider, one from the reservoir and one from the chamber. See P&ID
sheets FS-AS-001 and FS-AS-003.

### Effect on the gas modules

The pressure and surge volumes together exceed the 643.4 L gross lower cylinder
in both circuits under the assumptions below. The 3D model retains the existing
module envelope. Internal packaging remains open.

## Geometry and assumptions

The active core spans Z = -7.27 to -3.87 m. The absorber tank starts at the
active core bottom and ends at the plenum floor, Z = -3.62 m. Both cases
exclude the bottom reflector. The upper gas case counts the 0.25 m above the
active core as gas space. The internal partition remains undefined.

Pressures are absolute. The worksheet treats the reservoir as a bounding
cylinder. The rounded ends, wall thickness, fittings, residual salt and thermal
expansion reduce the space available. The gas balance retains the original
assumptions of equal gas temperatures, zero heel and constant inventory in
prefilled salt lines. The 3D route alone does not establish the actual line
fill or temperature distribution.

Density follows from the original report’s Eq. 1. The pressure vessel volume
equals the chamber charge. Initial reservoir gas pressure equals the initial
surge pressure. Calculated pressures are screening results only.

¢` Gravity = 9.81 m/s2 `

¢` SourcePressure = 337.79 kPa `

¢` SurgeInitial = 100 kPa `

¢` SourceHead = 7.2 m `

¢` PrimaryCharge = 0.1589 m3 `

¢` SecondaryCharge = 0.1938 m3 `

¢` ActiveHeight = 3.4 m `

¢` AbsorberTankLength = 2.1 m `

¢` AbsorberTankWidth = 0.08 m `

¢` AbsorberTankHeight = 3.65 m `

¢` WallTrial = 0.003 m `

¢` TankDiameter = 0.68 m `

¢` TankHeight = 0.89 m `

¢` ReservoirBottom = -3 m `

¢` CoreBottom = -7.27 m `

¢` CoreTop = -3.87 m `

¢` AbsorberTankBottom = -7.27 m `

¢` AbsorberTankTop = -3.62 m `

¢` UpperGasHeight = 0.25 m `

¢%%` Density = (SourcePressure - SurgeInitial) / (Gravity SourceHead) = 〔3,367〕
kg/m3 `

¢%%` Gradient = Density Gravity = 〔33〕 kPa/m `

¢%%` TankArea = π TankDiameter^2 / 4 = 〔0.363〕 m2 `

¢%%` TankVolume = TankArea TankHeight = 〔0.323〕 m3 `

¢%%` TankLitres = TankVolume = 〔323〕 L `

¢%%` AbsorberTankGrossL = AbsorberTankLength AbsorberTankWidth
AbsorberTankHeight = 〔613〕 L `

¢%%` AbsorberTankActiveL = AbsorberTankLength AbsorberTankWidth ActiveHeight =
〔571〕 L `

¢%%` TrialNetL = (AbsorberTankLength - 3 WallTrial) (AbsorberTankWidth - 2
WallTrial) ActiveHeight = 〔526〕 L `

¢%%` ChargeTotalL = (PrimaryCharge + SecondaryCharge) = 〔353〕 L `

¢%%` ReservoirTrialL = 0.8 TankLitres = 〔259〕 L `

The 3 mm wall/partition trial and 80% reservoir allowance are capacity
sensitivities only. No metal thickness, usable fill fraction or chamber
division is adopted. TankDiameter and TankHeight describe the reservoir.
AbsorberTank dimensions describe the in-core tank.

## Corrected source balance

Eq 5 must include the hydrostatic term in its denominator. The following two
cells use the original 3 m gap and a full reservoir with zero headspace.

¢%%` SourcePrimarySurgeL = SourcePressure PrimaryCharge / (SourcePressure / 2 +
Gradient * (3 'm') - SurgeInitial) = 〔320〕 L `

¢%%` SourceSecondarySurgeL = SourcePressure SecondaryCharge / (SourcePressure /
2 + Gradient * (3 'm') - SurgeInitial) = 〔390〕 L `

The result reproduces about 319.6 and 389.7 litres. Eq 14 has a sign
inconsistency. Eq 17 gives head = hp + initial salt depth - filled height -
reservoir level drop. At equal flow, velocity depends on cross-sectional area.

## Current reservoir and elevation screen

For each circuit, p0 is the static pressure needed to hold its chamber empty. On
switching, the pressure vessel mixes with the reservoir headspace. Final
reservoir pressure is (p0 Vp + ps0 Vg0)/(Vp + Vg0 + charge). With retained
chamber gas volume Va, the required surge volume is \[p0 charge + (p0 - final
gas pressure) Va] / (final gas pressure - initial surge pressure). This follows
from final hydrostatic balance and conservation of gas. The equilibrium
calculation does not address carryover. Both D-071 service isolation valves are
closed for this balance. It excludes shared headers and module-side dead legs.

### Active Band primary

¢%%` ActivePrimaryVolume = PrimaryCharge = 〔0.159〕 m3 `

¢%%` ActivePrimaryGasVolume = 0 'm3' = 〔0〕 m3 `

¢%%` ActivePrimaryDepth = ActivePrimaryVolume / TankArea = 〔0.438〕 m `

¢%%` ActivePrimaryHp = ReservoirBottom - CoreBottom = 〔4.27〕 m `

¢%%` ActivePrimaryHf = ReservoirBottom - CoreTop = 〔0.87〕 m `

¢%%` ActivePrimaryP0 = SurgeInitial + Gradient (ActivePrimaryHp +
ActivePrimaryDepth) = 〔255〕 kPa `

¢%%` ActivePrimaryFinal = (ActivePrimaryP0 ActivePrimaryVolume + SurgeInitial
(TankVolume - ActivePrimaryVolume)) / (ActivePrimaryVolume + TankVolume) =
〔118〕 kPa `

¢%%` ActivePrimarySurge = (ActivePrimaryP0 ActivePrimaryVolume +
(ActivePrimaryP0 - ActivePrimaryFinal - Gradient ActivePrimaryHf)
ActivePrimaryGasVolume) / (ActivePrimaryFinal + Gradient ActivePrimaryHf -
SurgeInitial) = 〔0.863〕 m3 `

¢%%` ActivePrimaryPressureL = ActivePrimaryVolume = 〔159〕 L `

¢%%` ActivePrimarySurgeL = ActivePrimarySurge = 〔863〕 L `

¢%%` ActivePrimaryTotalL = (ActivePrimaryVolume + ActivePrimarySurge) = 〔1,022〕 L `

¢%%` ActivePrimaryP0kPa = ActivePrimaryP0 = 〔255〕 kPa `

### Active Band secondary

¢%%` ActiveSecondaryVolume = SecondaryCharge = 〔0.194〕 m3 `

¢%%` ActiveSecondaryGasVolume = 0 'm3' = 〔0〕 m3 `

¢%%` ActiveSecondaryDepth = ActiveSecondaryVolume / TankArea = 〔0.534〕 m `

¢%%` ActiveSecondaryHp = ReservoirBottom - CoreBottom = 〔4.27〕 m `

¢%%` ActiveSecondaryHf = ReservoirBottom - CoreTop = 〔0.87〕 m `

¢%%` ActiveSecondaryP0 = SurgeInitial + Gradient (ActiveSecondaryHp +
ActiveSecondaryDepth) = 〔259〕 kPa `

¢%%` ActiveSecondaryFinal = (ActiveSecondaryP0 ActiveSecondaryVolume +
SurgeInitial (TankVolume - ActiveSecondaryVolume)) / (ActiveSecondaryVolume +
TankVolume) = 〔122〕 kPa `

¢%%` ActiveSecondarySurge = (ActiveSecondaryP0 ActiveSecondaryVolume +
(ActiveSecondaryP0 - ActiveSecondaryFinal - Gradient ActiveSecondaryHf)
ActiveSecondaryGasVolume) / (ActiveSecondaryFinal + Gradient
ActiveSecondaryHf - SurgeInitial) = 〔0.988〕 m3 `

¢%%` ActiveSecondaryPressureL = ActiveSecondaryVolume = 〔194〕 L `

¢%%` ActiveSecondarySurgeL = ActiveSecondarySurge = 〔988〕 L `

¢%%` ActiveSecondaryTotalL = (ActiveSecondaryVolume + ActiveSecondarySurge) =
〔1,182〕 L `

¢%%` ActiveSecondaryP0kPa = ActiveSecondaryP0 = 〔259〕 kPa `

### Upper Gas Space primary

¢%%` UpperPrimaryVolume = PrimaryCharge = 〔0.159〕 m3 `

¢%%` UpperPrimaryGasVolume = UpperPrimaryVolume / ActiveHeight * UpperGasHeight
= 〔0.0117〕 m3 `

¢%%` UpperPrimaryDepth = UpperPrimaryVolume / TankArea = 〔0.438〕 m `

¢%%` UpperPrimaryHp = ReservoirBottom - CoreBottom = 〔4.27〕 m `

¢%%` UpperPrimaryHf = ReservoirBottom - CoreTop = 〔0.87〕 m `

¢%%` UpperPrimaryP0 = SurgeInitial + Gradient (UpperPrimaryHp +
UpperPrimaryDepth) = 〔255〕 kPa `

¢%%` UpperPrimaryFinal = (UpperPrimaryP0 UpperPrimaryVolume + SurgeInitial
(TankVolume - UpperPrimaryVolume)) / (UpperPrimaryVolume + TankVolume) = 〔118〕 kPa `

¢%%` UpperPrimarySurge = (UpperPrimaryP0 UpperPrimaryVolume + (UpperPrimaryP0 -
UpperPrimaryFinal - Gradient UpperPrimaryHf) UpperPrimaryGasVolume) /
(UpperPrimaryFinal + Gradient UpperPrimaryHf - SurgeInitial) = 〔0.89〕 m3 `

¢%%` UpperPrimaryPressureL = UpperPrimaryVolume = 〔159〕 L `

¢%%` UpperPrimarySurgeL = UpperPrimarySurge = 〔890〕 L `

¢%%` UpperPrimaryTotalL = (UpperPrimaryVolume + UpperPrimarySurge) = 〔1,049〕 L `

¢%%` UpperPrimaryP0kPa = UpperPrimaryP0 = 〔255〕 kPa `

### Upper Gas Space secondary

¢%%` UpperSecondaryVolume = SecondaryCharge = 〔0.194〕 m3 `

¢%%` UpperSecondaryGasVolume = UpperSecondaryVolume / ActiveHeight *
UpperGasHeight = 〔0.0143〕 m3 `

¢%%` UpperSecondaryDepth = UpperSecondaryVolume / TankArea = 〔0.534〕 m `

¢%%` UpperSecondaryHp = ReservoirBottom - CoreBottom = 〔4.27〕 m `

¢%%` UpperSecondaryHf = ReservoirBottom - CoreTop = 〔0.87〕 m `

¢%%` UpperSecondaryP0 = SurgeInitial + Gradient (UpperSecondaryHp +
UpperSecondaryDepth) = 〔259〕 kPa `

¢%%` UpperSecondaryFinal = (UpperSecondaryP0 UpperSecondaryVolume + SurgeInitial
(TankVolume - UpperSecondaryVolume)) / (UpperSecondaryVolume + TankVolume) =
〔122〕 kPa `

¢%%` UpperSecondarySurge = (UpperSecondaryP0 UpperSecondaryVolume +
(UpperSecondaryP0 - UpperSecondaryFinal - Gradient UpperSecondaryHf)
UpperSecondaryGasVolume) / (UpperSecondaryFinal + Gradient UpperSecondaryHf -
SurgeInitial) = 〔1.02〕 m3 `

¢%%` UpperSecondaryPressureL = UpperSecondaryVolume = 〔194〕 L `

¢%%` UpperSecondarySurgeL = UpperSecondarySurge = 〔1,019〕 L `

¢%%` UpperSecondaryTotalL = (UpperSecondaryVolume + UpperSecondarySurge) =
〔1,212〕 L `

¢%%` UpperSecondaryP0kPa = UpperSecondaryP0 = 〔259〕 kPa `

## Interpretation

The cylinder enclosing each reservoir has a volume of 323.2 L. At the trial
allowance of 80%, 258.6 L exceeds either individual source charge. Each charge
has its own reservoir. Actual usable volume remains to be measured.

With the active band alone, the combined ideal gas volumes are 1022 L for the
primary and 1182 L for the secondary. Including the upper gas space gives 1049
L and 1212 L respectively. The upper enclosure offers 929.5 L of gross space
before equipment. The lower cylinder alone falls short in all four cases.

The original report gives 18.2 s and 22.2 s for its earlier configuration. There
is no new injection-time prediction. The drawn tubes establish endpoints only.
Hydraulic length, gas restrictions, line inventory and gas temperatures still
require review.

## Michigan team input and results record

Status: awaiting team input and review. This section records externally supplied
analysis; it contains no injection-time calculation. Blank entries mean not
provided, not zero. The historical times quoted above are not current results.

### Original dimensioned reference drawing

Historical geometry from page 1 of AbsorberSaltInjectionTime.docx. The drawing
is reproduced unchanged from the supplied document. Its dimensions and routing
have not been updated to the current 3D model. Use the geometry/model revision
field below to identify the drawing used by the Michigan team.

![1][]

The original drawing is a reference for the document's notation, not a new
dimensioned drawing of the current installation.

### Analysis identification

| Field                                 | Team entry     |
|---------------------------------------|----------------|
| Analysis title and case identifier    | To be supplied |
| Author and organization               | To be supplied |
| Analysis date and revision            | To be supplied |
| Report or calculation file reference  | To be supplied |
| Geometry/model file and revision used | To be supplied |
| Reviewer, review date and status      | Not reviewed   |
{.grid colWidths="null null"}

### Inputs and assumptions supplied by the team

Record the values actually used in the referenced analysis, including their
units and sources. Identify each entry as measured, reported, assumed or
reviewed. Reference the geometry section above where applicable and record any
differences; its values are not automatically adopted by this record. Duplicate
rows as needed.

| Input or assumption | Value or description | Units          | Source/revision | Status  |
|---------------------|----------------------|----------------|-----------------|---------|
| To be supplied      | To be supplied       | To be supplied | To be supplied  | Pending |
{.grid colWidths="null null null null null"}

### Team-reported results

Define the meaning of each reported time in the team report, and identify the
case and applicable limitations. Values below are entered from that report;
they are not calculated or validated by this worksheet.

+-------------------------+-----------------+-------------------+----------------+-----------------------+
| Result                  | Primary chamber | Secondary chamber | Units          | Report/case reference |
+=========================+=================+===================+================+=======================+
| Reported filling time   | Pending         | Pending           | s              | Pending               |
+-------------------------+-----------------+-------------------+----------------+-----------------------+
| Definition of reported  | Pending         | Pending           | Not applicable | Pending               |
| time                    |                 |                   |                |                       |
+-------------------------+-----------------+-------------------+----------------+-----------------------+
| Reported uncertainty or | Pending         | Pending           | As reported    | Pending               |
| range                   |                 |                   |                |                       |
+-------------------------+-----------------+-------------------+----------------+-----------------------+
{.grid colWidths="null null null null null"}

### Review notes and revision record

+--------------------------------------------------+----------------+
| Field                                            | Team entry     |
+==================================================+================+
| Applicability and limitations                    | To be supplied |
+--------------------------------------------------+----------------+
| Differences from the Word document or current    | To be supplied |
| geometry                                         |                |
+--------------------------------------------------+----------------+
| Open questions and responsible person            | To be supplied |
+--------------------------------------------------+----------------+
| Review disposition and supporting reference      | Pending        |
+--------------------------------------------------+----------------+
| Revision, date, author and description of change | To be supplied |
+--------------------------------------------------+----------------+
{.grid colWidths="null null"}

This section is maintained in this Hurmet Markdown file and preserved by the
worksheet generator. Keep its heading and the following Sources and
reproduction heading when editing.

## Sources and reproduction

The engineering basis preserves the original AbsorberSaltInjectionTime.docx
hash. The Blender measurements come from absorber-plenum-audit.json, scene 04
of WISTR-bottom-feed.blend, fastSaltModels revision b5812b2. D-078 records the
relocation. The earlier absorber-geometry-audit.json records the original
installation.

General gas-law reference: [DOE Fundamentals Handbook, Thermodynamics volume
1][2]. Absolute pressures and temperatures are required. This does not validate
the source isothermal assumption.

Run `absorber_capacity.py` and then `check_absorber_capacity.cjs` with
`HURMET_ENGINE` and `TEMML_ENGINE` set to the pinned project bundles. Python
independently checks measured elevations, counts, original source rounding and
final balance closure; Hurmet checks evaluation, reopening and parameter
sensitivity. Generated HTML remains ignored.

[1]: assets/absorber-injection-original-dimensioned.png
{.inline}

[2]: https://www.energy.gov/documents/doe-hdbk-1012-92vol1
