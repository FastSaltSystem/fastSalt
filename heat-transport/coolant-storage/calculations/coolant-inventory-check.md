# Coolant inventory and TK-401 storage

**[D-096 with removable covers](../../steam-generator/calculations/installed-hydraulics/README.md)** gives 1,060.58 m³ at fill and 1,122.47 m³ at 890 K. With the 10% allowance the target is 1,234.72 m³. The [D-102 tank](../../../decisions/index.md#d-102--tk-401-storage-diameter) provides 1,337.47 m³, leaving **102.75 m³**.

## D-092 reference with inspection tees

[Hurmet worksheet](Coolant%20inventory%20and%20storage%20capacity%20-%20Hurmet.md) · [Equipment record](../parameters.toml) · [Geometry review](../../../calculations/geometry-reconciliation.md)

For comparison the D-092 tee geometry holds **1,044.8 m³**. A full charge at 890 K plus 10% uncertainty requires **1,216.33 m³**, leaving **121.14 m³** with the same 12 m × 16 m tank. The original 11.5 m tank left 11.56 m³ in this case.

| Coolant space | Volume (m³) | Basis |
|---|---:|---|
| Reactor | 179.20 | Gross plenums and downcomer plus 24,576 channels of 14 mm bore through 3.95 m of core and reflectors |
| Six generators | 452.44 | 75.407 m³ each |
| Common piping and ties | 368.47 | 203.42 m at 1.425 m bore plus 56.07 m at 1.000 m bore |
| Vessel nozzles | 22.71 | Three sets of hot and cold stubs totaling 5.448 m per circuit at the assumed 1.33 m bore |
| Three pump cavities | 19.97 | Gross collectors to the cover, inlet necks and bounding outlet stubs |
| Services | 2.00 | Small lines, seal throats and ancillary liquid allowance |
| **Total** | **1,044.79** | Fixed equipment volume |

The increase from 1,021.5 m³ comprises 19.78 m³ in the generators, 0.18 m³ in the ties and 3.34 m³ in the pumps. Each physical path in the [shared export](../../coolant-pump/calculations/modular-pump/routes.json) counts once. The [former route export](coolant-inventory-routes.json) documents the earlier gallery. Plenum hardware and pump rotor displacements remain undeducted. Centerline intersections, transitions and fitted parts still require a net wetted-volume takeoff.

## One modular generator

| Part | m³ | What counts |
|---|---:|---|
| Formed salt tubes | 43.5953 | 7,200 legs with 10 m straights and integrated ends |
| Half-round chambers | 4.5073 | 10 × 2.214 m active length with solid ends and module gaps excluded |
| Upper connections | 1.5078 | 30 × 200 mm bore, including both inspection pockets |
| Two stepped headers | 22.5066 | 23.30 m each, five bore sizes with four 400 mm reducers per header |
| Lower connections | 3.2901 | 20 × 325 mm bore, risers to the header wall with a 0.50 m allowance |
| **Total** | **75.4070** | Agrees with the [gravity takeoff](../../steam-generator-gallery/calculations/modular-generator/sg-open-plenum/study.py) |

For inventory, each upper tee pair contributes 1.5998 m of filled bore including dead ends. The [pump study](../../coolant-pump/calculations/modular-pump/README.md) uses the 1.0298 m flowing path and 2.204 m lower centerline path. The estimates share dimensions and allowances. Agreement checks bookkeeping.

## Mass balance and storage allowances

Using ρ = 2112.68 − 0.5635 T in kg/m³ with T in K, a full charge at 450 °C weighs 1,781.6 t. At 810–890 K the circulating inventory weighs 1,708.0 t. The remaining 73.6 t occupy 43.1 m³ at 450 °C. The entire charge occupies 1,044.8 m³ after cooling or 1,105.8 m³ at 890 K. Both totals include the expansion inventory once.

The 25 mm radial wall and 100 mm total end deductions give 11.95 m inside diameter and 15.9 m cylinder height. Of 1,783.29 m³ internal volume, 356.66 m³ is reserved for gas and 89.16 m³ for heel. No head volume is credited. The equivalent bare diameter for the tee case is 11.446 m at 16 m height. The selected tank measures 12.702 m over insulation and cladding.

## Reproduce

1. Use the saved modular routes or [verify the installed Blender model](../../../calculations/geometry-reconciliation.md#reproduce).
2. Run `python3 -B coolant_inventory.py` here. The generator integrates 18 end profiles with the straights extended from 7 m to 10 m.
3. Set `HURMET_RUNTIME` to the directory containing hurmet.cjs and temml.mjs and run `node check_coolant_inventory.cjs`. This checks 56 results on save and reopen, the generator subtotal, tank diameter and temperature sensitivities. See the [local preview](outputs/coolant-inventory/coolant-inventory.html).
