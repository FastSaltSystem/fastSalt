---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Deeper feedwater and steam manifolds

¢` format = "h3" `

Keep the flat, unribbed tube sheets from the [three-manifold comparison][1].
Extend the walls straight down from the chamber face of each tube sheet, then
close the bottom with a semicircle. Use one common internal depth for the three
channels. Calculations are per service unless stated otherwise. This is a
geometric comparison and a pressure screen. The flat walls fail the trial
bending check.

## Reference and split geometry

Match the flow area of the original 534 mm clear half cylinder separately for
feedwater and steam. Use the wider wall trial from the preceding study. Each
bank keeps its 236, 278 and 236 mm sheet widths. The existing openings assume
2.65 mm between the edge of the last hole and the inside wall. No gap between
plates is included.

¢` Original = 534 mm `

¢` OuterWidth = 236 mm `

¢` CenterWidth = 278 mm `

¢` Wall = 40 mm `

¢` OuterCount = 4 `

¢` CenterCount = 5 `

¢%%` BankWidth = 2 * OuterWidth + CenterWidth = 〔750〕 mm `

¢%%` OuterBore = OuterWidth - 2 * Wall = 〔156〕 mm `

¢%%` CenterBore = CenterWidth - 2 * Wall = 〔198〕 mm `

¢%%` Goal = pi * Original^2 / 8 = 〔0.112〕 m2 `

¢%%` ShallowArea = pi * (2 * OuterBore^2 + CenterBore^2) / 8 = 〔0.0345〕 m2 `

## Equal inside depth

For a channel with opening b and total inside depth D the added rectangle is b
times (D minus b/2). Solve the sum of all three rectangular and semicircular
areas for D. Measure D from the underside of each plate. Plates of different
thickness put those faces at different elevations.

¢%%` SquareSum = 2 * OuterBore^2 + CenterBore^2 = 〔87,876〕 mm2 `

¢%%` Depth = (Goal - ShallowArea + SquareSum / 2) / (2 * OuterBore + CenterBore)
= 〔238〕 mm `

¢%%` OuterStraight = Depth - OuterBore / 2 = 〔160〕 mm `

¢%%` CenterStraight = Depth - CenterBore / 2 = 〔139〕 mm `

¢%%` OutsideDepth = Depth + Wall = 〔278〕 mm `

¢%%` OuterArea = OuterStraight * OuterBore + pi * OuterBore^2 / 8 = 〔0.0345〕 m2 `

¢%%` CenterArea = CenterStraight * CenterBore + pi * CenterBore^2 / 8 = 〔0.0429〕 m2 `

¢%%` Combined = 2 * OuterArea + CenterArea = 〔0.112〕 m2 `

¢%%` AreaRatio = Combined / Goal = 〔1〕 `

## Flow area per column

The following ratios compare mean end velocity with the reference at the same
total volume flow, assuming equal flow per tube. They do not predict how the
three channels actually divide the flow.

¢%%` ColumnCount = 2 * OuterCount + CenterCount = 〔13〕 `

¢%%` OuterSpeedRatio = OuterCount * Goal / (ColumnCount * OuterArea) = 〔0.998〕 `

¢%%` CenterSpeedRatio = CenterCount * Goal / (ColumnCount * CenterArea) = 〔1〕 `

An alternative is to match area per column exactly. These depths would replace
the common depth.

¢%%` ExactOuter = OuterBore / 2 + (Goal * OuterCount / ColumnCount - pi *
OuterBore^2 / 8) / OuterBore = 〔238〕 mm `

¢%%` ExactCenter = CenterBore / 2 + (Goal * CenterCount / ColumnCount - pi *
CenterBore^2 / 8) / CenterBore = 〔239〕 mm `

Hydraulic diameter uses four times the area divided by wetted perimeter,
counting the plate face. These are nominal sections away from tube openings.
[Friction losses][2] also depend on length, velocity and friction factor. A
header calculation must include changing axial flow, entries, exits and
distribution.

¢%%` OriginalHydraulic = 4 * Goal / (Original + pi * Original / 2) = 〔326〕 mm `

¢%%` OuterHydraulic = 4 * OuterArea / (OuterBore + 2 * OuterStraight + pi *
OuterBore / 2) = 〔192〕 mm `

¢%%` CenterHydraulic = 4 * CenterArea / (CenterBore + 2 * CenterStraight + pi *
CenterBore / 2) = 〔218〕 mm `

## Wall pressure check

Use the existing provisional 30 MPa differential and 120 MPa water and 80 MPa
steam stress assumptions. Give no credit for neighboring chambers supporting
each other. For a strip of straight wall with rotation prevented at both ends,
the uniform pressure gives an [end moment][3] per unit width of pH²/12. Divide
by the [section modulus][4] per unit width of t²/6. This idealization shows the
scale of wall bending alone. The actual curved bottom, plate and flat walls
deform together.

¢` Pressure = 30 'MPa' `

¢` WaterStress = 120 'MPa' `

¢` SteamStress = 80 'MPa' `

¢%%` OuterBend = Pressure * (OuterStraight / Wall)^2 / 2 = 〔240〕 MPa `

¢%%` CenterBend = Pressure * (CenterStraight / Wall)^2 / 2 = 〔181〕 MPa `

The direct tensile stress from the projected opening remains. The separate
values below exclude bending. Neither stress check includes joints, fatigue,
thermal gradients or creep.

¢%%` OuterDirect = Pressure * OuterBore / (2 * Wall) = 〔58.5〕 MPa `

¢%%` CenterDirect = Pressure * CenterBore / (2 * Wall) = 〔74.3〕 MPa `

## Floor clearance and footprint

Retain the previous simply supported plate estimates only as dimensional inputs.
Align all tube-side faces at the 500 mm trial elevation. Use the thickest sheet
in each bank for minimum floor clearance. Recalculate the coupled housing and
sheet before assigning pressure capacity.

¢` Lift = 500 mm `

¢` WaterPlate = 146.042 mm `

¢` SteamPlate = 178.864 mm `

¢` BankSpacing = 654.4 mm `

¢` SaltSheetSpacing = 1492 mm `

¢%%` WaterGap = Lift - WaterPlate - OutsideDepth = 〔75.9〕 mm `

¢%%` SteamGap = Lift - SteamPlate - OutsideDepth = 〔43.1〕 mm `

¢%%` BetweenBanks = BankSpacing - BankWidth = 〔-95.6〕 mm `

¢%%` SpareWidth = SaltSheetSpacing - 2 * BankWidth = 〔-8〕 mm `

Negative horizontal gaps indicate overlap in plan. Extending the sides adds no
width. The previous 40 mm wall arrangement already needs a revised tube layout.
Allow separately for insulation, inspection, supports, thermal motion and
access to the air inlet.

## Added mass for one generator

Include both straight side strips of all three channels on both services.
Compare with the same split semicircular shells and the same flat plates. No
allowance for ends, reinforcement, piping, welds or supports.

¢` Length = 17.958 m `

¢` SteelDensity = 7850 kg/m3 `

¢%%` AddedWaterSide = 2 * Wall * (2 * OuterStraight + CenterStraight) * Length *
SteelDensity = 〔5,178〕 kg `

¢%%` AddedBoth = 2 * AddedWaterSide = 〔10,357〕 kg `

¢%%` ExtraVolume = (Combined - ShallowArea) * Length = 〔1.39〕 m3 `

Extra volume is per service. The extra steel is the cost of restoring the
original flow area with this shape. Before increasing chamber depth, compare
the actual flow and pressure-drop budget for the six-generator arrangement with
the assumptions behind the original opening.

[1]: Three%20manifolds%20-%20Hurmet.md

[2]: https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1012-92%5FVOL3.pdf#page=53

[3]: https://engineeringlibrary.org/reference/beam-forces-moments-air-force-stress-manual

[4]: https://engineeringlibrary.org/reference/simple-beam-bending-air-force-stress-manual
