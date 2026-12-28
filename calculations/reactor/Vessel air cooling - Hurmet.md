---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Natural draft around the WISTR vessel

¢` format = "h3" `

Steady two-baffle estimate with empty maintenance tanks. The Python model solves
the coupled air, metal and pressure balances. This worksheet checks the
imported solution. Editing a cell changes the check only. Re-run vessel\_air.py
to solve a different case.

## Air heat balance

The current vessel has a 2.00 m opening, 330 and 252 mm floor passages and fins
at 50 mm nominal pitch, including behind all six tanks. Air enters at 25 °C and
leaves at 222.8 °C. The solver supplies the mass flow and exhaust temperature.

¢` AirMass = 12.046349816031 kg/s `

¢` SpecificHeat = 1.02 kJ/kg/K `

¢` Inlet = 298.15 K `

¢` Exhaust = 495.96350832359 K `

¢` Atmosphere = 101.325 kPa `

¢` GasConstant = 287.05 J/kg/K `

¢%%` InletFlow = AirMass * GasConstant * Inlet / Atmosphere = 〔10.2〕 m3/s `

¢%%` HotFlow = AirMass * GasConstant * Exhaust / Atmosphere = 〔16.9〕 m3/s `

¢%%` HeatRemoved = AirMass * SpecificHeat * (Exhaust - Inlet) = 〔2.43〕 MW `

## What doubling the fin count changes

All three layouts use the same floor passages. The vertical loss factors are 1,
1.25 and 1.50 times the bare values for no fins, 100 mm pitch and 50 mm pitch
respectively.

¢` MassBare = 11.607112640517 kg/s `

¢` ExitBare = 458.25338986623 K `

¢%%` HeatBare = MassBare * SpecificHeat * (ExitBare - Inlet) = 〔1.9〕 MW `

¢` MassPrevious = 11.862086306698 kg/s `

¢` ExitPrevious = 477.47595525905 K `

¢%%` HeatPrevious = MassPrevious * SpecificHeat * (ExitPrevious - Inlet) =
〔2.17〕 MW `

¢%%` AddedHeat = HeatRemoved - HeatPrevious = 〔261〕 kW `

¢%%` GainPercent = 100 * AddedHeat / HeatPrevious = 〔12〕 `

GainPercent gives the increase in percent relative to the 100 mm pitch layout.

## Fin geometry and heat transfer

Lengths sum the installed segments after cuts for brackets and nozzles. The
counts describe occupied angular positions. The calculation excludes tip area
and subtracts the wall covered by fin roots.

¢` NominalPitch = 50 mm `

¢` Projection = 50 mm `

¢` Thickness = 5 mm `

¢` LowerCount = 408 `

¢` UpperCount = 474 `

¢` LowerLength = 1707.385 m `

¢` UpperLength = 638.53 m `

¢` MetalConductivity = 20 W/m/K `

¢` AirFilm = 7.1421226742075 W/m2/K `

¢%%` ClearSpacing = NominalPitch - Thickness = 〔45〕 mm `

¢%%` FinLength = LowerLength + UpperLength = 〔2,346〕 m `

¢%%` FinFaces = 2 * Projection * FinLength = 〔235〕 m2 `

¢%%` FinParameter = Projection * sqrt(2 * AirFilm / (MetalConductivity *
Thickness)) = 〔0.598〕 `

¢%%` FinEfficiency = tanh(FinParameter) / FinParameter = 〔0.896〕 `

¢%%` NetArea = FinEfficiency * FinFaces - Thickness * FinLength = 〔198〕 m2 `

## Floor turn

Air moves inward below the 12 mm divider and outward above it. The area at each
rim includes a 10% allowance for support blockage.

¢` OpeningDiameter = 2 m `

¢` GapIn = 330 mm `

¢` GapOut = 252 mm `

¢` FreeFraction = 0.9 `

¢` TurnTemperature = 361.19035401766 K `

¢` ApproachLoss = 0.5 `

¢` TurnLoss = 2 `

¢%%` AreaIn = π * OpeningDiameter * GapIn * FreeFraction = 〔1.87〕 m2 `

¢%%` AreaOut = π * OpeningDiameter * GapOut * FreeFraction = 〔1.43〕 m2 `

¢%%` TurnDensity = Atmosphere / (GasConstant * TurnTemperature) = 〔0.977〕 kg/m3 `

¢%%` SpeedOut = AirMass / (TurnDensity * AreaOut) = 〔8.65〕 m/s `

¢%%` FloorLoss = AirMass^2 / (2 * TurnDensity) * (ApproachLoss / AreaIn^2 +
TurnLoss / AreaOut^2) = 〔83.8〕 Pa `

## Pressure balance

The air pressure is absolute. The draft and losses below are pressure
differences.

¢` Gravity = 9.80665 m/s2 `

¢` StackHeight = 29.67 m `

¢%%` StackDraft = Gravity * StackHeight * Atmosphere / GasConstant * (1 /
Inlet - 1 / Exhaust) = 〔137〕 Pa `

¢` WellDraft = 15.552359377611 Pa `

The vertical flow areas use the occupied positions to estimate blockage. The
assumed loss multiplier acts on these two paths only.

¢` RiserMultiplier = 1.5 `

¢` LowerGross = 7 m2 `

¢` LowerAir = 429.18201715624 K `

¢%%` LowerFree = LowerGross - LowerCount * Thickness * Projection = 〔6.9〕 m2 `

¢%%` LowerLoss = 3 * RiserMultiplier * AirMass^2 * GasConstant * LowerAir / (2 *
Atmosphere * LowerFree^2) = 〔8.34〕 Pa `

¢` UpperGross = 6.3255968080031 m2 `

¢` UpperAir = 483.34639913855 K `

¢%%` UpperFree = UpperGross - UpperCount * Thickness * Projection = 〔6.21〕 m2 `

¢%%` UpperLoss = 2 * RiserMultiplier * AirMass^2 * GasConstant * UpperAir / (2 *
Atmosphere * UpperFree^2) = 〔7.74〕 Pa `

Other losses include the inlet, baffle reversal, downflow, exhaust and stack exit.

¢` OtherLosses = 53.086400423033 Pa `

¢%%` Draft = WellDraft + StackDraft = 〔153〕 Pa `

¢%%` PressureLoss = FloorLoss + LowerLoss + UpperLoss + OtherLosses = 〔153〕 Pa `

The stack height is measured above the reactor branch. The well contribution
includes the negative draft from air descending between the baffles. The
reference case excludes flow from other stack branches.

## Assumptions and sensitivity

Air enters at 25 °C. Lower and upper shell temperatures of 810 K and 890 K use
the project coolant temperatures as proxies. The assumed emissivity of each
surface is 0.6. The coupled model uses provisional film and loss coefficients.
See the companion report for the complete set of assumptions, air temperatures
and pressure losses.

With half and double the floor resistance, respectively, the model gives 13.92
kg/s at 2.56 MW and 9.85 kg/s at 2.25 MW. These are separate calculations with
one assumption varied. They do not bound performance.

Reducing the coefficient on fin faces alone by 20% or 40% gives 2.33 MW or 2.22
MW. The model groups the parallel passages into one riser. It cannot resolve
flow between individual fins.

Geometry from fastSaltModels 2b7c8f0. The reference case assumes steady hot
walls. It does not establish decay heat capacity or predict a transient.
