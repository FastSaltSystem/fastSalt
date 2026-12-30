---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Coolant pump gas cushion

¢` format = "h3" `

Static sensitivity for each graphite seal. Reconstructed from the pump model,
with elevations relative to the discharge axis. The narrow annulus ends at the
supply chamber, below the 938 mm supply axis and 962 mm bushing face. The whole
straight interval is a geometric ceiling on travel.

¢` Bottom = 146 mm `

¢` Top = 909 mm `

¢` Shaft = 250 mm `

¢` Passage = 280 mm `

¢` Density = 1656.245 kg/m3 `

¢` Gravity = 9.80665 m/s2 `

¢%%` Travel = Top - Bottom = 〔763〕 mm `

¢%%` SweptVolume = pi * (Passage^2 - Shaft^2) * Travel / 4 = 〔9.53〕 L `

¢%%` Gradient = Density * Gravity = 〔16.2〕 kPa/m `

¢%%` FullSpan = Gradient * Travel = 〔12.4〕 kPa `

¢%%` HalfSpan = FullSpan / 2 = 〔6.2〕 kPa `

## Fixed gas pressure during a change in duty

Assume the upper generator gas pressure stays fixed. Start with a centered
surface. Use a rounded 70 kPa loss to suction and vary the unknown fraction of
running pump differential seen at the cavity. Positive liquid pressure change
raises the interface. All pressures here are differences.

¢` PumpRise = 214.31969045929 kPa `

¢` SuctionLoss = 70 kPa `

¢%%` BalanceFraction = SuctionLoss / PumpRise = 〔0.327〕 `

¢` FractionQuarter = 0.25 `

¢%%` ChangeQuarter = FractionQuarter * PumpRise - SuctionLoss = 〔-16.4〕 kPa `

¢%%` ShiftQuarter = ChangeQuarter / Gradient = 〔-1.01〕 m `

¢` FractionThirty = 0.3 `

¢%%` ChangeThirty = FractionThirty * PumpRise - SuctionLoss = 〔-5.7〕 kPa `

¢%%` ShiftThirty = ChangeThirty / Gradient = 〔-0.351〕 m `

¢` FractionThird = 0.33333333333333 `

¢%%` ChangeThird = FractionThird * PumpRise - SuctionLoss = 〔1.44〕 kPa `

¢%%` ShiftThird = ChangeThird / Gradient = 〔0.0887〕 m `

¢` FractionForty = 0.4 `

¢%%` ChangeForty = FractionForty * PumpRise - SuctionLoss = 〔15.7〕 kPa `

¢%%` ShiftForty = ChangeForty / Gradient = 〔0.968〕 m `

¢` FractionHalf = 0.5 `

¢%%` ChangeHalf = FractionHalf * PumpRise - SuctionLoss = 〔37.2〕 kPa `

¢%%` ShiftHalf = ChangeHalf / Gradient = 〔2.29〕 m `

¢` FractionFull = 1 `

¢%%` ChangeFull = FractionFull * PumpRise - SuctionLoss = 〔144〕 kPa `

¢%%` ShiftFull = ChangeFull / Gradient = 〔8.89〕 m `

A shift outside ±0.382 m means the static balance would leave the narrow
passage. The predicted shift then ceases to describe a physical level. Gas
compressibility, vortex formation, leakage and response of the regulator are
outside this calculation.

Sheet 6 shows PDCV-604A/B/C on the nitrogen branches below the graphite
bushings. The leakage returns G-404A/B/C start above them. The liquid
reference, pressure setting and response during starts and stops remain open.

See modular-pump/README.md for sources, assumptions and checks. Run design.py to
update linked inputs and Python results.
