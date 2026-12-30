---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Five-section module • reinforcement at the side openings

¢` format = "h3" `

Historical study, 30 December 2026. This comparison covers the earlier angled
connections and elbows. The later vertical inspection tees require a separate
assessment.

[View the comparison][1]. This area estimate reserves space and weight for
integral bosses. It does not qualify a nozzle, elbow or weld. The provisional
pressure and stresses come from the twin semicircular manifold study. The model
has two radial nozzles per service. Each axis is normal to its curved wall, 32°
from downward vertical.

## Common inputs

¢` Pressure = 30 'MPa' `

¢` Radius = 152.5 mm `

¢` Metal = 7850 kg/m3 `

¢` Bend = 155 mm `

¢` Angle = 32 `

¢%%` Phi = Angle * pi / 180 = 〔0.559〕 `

Use the Lamé bore hoop stress of a complete cylinder as a scale for the wall
thickness. Compare the full area removed in a longitudinal plane through the
nozzle with the added metal in that plane. Assume equal material strengths in
shell and boss. Give no credit for welds or excess shell or branch thickness.
The net pressure opening equals the fluid bore. A larger shell cutout would
change the result.

Base and Top are outside diameters projected normal to the branch. Height is
extra metal measured parallel to the nozzle axis. The outer profile tapers
linearly from Base to Top. The inner boundary of the added metal follows the
existing pipe OD. Need is the removed area, Added the trial area, and Ratio
compares the two. Minimum is a geometric height for the selected widths only.
Neither Ratio nor Minimum establishes an allowable load or a code margin.

## Feedwater per connection

The assumed stress applies at 325 °C. Drop is the vertical distance from the
half-shell axis to the horizontal branch centerline.

¢` WaterStress = 120 'MPa' `

¢` WaterShell = 44.4 mm `

¢` WaterPort = 65 mm `

¢` WaterOutside = 90 mm `

¢` WaterBase = 176 mm `

¢` WaterTop = 144 mm `

¢` WaterHeight = 45 mm `

¢` WaterDrop = 354.6 mm `

¢%%` WaterWall = Radius * (sqrt((WaterStress + Pressure) / (WaterStress -
Pressure)) - 1) = 〔44.4〕 mm `

¢%%` WaterNeck = (WaterOutside - WaterPort) / 2 = 〔12.5〕 mm `

¢%%` WaterNeckScale = WaterPort * WaterWall / (2 * Radius) = 〔9.46〕 mm `

¢%%` WaterNeed = WaterShell * WaterPort = 〔2,886〕 mm2 `

¢%%` WaterWidth = (WaterBase + WaterTop) / 2 - WaterOutside = 〔70〕 mm `

¢%%` WaterMinimum = WaterNeed / WaterWidth = 〔41.2〕 mm `

¢%%` WaterAdded = WaterWidth * WaterHeight = 〔3,150〕 mm2 `

¢%%` WaterRatio = WaterAdded / WaterNeed = 〔1.09〕 `

¢%%` WaterStraight = (WaterDrop - Bend * (1 - sin(Phi))) / cos(Phi) - Radius -
WaterShell = 〔135〕 mm `

¢%%` WaterRemaining = WaterStraight - WaterHeight = 〔90.3〕 mm `

¢%%` WaterMass = Metal * pi * WaterHeight * ((WaterBase^2 + WaterBase *
WaterTop + WaterTop^2) / 3 - WaterOutside^2) / 4 = 〔4.88〕 kg `

## Steam per connection

The assumed stress applies at 600 °C. Drop is the vertical distance from the
half-shell axis to the horizontal branch centerline.

¢` SteamStress = 80 'MPa' `

¢` SteamShell = 73.7 mm `

¢` SteamPort = 75 mm `

¢` SteamOutside = 116 mm `

¢` SteamBase = 250 mm `

¢` SteamTop = 206 mm `

¢` SteamHeight = 55 mm `

¢` SteamDrop = 324.4 mm `

¢%%` SteamWall = Radius * (sqrt((SteamStress + Pressure) / (SteamStress -
Pressure)) - 1) = 〔73.7〕 mm `

¢%%` SteamNeck = (SteamOutside - SteamPort) / 2 = 〔20.5〕 mm `

¢%%` SteamNeckScale = SteamPort * SteamWall / (2 * Radius) = 〔18.1〕 mm `

¢%%` SteamNeed = SteamShell * SteamPort = 〔5,528〕 mm2 `

¢%%` SteamWidth = (SteamBase + SteamTop) / 2 - SteamOutside = 〔112〕 mm `

¢%%` SteamMinimum = SteamNeed / SteamWidth = 〔49.4〕 mm `

¢%%` SteamAdded = SteamWidth * SteamHeight = 〔6,160〕 mm2 `

¢%%` SteamRatio = SteamAdded / SteamNeed = 〔1.11〕 `

¢%%` SteamStraight = (SteamDrop - Bend * (1 - sin(Phi))) / cos(Phi) - Radius -
SteamShell = 〔70.4〕 mm `

¢%%` SteamRemaining = SteamStraight - SteamHeight = 〔15.4〕 mm `

¢%%` SteamMass = Metal * pi * SteamHeight * ((SteamBase^2 + SteamBase *
SteamTop + SteamTop^2) / 3 - SteamOutside^2) / 4 = 〔13.1〕 kg `

## Total added mass

¢%%` ModuleMass = 2 * (WaterMass + SteamMass) = 〔36〕 kg `

¢%%` GeneratorMass = 10 * ModuleMass = 〔360〕 kg `

The mass formula integrates the tapered annulus along the nozzle axis. It
excludes fillets and manufacturing stock. Remaining is straight length on the
branch axis before the elbow starts. It is not weld access.

## Limits and sources

The archived geometry uses the earlier five-section module with side
connections. The pressure basis is the [twin manifold worksheet][2]. Compare
this estimate with the [area replacement discussion][3]. This is a geometric
comparison only. Credit limits and stress checks for this half shell must be
established separately.

Verify stress allowables, material, wall tolerances, corrosion allowance,
pressure classification, weld details, creep and fatigue. Analyze the flat
sheet, curved shell, transition and elbow together under pressure, thermal and
piping loads. A thicker boss cannot remedy an undersized parent shell.

[1]: ../outputs/modular-generator/sg-five-reinforcement/index.html

[2]: ../Twin%20semicircular%20manifolds%20-%20Hurmet.md

[3]: https://www.pveng.com/using-nozzle-f-factor/
