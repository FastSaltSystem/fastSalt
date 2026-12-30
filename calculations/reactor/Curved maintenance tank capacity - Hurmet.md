---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Curved maintenance tank capacity

¢` format = "h3" `

One vessel-mounted tank serves one of six equal sectors. Compare each
compartment separately. The October rectangular tank used a gross sector
envelope and a 50% deduction. This check uses the modeled dimensions and
individual displacements.

## Shared geometry

Source fastSaltModels 5bd4b5b, tall-tanks fit report and compact\_tanks.py. Use
ideal arcs between the end walls and dividers. Deduct four 150 mm OD air tubes
in each bay and a full plate envelope on each adjoining divider face. The
common air chamber lies below the floor.

¢` Tanks = 6 `

¢` Height = 4.05 m `

¢` InnerShell = 3.4100001552418 m `

¢` OuterShell = 3.9081373995255 m `

¢` AirOD = 0.15 m `

¢` AirCount = 4 `

¢` PlateThickness = 0.01 m `

¢` Floor = 40 mm `

¢` Lid = 52 mm `

¢` InnerWall = 30 mm `

¢` OuterWall = 28 mm `

¢` EdgeDeduction = 30 mm `

¢%%` ClearHeight = Height - Floor - Lid = 〔3.96〕 m `

¢%%` Inner = InnerShell + InnerWall = 〔3.44〕 m `

¢%%` Outer = OuterShell - OuterWall = 〔3.88〕 m `

¢%%` Cooling = AirCount * pi * AirOD^2 * ClearHeight / 4 = 〔0.28〕 m3 `

¢%%` Plate = PlateThickness * (Outer - Inner - EdgeDeduction) * (ClearHeight -
EdgeDeduction) = 〔0.0161〕 m3 `

## Paired inventories

U-M, Core Design Evolution of Wielenga Innovation Salt Tank Reactor, 15 November
2025, Table 47, p. 121, as transcribed by the model. Whole-core region
quantities are in litres. Bay spans are in degrees after wall deductions. The
model sized these spans for 25% extra space above inventory.

¢` Region1 = 1435 L `

¢` Region2 = 2187 L `

¢` Region3 = 3184 L `

¢` Region4 = 3254 L `

¢` Region5 = 3191 L `

¢` Region6 = 5273 L `

### R1/R2

¢` Bay1Degrees = 9.4395725205102 `

¢%%` Bay1Gross = pi * (Outer^2 - Inner^2) * ClearHeight * Bay1Degrees / 360 =
〔1.05〕 m3 `

¢%%` Bay1Net = Bay1Gross - Cooling - 1 * Plate = 〔0.755〕 m3 `

¢%%` Bay1Charge = (Region1 + Region2) / Tanks = 〔0.604〕 m3 `

¢%%` Bay1Space = Bay1Net - Bay1Charge = 〔0.151〕 m3 `

¢%%` Bay1Extra = Bay1Space / Bay1Charge = 〔0.25〕 `

### R3/R4

¢` Bay2Degrees = 14.85616355113 `

¢%%` Bay2Gross = pi * (Outer^2 - Inner^2) * ClearHeight * Bay2Degrees / 360 =
〔1.65〕 m3 `

¢%%` Bay2Net = Bay2Gross - Cooling - 2 * Plate = 〔1.34〕 m3 `

¢%%` Bay2Charge = (Region3 + Region4) / Tanks = 〔1.07〕 m3 `

¢%%` Bay2Space = Bay2Net - Bay2Charge = 〔0.268〕 m3 `

¢%%` Bay2Extra = Bay2Space / Bay2Charge = 〔0.25〕 `

### R5/R6

¢` Bay3Degrees = 18.50426392836 `

¢%%` Bay3Gross = pi * (Outer^2 - Inner^2) * ClearHeight * Bay3Degrees / 360 =
〔2.06〕 m3 `

¢%%` Bay3Net = Bay3Gross - Cooling - 1 * Plate = 〔1.76〕 m3 `

¢%%` Bay3Charge = (Region5 + Region6) / Tanks = 〔1.41〕 m3 `

¢%%` Bay3Space = Bay3Net - Bay3Charge = 〔0.353〕 m3 `

¢%%` Bay3Extra = Bay3Space / Bay3Charge = 〔0.25〕 `

## Total per tank

¢%%` TankNet = Bay1Net + Bay2Net + Bay3Net = 〔3.86〕 m3 `

¢%%` TankCharge = Bay1Charge + Bay2Charge + Bay3Charge = 〔3.09〕 m3 `

¢%%` TankSpace = Bay1Space + Bay2Space + Bay3Space = 〔0.772〕 m3 `

The agreement checks the model arithmetic. The inventory source and target
allowance are shared with the layout. Small fittings, internal pickups,
connected lines, changes of density and operating reserves remain outside the
calculation. The modeled stored level is above the core base. Capacity alone
does not establish retention, cooling or criticality margins.
