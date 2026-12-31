---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# Individually sealed center bolts

¢` format = "h3" `

One double-lobed cover per service. Compare two load models with the physical
strip left between bores. The example uses a trial M130 bolt and an
external-pressure metal face seal. See the report for sizing assumptions and
the full sweep. No central bolt arrangement is selected.

¢` Pressure = 30 'MPa' `

¢` Field = 2214 mm `

¢` Strip = 175 mm `

¢` Nominal = 130 mm `

¢` Thread = 6 mm `

¢` Clearance = 10 mm `

¢` Land = 5 mm `

¢` Groove = 5.08 mm `

¢` Scatter = 0.1 `

¢` Flats = 185 mm `

¢` Socket = 226 mm `

¢` Seating = 61.29439233625984 N/mm `

¢%%` Factor = (1 + Scatter) / (1 - Scatter) = 〔1.22〕 `

¢%%` Area = π * (Nominal - 0.9382 * Thread)^2 / 4 = 〔12,149〕 mm2 `

¢%%` Hole = Nominal + Clearance = 〔140〕 mm `

¢%%` Mean = Hole + 2 * Land + Groove = 〔155〕 mm `

¢%%` Footprint = Mean + Groove + 2 * Land = 〔170〕 mm `

¢%%` Traverse = Strip - Footprint = 〔4.84〕 mm `

¢%%` Seat = π * Mean * Seating = 〔29.9〕 kN `

¢%%` Credit = Pressure * π * Mean^2 / 4 = 〔567〕 kN `

¢%%` Step = Socket / 2 + Flats / sqrt(3) = 〔220〕 mm `

¢%%` Stagger = sqrt(Step^2 - Traverse^2) = 〔220〕 mm `

Use the smaller whole number of intervals plus one bolt. The stagger equation
assumes tool clearance governs and the next bolt in the same row clears.

¢%%` Intervals = (Field - Footprint) / Stagger = 〔9.3〕 `

## Water

Round demand up to a whole bolt. The trial count below is the rounded result
with full pressure credit.

¢` WaterForce = 40.080584756092506 MN `

¢` WaterLower = 32.31798807531381 MN `

¢` WaterLimit = 220 'MPa' `

¢` WaterBearing = 120 'MPa' `

¢` WaterTrial = 15 `

¢%%` WaterCapacity = WaterLimit * Area / Factor - Seat = 〔2.16〕 MN `

¢%%` WaterGross = WaterForce / WaterCapacity = 〔18.6〕 `

¢%%` WaterRelieved = WaterForce / (WaterCapacity + Credit) = 〔14.7〕 `

¢%%` WaterLowCount = WaterLower / (WaterCapacity + Credit) = 〔11.9〕 `

¢%%` WaterBoltLoad = (WaterForce / WaterTrial - Credit + Seat) * Factor = 〔2.61〕 MN `

¢%%` WaterPad = sqrt(Hole^2 + 4 * WaterBoltLoad / (π * WaterBearing)) = 〔217〕 mm `

## Steam

Round demand up to a whole bolt. The trial count below is the rounded result
with full pressure credit.

¢` SteamForce = 41.60344194637502 MN `

¢` SteamLower = 33.7018294386423 MN `

¢` SteamLimit = 200 'MPa' `

¢` SteamBearing = 80 'MPa' `

¢` SteamTrial = 17 `

¢%%` SteamCapacity = SteamLimit * Area / Factor - Seat = 〔1.96〕 MN `

¢%%` SteamGross = SteamForce / SteamCapacity = 〔21.2〕 `

¢%%` SteamRelieved = SteamForce / (SteamCapacity + Credit) = 〔16.5〕 `

¢%%` SteamLowCount = SteamLower / (SteamCapacity + Credit) = 〔13.3〕 `

¢%%` SteamBoltLoad = (SteamForce / SteamTrial - Credit + Seat) * Factor = 〔2.34〕 MN `

¢%%` SteamPad = sqrt(Hole^2 + 4 * SteamBoltLoad / (π * SteamBearing)) = 〔238〕 mm `
