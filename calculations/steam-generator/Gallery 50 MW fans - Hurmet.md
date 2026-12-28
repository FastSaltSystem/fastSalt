---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Supply fans for 50 MW of net cooling

¢` format = "h3" `

The solver varies common plenum pressure until the six generators remove the
requested heat plus pump work. These equations check the resulting operating
point. Changes to the duty, air passages or inlet conditions require a new flow
solution.

## Heat transferred from the salt

¢` Target = 50 MW `

¢` Nominal = 18500 kg/s `

¢` Fraction = 0.3 `

¢%%` Salt = Nominal * Fraction = 〔5,550〕 kg/s `

¢` Hot = 890 K `

¢` ReturnSalt = 880.92721579378 K `

¢` SaltCapacity = 0.99514819605155 kJ/kg/K `

¢%%` Gross = Salt * SaltCapacity * (Hot - ReturnSalt) = 〔50.1〕 MW `

¢` PumpEfficiency = 0.8 `

¢` MotorEfficiency = 0.96 `

¢` NorthRise = 25.574905063066 kPa `

¢` NorthDensity = 1616.2920854758 kg/m3 `

¢%%` NorthPower = Salt / 3 * NorthRise / NorthDensity = 〔29.3〕 kW `

¢` MiddleRise = 25.484379544646 kPa `

¢` MiddleDensity = 1616.2774695301 kg/m3 `

¢%%` MiddlePower = Salt / 3 * MiddleRise / MiddleDensity = 〔29.2〕 kW `

¢` SouthRise = 25.573333303329 kPa `

¢` SouthDensity = 1616.2629865064 kg/m3 `

¢%%` SouthPower = Salt / 3 * SouthRise / SouthDensity = 〔29.3〕 kW `

¢%%` PumpShaft = (NorthPower + MiddlePower + SouthPower) / PumpEfficiency =
〔110〕 kW `

¢%%` NetHeat = Gross - PumpShaft = 〔50〕 MW `

## Airflow at the cold inlet

¢` Inlet = 298.15 K `

¢` Exhaust = 868.92597966905 K `

¢` AirCapacity = 1.0513424023706 kJ/kg/K `

¢` AirDensity = 1.1839251532625 kg/m3 `

¢` Fans = 3 `

¢%%` Air = (Target + PumpShaft) / (AirCapacity * (Exhaust - Inlet)) = 〔83.5〕
kg/s `

¢%%` FanVolume = Air / (Fans * AirDensity) = 〔23.5〕 m3/s `

## Pressure per fan

The first air bank in the middle pair illustrates the pressure balance. All
banks see the same assist. Local losses include acceleration as the air heats up.

¢` CommonLoss = 35.532938226633 Pa `

¢` Friction = 1.7178172867207 kPa `

¢` LocalLoss = 787.46537175967 Pa `

¢` DuctLoss = 502.87095686825 Pa `

¢` FlueLoss = 73.700240184079 Pa `

¢` Draft = 308.57691780804 Pa `

¢%%` Assist = CommonLoss + Friction + LocalLoss + DuctLoss + FlueLoss - Draft =
〔2.81〕 kPa `

¢` OutletArea = 1.5719194368 m2 `

¢` LossFactor = 2 `

¢%%` VelocityHead = AirDensity * (FanVolume / OutletArea)^2 / 2 = 〔132〕 Pa `

¢%%` TotalPressure = Assist + LossFactor * VelocityHead = 〔3.07〕 kPa `

¢%%` StaticPressure = TotalPressure - VelocityHead = 〔2.94〕 kPa `

## Shaft power per fan and electrical demand for all three circuits

¢` FanEfficiency = 0.7 `

¢` DriveEfficiency = 0.9 `

¢%%` FanShaft = FanVolume * TotalPressure / FanEfficiency = 〔103〕 kW `

¢%%` FanElectric = Fans * FanShaft / DriveEfficiency = 〔344〕 kW `

¢%%` PumpElectric = PumpShaft / MotorEfficiency = 〔114〕 kW `

¢%%` Combined = FanElectric + PumpElectric = 〔458〕 kW `

## Allowance for fan selection

These are rounded flow and pressure pairs for comparing catalog curves. The
first covers either temperature change separately. The second covers both
changes together.

¢` SingleVolume = 26 m3/s `

¢` SinglePressure = 3.5 kPa `

¢%%` SingleShaft = SingleVolume * SinglePressure / FanEfficiency = 〔130〕 kW `

¢` TogetherVolume = 28 m3/s `

¢` TogetherPressure = 3.8 kPa `

¢%%` TogetherShaft = TogetherVolume * TogetherPressure / FanEfficiency = 〔152〕 kW `
