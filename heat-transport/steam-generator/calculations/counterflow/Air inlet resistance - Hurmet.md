---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-29
---------------

# Bottom inlet and air tube resistance

¢` format = "h3" `

[Read the study][1] for assumptions and sensitivity. This worksheet checks the
pressure arithmetic at fixed air flows. The Python model supplies the
equivalent slot coefficients, spread friction and temperature-weighted Darcy
factors for these two cases. Recompute those coefficients when changing the
geometry or flow.

## Measured geometry and inlet properties

¢` Density = 1.1839251532625 kg/m3 `

¢` Count = 1600 `

¢` Bore = 490.8637525119637 mm2 `

¢` Wetted = 85.291746071887 mm `

¢` Length = 10.1559998989105 m `

¢` Bank = 22.14 m `

¢` Deck = 12.090264 m2 `

¢` Throat = 2.2685722109017 m2 `

¢%%` Hydraulic = 4 * Bore / Wetted = 〔23〕 mm `

¢%%` Passages = Count * Bore = 〔0.785〕 m2 `

¢` FeedInner = 41.6 mm `

¢` FeedMiddle = 86.2 mm `

¢` FeedOuter = 88.1 mm `

¢%%` FeedArea = Bank * (FeedInner + FeedMiddle + FeedOuter) = 〔4.78〕 m2 `

¢` SteamInner = 12.3 mm `

¢` SteamMiddle = 27.6 mm `

¢` SteamOuter = 58.8 mm `

¢%%` SteamArea = Bank * (SteamInner + SteamMiddle + SteamOuter) = 〔2.19〕 m2 `

## Natural draft reference flow

The reference flow serves six generators, each with two parallel banks. The
pressure comparison uses equal bank flow.

¢` LowTotal = 26.9539520396632 kg/s `

¢` LowFriction = 0.0769790768893 `

¢` LowSpread = 0.5213885501703 Pa `

¢` LowFeedFactor = 1.6857790540669 `

¢` LowSteamFactor = 1.8846162257104 `

¢%%` LowMass = LowTotal / 12 = 〔2.25〕 kg/s `

¢%%` LowHead = LowMass^2 / (2 * Density * Passages^2) = 〔3.45〕 Pa `

¢%%` LowWall = LowFriction * (Length / Hydraulic) * LowHead = 〔117〕 Pa `

¢%%` LowCommon = LowSpread + LowHead * (2 * (Passages / Deck)^2 + (Passages /
Throat)^2 + 0.5) = 〔2.69〕 Pa `

¢%%` LowFeedGap = LowFeedFactor * LowHead * (Passages / FeedArea)^2 = 〔0.157〕 Pa `

¢%%` LowFeedInlet = LowCommon + LowFeedGap = 〔2.85〕 Pa `

¢%%` LowSteamGap = LowSteamFactor * LowHead * (Passages / SteamArea)^2 = 〔0.841〕 Pa `

¢%%` LowSteamInlet = LowCommon + LowSteamGap = 〔3.53〕 Pa `

¢%%` LowExtra = LowSteamGap - LowFeedGap = 〔0.684〕 Pa `

Extra pressure as a percentage of straight tube friction

¢%%` LowPercent = 100 * LowExtra / LowWall = 〔0.583〕 `

## Fan reference flow

The reference flow serves six generators, each with two parallel banks. The
pressure comparison uses equal bank flow.

¢` HighTotal = 83.4459220466278 kg/s `

¢` HighFriction = 0.0869878146125 `

¢` HighSpread = 1.6141509879327 Pa `

¢` HighFeedFactor = 1.6741848649956 `

¢` HighSteamFactor = 1.8299394727604 `

¢%%` HighMass = HighTotal / 12 = 〔6.95〕 kg/s `

¢%%` HighHead = HighMass^2 / (2 * Density * Passages^2) = 〔33.1〕 Pa `

¢%%` HighWall = HighFriction * (Length / Hydraulic) * HighHead = 〔1,271〕 Pa `

¢%%` HighCommon = HighSpread + HighHead * (2 * (Passages / Deck)^2 + (Passages /
Throat)^2 + 0.5) = 〔22.4〕 Pa `

¢%%` HighFeedGap = HighFeedFactor * HighHead * (Passages / FeedArea)^2 = 〔1.5〕 Pa `

¢%%` HighFeedInlet = HighCommon + HighFeedGap = 〔23.9〕 Pa `

¢%%` HighSteamGap = HighSteamFactor * HighHead * (Passages / SteamArea)^2 =
〔7.83〕 Pa `

¢%%` HighSteamInlet = HighCommon + HighSteamGap = 〔30.2〕 Pa `

¢%%` HighExtra = HighSteamGap - HighFeedGap = 〔6.33〕 Pa `

Extra pressure as a percentage of straight tube friction

¢%%` HighPercent = 100 * HighExtra / HighWall = 〔0.498〕 `

[1]: ../outputs/counterflow/air-inlet-resistance/index.html
