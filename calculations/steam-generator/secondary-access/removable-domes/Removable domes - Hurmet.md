---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# Individual water and steam domes

¢` format = "h3" `

Geometry and static load comparison for one section of a five-section module.
Use the report for assumptions and interference checks. Recompute the selected
pattern, depths and integrated volumes in estimate.py after a geometry change.

## Seal and opening force

¢` Pressure = 30 'MPa' `

¢` Width = 508 mm `

¢` Length = 428.8 mm `

¢` Offset = 10 mm `

¢` Seal = 364.2638173127 N/mm `

¢` Scatter = 0.1 `

¢` Density = 7850 kg/m3 `

¢` Diameter = 64 mm `

¢` Thread = 6 mm `

¢` Hole = 74 mm `

¢` Pad = 120 mm `

¢` Gap = 8 mm `

¢` Edge = 10 mm `

¢%%` Across = Width + 2 * Offset = 〔528〕 mm `

¢%%` Along = Length + 2 * Offset = 〔449〕 mm `

¢%%` Perimeter = 2 * (Across + Along) = 〔1,954〕 mm `

¢%%` Opening = Pressure * Across * Along = 〔7.11〕 MN `

¢%%` Seating = Seal * Perimeter = 〔0.712〕 MN `

¢%%` Upper = (Opening + Seating) * (1 + Scatter) / (1 - Scatter) = 〔9.56〕 MN `

¢%%` Line = Upper / Perimeter = 〔4,893〕 N/mm `

¢%%` Tensile = π * (Diameter - 0.9382 * Thread)^2 / 4 = 〔2,676〕 mm2 `

## Water cover

Intervals along the two sides count each corner bolt once. The shell volumes and
intersection with the flange come from integration of the curved profiles.

¢` WaterLimit = 120 'MPa' `

¢` WaterBoltLimit = 220 'MPa' `

¢` WaterWall = 44.4 mm `

¢` WaterHorizontal = 5 `

¢` WaterVertical = 4 `

¢` WaterDepth = 160 mm `

¢` WaterSlot = 740.9 mm `

¢` WaterInside = 28813386.786195226 mm3 `

¢` WaterOutside = 49921490.903427675 mm3 `

¢` WaterOverlap = 43197344.953622065 mm3 `

¢%%` WaterCount = 2 * (WaterHorizontal + WaterVertical) = 〔18〕 `

¢%%` WaterLoad = Line * max(Across / WaterHorizontal, Along / WaterVertical) =
〔549〕 kN `

¢%%` WaterStress = WaterLoad / Tensile = 〔205〕 MPa `

¢%%` WaterBearing = 4 * WaterLoad / (π * (Pad^2 - Hole^2)) = 〔78.3〕 MPa `

¢%%` WaterAxis = WaterWall + Pad / 2 + Gap = 〔112〕 mm `

¢%%` WaterRim = WaterAxis + Pad / 2 + Edge = 〔182〕 mm `

¢%%` WaterWidth = Width + 2 * WaterRim = 〔873〕 mm `

¢%%` WaterLength = Length + 2 * WaterRim = 〔794〕 mm `

¢%%` WaterExcess = WaterWidth - WaterSlot = 〔132〕 mm `

¢%%` WaterPitch = max((Width + 2 * WaterAxis) / WaterHorizontal, (Length + 2 *
WaterAxis) / WaterVertical) = 〔163〕 mm `

¢%%` WaterNet = WaterRim - Hole = 〔108〕 mm `

¢%%` WaterRoot = sqrt(6 * Line * (WaterAxis - Offset) / WaterLimit) = 〔158〕 mm `

¢%%` WaterShear = 1.5 * sqrt(3) * WaterLoad / (2 * WaterLimit * WaterNet) =
〔54.8〕 mm `

¢%%` WaterBridge = sqrt(6 * Line * WaterPitch^2 / (8 * WaterLimit * WaterNet)) =
〔86.8〕 mm `

¢%%` WaterShell = Density * (WaterOutside - WaterInside) = 〔166〕 kg `

¢%%` WaterFlange = Density * ((WaterWidth * WaterLength - WaterCount * π *
Hole^2 / 4) * WaterDepth - WaterOverlap) = 〔434〕 kg `

¢%%` WaterMass = WaterShell + WaterFlange = 〔599〕 kg `

## Steam cover

Intervals along the two sides count each corner bolt once. The shell volumes and
intersection with the flange come from integration of the curved profiles.

¢` SteamLimit = 80 'MPa' `

¢` SteamBoltLimit = 200 'MPa' `

¢` SteamWall = 73.7 mm `

¢` SteamHorizontal = 5 `

¢` SteamVertical = 5 `

¢` SteamDepth = 220 mm `

¢` SteamSlot = 770.2 mm `

¢` SteamInside = 28813386.786195226 mm3 `

¢` SteamOutside = 68340465.70939793 mm3 `

¢` SteamOverlap = 65848017.16527031 mm3 `

¢%%` SteamCount = 2 * (SteamHorizontal + SteamVertical) = 〔20〕 `

¢%%` SteamLoad = Line * max(Across / SteamHorizontal, Along / SteamVertical) =
〔517〕 kN `

¢%%` SteamStress = SteamLoad / Tensile = 〔193〕 MPa `

¢%%` SteamBearing = 4 * SteamLoad / (π * (Pad^2 - Hole^2)) = 〔73.7〕 MPa `

¢%%` SteamAxis = SteamWall + Pad / 2 + Gap = 〔142〕 mm `

¢%%` SteamRim = SteamAxis + Pad / 2 + Edge = 〔212〕 mm `

¢%%` SteamWidth = Width + 2 * SteamRim = 〔931〕 mm `

¢%%` SteamLength = Length + 2 * SteamRim = 〔852〕 mm `

¢%%` SteamExcess = SteamWidth - SteamSlot = 〔161〕 mm `

¢%%` SteamPitch = max((Width + 2 * SteamAxis) / SteamHorizontal, (Length + 2 *
SteamAxis) / SteamVertical) = 〔158〕 mm `

¢%%` SteamNet = SteamRim - Hole = 〔138〕 mm `

¢%%` SteamRoot = sqrt(6 * Line * (SteamAxis - Offset) / SteamLimit) = 〔220〕 mm `

¢%%` SteamShear = 1.5 * sqrt(3) * SteamLoad / (2 * SteamLimit * SteamNet) =
〔60.9〕 mm `

¢%%` SteamBridge = sqrt(6 * Line * SteamPitch^2 / (8 * SteamLimit * SteamNet)) =
〔91.4〕 mm `

¢%%` SteamShell = Density * (SteamOutside - SteamInside) = 〔310〕 kg `

¢%%` SteamFlange = Density * ((SteamWidth * SteamLength - SteamCount * π *
Hole^2 / 4) * SteamDepth - SteamOverlap) = 〔705〕 kg `

¢%%` SteamMass = SteamShell + SteamFlange = 〔1,016〕 kg `

## Ten modules on one rail set

¢` Clearance = 20 mm `

¢` Seam = 66 mm `

¢` Trim = 6 mm `

¢` Original = 23.594 m `

¢%%` ModuleLength = 5 * max(WaterLength, SteamLength) + 4 * Clearance = 〔4.34〕 m `

¢%%` Overall = 10 * (ModuleLength + Seam) - Trim = 〔44.1〕 m `

¢%%` Change = Overall - Original = 〔20.5〕 m `

¢%%` Bolts = 50 * (WaterCount + SteamCount) = 〔1,900〕 `

¢%%` CoverMass = 50 * (WaterMass + SteamMass) = 〔80,748〕 kg `
