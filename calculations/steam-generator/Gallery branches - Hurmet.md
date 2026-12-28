---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Coolant connections for six steam generators

¢` format = "h3" `

Preliminary dimensions for the raised annex. Nominal full load is divided
between three circuits and two generators per circuit. The high branch case
assigns 60% of one circuit to a single generator as a sensitivity.

¢` Plant = 18500 kg/s `

¢` Circuits = 3 `

¢` UnitsPerLoop = 2 `

¢` Limit = 3 m/s `

¢` HighShare = 0.6 `

¢` StepSize = 25 mm `

¢` Previous = 620 mm `

¢` Main = 1425 mm `

¢` Wall = 25 mm `

¢%%` LoopMass = Plant / Circuits = 〔6,167〕 kg/s `

¢%%` UnitMass = LoopMass / UnitsPerLoop = 〔3,083〕 kg/s `

¢` Intercept = 2112.68 kg/m3 `

¢` Slope = 0.5635 kg/m3/K `

## Hot salt

¢` HotTemp = 890 K `

¢` HotCover = 400 mm `

¢%%` HotDensity = Intercept - Slope * HotTemp = 〔1,611〕 kg/m3 `

¢%%` HotFlow = UnitMass / HotDensity = 〔1.91〕 m3/s `

¢%%` HotMinimum = sqrt(4 * HotFlow / (pi * Limit)) = 〔901〕 mm `

¢%%` HotHighMinimum = sqrt(4 * HighShare * LoopMass / (pi * HotDensity * Limit))
= 〔987〕 mm `

¢%%` HotMainMinimum = sqrt(4 * LoopMass / (pi * HotDensity * Limit)) = 〔1,275〕 mm `

## Cold salt

¢` ColdTemp = 810 K `

¢` ColdCover = 350 mm `

¢%%` ColdDensity = Intercept - Slope * ColdTemp = 〔1,656〕 kg/m3 `

¢%%` ColdFlow = UnitMass / ColdDensity = 〔1.86〕 m3/s `

¢%%` ColdMinimum = sqrt(4 * ColdFlow / (pi * Limit)) = 〔889〕 mm `

¢%%` ColdHighMinimum = sqrt(4 * HighShare * LoopMass / (pi * ColdDensity *
Limit)) = 〔974〕 mm `

¢%%` ColdMainMinimum = sqrt(4 * LoopMass / (pi * ColdDensity * Limit)) = 〔1,257〕 mm `

## Common branch bore and insulation envelopes

¢%%` Bore = ceil(max(HotHighMinimum, ColdHighMinimum) / StepSize) * StepSize =
〔1,000〕 mm `

¢%%` Bare = Bore + 2 * Wall = 〔1,050〕 mm `

¢%%` HotOldSpeed = 4 * HotFlow / (pi * Previous^2) = 〔6.34〕 m/s `

¢%%` HotSpeed = 4 * HotFlow / (pi * Bore^2) = 〔2.44〕 m/s `

¢%%` HotHighSpeed = 4 * HighShare * LoopMass / (pi * HotDensity * Bore^2) =
〔2.92〕 m/s `

¢%%` HotMainSpeed = 4 * LoopMass / (pi * HotDensity * Main^2) = 〔2.4〕 m/s `

¢%%` HotJacket = Bare + 2 * HotCover = 〔1,850〕 mm `

¢%%` HotMainJacket = Main + 2 * (Wall + HotCover) = 〔2,275〕 mm `

¢%%` ColdOldSpeed = 4 * ColdFlow / (pi * Previous^2) = 〔6.17〕 m/s `

¢%%` ColdSpeed = 4 * ColdFlow / (pi * Bore^2) = 〔2.37〕 m/s `

¢%%` ColdHighSpeed = 4 * HighShare * LoopMass / (pi * ColdDensity * Bore^2) =
〔2.84〕 m/s `

¢%%` ColdMainSpeed = 4 * LoopMass / (pi * ColdDensity * Main^2) = 〔2.33〕 m/s `

¢%%` ColdJacket = Bare + 2 * ColdCover = 〔1,750〕 mm `

¢%%` ColdMainJacket = Main + 2 * (Wall + ColdCover) = 〔2,175〕 mm `

Wall and insulation are inherited layout allowances. This checks average bore
velocities only. It does not rate the pipe, tees, supports or pump suction
conditions.
