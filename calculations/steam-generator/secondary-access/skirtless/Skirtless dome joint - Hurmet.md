---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# Skirtless hemispherical covers

¢` format = "h3" `

The dimensions and ring reactions below come from coupled.py. Run check.py and
report.py to change geometry or stiffness. This sheet checks load balance and
reference stress ratios independently. See the comparison for model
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

¢%%` Opening = Pressure * π * SealDiameter^2 / 4 = 〔10.9〕 MN `

¢%%` SealLoad = π * SealDiameter * SealLine = 〔0.778〕 MN `

¢%%` Retained = Opening + SealLoad = 〔11.7〕 MN `

¢%%` Nominal = Retained / ((1 - Loss) * (1 - Scatter)) = 〔14.4〕 MN `

¢%%` Upper = Nominal * (1 + Scatter) = 〔15.9〕 MN `

¢%%` Area = π * (Diameter - 0.9382 * Thread)^2 / 4 = 〔4,344〕 mm2 `

## Water side

Reference stresses and elastic results for 0.30 mm initial clearance and 50
MN/mm gasket stiffness. The section stresses are maxima across assembly and
both pressure cases. Reactions below are for the low preload pressure case.

¢` WaterCount = 18 `

¢` WaterSheet = 420 mm `

¢` WaterRim = 230 mm `

¢` WaterWall = 90 mm `

¢` WaterMetalReference = 120 'MPa' `

¢` WaterBoltReference = 220 'MPa' `

¢` WaterForce = 13.06665095899083 'MN' `

¢` WaterLand = 0.5762986406303751 'MN' `

¢` WaterSheetStress = 105.23148556780563 'MPa' `

¢` WaterRimStress = 86.01934984550326 'MPa' `

¢` WaterDomeStress = 111.0033085759341 'MPa' `

¢%%` WaterStack = WaterSheet + WaterRim = 〔650〕 mm `

¢%%` WaterSeat = WaterForce - Opening - WaterLand = 〔1.6〕 MN `

¢%%` WaterBoltStress = Upper / (WaterCount * Area) = 〔203〕 MPa `

¢%%` WaterSheetRatio = WaterSheetStress / WaterMetalReference = 〔0.877〕 `

¢%%` WaterRimRatio = WaterRimStress / WaterMetalReference = 〔0.717〕 `

¢%%` WaterDomeRatio = WaterDomeStress / WaterMetalReference = 〔0.925〕 `

## Steam side

Reference stresses and elastic results for 0.30 mm initial clearance and 50
MN/mm gasket stiffness. The section stresses are maxima across assembly and
both pressure cases. Reactions below are for the low preload pressure case.

¢` SteamCount = 20 `

¢` SteamSheet = 570 mm `

¢` SteamRim = 330 mm `

¢` SteamWall = 155 mm `

¢` SteamMetalReference = 80 'MPa' `

¢` SteamBoltReference = 200 'MPa' `

¢` SteamForce = 13.133326499448069 'MN' `

¢` SteamLand = 0.0 'MN' `

¢` SteamSheetStress = 76.66578976848386 'MPa' `

¢` SteamRimStress = 70.01286535117472 'MPa' `

¢` SteamDomeStress = 75.32396127477811 'MPa' `

¢%%` SteamStack = SteamSheet + SteamRim = 〔900〕 mm `

¢%%` SteamSeat = SteamForce - Opening - SteamLand = 〔2.24〕 MN `

¢%%` SteamBoltStress = Upper / (SteamCount * Area) = 〔182〕 MPa `

¢%%` SteamSheetRatio = SteamSheetStress / SteamMetalReference = 〔0.958〕 `

¢%%` SteamRimRatio = SteamRimStress / SteamMetalReference = 〔0.875〕 `

¢%%` SteamDomeRatio = SteamDomeStress / SteamMetalReference = 〔0.942〕 `
