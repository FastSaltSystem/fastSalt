---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# Circular water and steam covers

¢` format = "h3" `

Space and load estimates for the removable rims. See the comparison for model
limitations. The 10% loss is a sensitivity assumption. The seal load is
borrowed from the salt study.

## Common inputs

¢` Pressure = 30 'MPa' `

¢` Bore = 660 mm `

¢` SealDiameter = 680 mm `

¢` SealLine = 364.2638173127 N/mm `

¢` Scatter = 0.1 `

¢` Loss = 0.1 `

¢` Diameter = 80 mm `

¢` Thread = 6 mm `

¢` Hole = 88 mm `

¢` Pad = 145 mm `

¢` OldDiameter = 64 mm `

¢%%` Opening = Pressure * π * SealDiameter^2 / 4 = 〔10.9〕 MN `

¢%%` SealLoad = π * SealDiameter * SealLine = 〔0.778〕 MN `

¢%%` Retained = Opening + SealLoad = 〔11.7〕 MN `

¢%%` Nominal = Retained / ((1 - Loss) * (1 - Scatter)) = 〔14.4〕 MN `

¢%%` Upper = Nominal * (1 + Scatter) = 〔15.9〕 MN `

¢%%` Area = π * (Diameter - 0.9382 * Thread)^2 / 4 = 〔4,344〕 mm2 `

¢%%` OldStress = Upper / (24 * π * (OldDiameter - 0.9382 * Thread)^2 / 4) =
〔247〕 MPa `

## Water dome

Check the selected count against the calculated bolt demand. Count, diameter,
pitch circle and thickness are fixed layout inputs.

¢` WaterBoltLimit = 220 'MPa' `

¢` WaterRimLimit = 120 'MPa' `

¢` WaterCount = 18 `

¢` WaterCircle = 910 mm `

¢` WaterOutside = 1080 mm `

¢` WaterDepth = 320 mm `

¢%%` WaterDemand = Upper / (WaterBoltLimit * Area) = 〔16.6〕 `

¢%%` WaterForce = Upper / WaterCount = 〔881〕 kN `

¢%%` WaterStress = WaterForce / Area = 〔203〕 MPa `

¢%%` WaterBearing = 4 * WaterForce / (π * (Pad^2 - Hole^2)) = 〔84.4〕 MPa `

¢%%` WaterClear = WaterCircle * sin(π / WaterCount) - Pad = 〔13〕 mm `

¢%%` WaterArm = (WaterCircle - SealDiameter) / 2 = 〔115〕 mm `

¢%%` WaterMoment = Upper * WaterArm + Opening * (SealDiameter - Bore) / 2 =
〔1,931,989〕 N·m `

¢%%` WaterRatio = WaterOutside / Bore = 〔1.64〕 `

¢%%` WaterFactor = (0.66845 + 5.7169 * WaterRatio^2 * ln(WaterRatio) / (ln(10) *
(WaterRatio^2 - 1))) / (WaterRatio - 1) = 〔4.12〕 `

¢%%` WaterStrip = sqrt(6 * WaterMoment / (π * SealDiameter * WaterRimLimit)) =
〔213〕 mm `

¢%%` WaterRing = sqrt(WaterFactor * WaterMoment / (Bore * WaterRimLimit)) =
〔317〕 mm `

¢%%` WaterRimStress = WaterFactor * WaterMoment / (Bore * WaterDepth^2) = 〔118〕 MPa `

## Steam dome

Check the selected count against the calculated bolt demand. Count, diameter,
pitch circle and thickness are fixed layout inputs.

¢` SteamBoltLimit = 200 'MPa' `

¢` SteamRimLimit = 80 'MPa' `

¢` SteamCount = 20 `

¢` SteamCircle = 980 mm `

¢` SteamOutside = 1150 mm `

¢` SteamDepth = 420 mm `

¢%%` SteamDemand = Upper / (SteamBoltLimit * Area) = 〔18.2〕 `

¢%%` SteamForce = Upper / SteamCount = 〔793〕 kN `

¢%%` SteamStress = SteamForce / Area = 〔182〕 MPa `

¢%%` SteamBearing = 4 * SteamForce / (π * (Pad^2 - Hole^2)) = 〔76〕 MPa `

¢%%` SteamClear = SteamCircle * sin(π / SteamCount) - Pad = 〔8.31〕 mm `

¢%%` SteamArm = (SteamCircle - SealDiameter) / 2 = 〔150〕 mm `

¢%%` SteamMoment = Upper * SteamArm + Opening * (SealDiameter - Bore) / 2 =
〔2,486,827〕 N·m `

¢%%` SteamRatio = SteamOutside / Bore = 〔1.74〕 `

¢%%` SteamFactor = (0.66845 + 5.7169 * SteamRatio^2 * ln(SteamRatio) / (ln(10) *
(SteamRatio^2 - 1))) / (SteamRatio - 1) = 〔3.67〕 `

¢%%` SteamStrip = sqrt(6 * SteamMoment / (π * SealDiameter * SteamRimLimit)) =
〔295〕 mm `

¢%%` SteamRing = sqrt(SteamFactor * SteamMoment / (Bore * SteamRimLimit)) =
〔416〕 mm `

¢%%` SteamRimStress = SteamFactor * SteamMoment / (Bore * SteamDepth^2) = 〔78.4〕 MPa `
