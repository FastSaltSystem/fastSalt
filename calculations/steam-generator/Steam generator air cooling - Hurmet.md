---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Natural draft through the six steam generators

¢` format = "h3" `

This sheet checks the hot-wall case from gallery\_air.py. The solver iterates
flow and temperature. Changing a worksheet input updates the arithmetic only.
Re-run the solver for a different operating point.

## Geometry per generator

Three groups across 273 rows, with a separate straight air passage beside each
of the two legs. Bore measurements use the illustrative inner contour from
fastSaltModels 35f6d40.

¢%%` Passages = 3 * 273 * 2 = 〔1,638〕 `

¢` Bore = 492.6754322523 mm2 `

¢` Perimeter = 85.73271889441 mm `

¢%%` BundleArea = Passages * Bore = 〔0.807〕 m2 `

¢%%` Hydraulic = 4 * Bore / Perimeter = 〔23〕 mm `

## All six generators

Dry air at 25 °C and one atmosphere absolute. A uniform 850 K air-tube wall is
imposed. Air mass flow, mixed outlet temperature and mean heat capacity are
imported from the three pair solutions.

¢` Inlet = 298.15 K `

¢` Exhaust = 835.390055929 K `

¢` Atmosphere = 101.325 kPa `

¢` GasConstant = 287.05 J/kg/K `

¢` AirMass = 18.32401587187 kg/s `

¢` SpecificHeat = 1.047289670088 kJ/kg/K `

¢%%` InletFlow = AirMass * GasConstant * Inlet / Atmosphere = 〔15.5〕 m3/s `

¢%%` HotFlow = AirMass * GasConstant * Exhaust / Atmosphere = 〔43.4〕 m3/s `

¢%%` HeatRemoved = AirMass * SpecificHeat * (Exhaust - Inlet) = 〔10.3〕 MW `

¢%%` MeanMass = AirMass / 6 = 〔3.05〕 kg/s `

¢%%` PerUnit = HeatRemoved / 6 = 〔1.72〕 MW `

¢%%` PerPair = HeatRemoved / 3 = 〔3.44〕 MW `

## Center pair pressure balance

The stack lip is at 35 m above grade. The air passages start at 1.422 m. The hot
column starts above the 8.085 m heated length. Bundle draft and individual
losses come from the solver.

¢` BundleMass = 3.053998409755 kg/s `

¢` ExitTemp = 835.3898918554 K `

¢%%` StartSpeed = BundleMass * GasConstant * Inlet / (Atmosphere * BundleArea) =
〔3.2〕 m/s `

¢%%` EndSpeed = BundleMass * GasConstant * ExitTemp / (Atmosphere * BundleArea)
= 〔8.96〕 m/s `

¢` Gravity = 9.80665 m/s2 `

¢` HotHeight = 25.493 m `

¢` TubeDraft = 53.72479412853 Pa `

¢%%` UpperDraft = Gravity * HotHeight * Atmosphere / GasConstant * (1 / Inlet -
1 / ExitTemp) = 〔190〕 Pa `

¢%%` Draft = UpperDraft + TubeDraft = 〔244〕 Pa `

¢` Supply = 3.158847361379 Pa `

¢` Friction = 149.6872305734 Pa `

¢` Ends = 30.86948291008 Pa `

¢` Crown = 33.89363596137 Pa `

¢` Collector = 23.28028804443 Pa `

¢` Flue = 3.181808626557 Pa `

¢%%` PressureLoss = Supply + Friction + Ends + Crown + Collector + Flue = 〔244〕 Pa `

¢%%` FrictionShare = 100 * Friction / Draft = 〔61.3〕 `

Friction share is expressed in percent. See gallery-air.md for the bore and
thermal coupling comparisons. Actual coolant circulation and available heat are
outside this calculation.
