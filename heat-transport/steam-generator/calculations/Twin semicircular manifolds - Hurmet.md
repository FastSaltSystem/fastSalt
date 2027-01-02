---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Two independent semicircular manifolds per service

¢` format = "h3" `

Estimate the steel in the four flat tube sheets and four semicircular shells of
one generator, then scale to the [six-unit gallery][1]. The [top-entry
model][2] extends each secondary manifold toward the turbine hall, keeping the
existing tube field. The weight estimate uses the modeled thicknesses. The
pressure comparison below addresses the tube field and the shell away from the
branch. Local reinforcement remains an open design question.

## Tube layout and operating flow

Use the staggered 14-column bundle from the [single partition study][3]. The 365
rows of water tubes enclose 364 rows of salt and air passages. Air occupies
slots 2, 5, 9, 12 alternating with 3, 6, 8, 11. Each feedwater sheet serves
seven columns of U-tubes and the opposite ends enter the corresponding steam
sheet. The 305 mm dimension from the [velocity study][4] is the clear inside
diameter across the flat face of each semicircle.

¢` Bore = 305 mm `

¢` Columns = 7 `

¢` Rows = 365 `

¢` Pitch = 42 mm `

¢` RowPitch = 49.2 mm `

¢` Hole = 24.7 mm `

¢%%` Radius = Bore / 2 = 〔153〕 mm `

¢%%` Field = Rows * RowPitch = 〔18〕 m `

¢` Extension = 800 mm `

¢` Offset = 400 mm `

¢` WaterPort = 195 mm `

¢` SteamPort = 220 mm `

¢` Generators = 6 `

¢` ExtraDepth = 10 mm `

¢%%` Length = Field + Extension = 〔18.8〕 m `

Field is the original drilled length. Length includes the unperforated end
extension except for one new top port per sheet. Offset is measured from the
end of the tube bank to the center of the port. Both ports on each service use
the individual branch bore. The larger Y trunk and pipe outside diameters do
not set the drilled area.

¢%%` Holes = Columns * Rows = 〔2,555〕 `

¢%%` Tubes = 2 * Holes = 〔5,110〕 `

¢%%` Land = (Bore - (Columns - 1) * Pitch - Hole) / 2 = 〔14.2〕 mm `

¢%%` Void = Holes * pi * Hole^2 / 4 = 〔1.22〕 m2 `

¢%%` Fraction = (RowPitch - Hole) / RowPitch = 〔0.498〕 `

¢%%` Area = pi * Radius^2 / 2 = 〔0.0365〕 m2 `

¢` WaterFlow = 0.155147512679 m3/s `

¢` SteamFlow = 1.61095106460 m3/s `

¢%%` WaterSpeed = WaterFlow / (2 * Area) = 〔2.12〕 m/s `

¢%%` SteamSpeed = SteamFlow / (2 * Area) = 〔22〕 m/s `

Land measures the projected distance from the outermost hole edge to the inner
wall. Flow rates are per generator at 24 MPa absolute with six units sharing
the total duty. The velocities assume an equal split. Closer examination of the
outer tube ends is needed for inspection and plugging access.

## Pressure and material assumptions

Use the [previous pressure comparison][5] with a gauge pressure of 30 MPa. The
assumed stresses at 325 °C for feedwater and 600 °C for steam have not been
verified for thick sections, life, material grade or welds. No stock, corrosion
or tolerance allowance is included.

¢` Pressure = 30 'MPa' `

¢` WaterStress = 120 'MPa' `

¢` SteamStress = 80 'MPa' `

¢` Density = 7850 kg/m3 `

¢` Deck = 650 mm `

¢` InnerAxis = 255 mm `

¢` OuterAxis = 735 mm `

¢` SaltFace = 1030 mm `

¢%%` EndForce = Pressure * Area = 〔1,096〕 kN `

EndForce is the pressure thrust on one full blind end. The eight ends have no
assigned mass. The drawing shows removable covers for tool access. This
estimate excludes end hardware, the Ys and elbows, nozzle reinforcement, weld
metal, tubes, contents, insulation and supports.

## Shell and sheet estimates

Use the bore hoop stress of a [complete thick cylinder][6] to estimate the wall
scale. A half shell joined to a flat plate also develops joint forces and
bending. The full-cylinder expression cannot establish the capacity of those
joints. The average direct stress at each edge assumes half the total projected
pressure force is taken by each wall.

Use the same [beam strip calculation][7] as in the previous studies. The span
runs between the two wall midlines. Apply the pressure across this span and
reduce the section modulus by the longitudinal ligament fraction. The simply
supported estimate uses a peak moment per unit length of pressure times span
squared divided by eight. A fixed-edge comparison uses twelve in the
denominator. Compare the simply supported result with the thickness in the
drawing. Retain the drawn thickness for the mass calculation.

### How to read the opening comparison

SideLand is the distance from the opening to the inner edge of the semicircle.
FootLand measures from the elbow outside diameter to the sheet edge. EndLand
and FirstLand measure bore edge clearance to the end face and nearest tube
hole. Thrust is pressure times bore area, a load scale only.

Solid applies the beam calculation to a solid strip. For an illustrative
sensitivity, let an assumed longitudinal width W share the full strip load
across a centered opening of diameter D. The remaining fraction at the center
is (W − D) / W. Divide Solid by the square root of that fraction. Wide assumes
load sharing across the whole extension. Narrow assumes just one transverse
span. Both assume the port is centered in that width. These choices are
illustrative and do not bound the stress. Neither models the nozzle joint, the
end closure, local bending or stress concentration. They cannot establish a
required local thickness.

Gauge and Shell are the model dimensions. ExtraTen is the added mass for 10 mm
of extra plate over one extension, keeping the port open and ignoring any
transition.

### Feedwater per manifold

¢%%` WaterWall = Radius * (sqrt((WaterStress + Pressure) / (WaterStress -
Pressure)) - 1) = 〔44.4〕 mm `

¢%%` WaterTrialWidth = Bore + 2 * WaterWall = 〔394〕 mm `

¢%%` WaterDirect = Pressure * Bore / (2 * WaterWall) = 〔103〕 MPa `

¢%%` WaterSpan = Bore + WaterWall = 〔349〕 mm `

¢%%` WaterPlate = WaterSpan * sqrt(3 * Pressure / (4 * WaterStress * Fraction))
= 〔214〕 mm `

¢%%` WaterFixed = WaterSpan * sqrt(Pressure / (2 * WaterStress * Fraction)) =
〔175〕 mm `

### Feedwater top opening and extension

¢` WaterGauge = 214.4 mm `

¢` WaterShell = 44.4 mm `

¢` WaterOutside = 275 mm `

¢%%` WaterWidth = Bore + 2 * WaterShell = 〔394〕 mm `

¢%%` WaterPortArea = pi * WaterPort^2 / 4 = 〔29,865〕 mm2 `

¢%%` WaterSideLand = (Bore - WaterPort) / 2 = 〔55〕 mm `

¢%%` WaterFootLand = (WaterWidth - WaterOutside) / 2 = 〔59.4〕 mm `

¢%%` WaterEndLand = Extension - Offset - WaterPort / 2 = 〔303〕 mm `

¢%%` WaterFirstLand = Offset + RowPitch / 2 - (WaterPort + Hole) / 2 = 〔315〕 mm `

¢%%` WaterThrust = Pressure * WaterPortArea = 〔896〕 kN `

¢%%` WaterSolid = WaterSpan * sqrt(3 * Pressure / (4 * WaterStress)) = 〔151〕 mm `

¢%%` WaterWide = WaterSolid / sqrt(1 - WaterPort / Extension) = 〔174〕 mm `

¢%%` WaterNarrow = WaterSolid / sqrt(1 - WaterPort / WaterSpan) = 〔228〕 mm `

### Feedwater steel per manifold

¢%%` WaterSkinArea = pi * ((Radius + WaterShell)^2 - Radius^2) / 2 = 〔24,368〕 mm2 `

¢%%` WaterBase = (Field * (WaterSkinArea + WaterWidth * WaterGauge) - Void *
WaterGauge) * Density = 〔13,277〕 kg `

¢%%` WaterAddedSheet = Extension * WaterWidth * WaterGauge * Density = 〔530〕 kg `

¢%%` WaterAddedShell = Extension * WaterSkinArea * Density = 〔153〕 kg `

¢%%` WaterDrilled = WaterPortArea * WaterGauge * Density = 〔50.3〕 kg `

¢%%` WaterNet = WaterWidth * Length - Void - WaterPortArea = 〔6.13〕 m2 `

¢%%` WaterSkin = WaterSkinArea * Length * Density = 〔3,588〕 kg `

¢%%` WaterSheet = WaterNet * WaterGauge * Density = 〔10,322〕 kg `

¢%%` WaterUnit = WaterSkin + WaterSheet = 〔13,910〕 kg `

¢%%` WaterPair = 2 * WaterUnit = 〔27,820〕 kg `

¢%%` WaterDepth = WaterGauge + WaterWidth / 2 = 〔411〕 mm `

¢%%` WaterGap = Deck - WaterDepth = 〔239〕 mm `

¢%%` WaterExtraTen = (WaterWidth * Extension - WaterPortArea) * ExtraDepth *
Density = 〔22.4〕 kg `

### Steam per manifold

¢%%` SteamWall = Radius * (sqrt((SteamStress + Pressure) / (SteamStress -
Pressure)) - 1) = 〔73.7〕 mm `

¢%%` SteamTrialWidth = Bore + 2 * SteamWall = 〔452〕 mm `

¢%%` SteamDirect = Pressure * Bore / (2 * SteamWall) = 〔62.1〕 MPa `

¢%%` SteamSpan = Bore + SteamWall = 〔379〕 mm `

¢%%` SteamPlate = SteamSpan * sqrt(3 * Pressure / (4 * SteamStress * Fraction))
= 〔285〕 mm `

¢%%` SteamFixed = SteamSpan * sqrt(Pressure / (2 * SteamStress * Fraction)) =
〔232〕 mm `

### Steam top opening and extension

¢` SteamGauge = 284.6 mm `

¢` SteamShell = 73.7 mm `

¢` SteamOutside = 340 mm `

¢%%` SteamWidth = Bore + 2 * SteamShell = 〔452〕 mm `

¢%%` SteamPortArea = pi * SteamPort^2 / 4 = 〔38,013〕 mm2 `

¢%%` SteamSideLand = (Bore - SteamPort) / 2 = 〔42.5〕 mm `

¢%%` SteamFootLand = (SteamWidth - SteamOutside) / 2 = 〔56.2〕 mm `

¢%%` SteamEndLand = Extension - Offset - SteamPort / 2 = 〔290〕 mm `

¢%%` SteamFirstLand = Offset + RowPitch / 2 - (SteamPort + Hole) / 2 = 〔302〕 mm `

¢%%` SteamThrust = Pressure * SteamPortArea = 〔1,140〕 kN `

¢%%` SteamSolid = SteamSpan * sqrt(3 * Pressure / (4 * SteamStress)) = 〔201〕 mm `

¢%%` SteamWide = SteamSolid / sqrt(1 - SteamPort / Extension) = 〔236〕 mm `

¢%%` SteamNarrow = SteamSolid / sqrt(1 - SteamPort / SteamSpan) = 〔310〕 mm `

### Steam steel per manifold

¢%%` SteamSkinArea = pi * ((Radius + SteamShell)^2 - Radius^2) / 2 = 〔43,841〕 mm2 `

¢%%` SteamBase = (Field * (SteamSkinArea + SteamWidth * SteamGauge) - Void *
SteamGauge) * Density = 〔21,596〕 kg `

¢%%` SteamAddedSheet = Extension * SteamWidth * SteamGauge * Density = 〔809〕 kg `

¢%%` SteamAddedShell = Extension * SteamSkinArea * Density = 〔275〕 kg `

¢%%` SteamDrilled = SteamPortArea * SteamGauge * Density = 〔84.9〕 kg `

¢%%` SteamNet = SteamWidth * Length - Void - SteamPortArea = 〔7.22〕 m2 `

¢%%` SteamSkin = SteamSkinArea * Length * Density = 〔6,456〕 kg `

¢%%` SteamSheet = SteamNet * SteamGauge * Density = 〔16,139〕 kg `

¢%%` SteamUnit = SteamSkin + SteamSheet = 〔22,594〕 kg `

¢%%` SteamPair = 2 * SteamUnit = 〔45,189〕 kg `

¢%%` SteamDepth = SteamGauge + SteamWidth / 2 = 〔511〕 mm `

¢%%` SteamGap = Deck - SteamDepth = 〔139〕 mm `

¢%%` SteamExtraTen = (SteamWidth * Extension - SteamPortArea) * ExtraDepth *
Density = 〔25.4〕 kg `

## Change in mass

The original worksheet used unrounded estimates. Prior reproduces that basis.
BaseTotal uses the drawn gauges on the same 17.958 m tube field. Use BaseTotal
to isolate the impact of the extensions and bores. Both comparisons exclude
changes to attached piping. The earlier worksheet did not deduct underside
ports in the half shells. GalleryGain uses this same convention.

¢%%` WaterPrior = (pi * WaterWall * (Radius + WaterWall / 2) * Field +
(WaterTrialWidth * Field - Void) * WaterPlate) * Density = 〔13,273〕 kg `

¢%%` SteamPrior = (pi * SteamWall * (Radius + SteamWall / 2) * Field +
(SteamTrialWidth * Field - Void) * SteamPlate) * Density = 〔21,594〕 kg `

¢%%` Prior = 2 * (WaterPrior + SteamPrior) = 〔69,734〕 kg `

¢%%` BaseTotal = 2 * (WaterBase + SteamBase) = 〔69,745〕 kg `

¢%%` PlateGain = 2 * (WaterAddedSheet + SteamAddedSheet) = 〔2,678〕 kg `

¢%%` ShellGain = 2 * (WaterAddedShell + SteamAddedShell) = 〔857〕 kg `

¢%%` BoreLoss = 2 * (WaterDrilled + SteamDrilled) = 〔270〕 kg `

¢%%` Shells = 2 * (WaterSkin + SteamSkin) = 〔20,088〕 kg `

¢%%` Sheets = 2 * (WaterSheet + SteamSheet) = 〔52,921〕 kg `

¢%%` Total = Shells + Sheets = 〔73,009〕 kg `

¢%%` Gain = Total - BaseTotal = 〔3,264〕 kg `

¢%%` Gallery = Generators * Total = 〔438,053〕 kg `

¢%%` GalleryGain = Generators * Gain = 〔19,584〕 kg `

¢%%` ExtraTen = 2 * (WaterExtraTen + SteamExtraTen) = 〔95.6〕 kg `

¢%%` PercentGain = 100 * Gain / BaseTotal = 〔4.68〕 `

PercentGain is expressed in percent. To compare the two Blender arrangements
directly, deduct the old underside openings from BaseTotal. Each historical
volume below is for one vertical hole through the curved wall, integrated in
check_twin_manifolds.cjs using the old 195 and 220 mm bores. These fixed inputs
apply to the previous geometry only. The new curved shells have no underside
openings.

¢` OldWaterCut = 1386.228 cm3 `

¢` OldSteamCut = 2946.060 cm3 `

¢%%` Restored = 2 * (OldWaterCut + OldSteamCut) * Density = 〔68〕 kg `

¢%%` OldModel = BaseTotal - Restored = 〔69,677〕 kg `

¢%%` ModelGain = Total - OldModel = 〔3,332〕 kg `

¢%%` ModelPercent = 100 * ModelGain / OldModel = 〔4.78〕 `

¢%%` SixGain = Generators * ModelGain = 〔19,992〕 kg `

ModelPercent is the percent change against the former ported geometry. The
gallery mass is for the modeled sheets and shells alone. A local analysis of
the four openings and their connections is needed before assigning any
reinforcement mass. The [ASME tubesheet background][8] concerns conventional
exchangers. The unusual half-shell and flat-sheet joint, pressure and thermal
loads, restraint, welds, creep and fatigue require separate evaluation.

## Fit across the two banks

Use the actual center offsets of the [top-entry model][2]. Clearances exclude
welds, insulation and fitting access.

¢%%` WaterGapBetween = OuterAxis - InnerAxis - WaterWidth = 〔86.2〕 mm `

¢%%` SteamGapBetween = OuterAxis - InnerAxis - SteamWidth = 〔27.6〕 mm `

¢%%` BetweenBanks = 2 * InnerAxis - (WaterWidth + SteamWidth) / 2 = 〔86.9〕 mm `

¢%%` WaterEdge = SaltFace - OuterAxis - WaterWidth / 2 = 〔98.1〕 mm `

¢%%` SteamEdge = SaltFace - OuterAxis - SteamWidth / 2 = 〔68.8〕 mm `

## Reproduction

Edit this worksheet in Hurmet. Run check_twin_manifolds.cjs with Node.js 24 and
HURMET_ENGINE and TEMML_ENGINE set to the project modules to verify the
reference case and regenerate the preview. The check solves the cylinder stress
equation numerically and checks sheet and shell masses independently. Set
SG_DETAIL_CHECKS to the absolute path of outputs/sg-detail/checks.json in
fastSaltModels to compare inputs with the Blender model. Use --save to refresh
the displayed results.

[1]: ../../steam-generator-gallery/geometry/docs/sg-gallery-detail.md

[2]: ../geometry/docs/sg-detail.md

[3]: Single%20partition%20-%20Hurmet.md

[4]: Manifold%20flow%20area%20-%20Hurmet.md

[5]: Bottom%20tube%20sheets%20-%20Hurmet.md

[6]: https://engineeringlibrary.org/reference/thick-pressure-vessels-air-force-stress-manual

[7]: https://engineeringlibrary.org/reference/beam-forces-moments-air-force-stress-manual

[8]: https://www.asme.org/codes-standards/find-codes-standards/criteria-for-shell-and-tube-heat-exchangers-according-to-part-uhx-of-asme-section-viii-division-1
