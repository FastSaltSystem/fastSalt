---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# Shared center strongback

¢` format = "h3" `

One pair per service. Two outer rails remain. A single row of studs clamps both
inner shoulders through a removable beam. Comparison only. See the report for
the assumed load path, clearances and omissions.

¢` Pressure = 30 'MPa' `

¢` Width = 325 mm `

¢` Length = 2234 mm `

¢` Inside = 152.5 mm `

¢` Seal = 364.2638173127 N/mm `

¢` Scatter = 0.1 `

¢` Count = 7 `

¢` Thread = 6 mm `

¢` Extra = 10 mm `

¢%%` Opening = Pressure * Width * Length = 〔21.8〕 MN `

¢%%` Pitch = Length / Count = 〔319〕 mm `

¢%%` Line = (Pressure * Width / 2 + Seal) * (1 + Scatter) / (1 - Scatter) =
〔6,404〕 N/mm `

¢%%` High = Line * Pitch = 〔2.04〕 MN `

¢%%` EndLoad = Line * Width / 2 = 〔1.04〕 MN `

¢%%` Combined = 2 * High = 〔4.09〕 MN `

¢` Density = 7850 kg/m3 `

¢` ShellLength = 2214 mm `

¢` TubeHole = 24.7 mm `

¢` Holes = 630 `

The comparison uses solid rectangular sections with separate bending and shear
checks. Select trial depths manually by rounding each governing depth up to 10
mm. Prior edge masses and outside widths come from the shoulder study.

## Water pair

¢` WaterRadius = 196.9 mm `

¢` WaterDiameter = 160 mm `

¢` WaterContact = 60 mm `

¢` WaterPad = 290 mm `

¢` WaterPriorWidth = 723.8 mm `

¢` WaterSheet = 214.4 mm `

¢` WaterLip = 140 mm `

¢` WaterDepth = 300 mm `

¢` WaterBridge = 350 mm `

¢` WaterPriorMass = 1037.9488395169362 kg `

¢` WaterLimit = 120 'MPa' `

¢%%` WaterArea = π * (WaterDiameter - 0.9382 * Thread)^2 / 4 = 〔18,716〕 mm2 `

¢%%` WaterStress = Combined / WaterArea = 〔218〕 MPa `

¢%%` WaterHole = WaterDiameter + Extra = 〔170〕 mm `

¢%%` WaterBearing = 4 * Combined / (π * (WaterPad^2 - WaterHole^2)) = 〔94.3〕 MPa `

¢%%` WaterOffset = WaterHole / 2 + Extra = 〔95〕 mm `

¢%%` WaterReach = WaterRadius + WaterContact / 2 + Extra = 〔237〕 mm `

¢%%` WaterArm = WaterOffset + WaterContact / 2 = 〔125〕 mm `

¢%%` WaterCenters = 2 * (WaterReach + WaterOffset) = 〔664〕 mm `

¢%%` WaterSpan = WaterPriorWidth + WaterCenters = 〔1,388〕 mm `

¢%%` WaterSaved = 2 * WaterPriorWidth - WaterSpan = 〔60〕 mm `

¢%%` WaterBreadth = 2 * (WaterOffset + WaterContact + Extra) = 〔330〕 mm `

¢%%` WaterAlong = sqrt(12 * Line * Pitch^2 / (8 * (WaterBreadth - WaterHole) *
WaterLimit)) = 〔226〕 mm `

¢%%` WaterShear = 1.5 * sqrt(3) * High / ((WaterBreadth - WaterHole) *
WaterLimit) = 〔277〕 mm `

¢%%` WaterAcross = sqrt(6 * High * WaterArm / ((Pitch - WaterHole) *
WaterLimit)) = 〔293〕 mm `

¢%%` WaterCrossShear = 1.5 * sqrt(3) * High / ((Pitch - WaterHole) * WaterLimit)
= 〔297〕 mm `

¢%%` WaterBridgeBend = sqrt(3 * High * (WaterCenters - Width) / ((Pitch -
WaterHole) * WaterLimit)) = 〔341〕 mm `

¢%%` WaterSegment = (WaterRadius^2 * acos(Inside / WaterRadius) - Inside *
sqrt(WaterRadius^2 - Inside^2)) / 2 = 〔3,779〕 mm2 `

¢%%` WaterBeam = (WaterBreadth - π * WaterHole^2 / (4 * Pitch)) * WaterDepth *
Length * Density = 〔1,362〕 kg `

¢%%` WaterShoulders = 2 * ((WaterReach - Inside) * WaterLip - WaterSegment) *
Length * Density = 〔282〕 kg `

¢%%` WaterShells = π * (WaterRadius^2 - Inside^2) * ShellLength * Density =
〔847〕 kg `

¢%%` WaterOriginalSheet = (2 * WaterPriorWidth * Length - Holes * π * TubeHole^2
/ 4) * WaterSheet * Density = 〔4,935〕 kg `

¢%%` WaterOriginal = WaterOriginalSheet + WaterShells + 2 * WaterPriorMass =
〔7,858〕 kg `

¢%%` WaterShared = WaterOriginalSheet - WaterSaved * Length * WaterSheet *
Density + WaterShells + WaterPriorMass + WaterShoulders + WaterBeam = 〔8,238〕 kg `

¢%%` WaterChange = WaterShared - WaterOriginal = 〔380〕 kg `

¢%%` WaterThickening = (WaterCenters - Width) * (WaterBridge - WaterSheet) *
Length * Density = 〔806〕 kg `

## Steam pair

¢` SteamRadius = 226.2 mm `

¢` SteamDiameter = 170 mm `

¢` SteamContact = 90 mm `

¢` SteamPad = 315 mm `

¢` SteamPriorWidth = 812.4 mm `

¢` SteamSheet = 284.6 mm `

¢` SteamLip = 210 mm `

¢` SteamDepth = 480 mm `

¢` SteamBridge = 500 mm `

¢` SteamPriorMass = 1553.06263785036 kg `

¢` SteamLimit = 80 'MPa' `

¢%%` SteamArea = π * (SteamDiameter - 0.9382 * Thread)^2 / 4 = 〔21,220〕 mm2 `

¢%%` SteamStress = Combined / SteamArea = 〔193〕 MPa `

¢%%` SteamHole = SteamDiameter + Extra = 〔180〕 mm `

¢%%` SteamBearing = 4 * Combined / (π * (SteamPad^2 - SteamHole^2)) = 〔77.9〕 MPa `

¢%%` SteamOffset = SteamHole / 2 + Extra = 〔100〕 mm `

¢%%` SteamReach = SteamRadius + SteamContact / 2 + Extra = 〔281〕 mm `

¢%%` SteamArm = SteamOffset + SteamContact / 2 = 〔145〕 mm `

¢%%` SteamCenters = 2 * (SteamReach + SteamOffset) = 〔762〕 mm `

¢%%` SteamSpan = SteamPriorWidth + SteamCenters = 〔1,575〕 mm `

¢%%` SteamSaved = 2 * SteamPriorWidth - SteamSpan = 〔50〕 mm `

¢%%` SteamBreadth = 2 * (SteamOffset + SteamContact + Extra) = 〔400〕 mm `

¢%%` SteamAlong = sqrt(12 * Line * Pitch^2 / (8 * (SteamBreadth - SteamHole) *
SteamLimit)) = 〔236〕 mm `

¢%%` SteamShear = 1.5 * sqrt(3) * High / ((SteamBreadth - SteamHole) *
SteamLimit) = 〔302〕 mm `

¢%%` SteamAcross = sqrt(6 * High * SteamArm / ((Pitch - SteamHole) *
SteamLimit)) = 〔400〕 mm `

¢%%` SteamCrossShear = 1.5 * sqrt(3) * High / ((Pitch - SteamHole) * SteamLimit)
= 〔477〕 mm `

¢%%` SteamBridgeBend = sqrt(3 * High * (SteamCenters - Width) / ((Pitch -
SteamHole) * SteamLimit)) = 〔491〕 mm `

¢%%` SteamSegment = (SteamRadius^2 * acos(Inside / SteamRadius) - Inside *
sqrt(SteamRadius^2 - Inside^2)) / 2 = 〔8,520〕 mm2 `

¢%%` SteamBeam = (SteamBreadth - π * SteamHole^2 / (4 * Pitch)) * SteamDepth *
Length * Density = 〔2,696〕 kg `

¢%%` SteamShoulders = 2 * ((SteamReach - Inside) * SteamLip - SteamSegment) *
Length * Density = 〔649〕 kg `

¢%%` SteamShells = π * (SteamRadius^2 - Inside^2) * ShellLength * Density =
〔1,524〕 kg `

¢%%` SteamOriginalSheet = (2 * SteamPriorWidth * Length - Holes * π * TubeHole^2
/ 4) * SteamSheet * Density = 〔7,435〕 kg `

¢%%` SteamOriginal = SteamOriginalSheet + SteamShells + 2 * SteamPriorMass =
〔12,065〕 kg `

¢%%` SteamShared = SteamOriginalSheet - SteamSaved * Length * SteamSheet *
Density + SteamShells + SteamPriorMass + SteamShoulders + SteamBeam = 〔13,607〕 kg `

¢%%` SteamChange = SteamShared - SteamOriginal = 〔1,542〕 kg `

¢%%` SteamThickening = (SteamCenters - Width) * (SteamBridge - SteamSheet) *
Length * Density = 〔1,652〕 kg `

## Water long-side hardware

Nominal shanks with two threads beyond the nut. Tapped length replaces steel in
the sheet. Short ends are excluded throughout.

¢` WaterOuterStud = 100 mm `

¢` WaterOuterGrip = 200 mm `

¢` WaterOuterFlat = 145 mm `

¢` WaterCenterFlat = 230 mm `

¢%%` WaterOldSet = Density * (π * WaterOuterStud^2 * (WaterOuterGrip + 2 *
Thread) / 4 + sqrt(3) * WaterOuterFlat^2 * 0.8 * WaterOuterStud / 2) = 〔24.5〕 kg `

¢%%` WaterNewSet = Density * (π * WaterDiameter^2 * (WaterDepth + WaterLip + 2 *
Thread) / 4 + sqrt(3) * WaterCenterFlat^2 * 0.8 * WaterDiameter / 2) = 〔117〕 kg `

¢%%` WaterHardwareChange = Count * WaterNewSet - 20 * WaterOldSet = 〔332〕 kg `

¢%%` WaterTotalChange = WaterChange + WaterHardwareChange = 〔712〕 kg `

¢` WaterLightDepth = 280 mm `

¢%%` WaterLightChange = WaterTotalChange - (WaterDepth - WaterLightDepth) *
(WaterBeam / WaterDepth + Count * π * WaterDiameter^2 * Density / 4) = 〔599〕 kg `

## Steam long-side hardware

Nominal shanks with two threads beyond the nut. Tapped length replaces steel in
the sheet. Short ends are excluded throughout.

¢` SteamOuterStud = 110 mm `

¢` SteamOuterGrip = 260 mm `

¢` SteamOuterFlat = 155 mm `

¢` SteamCenterFlat = 240 mm `

¢%%` SteamOldSet = Density * (π * SteamOuterStud^2 * (SteamOuterGrip + 2 *
Thread) / 4 + sqrt(3) * SteamOuterFlat^2 * 0.8 * SteamOuterStud / 2) = 〔34.7〕 kg `

¢%%` SteamNewSet = Density * (π * SteamDiameter^2 * (SteamDepth + SteamLip + 2 *
Thread) / 4 + sqrt(3) * SteamCenterFlat^2 * 0.8 * SteamDiameter / 2) = 〔178〕 kg `

¢%%` SteamHardwareChange = Count * SteamNewSet - 20 * SteamOldSet = 〔555〕 kg `

¢%%` SteamTotalChange = SteamChange + SteamHardwareChange = 〔2,097〕 kg `

¢` SteamLightDepth = 310 mm `

¢%%` SteamLightChange = SteamTotalChange - (SteamDepth - SteamLightDepth) *
(SteamBeam / SteamDepth + Count * π * SteamDiameter^2 * Density / 4) = 〔931〕 kg `

## Five-section module

¢%%` Difference = WaterTotalChange + SteamTotalChange = 〔2,809〕 kg `

¢%%` WithBridge = Difference + WaterThickening + SteamThickening = 〔5,267〕 kg `
