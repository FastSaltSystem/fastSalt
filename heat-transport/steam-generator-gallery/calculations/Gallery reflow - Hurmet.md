---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Pump power and natural circulation with 1 m branches

¢` format = "h3" `

The Python solver computes individual circuit losses and coupled salt and air
flows. This worksheet checks the balances at those operating points. Rerun the
solver after changing geometry or boundary conditions.

## Normal steam production

¢` PlantFlow = 18500 kg/s `

¢` Supply = 890 K `

¢` ReturnTemp = 810 K `

¢` MeanCp = 1.01288 kJ/kg/K `

¢%%` ThermalPower = PlantFlow * MeanCp * (Supply - ReturnTemp) = 〔1,499〕 MW `

¢%%` LoopMass = PlantFlow / 3 = 〔6,167〕 kg/s `

¢%%` UnitMass = LoopMass / 2 = 〔3,083〕 kg/s `

¢` MeanDensity = 1633.705 kg/m3 `

¢` InletDensity = 1656.245 kg/m3 `

¢` Fittings = 3 `

Each path includes one hot and one cold branch. Both carry the flow for one
generator. Velocities use the mean salt density.

¢` OldBore = 620 mm `

¢` OldLength = 6 m `

¢%%` OldSpeed = 4 * UnitMass / (pi * OldBore^2 * MeanDensity) = 〔6.25〕 m/s `

¢` OldDarcy = 0.010228422216758 `

¢%%` OldLoss = (OldDarcy * OldLength / OldBore + Fittings) * MeanDensity *
OldSpeed^2 / 2 = 〔98.9〕 kPa `

¢` NewBore = 1000 mm `

¢` NewLength = 2.7583999656474 m `

¢%%` NewSpeed = 4 * UnitMass / (pi * NewBore^2 * MeanDensity) = 〔2.4〕 m/s `

¢` NewDarcy = 0.011056900980618 `

¢%%` NewLoss = (NewDarcy * NewLength / NewBore + Fittings) * MeanDensity *
NewSpeed^2 / 2 = 〔14.3〕 kPa `

## Three pumps with the revised routing

¢` PumpEfficiency = 0.8 `

¢` MotorEfficiency = 0.96 `

¢` CoreLoss = 62.816926969712 kPa `

¢` StraightLoss = 19.147742051704 kPa `

¢` EndsLoss = 40.138480599344 kPa `

¢` NozzleLoss = 9.2573112488319 kPa `

¢` HeadersLoss = 0.025299700554193 kPa `

¢` Buoyancy = 1.543756566744 kPa `

¢%%` SharedTerms = CoreLoss + StraightLoss + EndsLoss + NozzleLoss +
HeadersLoss + NewLoss - Buoyancy = 〔144〕 kPa `

¢` MainsA = 15.964178080115 kPa `

¢%%` RiseA = SharedTerms + MainsA = 〔160〕 kPa `

¢%%` HydraulicA = LoopMass * RiseA / InletDensity = 〔596〕 kW `

¢` MainsB = 15.148072921906 kPa `

¢%%` RiseB = SharedTerms + MainsB = 〔159〕 kPa `

¢%%` HydraulicB = LoopMass * RiseB / InletDensity = 〔593〕 kW `

¢` MainsC = 15.942210309603 kPa `

¢%%` RiseC = SharedTerms + MainsC = 〔160〕 kPa `

¢%%` HydraulicC = LoopMass * RiseC / InletDensity = 〔596〕 kW `

¢%%` MeanRise = (RiseA + RiseB + RiseC) / 3 = 〔160〕 kPa `

¢%%` ShaftPower = (HydraulicA + HydraulicB + HydraulicC) / PumpEfficiency =
〔2.23〕 MW `

¢%%` Electric = ShaftPower / MotorEfficiency = 〔2.32〕 MW `

¢` PreviousRise = 244.3297061845 kPa `

¢%%` PreviousPower = PlantFlow * PreviousRise / InletDensity / PumpEfficiency /
MotorEfficiency = 〔3.55〕 MW `

¢%%` Savings = PreviousPower - Electric = 〔1.23〕 MW `

¢%%` FractionSaved = Savings / PreviousPower = 〔0.346〕 `

## Natural circulation with pumps and fans off

Steam duty is zero. All seven bypass louvres are open. The solver finds three
salt flows, a shared air intake flow and a mixed salt return temperature.

¢` FreeArea = 15.556162 m2 `

¢` Stack = 45 m `

¢` SaltA = 153.57727831463 kg/s `

¢` SaltB = 153.50875816087 kg/s `

¢` SaltC = 153.07446914308 kg/s `

¢%%` SaltTotal = SaltA + SaltB + SaltC = 〔460〕 kg/s `

¢%%` SaltPerUnit = SaltTotal / 6 = 〔76.7〕 kg/s `

¢` AirA = 9.0060809384448 kg/s `

¢` AirB = 8.9846028390402 kg/s `

¢` AirC = 8.9632682621782 kg/s `

¢%%` AirTotal = AirA + AirB + AirC = 〔27〕 kg/s `

¢%%` AirPerUnit = AirTotal / 6 = 〔4.49〕 kg/s `

## Energy balance

Return and exhaust temperatures are enthalpy averages. The mean heat capacities
cover the corresponding temperature intervals.

¢` HotSalt = 890 K `

¢` ColdSalt = 856.89827649951 K `

¢` SaltCp = 1.0011554308751 kJ/kg/K `

¢%%` SaltDrop = HotSalt - ColdSalt = 〔33.1〕 K `

¢%%` SaltDuty = SaltTotal * SaltCp * SaltDrop = 〔15.2〕 MW `

¢` Outside = 298.15 K `

¢` Exhaust = 838.20005359327 K `

¢` AirCp = 1.0476229191502 kJ/kg/K `

¢%%` AirDuty = AirTotal * AirCp * (Exhaust - Outside) = 〔15.2〕 MW `

¢%%` MeanDuty = AirDuty / 6 = 〔2.54〕 MW `

## Salt pressure balance for the middle circuit

The individual return streams mix at the bottom of the active core. The second
term corrects for the difference between the middle circuit and the mixed
return.

¢` Gravity = 9.80665 m/s2 `

¢` HotDensity = 1611.165 kg/m3 `

¢` PairDensity = 1629.8034243843 kg/m3 `

¢` MixedDensity = 1629.8178211925 kg/m3 `

¢` Cooling = 5.316808708016 m `

¢` Heating = 3.53 m `

¢` MixPoint = 1.83 m `

¢%%` SaltHead = Gravity * ((PairDensity - HotDensity) * (Cooling - Heating) +
(PairDensity - MixedDensity) * (Heating - MixPoint)) = 〔326〕 Pa `

¢` Core = 142.57792576427 Pa `

¢` Straight = 69.787671709776 Pa `

¢` Ends = 74.727426864702 Pa `

¢` Mains = 25.049522248158 Pa `

¢` Pump = 14.211236907535 Pa `

¢%%` SaltResistance = Core + Straight + Ends + Mains + Pump = 〔326〕 Pa `

## Air pressure balance for the middle circuit

This path follows the rising salt leg. The local term includes the inlet,
heating, exit and U-bend bank.

¢` AirHead = 303.07877723803 Pa `

¢` Inlet = 4.5813352580391 Pa `

¢` Friction = 161.40815748039 Pa `

¢` Local = 79.139876166915 Pa `

¢` Collector = 50.542022506825 Pa `

¢` Flue = 7.4073858258593 Pa `

¢%%` AirResistance = Inlet + Friction + Local + Collector + Flue = 〔303〕 Pa `

## Change in natural circulation

¢` OldSalt = 429.40740311796 kg/s `

¢` OldDuty = 15.220804451383 MW `

¢%%` SaltGain = SaltTotal - OldSalt = 〔30.8〕 kg/s `

¢%%` HeatGain = SaltDuty - OldDuty = 〔28.9〕 kW `

## Forced air at 30% salt flow

The fan solver targets 50 MW net. The energy balance charges pump shaft work to
the salt. The electrical total includes the fan and pump motors.

¢` GrossHeat = 50.07635611228 MW `

¢` PumpInput = 79.535349075036 kW `

¢` FanInput = 343.39471840186 kW `

¢%%` NetHeat = GrossHeat - PumpInput * MotorEfficiency = 〔50〕 MW `

¢%%` TotalInput = PumpInput + FanInput = 〔423〕 kW `
