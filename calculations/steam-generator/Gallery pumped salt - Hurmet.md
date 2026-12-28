---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Pumped salt and forced air

¢` format = "h3" `

The Python solver fixes the salt flow, solves the air flow against the fan
envelope and computes the pressure rise required in each coolant circuit. The
steam side is inactive. Totals cover all six generators.

## Reference conditions

¢` Nominal = 18500 kg/s `

¢` Hot = 890 K `

¢` Inlet = 298.15 K `

¢` PumpEfficiency = 0.8 `

¢` MotorEfficiency = 0.96 `

¢` Fans = 3 `

¢` MaxVolume = 15 m3/s `

¢` MaxPressure = 1.35 kPa `

¢` AirDensity = 1.1839251532625 kg/m3 `

¢` FanEfficiency = 0.7 `

¢` DriveEfficiency = 0.9 `

## Full salt flow

¢` FractionA = 1 `

¢%%` SaltA = Nominal * FractionA = 〔18,500〕 kg/s `

¢` ReturnSaltA = 888.25929876058 K `

¢` SaltCapacityA = 0.99331517530985 kJ/kg/K `

¢%%` SaltDropA = Hot - ReturnSaltA = 〔1.74〕 K `

¢%%` GrossA = SaltA * SaltCapacityA * SaltDropA = 〔32〕 MW `

¢` AirA = 52.010370743409 kg/s `

¢` ExhaustA = 882.22256724088 K `

¢` AirCapacityA = 1.0529949274503 kJ/kg/K `

¢%%` AirDutyA = AirA * AirCapacityA * (ExhaustA - Inlet) = 〔32〕 MW `

¢%%` FanVolumeA = AirA / (Fans * AirDensity) = 〔14.6〕 m3/s `

¢%%` FanPowerA = Fans * FanVolumeA * MaxPressure / (FanEfficiency *
DriveEfficiency) = 〔94.1〕 kW `

The three pressure rises include the core, generator, main and branch losses
less the calculated buoyancy. Each loop carries one third of the total salt flow.

¢` NorthRiseA = 247.98233420015 kPa `

¢` NorthDensityA = 1612.1485039488 kg/m3 `

¢%%` NorthPowerA = SaltA / 3 * NorthRiseA / NorthDensityA = 〔949〕 kW `

¢` MiddleRiseA = 247.15595204864 kPa `

¢` MiddleDensityA = 1612.1458777008 kg/m3 `

¢%%` MiddlePowerA = SaltA / 3 * MiddleRiseA / MiddleDensityA = 〔945〕 kW `

¢` SouthRiseA = 247.95695030562 kPa `

¢` SouthDensityA = 1612.1432737895 kg/m3 `

¢%%` SouthPowerA = SaltA / 3 * SouthRiseA / SouthDensityA = 〔948〕 kW `

¢%%` ShaftA = (NorthPowerA + MiddlePowerA + SouthPowerA) / PumpEfficiency =
〔3.55〕 MW `

¢%%` NetHeatA = GrossA - ShaftA = 〔28.4〕 MW `

¢%%` TotalElectricA = ShaftA / MotorEfficiency + FanPowerA = 〔3.8〕 MW `

## Thirty percent salt flow

¢` FractionB = 0.3 `

¢%%` SaltB = Nominal * FractionB = 〔5,550〕 kg/s `

¢` ReturnSaltB = 884.22065980184 K `

¢` SaltCapacityB = 0.99432483504954 kJ/kg/K `

¢%%` SaltDropB = Hot - ReturnSaltB = 〔5.78〕 K `

¢%%` GrossB = SaltB * SaltCapacityB * SaltDropB = 〔31.9〕 MW `

¢` AirB = 52.148796432011 kg/s `

¢` ExhaustB = 879.16414666057 K `

¢` AirCapacityB = 1.0526125248908 kJ/kg/K `

¢%%` AirDutyB = AirB * AirCapacityB * (ExhaustB - Inlet) = 〔31.9〕 MW `

¢%%` FanVolumeB = AirB / (Fans * AirDensity) = 〔14.7〕 m3/s `

¢%%` FanPowerB = Fans * FanVolumeB * MaxPressure / (FanEfficiency *
DriveEfficiency) = 〔94.4〕 kW `

The three pressure rises include the core, generator, main and branch losses
less the calculated buoyancy. Each loop carries one third of the total salt flow.

¢` NorthRiseB = 25.62170896328 kPa `

¢` NorthDensityB = 1614.430339958 kg/m3 `

¢%%` NorthPowerB = SaltB / 3 * NorthRiseB / NorthDensityB = 〔29.4〕 kW `

¢` MiddleRiseB = 25.53088065899 kPa `

¢` MiddleDensityB = 1614.4216334768 kg/m3 `

¢%%` MiddlePowerB = SaltB / 3 * MiddleRiseB / MiddleDensityB = 〔29.3〕 kW `

¢` SouthRiseB = 25.619557206027 kPa `

¢` SouthDensityB = 1614.4130011033 kg/m3 `

¢%%` SouthPowerB = SaltB / 3 * SouthRiseB / SouthDensityB = 〔29.4〕 kW `

¢%%` ShaftB = (NorthPowerB + MiddlePowerB + SouthPowerB) / PumpEfficiency =
〔0.11〕 MW `

¢%%` NetHeatB = GrossB - ShaftB = 〔31.8〕 MW `

¢%%` TotalElectricB = ShaftB / MotorEfficiency + FanPowerB = 〔0.209〕 MW `

Net heat assumes all pump shaft work heats the salt. Motor and fan losses remain
outside the salt circuit. The two flow rates require confirmation against pump
curves.
