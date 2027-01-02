---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Salt manifold flow and tube-sheet bending

¢` format = "h3" `

Compare three options in the [detailed model][1] of a single generator. The
water and steam manifolds are separate. The two vertical salt sheets each have
nine levels of 364 holes. This comparison leaves all geometry unchanged.

## Flow basis

Use the [gallery branch assumptions][2] and the salt density relation in the
[gallery solver][3]. Compare the normal 50 percent share of one circuit and an
illustrative 60 percent share. The 3 m/s project target is applied to mean
velocity. The high share is a separate sensitivity at unchanged endpoint
temperatures.

¢` Plant = 18500 kg/s `

¢` Loops = 3 `

¢` Share = 0.5 `

¢` HighShare = 0.6 `

¢` Target = 3 m/s `

¢` HotTemperature = 890 K `

¢` ColdTemperature = 810 K `

¢` Intercept = 2112.68 kg/m3 `

¢` Slope = 0.5635 kg/m3/K `

¢%%` Normal = Plant * Share / Loops = 〔3,083〕 kg/s `

¢%%` Higher = Plant * HighShare / Loops = 〔3,700〕 kg/s `

¢%%` Ratio = HighShare / Share = 〔1.2〕 `

## Clear sections from the model

The tall integral area is the polygon in scenes 12 to 14. Take one end feed or
discharge for the peak longitudinal mean. The small half shell in scenes 01 to
03 is a different option. Scenes 09 to 11 use eight evenly spaced branch
connections along the compact shell. Assume equal takeoff flows and equal axial
distribution on each side of every connection. The model represents the nozzles
as intersecting outlines. Actual openings, junction losses and uniformity
remain unresolved.

¢` Integral = 1.18904 m2 `

¢` Branch = 1000 mm `

¢` CompactRadius = 198 mm `

¢` Taps = 8 `

¢` TapBore = 360 mm `

¢` Tubes = 3276 `

¢` EndBore = 20 mm `

¢` Major = 27 mm `

¢` Minor = 11 mm `

¢%%` Header = pi * Branch^2 / 4 = 〔0.785〕 m2 `

¢%%` Compact = pi * CompactRadius^2 / 2 = 〔0.0616〕 m2 `

¢%%` TapTotal = Taps * pi * TapBore^2 / 4 = 〔0.814〕 m2 `

¢%%` Ends = Tubes * pi * EndBore^2 / 4 = 〔1.03〕 m2 `

¢%%` Ovals = Tubes * pi * Major * Minor / 4 = 〔0.764〕 m2 `

### Hot salt

¢%%` HotDensity = Intercept - Slope * HotTemperature = 〔1,611〕 kg/m3 `

¢%%` HotFlow = Normal / HotDensity = 〔1.91〕 m3/s `

¢%%` HotMinimum = HotFlow / Target = 〔0.638〕 m2 `

¢%%` HotHighMinimum = HotMinimum * Ratio = 〔0.765〕 m2 `

¢%%` HotIntegral = HotFlow / Integral = 〔1.61〕 m/s `

¢%%` HotIntegralHigh = HotIntegral * Ratio = 〔1.93〕 m/s `

¢%%` HotBranch = HotFlow / Header = 〔2.44〕 m/s `

¢%%` HotBranchHigh = HotBranch * Ratio = 〔2.92〕 m/s `

¢%%` HotCompact = HotFlow / Compact = 〔31.1〕 m/s `

¢%%` HotCompactHigh = HotCompact * Ratio = 〔37.3〕 m/s `

¢%%` HotTakeoff = HotFlow / TapTotal = 〔2.35〕 m/s `

¢%%` HotTakeoffHigh = HotTakeoff * Ratio = 〔2.82〕 m/s `

¢%%` HotBay = HotFlow / (2 * Taps * Compact) = 〔1.94〕 m/s `

¢%%` HotBayHigh = HotBay * Ratio = 〔2.33〕 m/s `

¢%%` HotEnds = HotFlow / Ends = 〔1.86〕 m/s `

¢%%` HotEndsHigh = HotEnds * Ratio = 〔2.23〕 m/s `

¢%%` HotOvals = HotFlow / Ovals = 〔2.5〕 m/s `

¢%%` HotOvalsHigh = HotOvals * Ratio = 〔3.01〕 m/s `

### Cold salt

¢%%` ColdDensity = Intercept - Slope * ColdTemperature = 〔1,656〕 kg/m3 `

¢%%` ColdFlow = Normal / ColdDensity = 〔1.86〕 m3/s `

¢%%` ColdMinimum = ColdFlow / Target = 〔0.621〕 m2 `

¢%%` ColdHighMinimum = ColdMinimum * Ratio = 〔0.745〕 m2 `

¢%%` ColdIntegral = ColdFlow / Integral = 〔1.57〕 m/s `

¢%%` ColdIntegralHigh = ColdIntegral * Ratio = 〔1.88〕 m/s `

¢%%` ColdBranch = ColdFlow / Header = 〔2.37〕 m/s `

¢%%` ColdBranchHigh = ColdBranch * Ratio = 〔2.84〕 m/s `

¢%%` ColdCompact = ColdFlow / Compact = 〔30.2〕 m/s `

¢%%` ColdCompactHigh = ColdCompact * Ratio = 〔36.3〕 m/s `

¢%%` ColdTakeoff = ColdFlow / TapTotal = 〔2.29〕 m/s `

¢%%` ColdTakeoffHigh = ColdTakeoff * Ratio = 〔2.74〕 m/s `

¢%%` ColdBay = ColdFlow / (2 * Taps * Compact) = 〔1.89〕 m/s `

¢%%` ColdBayHigh = ColdBay * Ratio = 〔2.27〕 m/s `

¢%%` ColdEnds = ColdFlow / Ends = 〔1.81〕 m/s `

¢%%` ColdEndsHigh = ColdEnds * Ratio = 〔2.17〕 m/s `

¢%%` ColdOvals = ColdFlow / Ovals = 〔2.44〕 m/s `

¢%%` ColdOvalsHigh = ColdOvals * Ratio = 〔2.92〕 m/s `

Bay is the maximum longitudinal mean in a uniformly supplied half bay. Ends and
Ovals assume equal flow among all tubes. These are nominal open areas. Local
velocities, the path to the lower slot and the transition losses need a
separate distribution calculation.

## Vertical salt tube sheets

Borrow the 1 MPa differential and 50 MPa effective stress from the [salt pipe
screen][4]. Neither is an established plate design value. The current gallery
pressure profile and maximum credible differential at the sheets are
unresolved. Use net thickness without corrosion, fabrication or tolerance
allowances. The lower pressure is a sensitivity only.

¢` Pressure = 1 MPa `

¢` Lower = 0.25 MPa `

¢` Stress = 50 MPa `

¢` Hole = 24.7 mm `

¢` Pitch = 49.2 mm `

¢` Plate = 30 mm `

¢` Height = 426 mm `

¢` Rim = 15 mm `

¢` Opening = 401 mm `

¢` Length = 17.958 m `

¢` Density = 7850 kg/m3 `

¢%%` Fraction = (Pitch - Hole) / Pitch = 〔0.498〕 `

¢%%` CompactSpan = Height - Rim = 〔411〕 mm `

¢%%` Metal = Length * Height - Tubes * pi * Hole^2 / 4 = 〔6.08〕 m2 `

¢%%` Mass = Metal * Plate * Density = 〔1,432〕 kg `

Use the [previous strip method][5] for bending across the short direction. Take
a projected 401 mm clear opening for the integral chamber and a 411 mm wall
midpoint span for the compact version. Also evaluate the entire 426 mm height
as a span sensitivity. The weld and actual support lines have not been defined.
Uniform pressure gives a [bending moment][6] per unit length of pressure times
span squared divided by eight for simple supports or twelve at fixed ends.
Reduce the section modulus by the along-row ligament fraction. This
approximation ignores tube restraint and local stress concentrations.

### Integral span

¢%%` IntegralBend = 3 * Pressure * Opening^2 / (4 * Fraction * Plate^2) = 〔269〕 MPa `

¢%%` IntegralFixedStress = Pressure * Opening^2 / (2 * Fraction * Plate^2) =
〔179〕 MPa `

¢%%` IntegralSimple = Opening * sqrt(3 * Pressure / (4 * Fraction * Stress)) =
〔69.6〕 mm `

¢%%` IntegralFixed = Opening * sqrt(Pressure / (2 * Fraction * Stress)) = 〔56.8〕 mm `

¢%%` IntegralLowerSimple = IntegralSimple * sqrt(Lower / Pressure) = 〔34.8〕 mm `

¢%%` IntegralLowerFixed = IntegralFixed * sqrt(Lower / Pressure) = 〔28.4〕 mm `

### Compact span

¢%%` CompactBend = 3 * Pressure * CompactSpan^2 / (4 * Fraction * Plate^2) =
〔283〕 MPa `

¢%%` CompactFixedStress = Pressure * CompactSpan^2 / (2 * Fraction * Plate^2) =
〔188〕 MPa `

¢%%` CompactSimple = CompactSpan * sqrt(3 * Pressure / (4 * Fraction * Stress))
= 〔71.3〕 mm `

¢%%` CompactFixed = CompactSpan * sqrt(Pressure / (2 * Fraction * Stress)) =
〔58.2〕 mm `

¢%%` CompactLowerSimple = CompactSimple * sqrt(Lower / Pressure) = 〔35.7〕 mm `

¢%%` CompactLowerFixed = CompactFixed * sqrt(Lower / Pressure) = 〔29.1〕 mm `

### Full span

¢%%` FullBend = 3 * Pressure * Height^2 / (4 * Fraction * Plate^2) = 〔304〕 MPa `

¢%%` FullFixedStress = Pressure * Height^2 / (2 * Fraction * Plate^2) = 〔202〕 MPa `

¢%%` FullSimple = Height * sqrt(3 * Pressure / (4 * Fraction * Stress)) = 〔73.9〕 mm `

¢%%` FullFixed = Height * sqrt(Pressure / (2 * Fraction * Stress)) = 〔60.4〕 mm `

¢%%` FullLowerSimple = FullSimple * sqrt(Lower / Pressure) = 〔37〕 mm `

¢%%` FullLowerFixed = FullFixed * sqrt(Lower / Pressure) = 〔30.2〕 mm `

## Separate check on the tall outer wall

The integral chamber has a 25 mm flat back. As a sensitivity take the clear
vertical height as a one-way span with fixed ends, omitting any intermediate
support. Compute the pressure at which the elastic strip would first reach the
trial stress. The result signals the scale of the support problem. It cannot
predict the behavior of the assembled chamber.

¢` Back = 25 mm `

¢` BackSpan = 2835 mm `

¢%%` BackThreshold = 2 * Stress * (Back / BackSpan)^2 = 〔7.78〕 kPa `

¢%%` SaltVolume = 2 * Integral * Length = 〔42.7〕 m3 `

The back wall and attachment of the tube sheet need a common structural model. A
velocity check does not qualify the pressure boundary. Confirm load cases, end
reactions, material properties, welds, corrosion allowance, thermal expansion,
creep and fatigue. The jacket overlap and plant routing remain open.

Open this worksheet in Hurmet. Run check_salt_manifolds.cjs with Node.js 24,
HURMET_ENGINE and TEMML_ENGINE set to the project modules to reproduce the
reference case. The checker uses the local Blender area and pitch records when
available.

[1]: ../geometry/docs/sg-detail.md

[2]: ../../steam-generator-gallery/calculations/Gallery%20branches%20-%20Hurmet.md

[3]: ../../steam-generator-gallery/calculations/gallery_coupled.py

[4]: ../../coolant-circuit/calculations/Molten-salt%20coolant%20pipe%20wall%20-%20Hurmet.md

[5]: Twin%20semicircular%20manifolds%20-%20Hurmet.md

[6]: https://engineeringlibrary.org/reference/beam-forces-moments-air-force-stress-manual

[7]: ../../steam-generator-gallery/calculations/gallery_coupled.py

[8]: ../../steam-generator-gallery/calculations/gallery_coupled.py

[9]: ../../steam-generator-gallery/calculations/gallery_coupled.py

[10]: ../../steam-generator-gallery/calculations/gallery_coupled.py

[11]: ../../steam-generator-gallery/calculations/gallery_coupled.py

[12]: ../../steam-generator-gallery/calculations/gallery_coupled.py
