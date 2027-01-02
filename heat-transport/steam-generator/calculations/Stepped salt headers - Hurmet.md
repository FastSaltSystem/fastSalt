---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Stepped round headers for eight salt connections

¢` format = "h3" `

Use the compact semicircular chambers with eight distributed connections on each
side of the [generator detail][1]. Compare reducing the round header after each
connection with reducing it after every second connection. Each service uses
the same bores, listed from the plant connection to the far end. Hot salt
travels toward the small end. Cold salt collects in the opposite direction
toward the large outlet.

## Flow basis

Use the [gallery branch case][2] and [salt manifold comparison][3]. Assume equal
sharing between the eight taps. Nominal flow is half of one circuit. Higher
flow represents one generator taking 60 percent of its circuit. The velocity
target applies to cross-sectional means.

¢` Plant = 18500 kg/s `

¢` Circuits = 3 `

¢` Generators = 6 `

¢` HigherShare = 0.60 `

¢` Target = 3 m/s `

¢` HotDensity = 1611.165 kg/m3 `

¢` ColdDensity = 1656.245 kg/m3 `

¢` Length = 17.958 m `

¢` TapBore = 360 mm `

¢` CompactRadius = 198 mm `

¢` MainBore = 1000 mm `

¢` MinimumTail = 450 mm `

¢` Step = 25 mm `

¢%%` Pitch = Length / 8 = 〔2.24〕 m `

¢%%` TapArea = pi * TapBore^2 / 4 = 〔0.102〕 m2 `

¢%%` CompactArea = pi * CompactRadius^2 / 2 = 〔0.0616〕 m2 `

¢%%` Nominal = Plant / Generators = 〔3,083〕 kg/s `

¢%%` Higher = HigherShare * Plant / Circuits = 〔3,700〕 kg/s `

¢%%` Hot = Higher / HotDensity = 〔2.3〕 m3/s `

¢%%` Cold = Higher / ColdDensity = 〔2.23〕 m3/s `

¢%%` HotTap = Hot / (8 * TapArea) = 〔2.82〕 m/s `

¢%%` ColdTap = Cold / (8 * TapArea) = 〔2.74〕 m/s `

¢%%` HotBay = Hot / (16 * CompactArea) = 〔2.33〕 m/s `

¢%%` ColdBay = Cold / (16 * CompactArea) = 〔2.27〕 m/s `

Bay velocities assume each tap feeds or collects from two equal half bays. The
rate in the longitudinal header drops by one eighth at each successive station
when counting from the plant end. Flow distribution and local velocities at
junctions need a separate check.

## Clear bores

Hot salt controls the area at equal mass flow. Round each intermediate bore
upward in 25 mm increments. Keep the 1 m plant connection and a provisional 450
mm minimum at the tail to avoid a final branch almost as wide as the header.
The tail floor is a layout choice. Check fitting availability and reinforcement
separately.

¢%%` MinA = sqrt(4 * Hot * 8 / (8 * pi * Target)) = 〔987〕 mm `

¢%%` BoreA = MainBore = 〔1,000〕 mm `

¢%%` HotA = 4 * Hot * 8 / (8 * pi * BoreA^2) = 〔2.92〕 m/s `

¢%%` ColdA = 4 * Cold * 8 / (8 * pi * BoreA^2) = 〔2.84〕 m/s `

¢%%` MinB = sqrt(4 * Hot * 7 / (8 * pi * Target)) = 〔923〕 mm `

¢%%` BoreB = max(ceil(MinB / Step) * Step, MinimumTail) = 〔925〕 mm `

¢%%` HotB = 4 * Hot * 7 / (8 * pi * BoreB^2) = 〔2.99〕 m/s `

¢%%` ColdB = 4 * Cold * 7 / (8 * pi * BoreB^2) = 〔2.91〕 m/s `

¢%%` MinC = sqrt(4 * Hot * 6 / (8 * pi * Target)) = 〔855〕 mm `

¢%%` BoreC = max(ceil(MinC / Step) * Step, MinimumTail) = 〔875〕 mm `

¢%%` HotC = 4 * Hot * 6 / (8 * pi * BoreC^2) = 〔2.86〕 m/s `

¢%%` ColdC = 4 * Cold * 6 / (8 * pi * BoreC^2) = 〔2.79〕 m/s `

¢%%` MinD = sqrt(4 * Hot * 5 / (8 * pi * Target)) = 〔780〕 mm `

¢%%` BoreD = max(ceil(MinD / Step) * Step, MinimumTail) = 〔800〕 mm `

¢%%` HotD = 4 * Hot * 5 / (8 * pi * BoreD^2) = 〔2.86〕 m/s `

¢%%` ColdD = 4 * Cold * 5 / (8 * pi * BoreD^2) = 〔2.78〕 m/s `

¢%%` MinE = sqrt(4 * Hot * 4 / (8 * pi * Target)) = 〔698〕 mm `

¢%%` BoreE = max(ceil(MinE / Step) * Step, MinimumTail) = 〔700〕 mm `

¢%%` HotE = 4 * Hot * 4 / (8 * pi * BoreE^2) = 〔2.98〕 m/s `

¢%%` ColdE = 4 * Cold * 4 / (8 * pi * BoreE^2) = 〔2.9〕 m/s `

¢%%` MinF = sqrt(4 * Hot * 3 / (8 * pi * Target)) = 〔605〕 mm `

¢%%` BoreF = max(ceil(MinF / Step) * Step, MinimumTail) = 〔625〕 mm `

¢%%` HotF = 4 * Hot * 3 / (8 * pi * BoreF^2) = 〔2.81〕 m/s `

¢%%` ColdF = 4 * Cold * 3 / (8 * pi * BoreF^2) = 〔2.73〕 m/s `

¢%%` MinG = sqrt(4 * Hot * 2 / (8 * pi * Target)) = 〔494〕 mm `

¢%%` BoreG = max(ceil(MinG / Step) * Step, MinimumTail) = 〔500〕 mm `

¢%%` HotG = 4 * Hot * 2 / (8 * pi * BoreG^2) = 〔2.92〕 m/s `

¢%%` ColdG = 4 * Cold * 2 / (8 * pi * BoreG^2) = 〔2.84〕 m/s `

¢%%` MinH = sqrt(4 * Hot * 1 / (8 * pi * Target)) = 〔349〕 mm `

¢%%` BoreH = max(ceil(MinH / Step) * Step, MinimumTail) = 〔450〕 mm `

¢%%` HotH = 4 * Hot * 1 / (8 * pi * BoreH^2) = 〔1.8〕 m/s `

¢%%` ColdH = 4 * Cold * 1 / (8 * pi * BoreH^2) = 〔1.76〕 m/s `

## Inventory per generator

Include two straight round headers. The first tap is half a pitch from the plant
end. The remaining taps are one pitch apart with another half pitch after the
last tap. Include the filled blind tail at the final bore. The ideal volumes
assume instantaneous diameter changes at tap centers.

¢%%` Base = 2 * pi * MainBore^2 / 4 * Length = 〔28.2〕 m3 `

¢%%` Fine = pi * Pitch / 2 * (0.5 * BoreA^2 + BoreB^2 + BoreC^2 + BoreD^2 +
BoreE^2 + BoreF^2 + BoreG^2 + 1.5 * BoreH^2) = 〔14.8〕 m3 `

¢%%` Coarse = pi * Pitch / 2 * (1.5 * BoreA^2 + 2 * BoreC^2 + 2 * BoreE^2 +
2.5 * BoreG^2) = 〔16.3〕 m3 `

¢%%` Chambers = 2 * CompactArea * Length = 〔2.21〕 m3 `

## Reducer and connection sensitivity

Start each concentric reduction 300 mm beyond the tap center and allow 400 mm
for a linear taper. Keep the header axes fixed. Approximate added reach of each
360 mm connection by the change in header inside radius. The allowance for
reducers replaces small-bore cylinder volume by a short larger land and a
conical frustum. Omit detailed junction volumes, closures and changes in wall
thickness.

¢` Run = 300 mm `

¢` Taper = 400 mm `

¢%%` Space = Pitch - Run - Taper - TapBore / 2 = 〔1,365〕 mm `

For each transition, D and d are the larger and smaller bores. The correction
for one header is pi times the sum of Run times (D² − d²) divided by four and
Taper times (D² + Dd − 2d²) divided by twelve. The straight run terms telescope
over the header.

¢%%` FineEnds = BoreA^2 - BoreH^2 = 〔0.797〕 m2 `

¢%%` FineTurns = BoreA * BoreB - BoreB^2 + BoreB * BoreC - BoreC^2 + BoreC *
BoreD - BoreD^2 + BoreD * BoreE - BoreE^2 + BoreE * BoreF - BoreF^2 + BoreF *
BoreG - BoreG^2 + BoreG * BoreH - BoreH^2 = 〔0.375〕 m2 `

¢%%` FineAdded = pi * (Run * FineEnds / 2 + Taper * (FineEnds + FineTurns) / 6)
= 〔0.621〕 m3 `

¢%%` FineReach = TapArea * (8 * MainBore - 1 * (BoreA + BoreB + BoreC + BoreD +
BoreE + BoreF + BoreG + BoreH)) = 〔0.216〕 m3 `

¢%%` FineHeaders = Fine + FineAdded = 〔15.4〕 m3 `

¢%%` FineSaving = Base - FineHeaders - FineReach = 〔12.6〕 m3 `

¢%%` FineMass = FineSaving * (HotDensity + ColdDensity) / 2 = 〔20,547〕 kg `

¢%%` CoarseEnds = BoreA^2 - BoreG^2 = 〔0.75〕 m2 `

¢%%` CoarseTurns = BoreA * BoreC - BoreC^2 + BoreC * BoreE - BoreE^2 + BoreE *
BoreG - BoreG^2 = 〔0.332〕 m2 `

¢%%` CoarseAdded = pi * (Run * CoarseEnds / 2 + Taper * (CoarseEnds +
CoarseTurns) / 6) = 〔0.58〕 m3 `

¢%%` CoarseReach = TapArea * (8 * MainBore - 2 * (BoreA + BoreC + BoreE +
BoreG)) = 〔0.188〕 m3 `

¢%%` CoarseHeaders = Coarse + CoarseAdded = 〔16.9〕 m3 `

¢%%` CoarseSaving = Base - CoarseHeaders - CoarseReach = 〔11.1〕 m3 `

¢%%` CoarseMass = CoarseSaving * (HotDensity + ColdDensity) / 2 = 〔18,122〕 kg `

¢%%` ExtraSaving = FineSaving - CoarseSaving = 〔1.48〕 m3 `

¢%%` PlantSaving = Generators * FineSaving = 〔75.5〕 m3 `

¢%%` PlantMass = Generators * FineMass = 〔123,280〕 kg `

Savings are relative to the two constant 1 m headers. The unchanged compact
chambers and original lengths of the tap pipes cancel in the comparison. Peak
width at the large end remains unchanged. The shorter-radius sections require a
drain and vent review. The [header distribution literature][4] illustrates why
equal flow is an assumption. This study does not update pressure losses,
natural circulation, wall thickness, the tube sheets or the installed gallery.

Edit in Hurmet. Run check_stepped_headers.cjs with Node.js 24 and the project
HURMET_ENGINE and TEMML_ENGINE variables to reproduce the reference case, plot
and HTML preview.

[1]: ../geometry/docs/sg-detail.md

[2]: ../../steam-generator-gallery/calculations/Gallery%20branches%20-%20Hurmet.md

[3]: Salt%20manifold%20check%20-%20Hurmet.md

[4]: https://www.sciencedirect.com/science/article/pii/S0263876211003005
