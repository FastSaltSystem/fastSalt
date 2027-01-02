---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Raised annex circulation balances

¢` format = "h3" `

The Python model gallery_annex_flow.py solves for the three salt flows and six
pairs of air streams. This sheet checks the heat and pressure balances at that
solution. Changes in geometry or operating conditions require a new solver run.

## Six generators on a common intake

¢` Rows = 364 `

¢` Groups = 3 `

¢` LegLength = 7 m `

¢` Deck = 2.1 m `

¢` Offset = 1.422 m `

¢` Stack = 45 m `

¢%%` AirPassages = 2 * Rows * Groups = 〔2,184〕 `

¢%%` SaltPaths = 3 * Rows * Groups = 〔3,276〕 `

¢%%` HeatedBase = Deck + Offset = 〔3.52〕 m `

¢%%` HeatedTop = HeatedBase + LegLength = 〔10.5〕 m `

¢%%` HotColumn = Stack - HeatedTop = 〔34.5〕 m `

## Circulation summed over three circuits

¢` SaltA = 143.37291681817 kg/s `

¢` SaltB = 143.28649154099 kg/s `

¢` SaltC = 142.93181452142 kg/s `

¢%%` SaltTotal = SaltA + SaltB + SaltC = 〔430〕 kg/s `

¢%%` SaltPerUnit = SaltTotal / 6 = 〔71.6〕 kg/s `

¢` AirA = 9.0181978094103 kg/s `

¢` AirB = 8.9967284736213 kg/s `

¢` AirC = 8.9753975143079 kg/s `

¢%%` AirTotal = AirA + AirB + AirC = 〔27〕 kg/s `

¢%%` AirPerUnit = AirTotal / 6 = 〔4.5〕 kg/s `

## Energy balance

Return and exhaust temperatures are enthalpy averages. The mean heat capacities
cover the corresponding temperature intervals.

¢` HotSalt = 890 K `

¢` ColdSalt = 854.58177630662 K `

¢` SaltCp = 1.0017345559233 kJ/kg/K `

¢%%` SaltDrop = HotSalt - ColdSalt = 〔35.4〕 K `

¢%%` SaltDuty = SaltTotal * SaltCp * SaltDrop = 〔15.2〕 MW `

¢` Outside = 298.15 K `

¢` Exhaust = 837.24903859582 K `

¢` AirCp = 1.0475100045689 kJ/kg/K `

¢%%` AirDuty = AirTotal * AirCp * (Exhaust - Outside) = 〔15.2〕 MW `

¢%%` MeanDuty = AirDuty / 6 = 〔2.54〕 MW `

## Salt pressure balance for the middle circuit

The individual return streams mix at the bottom of the active core. The second
term corrects for the difference between the middle circuit and the mixed
return.

¢` Gravity = 9.80665 m/s2 `

¢` HotDensity = 1611.165 kg/m3 `

¢` PairDensity = 1631.1110755345 kg/m3 `

¢` MixedDensity = 1631.1231690512 kg/m3 `

¢` Cooling = 5.3153340781173 m `

¢` Heating = 3.53 m `

¢` MixPoint = 1.83 m `

¢%%` SaltHead = Gravity * ((PairDensity - HotDensity) * (Cooling - Heating) +
(PairDensity - MixedDensity) * (Heating - MixPoint)) = 〔349〕 Pa `

¢` Core = 132.8602092861 Pa `

¢` Straight = 65.236470520472 Pa `

¢` Ends = 69.124950374997 Pa `

¢` Mains = 69.42391287067 Pa `

¢` Pump = 12.371653545543 Pa `

¢%%` SaltResistance = Core + Straight + Ends + Mains + Pump = 〔349〕 Pa `

## Air pressure balance for the middle circuit

This path follows the rising salt leg. The local term includes the inlet,
heating, exit and U-bend bank.

¢` AirHead = 302.9012965528 Pa `

¢` Inlet = 3.7121404333868 Pa `

¢` Friction = 161.88687489239 Pa `

¢` Local = 79.262399882103 Pa `

¢` Collector = 50.62093080205 Pa `

¢` Flue = 7.418950542873 Pa `

¢%%` AirResistance = Inlet + Friction + Local + Collector + Flue = 〔303〕 Pa `

## Comparison at the same temperatures

¢` OldDuty = 10.285187317246 MW `

¢` ShortStackDuty = 13.306147880367 MW `

¢%%` StackGain = AirDuty - ShortStackDuty = 〔1.94〕 MW `

¢%%` OverallGain = AirDuty - OldDuty = 〔4.96〕 MW `
