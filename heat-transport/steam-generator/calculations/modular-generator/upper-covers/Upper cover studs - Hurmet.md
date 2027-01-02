---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# Upper salt cover studs

¢` format = "h3" `

D-094. One five-section module has two covers with 64 retained M18 studs each.
This comparison uses the most heavily loaded pitch and assumes full retention
of the high assembly preload.

## Load per stud

The trial seating load includes a 30% allowance for ring shape. The lever ratio
assumes an outer edge reaction. The pressure input is gauge pressure.

¢` SeatLine = 364.2638173127 N/mm `

¢` Spacing = 85.4 mm `

¢` Lever = 42 mm `

¢` Arm = 25.5 mm `

¢` Scatter = 0.1 `

¢` Pressure = 1 bar `

¢` HalfWidth = 197 mm `

¢%%` Nominal = SeatLine * Spacing * Lever / (Arm * (1 - Scatter)) = 〔56.9〕 kN `

¢%%` Opening = Pressure * HalfWidth * Spacing = 〔1.68〕 kN `

¢%%` HighLoad = Nominal * (1 + Scatter) + Opening = 〔64.3〕 kN `

## Blind hole and assumed overlap

The floor and tip space are nominal. The shear estimate credits the full
insertion length. Losing two pitches illustrates the sensitivity to incomplete
threads.

¢` Thickness = 55 mm `

¢` Depth = 43 mm `

¢` Insertion = 36 mm `

¢` Pitch = 2.5 mm `

¢%%` FloorStock = Thickness - Depth = 〔12〕 mm `

¢%%` TipGap = Depth - Insertion = 〔7〕 mm `

¢%%` Reduced = Insertion - 2 * Pitch = 〔31〕 mm `

## Average thread shear

Trial diameters for the tapped rim. The average hides the load concentration at
the first engaged threads.

¢` Major = 17.623 mm `

¢` Inner = 16.600 mm `

¢%%` PerLength = π * Major * (0.5 + (Major - Inner) / (sqrt(3) * Pitch)) =
〔40.8〕 mm `

¢%%` RimArea = PerLength * Insertion = 〔1,467〕 mm2 `

¢%%` RimShear = HighLoad / RimArea = 〔43.8〕 MPa `

¢%%` ReducedShear = HighLoad / (PerLength * Reduced) = 〔50.9〕 MPa `

## Time sensitivity

Assume a 316H rim at 600 °C and 100,000 h exposure. Treating the entire retained
force as sustained primary shear is a sensitivity case. Effective overlap,
creep redistribution, seal retention and the stud material remain open.

¢` ReferenceStress = 62 MPa `

¢%%` Benchmark = 0.6 * ReferenceStress = 〔37.2〕 MPa `

¢%%` ComparisonLength = HighLoad / (PerLength * Benchmark) = 〔42.4〕 mm `
