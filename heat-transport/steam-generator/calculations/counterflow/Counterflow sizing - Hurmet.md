---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-29
---------------

# Counterflow steam generator

¢` format = "h3" `

Exploratory layout for six generators. The [thermal study][1] supplies the
required height and crossover temperature at the reference dimensions. Rerun
thermal.py and study.py when changing thermal inputs. These cells independently
check the flow areas and dimensions.

## Duty and mass flow

¢` Plant = 1500 MW `

¢` Units = 6 `

¢` SaltFlow = 18500 kg/s `

¢` HotDensity = 1611.165 kg/m3 `

¢` CrossDensity = 1625.4173232013 kg/m3 `

¢` Rise = 2107.71773539940 kJ/kg `

¢` WaterDensity = 764.509244639 kg/m3 `

¢` SteamDensity = 73.6283741527 kg/m3 `

¢%%` Duty = Plant / Units = 〔250〕 MW `

¢%%` Salt = SaltFlow / Units = 〔3,083〕 kg/s `

¢%%` Water = Duty / Rise = 〔119〕 kg/s `

## Bundle dimensions

Each module contains eight rows of salt tubes and nine rows of water tubes. A
water tube makes both passes. The two salt legs are separate tubes.

¢` Modules = 50 `

¢` Pitch = 49.2 mm `

¢` Active = 10 m `

¢` Required = 9.6145078832 m `

¢` Allowance = 0.8 m `

¢` Level = 0.65 m `

¢` Overhead = 4.086 m `

¢%%` Length = Modules * 9 * Pitch = 〔22.1〕 m `

¢%%` Extended = Length + Allowance = 〔22.9〕 m `

¢%%` Crown = Level + Active + Overhead = 〔14.7〕 m `

¢%%` Excess = Active - Required = 〔0.385〕 m `

¢%%` Paths = Modules * 8 * 9 = 〔3,600〕 `

¢%%` Pieces = 2 * Paths = 〔7,200〕 `

¢%%` Utubes = Modules * 9 * 14 = 〔6,300〕 `

¢%%` Air = 2 * Modules * 8 * 4 = 〔3,200〕 `

## Mean salt velocities

The high flow case assigns 60% of a pump circuit to one generator and uses the
inlet density throughout. The preceding study used the same allowance. It
assumes equal sharing within each generator.

¢` Limit = 3 m/s `

¢` Current = 146 mm `

¢` Crossings = 25 `

¢` Bore = 200 mm `

¢` Ports = 10 `

¢` DropBore = 325 mm `

¢` Oval = 232.59744 mm2 `

¢` Formed = 490.86369132 mm2 `

¢%%` High = SaltFlow * 0.60 / 3 = 〔3,700〕 kg/s `

¢%%` Volume = Salt / CrossDensity = 〔1.9〕 m3/s `

¢%%` OldSpeed = Volume / (12 * pi * Current^2 / 4) = 〔9.44〕 m/s `

¢%%` MinBore = sqrt(4 * High / (HotDensity * Crossings * pi * Limit)) = 〔197〕 mm `

¢%%` Speed = Volume / (Crossings * pi * Bore^2 / 4) = 〔2.42〕 m/s `

¢%%` Fast = High / (HotDensity * Crossings * pi * Bore^2 / 4) = 〔2.92〕 m/s `

¢%%` Spacing = Length / Crossings = 〔886〕 mm `

¢%%` DropSpeed = High / (HotDensity * Ports * pi * DropBore^2 / 4) = 〔2.77〕 m/s `

¢%%` OvalSpeed = High / (HotDensity * Paths * Oval) = 〔2.74〕 m/s `

¢%%` LegSpeed = High / (HotDensity * Paths * Formed) = 〔1.3〕 m/s `

## Secondary flow

Two semicircular passages per service have the same total flow area as one full
circle of the same diameter. The water properties come from the Michigan State
November workbook at 24 MPa.

¢` Chamber = 305 mm `

¢` Inside = 20 mm `

¢%%` Section = pi * Chamber^2 / 4 = 〔0.0731〕 m2 `

¢%%` FeedSpeed = Water / (WaterDensity * Section) = 〔2.12〕 m/s `

¢%%` SteamSpeed = Water / (SteamDensity * Section) = 〔22〕 m/s `

¢%%` Flux = Water / (Utubes * pi * Inside^2 / 4) = 〔59.9〕 kg/m2/s `

[1]: ../outputs/counterflow/counterflow-sizing/index.html
