# Coolant inventory and TK-401 storage

[Live Hurmet worksheet](Coolant%20inventory%20and%20storage%20capacity%20-%20Hurmet.md) · [Equipment record](../../design/engineering/coolant-storage.toml) · [Counterflow studies](../steam-generator/counterflow/README.md)

The six-generator installation holds **1,021.5 m³**. A full charge at 450 °C weighs approximately **1,742 tonnes**. The 11.5 m × 16 m bare tank provides **1,227.9 m³** of working capacity. The same charge at 890 K plus 10% inventory uncertainty requires **1,189.2 m³**, leaving **38.7 m³**. This replaces the compact three-generator estimate of 452.3 m³ and the 622.1 m³ working tank.

| Coolant space | Volume (m³) | Basis |
|---|---:|---|
| Reactor | 179.2 | Gross plenums and downcomer plus 24,576 channels of 14 mm bore through core and reflectors |
| Six generators | 432.7 | 72.111 m³ each including chambers, headers, drops and crossovers |
| Common piping and ties | 368.3 | 203.42 m at 1.425 m bore plus 55.85 m at 1.000 m bore |
| Vessel nozzles | 22.7 | Inner wall to gallery route starts at the inherited 1.33 m bore |
| Three pump cavities | 16.6 | Half of each 2.8 m × 1.8 m volute envelope |
| Services | 2.0 | Small lines and ancillary liquid inventory allowance |
| **Total** | **1,021.5** | Fixed equipment volume |

The model counts every physical branch once, including parallel branches. The [route export](coolant-inventory-routes.json) ends at each generator header. Centerline junction overlaps, internal displacements, nozzle transitions and pump cavities remain approximate. At 0–100% pump void fraction the required working capacity changes by about ±19.4 m³. The 10% provision is a planning assumption.

## Mass balance

The counterflow study uses ρ = 2112.68 − 0.5635 T in kg/m³ with T in K. At 810–890 K the circulating inventory weighs about 1,670 tonnes. The remaining 72 tonnes occupy 42.2 m³ at the assumed 450 °C storage temperature. The entire charge occupies 1,021.5 m³ after cooling to 450 °C or 1,081.1 m³ at 890 K. Both totals include this expansion inventory exactly once.

## Storage allowance

The 25 mm radial wall and 100 mm total end deductions give 11.45 m inside diameter and 15.9 m usable cylinder height. Of 1,637.2 m³ internal volume, 327.4 m³ is reserved for gas and 81.9 m³ for heel. No head volume is credited. The minimum calculated external diameter at 16 m height is 11.318 m. The selected 11.5 m diameter becomes 12.202 m with 350 mm insulation and 1 mm cladding on each side. Confirm actual liquid cavities and tank internals before fixing construction dimensions. This check addresses space and inventory only.

## Reproduce

1. For changed routes, run Blender on fastSaltModels/scripts/export_coolant_routes.py and copy the resulting outputs/coolant-storage/coolant-inventory-routes.json into this directory. Otherwise use the saved export.
2. Run `python3 coolant_inventory.py` here with fastSaltModels beside fastSalt. The generator integrates the exported 18 profiles, extends their 7 m straights to 10 m and follows the counterflow sizing study for chambers, crossovers, headers and drops.
3. Set `HURMET_RUNTIME` to the directory containing hurmet.cjs and temml.mjs and run `node check_coolant_inventory.cjs`. It checks 51 results on save and reopen, the generator subtotal, tank diameter and two temperature sensitivities. The browser preview is in outputs/coolant-inventory/coolant-inventory.html.
