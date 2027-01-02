---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Dividing each bottom manifold into three

¢` format = "h3" `

The two U-tube ends open into separate half cylinders below the bundle. These
calculations estimate the scale of pressure bending for each long flat sheet.
The two supports are the longitudinal shell walls. Keep the tube sheet and
chamber in the same structural review.

## Pressure and stress inputs

The [pipe study][1] used 24 MPa absolute operating pressure and 30 MPa gauge
design pressure. Assume air outside at atmospheric pressure. Borrow the pipe
study's trial stresses at 325 °C for feedwater and 600 °C for steam. A material
grade, service life and applicable stress limits for thick plate still need
selection.

¢` DeltaP = 30 'MPa' `

¢` WaterStress = 120 'MPa' `

¢` SteamStress = 80 'MPa' `

## Original geometry of either sheet

The [Blender study][2] uses a half cylinder below each sheet. Assume the load
reacts at the midpoint of each shell wall. The reaction line can move when the
connection is modeled. The outer width follows the shell diameter in this trial.

¢` Width = 574 mm `

¢` ShellWall = 20 mm `

¢` Trial = 100 mm `

¢` Lift = 500 mm `

¢` Hole = 24.7 mm `

¢` PitchAcross = 42 mm `

¢` PitchAlong = 49.2 mm `

¢` Columns = 13 `

¢` Rows = 365 `

¢%%` ClearSpan = Width - 2 * ShellWall = 〔534〕 mm `

¢%%` Span = Width - ShellWall = 〔554〕 mm `

¢%%` Length = Rows * PitchAlong = 〔18〕 m `

¢%%` HoleCount = Rows * Columns = 〔4,745〕 `

¢%%` RimLand = (ClearSpan - (Columns - 1) * PitchAcross - Hole) / 2 = 〔2.65〕 mm `

¢%%` WebAcross = PitchAcross - Hole = 〔17.3〕 mm `

¢%%` WebAlong = PitchAlong - Hole = 〔24.5〕 mm `

The strip bends across the short span. A cut through one column parallel to the
long edge leaves the following fraction of metal per repeat. Use it as a
sensitivity factor on bending section modulus. It is a simplified net section
and cannot represent the actual local stress field. The 42 mm pitch sets the
distance between columns across the span.

¢%%` Fraction = WebAlong / PitchAlong = 〔0.498〕 `

## Pressure bending

Apply uniform pressure across the assumed span, with no tube support or relief
for holes. For a strip one unit wide, the [beam moments][3] are pL²/12 at the
fixed ends or pL²/8 at midspan with simple supports. The solid section modulus
per unit width is t²/6. Equate nominal bending stress to each trial stress. The
first two results ignore all holes.

¢%%` SolidFixedWater = Span * sqrt(DeltaP / (2 * WaterStress)) = 〔196〕 mm `

¢%%` SolidFixedSteam = Span * sqrt(DeltaP / (2 * SteamStress)) = 〔240〕 mm `

For a sensitivity check, reduce the section modulus everywhere by the metal
fraction. Applying the reduction even at the solid edges is deliberately
pessimistic there. Neither support model establishes a bound on actual local
stress.

¢%%` FixedWater = SolidFixedWater / sqrt(Fraction) = 〔278〕 mm `

¢%%` FixedSteam = SolidFixedSteam / sqrt(Fraction) = 〔340〕 mm `

¢%%` SimpleWater = Span * sqrt(3 * DeltaP / (4 * WaterStress * Fraction)) =
〔340〕 mm `

¢%%` SimpleSteam = Span * sqrt(3 * DeltaP / (4 * SteamStress * Fraction)) =
〔416〕 mm `

Repeat the rotating-edge estimate at the shorter clear opening.

¢%%` ClearWater = SimpleWater * ClearSpan / Span = 〔328〕 mm `

¢%%` ClearSteam = SimpleSteam * ClearSpan / Span = 〔401〕 mm `

Even with solid metal and fixed edges the original trial sheet gives this
nominal stress.

¢%%` TrialStress = DeltaP * (Span / Trial)^2 / 2 = 〔460〕 MPa `

## Chamber and joint check

The projected width of the pressurized half cylinder sets the total separating
load. Each long seam carries half the resultant in a symmetric free body
without other supports. Divide the force on a one-metre length of one seam by
its shell section to see the average direct stress. This check uses only the
shell pressure load. It excludes bending, weld geometry and any reinforcement.

¢` StripLength = 1 m `

¢%%` SeamLoad = DeltaP * ClearSpan * StripLength / 2 = 〔8,010〕 kN `

¢%%` ShellStress = SeamLoad / (ShellWall * StripLength) = 〔401〕 MPa `

## Original space and mass

Use the rotating-edge results for this comparison. Keep the chamber outer radius
unchanged. Negative floor clearance means that the chamber projects below the
floor datum. Insulation, supports, end closures, corrosion, manufacturing
tolerances and service room are excluded. Use a provisional steel density and
deduct the cylindrical holes.

¢` SteelDensity = 7850 kg/m3 `

¢%%` WaterGap = Lift - Width / 2 - SimpleWater = 〔-127〕 mm `

¢%%` SteamGap = Lift - Width / 2 - SimpleSteam = 〔-203〕 mm `

¢%%` MetalArea = Width * Length - HoleCount * pi * Hole^2 / 4 = 〔8.03〕 m2 `

¢%%` WaterMass = MetalArea * SimpleWater * SteelDensity = 〔21,440〕 kg `

¢%%` SteamMass = MetalArea * SimpleSteam * SteelDensity = 〔26,259〕 kg `

## Three separate half cylinders per service

Try two outer banks of four columns and a central bank of five. Keep all 365
rows, the original hole diameter, the pitch inside each bank and the same edge
land. Each chamber has its own flat sheet. Allow no space between adjacent
sheet edges, so these widths are minimum envelopes. Each U-tube needs the same
grouping at both ends.

¢` OuterCount = 4 `

¢%%` CenterCount = Columns - 2 * OuterCount = 〔5〕 `

¢%%` OuterOpening = (OuterCount - 1) * PitchAcross + Hole + 2 * RimLand = 〔156〕 mm `

¢%%` CenterOpening = (CenterCount - 1) * PitchAcross + Hole + 2 * RimLand =
〔198〕 mm `

The first comparison keeps the old wall thickness. Change the split wall input
independently to test another housing. Each bending span is the clear opening
plus one wall thickness.

¢` SplitWall = 20 mm `

¢%%` OuterSpan = OuterOpening + SplitWall = 〔176〕 mm `

¢%%` CenterSpan = CenterOpening + SplitWall = 〔218〕 mm `

¢%%` OuterWidth = OuterSpan + SplitWall = 〔196〕 mm `

¢%%` CenterWidth = CenterSpan + SplitWall = 〔238〕 mm `

¢%%` BankWidth = 2 * OuterWidth + CenterWidth = 〔630〕 mm `

¢%%` BoundaryPitch = Hole + 2 * RimLand + 2 * SplitWall = 〔70〕 mm `

¢%%` ExtraWidth = BankWidth - Width = 〔56〕 mm `

## Bending and drilled mass

For the same perforations, pressure and trial stress, thickness scales linearly
with reaction span in the strip model. Use the simple support case for the mass
comparison.

¢%%` OuterWater = SimpleWater * OuterSpan / Span = 〔108〕 mm `

¢%%` CenterWater = SimpleWater * CenterSpan / Span = 〔134〕 mm `

¢%%` OuterSteam = SimpleSteam * OuterSpan / Span = 〔132〕 mm `

¢%%` CenterSteam = SimpleSteam * CenterSpan / Span = 〔164〕 mm `

¢%%` FixedOuterWater = FixedWater * OuterSpan / Span = 〔88.2〕 mm `

¢%%` FixedCenterWater = FixedWater * CenterSpan / Span = 〔109〕 mm `

¢%%` FixedOuterSteam = FixedSteam * OuterSpan / Span = 〔108〕 mm `

¢%%` FixedCenterSteam = FixedSteam * CenterSpan / Span = 〔134〕 mm `

¢%%` OuterMetal = OuterWidth * Length - Rows * OuterCount * pi * Hole^2 / 4 =
〔2.82〕 m2 `

¢%%` CenterMetal = CenterWidth * Length - Rows * CenterCount * pi * Hole^2 / 4 =
〔3.4〕 m2 `

¢%%` NewWaterMass = (2 * OuterWater * OuterMetal + CenterWater * CenterMetal) *
SteelDensity = 〔8,352〕 kg `

¢%%` NewSteamMass = (2 * OuterSteam * OuterMetal + CenterSteam * CenterMetal) *
SteelDensity = 〔10,229〕 kg `

¢%%` OldPair = WaterMass + SteamMass = 〔47,699〕 kg `

¢%%` NewPair = NewWaterMass + NewSteamMass = 〔18,580〕 kg `

¢%%` SavedFraction = 1 - NewPair / OldPair = 〔0.61〕 `

¢%%` SixSaved = 6 * (OldPair - NewPair) = 〔174,711〕 kg `

Using the thickest plate across all three banks on each side would simplify
stock selection. This includes the center thickness on both outer banks.

¢%%` CommonStockMass = (2 * OuterMetal + CenterMetal) * (CenterWater +
CenterSteam) * SteelDensity = 〔21,119〕 kg `

## Cross section and shell stress

The area below measures the combined internal half circles of the three new
channels on one side. For unchanged total volumetric flow and comparable end
connections, the ratio of old to new area gives a mean velocity multiple at the
feed or collection end. Actual flow sharing and losses require a hydraulic
model.

¢%%` OldArea = pi * ClearSpan^2 / 8 = 〔0.112〕 m2 `

¢%%` SplitArea = pi * (2 * OuterOpening^2 + CenterOpening^2) / 8 = 〔0.0345〕 m2 `

¢%%` AreaFraction = SplitArea / OldArea = 〔0.308〕 `

¢%%` SpeedMultiple = OldArea / SplitArea = 〔3.24〕 `

¢%%` OuterDirect = DeltaP * OuterOpening / (2 * SplitWall) = 〔117〕 MPa `

¢%%` CenterDirect = DeltaP * CenterOpening / (2 * SplitWall) = 〔149〕 MPa `

## Wider wall sensitivity

Hold both clear openings fixed and increase the trial shell wall. This widening
increases the support span and the mass of the flat sheets. Compare average
direct stress only. No joint or wall qualification is implied.

¢` ThickWall = 40 mm `

¢%%` ThickWidth = 2 * OuterOpening + CenterOpening + 6 * ThickWall = 〔750〕 mm `

¢%%` ThickDirect = DeltaP * CenterOpening / (2 * ThickWall) = 〔74.3〕 MPa `

¢%%` ThickOuterWater = SimpleWater * (OuterOpening + ThickWall) / Span = 〔120〕 mm `

¢%%` ThickCenterWater = SimpleWater * (CenterOpening + ThickWall) / Span = 〔146〕 mm `

¢%%` ThickOuterSteam = SimpleSteam * (OuterOpening + ThickWall) / Span = 〔147〕 mm `

¢%%` ThickCenterSteam = SimpleSteam * (CenterOpening + ThickWall) / Span = 〔179〕 mm `

¢%%` AddedArea = 2 * (ThickWall - SplitWall) * Length = 〔0.718〕 m2 `

¢%%` ThickOuterMass = (ThickOuterWater + ThickOuterSteam) * (OuterMetal +
AddedArea) * SteelDensity = 〔7,432〕 kg `

¢%%` ThickCenterMass = (ThickCenterWater + ThickCenterSteam) * (CenterMetal +
AddedArea) * SteelDensity = 〔10,503〕 kg `

¢%%` ThickTotal = 2 * ThickOuterMass + ThickCenterMass = 〔25,367〕 kg `

¢%%` ThickSaving = 1 - ThickTotal / OldPair = 〔0.468〕 `

## Space between the two salt sheets

The opposing salt sheets start 746 mm from the generator centerline. Both bottom
banks sit in the opening between them in plan. These horizontal checks omit
vertical offsets, bend paths, access and insulation. A negative result signals
overlap in projection.

¢` SideOffset = 746 mm `

¢` BankOffset = 327.2 mm `

¢%%` SplitCenterGap = 2 * BankOffset - BankWidth = 〔24.4〕 mm `

¢%%` ThickCenterGap = 2 * BankOffset - ThickWidth = 〔-95.6〕 mm `

¢%%` ThickPlanSpace = 2 * SideOffset - 2 * ThickWidth = 〔-8〕 mm `

This comparison covers drilled plate mass only. Extra shell walls, collectors,
welds and support structure are excluded. The original outer hole margin is
carried forward only for comparison. No allowance is included for joining
tools, weld preparation or gaps. Review tube spreading, salt elbow clearance
and air access before changing the gallery.

The computed thicknesses are comparable to the span. Elementary beam theory
loses accuracy in that regime. The housing, perforated sheet and tube joints
need a coupled thick-section assessment including transverse shear, stress
concentrations, thermal gradients, fatigue and time-dependent material
behavior. Establish the governing construction rules before choosing a nominal
thickness. [ASME PTB-7][4] describes conventional tubesheet criteria. This
calculation makes no claim of code compliance.

[1]: ../../../power-plant/calculations/steam-water-piping/steam-water-pipe-check.md

[2]: ../geometry/docs/sg-detail.md

[3]: https://people.duke.edu/%7Ehpgavin/egr201/CourseNotes/BeamAnalysisTables-AISC.pdf

[4]: https://www.asme.org/codes-standards/find-codes-standards/criteria-for-shell-and-tube-heat-exchangers-according-to-part-uhx-of-asme-section-viii-division-1
