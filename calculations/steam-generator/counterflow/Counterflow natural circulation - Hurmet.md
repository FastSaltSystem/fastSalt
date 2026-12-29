---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-29
---------------

# Counterflow steam generators • natural circulation

¢` format = "h3" `

[Steady-state study and assumptions][1]

The Python solver supplies circuit flows, temperatures, effective elevations and
losses. This worksheet checks the balances. Rerun the solver for a changed
geometry or thermal condition.

## Geometry and boundary conditions

¢` Deck = 2.1 m `

¢` Offset = 0.65 m `

¢` Entry = 2.372 m `

¢` Leg = 10 m `

¢%%` Bottom = Deck + Offset + Entry = 〔5.12〕 m `

¢%%` Top = Bottom + Leg = 〔15.1〕 m `

¢` Stack = 45 m `

¢` Bore = 490.863752511964 mm2 `

¢` Rim = 85.291746071887 mm `

¢%%` Hydraulic = 4 * Bore / Rim = 〔23〕 mm `

¢%%` AirArea = 1600 * Bore = 〔0.785〕 m2 `

¢%%` SaltArea = 3600 * Bore = 〔1.77〕 m2 `

## Three circuits with two generators each

¢` SaltA = 214.587814861664 kg/s `

¢` SaltB = 214.02953255627 kg/s `

¢` SaltC = 212.917148356625 kg/s `

¢%%` SaltTotal = SaltA + SaltB + SaltC = 〔642〕 kg/s `

¢%%` SaltUnit = SaltTotal / 6 = 〔107〕 kg/s `

¢` AirA = 10.4768226050827 kg/s `

¢` AirB = 10.3883342806612 kg/s `

¢` AirC = 10.3017986052796 kg/s `

¢%%` AirTotal = AirA + AirB + AirC = 〔31.2〕 kg/s `

¢%%` AirUnit = AirTotal / 6 = 〔5.19〕 kg/s `

¢` Nominal = 18500 kg/s `

¢%%` Fraction = SaltTotal / Nominal = 〔0.0347〕 `

## Independent checks of heat transfer

¢` Hot = 890 K `

¢` ReturnTemp = 861.364948678241 K `

¢` Ambient = 298.15 K `

¢` Exhaust = 859.427463737653 K `

¢` Intercept = 1437.88 J/kg/K `

¢` Slope = 0.5 J/kg/K2 `

¢%%` SaltCp = Intercept - Slope * (Hot + ReturnTemp) / 2 = 〔1,000〕 J/kg/K `

¢%%` SaltDrop = Hot - ReturnTemp = 〔28.6〕 K `

¢%%` SaltDuty = SaltTotal * SaltCp * SaltDrop = 〔18.4〕 MW `

¢` MeanAirCp = 1050.17778693375 J/kg/K `

¢%%` AirDuty = AirTotal * MeanAirCp * (Exhaust - Ambient) = 〔18.4〕 MW `

¢%%` UnitDuty = AirDuty / 6 = 〔3.06〕 MW `

¢` Previous = 15.2497054681907 MW `

¢%%` Gain = SaltDuty - Previous = 〔3.12〕 MW `

## Salt pressure balance in circuit B

¢` Cooling = 7.53599736315265 m `

¢` Heating = 3.53 m `

¢` Mixing = 1.83 m `

¢` Gravity = 9.80665 m/s2 `

¢` PairReturn = 861.390543673933 K `

¢` DensitySlope = 0.5635 kg/m3/K `

¢%%` HeadSalt = Gravity * DensitySlope * ((Hot - PairReturn) * (Cooling -
Heating) + (ReturnTemp - PairReturn) * (Heating - Mixing)) = 〔633〕 Pa `

¢` Core = 202.030974289573 Pa `

¢` Straight = 126.224058108103 Pa `

¢` Ends = 167.99307993457 Pa `

¢` Crossover = 17.9908913628725 Pa `

¢` Headers = 41.272690726132 Pa `

¢` Mains = 49.9164487307267 Pa `

¢` Stopped = 27.6684093279674 Pa `

¢%%` SaltResistance = Core + Straight + Ends + Crossover + Headers + Mains +
Stopped = 〔633〕 Pa `

## Air pressure balance in circuit B

The air on the steam side rises alongside the hot salt. The Python solver
integrates density over the heated passage and the hot column up to the stack lip.

¢` Draft = 292.831157863529 Pa `

¢` AirIntake = 5.90824122204962 Pa `

¢` AirBottom = 4.59080257633378 Pa `

¢` AirFriction = 151.975039126002 Pa `

¢` AirAcceleration = 8.64827913952325 Pa `

¢` AirExit = 13.2321741714052 Pa `

¢` AirCrown = 26.4643483428104 Pa `

¢` AirDuct = 72.3082562994658 Pa `

¢` AirFlue = 9.70401698449322 Pa `

¢%%` AirResistance = AirIntake + AirBottom + AirFriction + AirAcceleration +
AirExit + AirCrown + AirDuct + AirFlue = 〔293〕 Pa `

## Local wall temperature screen

¢` Wall = 724.040184057415 K `

¢` Screen = 675 K `

¢%%` Difference = Wall - Screen = 〔49〕 K `

This is an approximate contact temperature. Local cold spots, cooldown and loss
of liquid continuity are unresolved.

[1]: ../outputs/counterflow/counterflow-natural/index.html
