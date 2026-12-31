---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# Double-lobed manifold with an internal tie

¢` format = "h3" `

One pair of like-service covers per calculation. A solid central spine
represents the space available for an internal restraint. Its joint is
unresolved. See the report for assumptions, non-fitting cases and handling
allowances.

¢` Pressure = 30 'MPa' `

¢` Length = 2234 mm `

¢` Field = 2214 mm `

¢` Spacing = 480 mm `

¢` Bore = 305 mm `

¢` Single = 325 mm `

¢` Density = 7850 kg/m3 `

¢` Seal = 364.2638173127 N/mm `

¢` Row = 49.2 mm `

¢` Tube = 24.7 mm `

¢` Holes = 630 `

¢` OldEnd = 40 mm `

¢` Margin = 10 mm `

¢%%` Width = Single + Spacing = 〔805〕 mm `

¢%%` Half = Width / 2 = 〔403〕 mm `

¢%%` Gap = Spacing - Bore = 〔175〕 mm `

¢%%` Thrust = Pressure * Width * Length = 〔54〕 MN `

¢%%` Gasket = 2 * (Width + Length) * Seal = 〔2.21〕 MN `

¢%%` Fraction = (Row - Tube) / Row = 〔0.498〕 `

## Water

¢` WaterLimit = 120 'MPa' `

¢` WaterPrior = 723.8 mm `

¢` WaterStud = 100 mm `

¢` WaterDepth = 200 mm `

¢` WaterPlate = 300 mm `

¢` WaterRadius = 196.9 mm `

¢` WaterSides = 1037.9488395169362 kg `

¢` WaterFastener = 24.505335859208927 kg `

¢%%` WaterBreadth = WaterPrior + Spacing = 〔1,204〕 mm `

¢%%` WaterOverall = Length + WaterPrior - Single = 〔2,633〕 mm `

¢%%` WaterSpan = WaterBreadth / 2 - WaterStud = 〔502〕 mm `

¢%%` WaterOutside = Pressure * Half^2 / (2 * WaterSpan) = 〔4,842〕 N/mm `

¢%%` WaterCenter = 2 * (Pressure * Half - WaterOutside) = 〔14,466〕 N/mm `

¢%%` WaterReaction = WaterCenter * Length = 〔32.3〕 MN `

¢%%` WaterRequired = WaterCenter * Length / (Field * WaterLimit) = 〔122〕 mm `

¢%%` WaterContinuous = (Pressure * Width - Pressure * Half^3 * (4 * WaterSpan -
Half) / (4 * WaterSpan^3)) * Length / (Field * WaterLimit) = 〔151〕 mm `

¢%%` WaterFullForce = WaterContinuous * WaterLimit * Field = 〔40.1〕 MN `

¢%%` WaterKeyHeight = sqrt(3) * WaterContinuous / 2 = 〔131〕 mm `

¢%%` WaterCapture = 2 * WaterContinuous = 〔302〕 mm `

¢%%` WaterExtraStock = (WaterCapture - Gap) * Field * WaterDepth * Density =
〔440〕 kg `

¢%%` WaterSheetCheck = sqrt(6 * WaterCenter^2 / (8 * Pressure * WaterLimit *
Fraction)) = 〔296〕 mm `

¢%%` WaterSegment = (WaterRadius^2 * acos(Bore / (2 * WaterRadius)) - Bore / 2 *
sqrt(WaterRadius^2 - (Bore / 2)^2)) / 2 = 〔3,779〕 mm2 `

¢%%` WaterSpine = (Gap * WaterDepth - 2 * WaterSegment) * Field * Density =
〔477〕 kg `

¢%%` WaterLobes = π * (WaterRadius^2 - (Bore / 2)^2) * Field * Density = 〔847〕 kg `

¢%%` WaterRails = WaterSides - (Length - Field) * (WaterPrior - Bore) *
WaterDepth * Density = 〔1,025〕 kg `

¢%%` WaterEnds = ((WaterOverall - Field) * WaterBreadth - 8 * π * (WaterStud +
Margin)^2 / 4) * WaterDepth * Density = 〔672〕 kg `

¢%%` WaterCover = WaterSpine + WaterLobes + WaterRails + WaterEnds = 〔3,021〕 kg `

¢%%` WaterFixed = (WaterOverall * WaterBreadth - Holes * π * Tube^2 / 4) *
WaterPlate * Density = 〔6,753〕 kg `

¢%%` WaterAssembly = WaterCover + WaterFixed + 28 * WaterFastener = 〔10,460〕 kg `

¢%%` WaterPriorPlateCheck = sqrt(6 * Pressure * (2 * (WaterPrior - 2 *
WaterStud) * Single - Single^2) / (8 * WaterLimit * Fraction)) = 〔297〕 mm `

## Steam

¢` SteamLimit = 80 'MPa' `

¢` SteamPrior = 812.4 mm `

¢` SteamStud = 110 mm `

¢` SteamDepth = 260 mm `

¢` SteamPlate = 380 mm `

¢` SteamRadius = 226.2 mm `

¢` SteamSides = 1553.06263785036 kg `

¢` SteamFastener = 34.66444875082972 kg `

¢%%` SteamBreadth = SteamPrior + Spacing = 〔1,292〕 mm `

¢%%` SteamOverall = Length + SteamPrior - Single = 〔2,721〕 mm `

¢%%` SteamSpan = SteamBreadth / 2 - SteamStud = 〔536〕 mm `

¢%%` SteamOutside = Pressure * Half^2 / (2 * SteamSpan) = 〔4,532〕 N/mm `

¢%%` SteamCenter = 2 * (Pressure * Half - SteamOutside) = 〔15,086〕 N/mm `

¢%%` SteamReaction = SteamCenter * Length = 〔33.7〕 MN `

¢%%` SteamRequired = SteamCenter * Length / (Field * SteamLimit) = 〔190〕 mm `

¢%%` SteamContinuous = (Pressure * Width - Pressure * Half^3 * (4 * SteamSpan -
Half) / (4 * SteamSpan^3)) * Length / (Field * SteamLimit) = 〔235〕 mm `

¢%%` SteamFullForce = SteamContinuous * SteamLimit * Field = 〔41.6〕 MN `

¢%%` SteamKeyHeight = sqrt(3) * SteamContinuous / 2 = 〔203〕 mm `

¢%%` SteamCapture = 2 * SteamContinuous = 〔470〕 mm `

¢%%` SteamExtraStock = (SteamCapture - Gap) * Field * SteamDepth * Density =
〔1,332〕 kg `

¢%%` SteamSheetCheck = sqrt(6 * SteamCenter^2 / (8 * Pressure * SteamLimit *
Fraction)) = 〔378〕 mm `

¢%%` SteamSegment = (SteamRadius^2 * acos(Bore / (2 * SteamRadius)) - Bore / 2 *
sqrt(SteamRadius^2 - (Bore / 2)^2)) / 2 = 〔8,520〕 mm2 `

¢%%` SteamSpine = (Gap * SteamDepth - 2 * SteamSegment) * Field * Density =
〔495〕 kg `

¢%%` SteamLobes = π * (SteamRadius^2 - (Bore / 2)^2) * Field * Density = 〔1,524〕 kg `

¢%%` SteamRails = SteamSides - (Length - Field) * (SteamPrior - Bore) *
SteamDepth * Density = 〔1,532〕 kg `

¢%%` SteamEnds = ((SteamOverall - Field) * SteamBreadth - 8 * π * (SteamStud +
Margin)^2 / 4) * SteamDepth * Density = 〔1,154〕 kg `

¢%%` SteamCover = SteamSpine + SteamLobes + SteamRails + SteamEnds = 〔4,705〕 kg `

¢%%` SteamFixed = (SteamOverall * SteamBreadth - Holes * π * Tube^2 / 4) *
SteamPlate * Density = 〔9,591〕 kg `

¢%%` SteamAssembly = SteamCover + SteamFixed + 28 * SteamFastener = 〔15,266〕 kg `

¢%%` SteamPriorPlateCheck = sqrt(6 * Pressure * (2 * (SteamPrior - 2 *
SteamStud) * Single - Single^2) / (8 * SteamLimit * Fraction)) = 〔397〕 mm `
