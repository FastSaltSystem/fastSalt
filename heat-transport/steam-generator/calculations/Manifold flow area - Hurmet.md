---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Clear flow area for feedwater and steam manifolds

¢` format = "h3" `

Estimate the largest mean axial velocity in each bottom passage of a
six-generator plant. Assume feedwater enters and steam leaves at one end, with
equal duty per generator and equal mass flow per U-tube. Each passage carries
its full allocated flow at the connection end. Its axial flow decreases toward
the blind end. Use the open cross section perpendicular to that flow, excluding
walls, partitions and other obstructions.

## Plant and project targets

Take full header volume rates P9 and P1 from the [motor-driven feed pump
study][1] before the main steam reheat split. The [cycle][2] supplies 1500 MW
thermal at 24 MPa absolute, with 560 K feedwater and 830 K steam. Replace the
property inputs if those states change. The older [piping worksheet][3]
supplies project velocity targets. Its three-generator branch rates have been
superseded for this calculation by the [six-generator gallery][4]. These
targets are engineering assumptions for mean velocity.

¢` Generators = 6 `

¢` WaterHeader = 0.930885076075 m3/s `

¢` SteamHeader = 9.66570638759 m3/s `

¢` WaterDensity = 764.509244639 kg/m3 `

¢` SteamDensity = 73.6283741527 kg/m3 `

¢` WaterLimit = 3 m/s `

¢` SteamLimit = 25 m/s `

¢` Columns = 14 `

¢` Rows = 365 `

¢` Pitch = 42 mm `

¢` Hole = 24.7 mm `

¢` Land = 2.65 mm `

¢%%` Tubes = Columns * Rows = 〔5,110〕 `

## Full-flow end of one generator

Use [continuity][5] to calculate clear area as volume flow divided by mean
velocity. The round connection diameter is the equivalent clear bore for one
undivided connection carrying all of that service. The two equal passages in
the [single partition study][6] each carry half. Existing areas below are the
net sums of both passages from that study, using a different partition gauge
for each service.

¢` WaterExisting = 0.135776802911 m2 `

¢` SteamExisting = 0.140885757662 m2 `

### Feedwater

¢%%` WaterFlow = WaterHeader / Generators = 〔0.155〕 m3/s `

¢%%` WaterMass = WaterFlow * WaterDensity = 〔119〕 kg/s `

¢%%` WaterMinimum = WaterFlow / WaterLimit = 〔0.0517〕 m2 `

¢%%` WaterHalf = WaterMinimum / 2 = 〔0.0259〕 m2 `

¢%%` WaterBore = sqrt(4 * WaterMinimum / pi) = 〔257〕 mm `

¢%%` WaterVelocity = WaterFlow / WaterExisting = 〔1.14〕 m/s `

¢%%` WaterRatio = WaterExisting / WaterMinimum = 〔2.63〕 `

¢%%` WaterColumn = WaterMinimum / Columns = 〔3,694〕 mm2 `

### Steam

¢%%` SteamFlow = SteamHeader / Generators = 〔1.61〕 m3/s `

¢%%` SteamMass = SteamFlow * SteamDensity = 〔119〕 kg/s `

¢%%` SteamMinimum = SteamFlow / SteamLimit = 〔0.0644〕 m2 `

¢%%` SteamHalf = SteamMinimum / 2 = 〔0.0322〕 m2 `

¢%%` SteamBore = sqrt(4 * SteamMinimum / pi) = 〔286〕 mm `

¢%%` SteamVelocity = SteamFlow / SteamExisting = 〔11.4〕 m/s `

¢%%` SteamRatio = SteamExisting / SteamMinimum = 〔2.19〕 `

¢%%` SteamColumn = SteamMinimum / Columns = 〔4,603〕 mm2 `

## Separate semicircular manifolds

Compare two banks of seven columns with a 3, 4, 4, 3 split for each service. The
air slots alternate by row as before. Each group receives flow in proportion to
the number of columns it serves. Semicircle area is pi times clear width
squared divided by eight. The width based on the hole pattern allows only the
previous nominal edge land. Compare it with the inside diameter needed for
velocity alone.

¢` TrialWidth = 290 mm `

### Seven columns per passage

¢` SevenCount = 7 `

¢%%` SevenWidth = (SevenCount - 1) * Pitch + Hole + 2 * Land = 〔282〕 mm `

¢%%` SevenArea = pi * SevenWidth^2 / 8 = 〔0.0312〕 m2 `

¢%%` WaterSevenArea = SevenCount * WaterColumn = 〔0.0259〕 m2 `

¢%%` WaterSevenDiameter = sqrt(8 * WaterSevenArea / pi) = 〔257〕 mm `

¢%%` WaterSevenSpeed = WaterFlow * SevenCount / (Columns * SevenArea) = 〔2.48〕 m/s `

¢%%` SteamSevenArea = SevenCount * SteamColumn = 〔0.0322〕 m2 `

¢%%` SteamSevenDiameter = sqrt(8 * SteamSevenArea / pi) = 〔286〕 mm `

¢%%` SteamSevenSpeed = SteamFlow * SevenCount / (Columns * SevenArea) = 〔25.8〕 m/s `

### Three columns per passage

¢` ThreeCount = 3 `

¢%%` ThreeWidth = (ThreeCount - 1) * Pitch + Hole + 2 * Land = 〔114〕 mm `

¢%%` ThreeArea = pi * ThreeWidth^2 / 8 = 〔0.0051〕 m2 `

¢%%` WaterThreeArea = ThreeCount * WaterColumn = 〔0.0111〕 m2 `

¢%%` WaterThreeDiameter = sqrt(8 * WaterThreeArea / pi) = 〔168〕 mm `

¢%%` WaterThreeSpeed = WaterFlow * ThreeCount / (Columns * ThreeArea) = 〔6.51〕 m/s `

¢%%` SteamThreeArea = ThreeCount * SteamColumn = 〔0.0138〕 m2 `

¢%%` SteamThreeDiameter = sqrt(8 * SteamThreeArea / pi) = 〔188〕 mm `

¢%%` SteamThreeSpeed = SteamFlow * ThreeCount / (Columns * ThreeArea) = 〔67.6〕 m/s `

### Four columns per passage

¢` FourCount = 4 `

¢%%` FourWidth = (FourCount - 1) * Pitch + Hole + 2 * Land = 〔156〕 mm `

¢%%` FourArea = pi * FourWidth^2 / 8 = 〔0.00956〕 m2 `

¢%%` WaterFourArea = FourCount * WaterColumn = 〔0.0148〕 m2 `

¢%%` WaterFourDiameter = sqrt(8 * WaterFourArea / pi) = 〔194〕 mm `

¢%%` WaterFourSpeed = WaterFlow * FourCount / (Columns * FourArea) = 〔4.64〕 m/s `

¢%%` SteamFourArea = FourCount * SteamColumn = 〔0.0184〕 m2 `

¢%%` SteamFourDiameter = sqrt(8 * SteamFourArea / pi) = 〔217〕 mm `

¢%%` SteamFourSpeed = SteamFlow * FourCount / (Columns * FourArea) = 〔48.2〕 m/s `

## Common trial width for two seven-column manifolds

For each service use two independent semicircles of equal width. TrialWidth is
the inside diameter of each. The trial land measures the clear distance from
the edge of the last drilled hole to the inside face of the wall for a centered row.

¢%%` TrialArea = pi * TrialWidth^2 / 8 = 〔0.033〕 m2 `

¢%%` TrialLand = (TrialWidth - (SevenCount - 1) * Pitch - Hole) / 2 = 〔6.65〕 mm `

¢%%` WaterTrial = WaterFlow / (2 * TrialArea) = 〔2.35〕 m/s `

¢%%` SteamTrial = SteamFlow / (2 * TrialArea) = 〔24.4〕 m/s `

¢%%` WaterFraction = TrialArea / WaterMinimum = 〔0.639〕 `

¢%%` SteamFraction = TrialArea / SteamMinimum = 〔0.513〕 `

Fraction is the largest share of generator flow one trial passage could carry at
the selected limit. A value near one half leaves little room for uneven flow.
The calculation excludes pressure drop, transient flow, local contraction and
jet velocities, tube projection, structural thickness and welding access. It
assumes one connection end per passage. Changing the number or position of
connections changes the maximum axial flow.

## Unequal flow sensitivity

Use a deliberately uneven split for illustration. The larger share sets the
required section of each identical half. This does not predict the actual split.

¢` HeavyShare = 0.55 `

¢%%` WaterHeavy = WaterFlow * HeavyShare / TrialArea = 〔2.58〕 m/s `

¢%%` SteamHeavy = SteamFlow * HeavyShare / TrialArea = 〔26.8〕 m/s `

¢%%` WaterWide = sqrt(8 * HeavyShare * WaterMinimum / pi) = 〔269〕 mm `

¢%%` SteamWide = sqrt(8 * HeavyShare * SteamMinimum / pi) = 〔300〕 mm `

¢` LargerWidth = 305 mm `

¢%%` LargerArea = pi * LargerWidth^2 / 8 = 〔0.0365〕 m2 `

¢%%` WaterLarger = WaterFlow * HeavyShare / LargerArea = 〔2.34〕 m/s `

¢%%` SteamLarger = SteamFlow * HeavyShare / LargerArea = 〔24.3〕 m/s `

Open in Hurmet for editing. Run check_manifold_flow_area.cjs with Node.js 24 and
HURMET_ENGINE and TEMML\_ENGINE pointing to the project runtime for the
reference check and HTML preview. The verification script is pinned to the
six-generator case.

[1]: ../../../power-plant/calculations/power-cycle/Motor-BFP%20equipment%20sizing%20-%20Hurmet.md

[2]: ../../../power-plant/calculations/power-cycle/BFP%20drive%20comparison%20-%20Hurmet.md

[3]: ../../../power-plant/calculations/steam-water-piping/Steam%20and%20feedwater%20pipe%20sizing%20-%20Hurmet.md

[4]: ../../steam-generator-gallery/calculations/gallery-reflow.md

[5]: https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/mass-flow-rate/

[6]: Single%20partition%20-%20Hurmet.md
