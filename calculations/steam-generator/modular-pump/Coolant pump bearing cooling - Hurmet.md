---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Coolant pump bearing cooling

¢` format = "h3" `

One pump with a 962 mm shell, 12 ribs, 96 added fins and a 110 mm spacer stack.
The 40 °C inlet, exterior shroud and separate air passages through both seats
are assumptions. The Blender model includes fins and spacers but omits the
shroud and seat air paths. The temperature comparison is at the outer-ring
interface.

## Heat entering the pedestal

¢` HotEnd = 537 °C `

¢` ShaftOD = 250 mm `

¢` ShaftID = 150 mm `

¢` Path = 0.3 m `

¢` Metal = 20 W/m/K `

¢` Speed = 460 rpm `

¢` LowerLoad = 50 kN `

¢` UpperLoad = 100 kN `

¢` LowerFriction = 0.001 `

¢` UpperFriction = 0.002 `

The Python heat balance supplies both seat temperatures and the cool face of the
break. The break resistance comes from the pedestal worksheet. Changing the
airflow, loads or resistances requires solving the temperatures again.

¢` LowerSeat = 66.125564042862 °C `

¢` UpperSeat = 55.983022026103 °C `

¢` CoolFace = 120.02716600585 °C `

¢` Resistance = 0.16328821487168 K/W `

¢%%` FootHeat = (HotEnd - CoolFace) / Resistance = 〔2.55〕 kW `

¢%%` ShaftArea = pi * (ShaftOD^2 - ShaftID^2) / 4 = 〔314〕 cm2 `

¢%%` ShaftHeat = Metal * ShaftArea * (HotEnd - LowerSeat) / Path = 〔0.986〕 kW `

¢%%` LowerLoss = LowerFriction * LowerLoad * ShaftOD * Speed / 2 = 〔301〕 W `

¢%%` UpperLoss = UpperFriction * UpperLoad * ShaftOD * Speed / 2 = 〔1,204〕 W `

¢%%` Heat = FootHeat + ShaftHeat + LowerLoss + UpperLoss = 〔5.05〕 kW `

## Motor losses are separate

The motor efficiency comes from the duty worksheet. Motor loss is excluded from
the pedestal balance. No motor ventilation or heat split is specified.

¢` ShaftPower = 997.66616606633 kW `

¢` MotorEfficiency = 0.96 `

¢%%` MotorLoss = ShaftPower * (1 / MotorEfficiency - 1) = 〔41.6〕 kW `

## Parallel air paths

The exterior and seat pressure losses are from cooling.py. Use the higher
pressure drop across all three branches with ideal balancing and 60% total
blower efficiency. Motor cooling and external duct losses are excluded.

¢` Exterior = 1.5 m3/s `

¢` HolesPerSeat = 80 `

¢` Hole = 16 mm `

¢` AirSpeed = 30 m/s `

¢` ExteriorDrop = 0.66822405160456 kPa `

¢` SeatDrop = 1.3606416761374 kPa `

¢` Efficiency = 0.6 `

¢%%` SeatFlow = HolesPerSeat * pi * Hole^2 * AirSpeed / 4 = 〔0.483〕 m3/s `

¢%%` AirFlow = Exterior + 2 * SeatFlow = 〔2.47〕 m3/s `

¢%%` Blower = AirFlow * max(ExteriorDrop, SeatDrop) / Efficiency = 〔5.59〕 kW `

## Temperature sensitivity from the Python model

The combined case uses higher conduction, 50 °C air, 30% weaker convection,
twice the friction heat and 500 W extra at the lower seat. The 80 °C comparison
is provisional. Negative differences indicate an exceedance.

¢` Target = 80 °C `

¢` AdverseLower = 97.950644487516 °C `

¢` AdverseUpper = 87.224499799085 °C `

¢%%` NominalMargin = Target - LowerSeat = 〔13.9〕 K `

¢%%` AdverseMargin = Target - AdverseLower = 〔-18〕 K `

For comparison, the original 1,072 mm shell used 12 ribs and no added fins. The
following Python results give the resistance needed for the same 80 °C
comparison at fixed seat elevations with 12 ribs and both seat air paths.

¢` OriginalRequired = 0.028459930348175 K/W `

¢` RaisedRequired = 0.1027389360817 K/W `

See modular-pump/README.md for sources, assumptions and checks. Run design.py to
update linked inputs and Python results.
