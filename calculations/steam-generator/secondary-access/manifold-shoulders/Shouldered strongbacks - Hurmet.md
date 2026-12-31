---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# Shoulders under the manifold studs

¢` format = "h3" `

Layout comparison only. One cover per manifold. Use the accompanying report for
the load path and geometry limits. The pressure projection follows the V-clamp
trial. Mass includes the two long sides of one cover. The end rows are excluded.

¢` Pressure = 30 'MPa' `

¢` Width = 325 mm `

¢` Length = 2234 mm `

¢` Inside = 152.5 mm `

¢` Seal = 364.2638173127 N/mm `

¢` Scatter = 0.1 `

¢` Count = 10 `

¢` Thread = 6 mm `

¢` Extra = 10 mm `

¢%%` Opening = Pressure * Width * Length = 〔21.8〕 MN `

¢%%` Pitch = Length / Count = 〔223〕 mm `

¢%%` Line = (Pressure * Width / 2 + Seal) * (1 + Scatter) / (1 - Scatter) =
〔6,404〕 N/mm `

¢%%` High = Line * Pitch = 〔1.43〕 MN `

¢%%` EndLoad = Line * Width / 2 = 〔1.04〕 MN `

¢` Gap = 10 mm `

¢` Rim = 10 mm `

¢` Density = 7850 kg/m3 `

Depth is a selected trial rounded to the next 10 mm. Check it against all three
depth estimates after editing. The shell overlap is calculated from a circular
segment measured outboard of the bore tangent.

## Water

¢` WaterRadius = 196.9 mm `

¢` WaterDiameter = 100 mm `

¢` WaterPad = 180 mm `

¢` WaterPriorWidth = 240 mm `

¢` WaterPriorDepth = 230 mm `

¢` WaterDepth = 200 mm `

¢` WaterLimit = 120 'MPa' `

¢%%` WaterHole = WaterDiameter + Extra = 〔110〕 mm `

¢%%` WaterAxis = WaterRadius + Gap + WaterHole / 2 = 〔262〕 mm `

¢%%` WaterMove = WaterRadius + WaterPriorWidth / 2 - WaterAxis = 〔55〕 mm `

¢%%` WaterArm = WaterAxis - Width / 2 = 〔99.4〕 mm `

¢%%` WaterBreadth = WaterAxis + WaterPad / 2 + Rim - Inside = 〔209〕 mm `

¢%%` WaterOverall = 2 * (Inside + WaterBreadth) = 〔724〕 mm `

¢%%` WaterSegment = (WaterRadius^2 * acos(Inside / WaterRadius) - Inside *
sqrt(WaterRadius^2 - Inside^2)) / 2 = 〔3,779〕 mm2 `

¢%%` WaterRoot = sqrt(6 * Line * WaterArm / WaterLimit) = 〔178〕 mm `

¢%%` WaterShear = (1.5 * sqrt(3) * High / (2 * WaterLimit) + WaterSegment) /
(WaterBreadth - WaterHole) = 〔194〕 mm `

¢%%` WaterAlong = sqrt(6 * Line * Pitch^2 / (8 * (WaterBreadth - WaterHole) *
WaterLimit)) = 〔142〕 mm `

¢%%` WaterSeat = 4 * High / (π * (WaterPad^2 - WaterHole^2)) = 〔89.7〕 MPa `

¢%%` WaterBefore = 2 * Length * Density * ((WaterRadius + WaterPriorWidth -
Inside - π * WaterHole^2 / (4 * Pitch)) * WaterPriorDepth - WaterSegment) =
〔1,819〕 kg `

¢%%` WaterAfter = 2 * Length * Density * ((WaterBreadth - π * WaterHole^2 / (4 *
Pitch)) * WaterDepth - WaterSegment) = 〔1,038〕 kg `

¢%%` WaterLess = WaterBefore - WaterAfter = 〔781〕 kg `

## Steam

¢` SteamRadius = 226.2 mm `

¢` SteamDiameter = 110 mm `

¢` SteamPad = 200 mm `

¢` SteamPriorWidth = 260 mm `

¢` SteamPriorDepth = 310 mm `

¢` SteamDepth = 260 mm `

¢` SteamLimit = 80 'MPa' `

¢%%` SteamHole = SteamDiameter + Extra = 〔120〕 mm `

¢%%` SteamAxis = SteamRadius + Gap + SteamHole / 2 = 〔296〕 mm `

¢%%` SteamMove = SteamRadius + SteamPriorWidth / 2 - SteamAxis = 〔60〕 mm `

¢%%` SteamArm = SteamAxis - Width / 2 = 〔134〕 mm `

¢%%` SteamBreadth = SteamAxis + SteamPad / 2 + Rim - Inside = 〔254〕 mm `

¢%%` SteamOverall = 2 * (Inside + SteamBreadth) = 〔812〕 mm `

¢%%` SteamSegment = (SteamRadius^2 * acos(Inside / SteamRadius) - Inside *
sqrt(SteamRadius^2 - Inside^2)) / 2 = 〔8,520〕 mm2 `

¢%%` SteamRoot = sqrt(6 * Line * SteamArm / SteamLimit) = 〔253〕 mm `

¢%%` SteamShear = (1.5 * sqrt(3) * High / (2 * SteamLimit) + SteamSegment) /
(SteamBreadth - SteamHole) = 〔237〕 mm `

¢%%` SteamAlong = sqrt(6 * Line * Pitch^2 / (8 * (SteamBreadth - SteamHole) *
SteamLimit)) = 〔150〕 mm `

¢%%` SteamSeat = 4 * High / (π * (SteamPad^2 - SteamHole^2)) = 〔71.1〕 MPa `

¢%%` SteamBefore = 2 * Length * Density * ((SteamRadius + SteamPriorWidth -
Inside - π * SteamHole^2 / (4 * Pitch)) * SteamPriorDepth - SteamSegment) =
〔2,779〕 kg `

¢%%` SteamAfter = 2 * Length * Density * ((SteamBreadth - π * SteamHole^2 / (4 *
Pitch)) * SteamDepth - SteamSegment) = 〔1,553〕 kg `

¢%%` SteamLess = SteamBefore - SteamAfter = 〔1,226〕 kg `
