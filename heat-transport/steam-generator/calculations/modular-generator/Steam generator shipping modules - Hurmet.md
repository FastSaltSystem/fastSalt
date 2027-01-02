---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Shipping modules for the 50-section steam generator

¢` format = "h3" `

Historical study, 30 December 2026. The five- and ten-section loads include
extensions and removable end covers. The later design uses solid ends and tee
access.

[Return to the comparison][1]. The model uses 7850 kg/m³ for metal. The measured
masses below refer to one 442.8 mm repeat unless otherwise indicated. The
sheets are drilled. Their continuous display envelopes overstate mass. Each
block retains four secondary extensions and eight removable secondary covers.
Salt chambers terminate with eight blind ends.

## Mass by component

¢` WaterTubes = 3646.87973595 kg `

¢` SaltTubes = 3021.649632 kg `

¢` AirTubes = 1087.6276736 kg `

¢` PostAndSupports = 1338.54781137 kg `

¢` Joint = 13.8787916694 kg `

¢` SecondaryFields = 1721.0648191 kg `

¢` SaltSheets = 125.2538935 kg `

¢` SaltShells = 70.412173574 kg `

¢` BridgeAndTap = 32.5563678 kg `

¢` GasPipe = 2.004937885 kg `

¢` RailRate = 579.579975961 kg/m `

Each independent module needs the following end hardware. The salt ports and
stubs are the net change for two connections per group of five sections.

¢` Extensions = 3264.0088678 kg `

¢` Covers = 248.827259 kg `

¢` Nozzles = 258.452544426 kg `

¢` BlankEnds = 35.2129962 kg `

¢` SaltBranches = 19.9283434959 kg `

¢` FullForks = 5862.4793025 kg `

## Shipping assumptions

Allow 5% for unmodeled detail and an additional 8% for the shipping fixture.
Packaging adds 0.50 m in length, 0.20 m in width and 0.35 m in height overall.
Vehicle and trailer dimensions are excluded. The former vertical axis lies
along the load. Keep the 2.90 m salt nozzle span vertical for the low package.

¢` DetailFraction = 0.05 `

¢` FrameFraction = 0.08 `

¢` Pitch = 0.4428 m `

¢` Extension = 0.8 m `

¢` EndProjection = 0.068 m `

¢` SaltSpan = 2.9 m `

¢` Axis = 15.05 m `

¢` EndPadding = 0.5 m `

¢` SidePadding = 0.2 m `

¢` SaddleHeight = 0.35 m `

¢%%` TubeMass = WaterTubes + SaltTubes + AirTubes = 〔7,756〕 kg `

¢%%` FixedEnds = Extensions + Covers + Nozzles + BlankEnds = 〔3,807〕 kg `

¢%%` PerSection = TubeMass + PostAndSupports + SecondaryFields + SaltSheets +
SaltShells + GasPipe = 〔11,013〕 kg `

¢%%` ShippingLength = Axis + EndPadding = 〔15.6〕 m `

¢%%` ShippingHeight = SaltSpan + SaddleHeight = 〔3.25〕 m `

## Five sections

¢` RowsFive = 5 `

¢` CrossoversFive = 3 `

¢%%` BankFive = RowsFive * Pitch = 〔2.21〕 m `

¢%%` RailsFive = (BankFive + Extension) * RailRate = 〔1,747〕 kg `

¢%%` CoreFive = RowsFive * PerSection + RailsFive + (RowsFive - 1) * Joint =
〔56,870〕 kg `

¢%%` NetFive = CoreFive + FixedEnds + CrossoversFive * BridgeAndTap + RowsFive *
SaltBranches / 5 = 〔60,794〕 kg `

¢%%` DryFive = NetFive * (1 + DetailFraction) = 〔63,833〕 kg `

¢%%` ShippedFive = DryFive * (1 + FrameFraction) = 〔68,940〕 kg `

¢%%` WithForksFive = (NetFive + FullForks - Nozzles) * (1 + DetailFraction) =
〔69,718〕 kg `

¢%%` DepthFive = BankFive + Extension + 2 * EndProjection = 〔3.15〕 m `

¢%%` WidthFive = DepthFive + SidePadding = 〔3.35〕 m `

¢%%` TurnedHeightFive = DepthFive + SaddleHeight = 〔3.5〕 m `

## Ten sections

¢` RowsTen = 10 `

¢` CrossoversTen = 5 `

¢%%` BankTen = RowsTen * Pitch = 〔4.43〕 m `

¢%%` RailsTen = (BankTen + Extension) * RailRate = 〔3,030〕 kg `

¢%%` CoreTen = RowsTen * PerSection + RailsTen + (RowsTen - 1) * Joint =
〔113,289〕 kg `

¢%%` NetTen = CoreTen + FixedEnds + CrossoversTen * BridgeAndTap + RowsTen *
SaltBranches / 5 = 〔117,299〕 kg `

¢%%` DryTen = NetTen * (1 + DetailFraction) = 〔123,163〕 kg `

¢%%` ShippedTen = DryTen * (1 + FrameFraction) = 〔133,016〕 kg `

¢%%` WithForksTen = (NetTen + FullForks - Nozzles) * (1 + DetailFraction) =
〔129,048〕 kg `

¢%%` DepthTen = BankTen + Extension + 2 * EndProjection = 〔5.36〕 m `

¢%%` WidthTen = DepthTen + SidePadding = 〔5.56〕 m `

¢%%` TurnedHeightTen = DepthTen + SaddleHeight = 〔5.71〕 m `

## Common hardware shipped separately

Round headers and drops use hollow walls. The air casing and insulation are
common to a generator. The enclosure estimate uses the reference area of 853.23
m², 400 mm wool at 145 kg/m³ and a pair of 3 mm skins. Shared equipment will
change with the final module spacing.

¢` Trunks = 21019.0600902 kg `

¢` Drops = 3921.72955831 kg `

¢` Saddles = 6100.8765648 kg `

¢` AirCasing = 45128.9486025 kg `

¢` Jacket = 89674.27331 kg `

¢%%` SharedMass = Trunks + Drops + Saddles + AirCasing + Jacket = 〔165,845〕 kg `

[1]: ../outputs/modular-generator/counterflow-shipping/index.html
