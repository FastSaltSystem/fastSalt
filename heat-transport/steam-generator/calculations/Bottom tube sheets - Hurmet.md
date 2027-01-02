---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Bottom tube sheets for one gallery generator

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

## Geometry of either sheet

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

## Space and mass for discussion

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
