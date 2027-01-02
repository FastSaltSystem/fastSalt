---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Coolant pump duty with modular counterflow generators

¢` format = "h3" `

Preliminary estimate for normal steam production with three circulation pumps,
two parallel generators per pump and ten parallel modules per generator. The
indicated pressures are differences. The Python model supplies fixed losses at
this flow. Rerun it for a change in flow or geometry.

## Flow and pump inlet

¢` PlantFlow = 18500 kg/s `

¢` HotTemp = 890 K `

¢` ColdTemp = 810 K `

¢` ColdDensity = 1656.245 kg/m3 `

¢` HotDensity = 1611.165 kg/m3 `

¢` Gravity = 9.80665 m/s2 `

¢` PumpEfficiency = 0.8 `

¢` MotorEfficiency = 0.96 `

¢%%` LoopMass = PlantFlow / 3 = 〔6,167〕 kg/s `

¢%%` VolumeRate = LoopMass / ColdDensity = 〔3.72〕 m3/s `

¢%%` BankMass = LoopMass / 2 = 〔3,083〕 kg/s `

¢%%` ModuleMass = BankMass / 10 = 〔308〕 kg/s `

## One generator path

The formed legs, nonheated tube runs and tube fittings come from the 10 m
counterflow sizing study. The stepped headers and semicircular chambers use
flow-weighted friction and provisional local losses. The header value includes
the supply and return sides.

¢` Formed = 23.320418471717 kPa `

¢` TubeEnds = 34.396922224174 kPa `

¢` TubeFittings = 15.126497676737 kPa `

¢` Headers = 7.3575201147902 kPa `

¢` Chambers = 6.511590621959 kPa `

¢%%` Tubes = Formed + TubeEnds + TubeFittings = 〔72.8〕 kPa `

### Two upper tees per crossover

The provisional combined loss coefficient includes the two turns and their
transitions. The 30 crossovers share flow equally.

¢` CrossCount = 30 `

¢` CrossBore = 200 mm `

¢` CrossLength = 1.0298 m `

¢` CrossDensity = 1625.4173232013 kg/m3 `

¢` CrossDarcy = 0.015190506603 `

¢` CrossK = 3 `

¢%%` CrossSpeed = 4 * BankMass / (CrossCount * pi * CrossBore^2 * CrossDensity)
= 〔2.01〕 m/s `

¢%%` CrossLoss = (CrossK + CrossDarcy * CrossLength / CrossBore) *
CrossDensity * CrossSpeed^2 / 2 = 〔10.1〕 kPa `

### Lower connections

Each module has one hot and one cold 325 mm connection. The assumed coefficient
applies to each connection separately.

¢` DropBore = 325 mm `

¢` DropLength = 2.204 m `

¢` DropK = 2 `

¢` HotDarcy = 0.013429409157968 `

¢%%` HotSpeed = 4 * ModuleMass / (pi * DropBore^2 * HotDensity) = 〔2.31〕 m/s `

¢%%` HotDrop = (DropK + HotDarcy * DropLength / DropBore) * HotDensity *
HotSpeed^2 / 2 = 〔8.96〕 kPa `

¢` ColdDarcy = 0.013764101996754 `

¢%%` ColdSpeed = 4 * ModuleMass / (pi * DropBore^2 * ColdDensity) = 〔2.24〕 m/s `

¢%%` ColdDrop = (DropK + ColdDarcy * DropLength / DropBore) * ColdDensity *
ColdSpeed^2 / 2 = 〔8.73〕 kPa `

¢%%` GeneratorLoss = Tubes + Headers + Chambers + CrossLoss + HotDrop + ColdDrop
= 〔115〕 kPa `

## Closed loop pressure balance

The effective cooling elevation uses the salt temperature profile along the two
legs. Only the density difference contributes a net static pressure in the
filled loop.

¢` Heating = 3.53 m `

¢` Cooling = 10.341102563047 m `

¢%%` Buoyancy = Gravity * (ColdDensity - HotDensity) * (Cooling - Heating) =
〔3.01〕 kPa `

¢` CoreLoss = 62.816926969712 kPa `

The two vessel nozzles total 5.448 m per circuit at 1.33 m bore, from the inner
walls to the 6.24 m gallery connection radius. The pump duty and storage
worksheets share this length.

¢` Nozzles = 9.3003796068222 kPa `

¢` BranchLoss = 14.641433284016 kPa `

¢%%` Shared = CoreLoss + Nozzles + BranchLoss + GeneratorLoss - Buoyancy = 〔198〕 kPa `

## P-101 · circuit A

¢` MainsA = 16.373789086812 kPa `

¢%%` RiseA = Shared + MainsA = 〔215〕 kPa `

¢%%` HeadA = RiseA / (ColdDensity * Gravity) = 〔13.2〕 m `

¢%%` HydraulicA = RiseA * VolumeRate = 〔799〕 kW `

¢%%` ShaftA = HydraulicA / PumpEfficiency = 〔999〕 kW `

¢%%` InputA = ShaftA / MotorEfficiency = 〔1,041〕 kW `

## P-102 · circuit B

¢` MainsB = 15.461009654674 kPa `

¢%%` RiseB = Shared + MainsB = 〔214〕 kPa `

¢%%` HeadB = RiseB / (ColdDensity * Gravity) = 〔13.2〕 m `

¢%%` HydraulicB = RiseB * VolumeRate = 〔796〕 kW `

¢%%` ShaftB = HydraulicB / PumpEfficiency = 〔995〕 kW `

¢%%` InputB = ShaftB / MotorEfficiency = 〔1,036〕 kW `

## P-103 · circuit C

¢` MainsC = 16.384619510217 kPa `

¢%%` RiseC = Shared + MainsC = 〔215〕 kPa `

¢%%` HeadC = RiseC / (ColdDensity * Gravity) = 〔13.2〕 m `

¢%%` HydraulicC = RiseC * VolumeRate = 〔799〕 kW `

¢%%` ShaftC = HydraulicC / PumpEfficiency = 〔999〕 kW `

¢%%` InputC = ShaftC / MotorEfficiency = 〔1,041〕 kW `

## Three pumps in service

¢%%` MeanRise = (RiseA + RiseB + RiseC) / 3 = 〔214〕 kPa `

¢%%` MeanHead = MeanRise / (Gravity * ColdDensity) = 〔13.2〕 m `

¢%%` TotalShaft = ShaftA + ShaftB + ShaftC = 〔2.99〕 MW `

¢%%` TotalInput = InputA + InputB + InputC = 〔3.12〕 MW `

¢` Previous = 2.324453715407 MW `

¢%%` Added = TotalInput - Previous = 〔0.793〕 MW `

## Sensitivity to local losses

Half and double cases scale the local coefficients in the generators and their 1
m branches, keeping the core and common mains fixed. The values below describe
scenarios at the same flow and efficiencies. They are not motor ratings or
statistical bounds.

¢` HalfRise = 180.01718905167 kPa `

¢%%` HalfHead = HalfRise / (Gravity * ColdDensity) = 〔11.1〕 m `

¢%%` HalfInput = 3 * HalfRise * VolumeRate / (PumpEfficiency * MotorEfficiency)
= 〔2.62〕 MW `

¢` DoubleRise = 283.0538983485 kPa `

¢%%` DoubleHead = DoubleRise / (Gravity * ColdDensity) = 〔17.4〕 m `

¢%%` DoubleInput = 3 * DoubleRise * VolumeRate / (PumpEfficiency *
MotorEfficiency) = 〔4.12〕 MW `

Sources include the gallery reflow model, the counterflow sizing study and
Blender routes from fastSaltModels 64fcd9f. See modular-pump/README.md for the
coefficient assumptions and reproduction instructions.
