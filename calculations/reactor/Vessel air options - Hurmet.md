---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Vessel air cooling options

¢` format = "h3" `

The comparison solver supplies the air mass flows and outlet temperatures.
Hurmet checks the energy balance. The current geometry comes from vessel_air.py
at model revision 2b7c8f0. Run vessel_air\_options.py again after changing the
source inputs.

¢` AmbientAir = 298.15 K `

¢` AirHeat = 1.02 kJ/kg/K `

## Current geometry and previous fin count

Both use the 2.00 m opening, 330 and 252 mm gaps and 5 mm thick fins projecting
50 mm. The fins also run behind the maintenance tanks. The current nominal
pitch is 50 mm. The previous pitch was 100 mm.

¢` MassCurrent = 12.046349816031 kg/s `

¢` ExitCurrent = 495.96350832359 K `

¢%%` HeatCurrent = MassCurrent * AirHeat * (ExitCurrent - AmbientAir) = 〔2.43〕 MW `

¢` MassPrevious = 11.862086306698 kg/s `

¢` ExitPrevious = 477.47595525905 K `

¢%%` HeatPrevious = MassPrevious * AirHeat * (ExitPrevious - AmbientAir) =
〔2.17〕 MW `

¢%%` GainDoubleFins = HeatCurrent - HeatPrevious = 〔261〕 kW `

## Earlier geometry study

The following historical alternatives use the original 220 and 168 mm gaps as
their starting point. Their idealized fins cover exposed surfaces only. The 1.5
times gap case without fins has the current floor dimensions.

### Original 1.30 m opening, no fins

¢` MassBase = 6.5570495908551 kg/s `

¢` ExitBase = 540.24935185971 K `

¢%%` HeatBase = MassBase * AirHeat * (ExitBase - AmbientAir) = 〔1.62〕 MW `

### 1.30 m opening, double gaps

¢` MassTall = 10.49017945889 kg/s `

¢` ExitTall = 465.18059268768 K `

¢%%` HeatTall = MassTall * AirHeat * (ExitTall - AmbientAir) = 〔1.79〕 MW `

### 2.00 m opening, original gaps

¢` MassLarger = 9.172639409737 kg/s `

¢` ExitLarger = 494.22472152386 K `

¢%%` HeatLarger = MassLarger * AirHeat * (ExitLarger - AmbientAir) = 〔1.83〕 MW `

### 2.00 m, 1.5 times original gaps

¢` MassIntermediate = 11.607112640517 kg/s `

¢` ExitIntermediate = 458.25338986623 K `

¢%%` HeatIntermediate = MassIntermediate * AirHeat * (ExitIntermediate -
AmbientAir) = 〔1.9〕 MW `

### 2.00 m opening, double gaps

¢` MassWide = 13.097851848985 kg/s `

¢` ExitWide = 440.82446692814 K `

¢%%` HeatWide = MassWide * AirHeat * (ExitWide - AmbientAir) = 〔1.91〕 MW `

### 2.60 m opening, double gaps

¢` MassDouble = 14.237064967324 kg/s `

¢` ExitDouble = 431.80204913577 K `

¢%%` HeatDouble = MassDouble * AirHeat * (ExitDouble - AmbientAir) = 〔1.94〕 MW `

### 2.00 m, double gaps + holes

¢` MassHoles = 13.801249357626 kg/s `

¢` ExitHoles = 434.57648480813 K `

¢%%` HeatHoles = MassHoles * AirHeat * (ExitHoles - AmbientAir) = 〔1.92〕 MW `

### 2.00 m, double gaps + fins

¢` MassFins = 13.252568982734 kg/s `

¢` ExitFins = 453.97774536453 K `

¢%%` HeatFins = MassFins * AirHeat * (ExitFins - AmbientAir) = 〔2.11〕 MW `

### 2.00 m, double gaps + both

¢` MassBoth = 13.950645424557 kg/s `

¢` ExitBoth = 447.51369761762 K `

¢%%` HeatBoth = MassBoth * AirHeat * (ExitBoth - AmbientAir) = 〔2.13〕 MW `

## Gains relative to the 2.00 m opening with doubled gaps

¢%%` AddedHoles = HeatHoles - HeatWide = 〔14.4〕 kW `

¢%%` AddedFins = HeatFins - HeatWide = 〔200〕 kW `

The original gaps are 220 and 168 mm. The hole case adds twelve 200 mm holes.
The earlier study fins project 50 mm at 100 mm pitch and are 5 mm thick. See
vessel-air-options.md for assumptions and sensitivity.
