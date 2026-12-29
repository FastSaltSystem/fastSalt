---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Single center partition with seven steam columns per side

¢` format = "h3" `

Compare a pair of quarter shells joined at a single central partition with the
[three-passage estimate][1]. All masses are for one generator with one
feedwater and one steam bank. This is a material and clearance estimate at
trial stresses. It does not establish pressure capacity.

## Staggered tube pattern

Retain the [previous model][2] row spacing, end pitch within each half, nominal
edge land and length. Number the thirteen intervening slots from 1 to 13 across
one leg. Alternate air slots 2, 5, 9, 12 with 3, 6, 8, 11. Salt occupies the
remaining slots. The neighboring salt counts for a steam row between those
patterns are 2, 3, 2, 3, 3, 2, 3, 3, 2, 3, 3, 2, 3, 2. End rows have neighbors
on one side only. These counts describe placement. Actual contact and flow
distribution remain open.

¢` HalfCount = 7 `

¢` Rows = 365 `

¢` AirSlots = 4 `

¢` Pitch = 42 mm `

¢` RowPitch = 49.2 mm `

¢` Hole = 24.7 mm `

¢` Land = 2.65 mm `

¢%%` Length = Rows * RowPitch = 〔18〕 m `

¢%%` Holes = 2 * HalfCount * Rows = 〔5,110〕 `

¢%%` SaltTubes = (2 * HalfCount - 1 - AirSlots) * (Rows - 1) = 〔3,276〕 `

¢%%` AirTubes = 2 * AirSlots * (Rows - 1) = 〔2,912〕 `

¢%%` Clear = (HalfCount - 1) * Pitch + Hole + 2 * Land = 〔282〕 mm `

¢%%` Removed = Holes * pi * Hole^2 / 4 = 〔2.45〕 m2 `

¢%%` Ligament = (RowPitch - Hole) / RowPitch = 〔0.498〕 `

Clear is the distance between the web face and the inside edge of the curved
shell at the sheet. The land of 2.65 mm is a geometric placeholder only.
Welding and inspection access may increase it. The salt and air stagger leaves
the water holes unchanged.

## Pressure and center reaction

Retain the [bottom sheet inputs][3] for feedwater at 325 °C and steam at 600 °C.
The trial stresses are borrowed from a pipe study. They are unverified for
these thick sections. Use equal pressure in the two passages of each bank.

¢` Pressure = 30 'MPa' `

¢` WaterLimit = 120 'MPa' `

¢` SteamLimit = 80 'MPa' `

¢` Density = 7850 kg/m3 `

¢` Trial = 40 mm `

¢` Deck = 500 mm `

¢` Spacing = 654.4 mm `

¢` Envelope = 1492 mm `

¢` Strip = 1 m `

¢` Share = 0.5 `

¢%%` Load = 2 * Pressure * Clear * Strip = 〔16,920〕 kN `

¢%%` Reaction = Share * Load = 〔8,460〕 kN `

¢%%` TrialStress = Reaction / (Strip * Trial) = 〔212〕 MPa `

¢%%` WaterWeb = Reaction / (Strip * WaterLimit) = 〔70.5〕 mm `

¢%%` SteamWeb = Reaction / (Strip * SteamLimit) = 〔106〕 mm `

¢%%` CommonWeb = max(WaterWeb, SteamWeb) = 〔106〕 mm `

¢%%` WaterHigher = WaterWeb * 0.625 / Share = 〔88.1〕 mm `

¢%%` SteamHigher = SteamWeb * 0.625 / Share = 〔132〕 mm `

Treat each drilled half as simply supported for the center reaction. Thus the
web takes half of each clear opening load, in tension. Equal pressure cancels
lateral loading on the web. Higher shows the effect on web thickness alone if
the assumed share rises to 62.5 percent. The actual share depends on the
stiffness of the curved shell, sheet, web and joints. Do not assume either
value is a bound. Differential pressure would add web bending.

## Section model

The two quarter shells form a continuous semicircle in section. The web fits
inside the bore and terminates on its circular surface. The curved shell
reference uses the peak hoop stress for a [complete thick cylinder][4]. It
omits the bending introduced where the center tie pulls on the shell. For the
drilled plate keep the previous [simply supported strip][5] between support
midlines, with the longitudinal ligament fraction applied to section modulus.
The wall width in this span convention adds an allowance beyond the clear
opening. Thick plate shear, weld loads, end effects, thermal gradients, fatigue
and creep require a coupled analysis.

¢%%` WaterRatio = sqrt((WaterLimit + Pressure) / (WaterLimit - Pressure)) =
〔1.29〕 `

¢%%` SteamRatio = sqrt((SteamLimit + Pressure) / (SteamLimit - Pressure)) =
〔1.48〕 `

¢%%` WaterScale = sqrt(3 * Pressure / (4 * WaterLimit * Ligament)) = 〔0.614〕 `

¢%%` SteamScale = sqrt(3 * Pressure / (4 * SteamLimit * Ligament)) = 〔0.752〕 `

### Feedwater

¢%%` WaterPitch = WaterWeb + Hole + 2 * Land = 〔101〕 mm `

¢%%` WaterRadius = Clear + WaterWeb / 2 = 〔317〕 mm `

¢%%` WaterWall = WaterRadius * (WaterRatio - 1) = 〔92.3〕 mm `

¢%%` WaterWidth = 2 * (WaterRadius + WaterWall) = 〔819〕 mm `

¢%%` WaterSpan = WaterRadius + WaterWall / 2 = 〔363〕 mm `

¢%%` WaterPlate = WaterSpan * WaterScale = 〔223〕 mm `

¢%%` WaterWebArea = WaterWeb / 2 * sqrt(WaterRadius^2 - (WaterWeb / 2)^2) +
WaterRadius^2 * asin(WaterWeb / (2 * WaterRadius)) = 〔22,320〕 mm2 `

¢%%` WaterFlow = pi * WaterRadius^2 / 2 - WaterWebArea = 〔0.136〕 m2 `

¢%%` WaterSkinArea = pi / 2 * ((WaterWidth / 2)^2 - WaterRadius^2) = 〔105,398〕 mm2 `

¢%%` WaterSkinMass = WaterSkinArea * Length * Density = 〔14,858〕 kg `

¢%%` WaterWebMass = WaterWebArea * Length * Density = 〔3,146〕 kg `

¢%%` WaterSheetMass = (WaterWidth * Length - Removed) * WaterPlate * Density =
〔21,464〕 kg `

¢%%` WaterBank = WaterSkinMass + WaterWebMass + WaterSheetMass = 〔39,468〕 kg `

¢%%` WaterDepth = WaterPlate + WaterWidth / 2 = 〔633〕 mm `

¢%%` WaterGap = Deck - WaterDepth = 〔-133〕 mm `

### Steam

¢%%` SteamPitch = SteamWeb + Hole + 2 * Land = 〔136〕 mm `

¢%%` SteamRadius = Clear + SteamWeb / 2 = 〔335〕 mm `

¢%%` SteamWall = SteamRadius * (SteamRatio - 1) = 〔162〕 mm `

¢%%` SteamWidth = 2 * (SteamRadius + SteamWall) = 〔993〕 mm `

¢%%` SteamSpan = SteamRadius + SteamWall / 2 = 〔416〕 mm `

¢%%` SteamPlate = SteamSpan * SteamScale = 〔312〕 mm `

¢%%` SteamWebArea = SteamWeb / 2 * sqrt(SteamRadius^2 - (SteamWeb / 2)^2) +
SteamRadius^2 * asin(SteamWeb / (2 * SteamRadius)) = 〔35,265〕 mm2 `

¢%%` SteamFlow = pi * SteamRadius^2 / 2 - SteamWebArea = 〔0.141〕 m2 `

¢%%` SteamSkinArea = pi / 2 * ((SteamWidth / 2)^2 - SteamRadius^2) = 〔211,381〕 mm2 `

¢%%` SteamSkinMass = SteamSkinArea * Length * Density = 〔29,798〕 kg `

¢%%` SteamWebMass = SteamWebArea * Length * Density = 〔4,971〕 kg `

¢%%` SteamSheetMass = (SteamWidth * Length - Removed) * SteamPlate * Density =
〔37,753〕 kg `

¢%%` SteamBank = SteamSkinMass + SteamWebMass + SteamSheetMass = 〔72,523〕 kg `

¢%%` SteamDepth = SteamPlate + SteamWidth / 2 = 〔809〕 mm `

¢%%` SteamGap = Deck - SteamDepth = 〔-309〕 mm `

### Feedwater with the steam drilling pattern

Use the same center land and pitch across the partition at both ends of every
U-tube. The steam side remains unchanged. Only the web and drilling coordinates
are common. The shell and plate gauges still differ.

¢%%` CommonPitch = CommonWeb + Hole + 2 * Land = 〔136〕 mm `

¢%%` CommonRadius = Clear + CommonWeb / 2 = 〔335〕 mm `

¢%%` CommonWall = CommonRadius * (WaterRatio - 1) = 〔97.4〕 mm `

¢%%` CommonWidth = 2 * (CommonRadius + CommonWall) = 〔865〕 mm `

¢%%` CommonSpan = CommonRadius + CommonWall / 2 = 〔384〕 mm `

¢%%` CommonPlate = CommonSpan * WaterScale = 〔235〕 mm `

¢%%` CommonWebArea = CommonWeb / 2 * sqrt(CommonRadius^2 - (CommonWeb / 2)^2) +
CommonRadius^2 * asin(CommonWeb / (2 * CommonRadius)) = 〔35,265〕 mm2 `

¢%%` CommonFlow = pi * CommonRadius^2 / 2 - CommonWebArea = 〔0.141〕 m2 `

¢%%` CommonSkinArea = pi / 2 * ((CommonWidth / 2)^2 - CommonRadius^2) =
〔117,434〕 mm2 `

¢%%` CommonSkinMass = CommonSkinArea * Length * Density = 〔16,555〕 kg `

¢%%` CommonWebMass = CommonWebArea * Length * Density = 〔4,971〕 kg `

¢%%` CommonSheetMass = (CommonWidth * Length - Removed) * CommonPlate * Density
= 〔24,166〕 kg `

¢%%` CommonBank = CommonSkinMass + CommonWebMass + CommonSheetMass = 〔45,693〕 kg `

¢%%` CommonDepth = CommonPlate + CommonWidth / 2 = 〔668〕 mm `

¢%%` CommonGap = Deck - CommonDepth = 〔-168〕 mm `

## Combined mass and clearance

Use the locally thickened three-passage case from the earlier worksheet as a
comparison. It retained 40 mm partitions and thirteen steam columns. Comparing
the two cases mixes a change in geometry with a change in how web thickness is
estimated. The earlier case is not a qualified alternative.

¢` Previous = 48999.63 kg `

¢%%` Pair = WaterBank + SteamBank = 〔111,991〕 kg `

¢%%` Matching = CommonBank + SteamBank = 〔118,215〕 kg `

¢%%` Penalty = Matching - Pair = 〔6,224〕 kg `

¢%%` Difference = Pair - Previous = 〔62,992〕 kg `

¢%%` Sheets = WaterSheetMass + SteamSheetMass = 〔59,217〕 kg `

¢%%` Manifolds = Pair - Sheets = 〔52,774〕 kg `

¢%%` PairGap = Spacing - (WaterWidth + SteamWidth) / 2 = 〔-252〕 mm `

¢%%` Spare = Envelope - WaterWidth - SteamWidth = 〔-321〕 mm `

¢%%` MatchingSpare = Envelope - CommonWidth - SteamWidth = 〔-366〕 mm `

Negative gaps indicate geometric interference. PairGap is the gap between
adjacent outside edges at current bank centers. Spare compares the sum of bank
widths with the space between salt sheet faces, even if the banks are moved.
Depth starts at the bundle face of the sheet. No allowance for supports,
insulation, thermal movement or access is included.

Mass includes both quarter shells per bank, each center web and the drilled tube
sheets. It excludes end plates, joint preparation, reinforcement, transitions,
nozzles, tubes, contents and supports. No manufacturing tolerances or stock
rounding are applied. The comparison keeps the tube pitch fixed and lets the
flow area change.

## Three passages with the same reaction assumption

Repeat the earlier 4, 5, 4 calculation with each internal web carrying half the
load on each adjacent clear opening. Retain the locally thickened floor, the
84.05 mm straight section and the earlier flow area. Use the same full cylinder
and drilled strip estimates for each service. Only the previous web thickness
assumption changes. This comparison still differs in column count and bore area.

¢` Side = 156 mm `

¢` Center = 198 mm `

¢` Straight = 84.0501959451 mm `

¢%%` OldReaction = (Side + Center) * Pressure * Strip / 2 = 〔5,310〕 kN `

¢%%` WaterOldWeb = OldReaction / (Strip * WaterLimit) = 〔44.3〕 mm `

¢%%` WaterArc = Side * (WaterRatio - 1) = 〔45.4〕 mm `

¢%%` WaterFloor = Center * sqrt(Pressure / (2 * WaterLimit)) = 〔70〕 mm `

¢%%` WaterSidePlate = (Side + (WaterArc + WaterOldWeb) / 2) * WaterScale = 〔123〕 mm `

¢%%` WaterMiddlePlate = (Center + WaterOldWeb) * WaterScale = 〔149〕 mm `

¢%%` WaterOldSection = WaterArc * (2 * Straight + pi * (Side + WaterArc / 2)) +
(Center + 2 * WaterOldWeb) * WaterFloor + 2 * WaterOldWeb * (Straight + Side) =
〔74,416〕 mm2 `

¢%%` WaterSideNet = (Side + WaterArc + WaterOldWeb / 2) * Length - 4 * Rows *
pi * Hole^2 / 4 = 〔3.31〕 m2 `

¢%%` WaterMiddleNet = (Center + WaterOldWeb) * Length - 5 * Rows * pi * Hole^2 /
4 = 〔3.48〕 m2 `

¢%%` WaterOldMass = (WaterOldSection * Length + 2 * WaterSideNet *
WaterSidePlate + WaterMiddleNet * WaterMiddlePlate) * Density = 〔20,959〕 kg `

¢%%` SteamOldWeb = OldReaction / (Strip * SteamLimit) = 〔66.4〕 mm `

¢%%` SteamArc = Side * (SteamRatio - 1) = 〔75.4〕 mm `

¢%%` SteamFloor = Center * sqrt(Pressure / (2 * SteamLimit)) = 〔85.7〕 mm `

¢%%` SteamSidePlate = (Side + (SteamArc + SteamOldWeb) / 2) * SteamScale = 〔171〕 mm `

¢%%` SteamMiddlePlate = (Center + SteamOldWeb) * SteamScale = 〔199〕 mm `

¢%%` SteamOldSection = SteamArc * (2 * Straight + pi * (Side + SteamArc / 2)) +
(Center + 2 * SteamOldWeb) * SteamFloor + 2 * SteamOldWeb * (Straight + Side) =
〔118,769〕 mm2 `

¢%%` SteamSideNet = (Side + SteamArc + SteamOldWeb / 2) * Length - 4 * Rows *
pi * Hole^2 / 4 = 〔4.05〕 m2 `

¢%%` SteamMiddleNet = (Center + SteamOldWeb) * Length - 5 * Rows * pi * Hole^2 /
4 = 〔3.87〕 m2 `

¢%%` SteamOldMass = (SteamOldSection * Length + 2 * SteamSideNet *
SteamSidePlate + SteamMiddleNet * SteamMiddlePlate) * Density = 〔33,630〕 kg `

¢%%` Revised = WaterOldMass + SteamOldMass = 〔54,589〕 kg `

¢%%` MassRatio = Pair / Revised = 〔2.05〕 `

## Reproduction

Open in Hurmet to edit. The companion check_single_partition.cjs script verifies
the saved case with independent geometry and quadrature, then builds the
illustrated preview. Run with Node.js 24 and the HURMET_ENGINE and TEMML_ENGINE
environment variables pointing to the local Hurmet and Temml modules. The
verifier uses the fixed study inputs.

[1]: Shared%20manifolds%20-%20Hurmet.md

[2]: ../../../fastSaltModels/docs/sg-detail.md

[3]: Bottom%20tube%20sheets%20-%20Hurmet.md

[4]: https://engineeringlibrary.org/reference/thick-pressure-vessels-air-force-stress-manual

[5]: https://engineeringlibrary.org/reference/beam-forces-moments-air-force-stress-manual
