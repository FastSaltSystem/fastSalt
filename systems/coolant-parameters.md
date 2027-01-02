# Coolant circulation and storage · shared parameters

See the [D-096 generator study](../heat-transport/steam-generator/calculations/installed-hydraulics/README.md) for revised pump and tank estimates. Use D-102 for the tank, D-096 for the installed inventory and D-103 for adopted pump duty. D-092 supplies the tee comparison.

[Shared coolant record](../heat-transport/coolant-circuit/parameters.toml) · [Input reader](../design/engineering/fast_salt_engineering/circulation.py) · [Pump change](pump-impact.md) · [Routing change](circulation-impact.md) · [Tracker guide](tracking.md)

Edit the three D-096 circulation pumps P-101 through P-103 and their common pipe specifications in the shared coolant record. The gas bias remains in the coolant P&ID. P-401 transfers stored coolant and has a separate duty.

## Where to make a change

| Quantity | Editable location | Where it goes |
|---|---|---|
| Main bore and wall | `specifications.common` in metres | Both legs, pump inlet, branch study, main loss and inventory, jacket radii, P&ID and Blender |
| Branch bore | `gallery.branch_bore_mm` | Six pairs of ties, branch sizing check, inventory, pressure, gallery circulation and coastdown |
| Insulation | `specifications.hot.insulation` and `specifications.cold.insulation` | Separate jacket radii for each side and the pump discharge transition |
| Plant mass flow and efficiencies | `cases.normal` | Divide total flow by the circuit count and each circuit flow by two. The Julia balance reads total flow and efficiencies directly. |
| Supply and return temperatures | `cases.normal` in K | Thermal sizing, inventory, pressure and pump calculations. The temperature calculated by the thermal solver remains an independent check. |
| Density and gravity | `hydraulics.density_intercept`, `hydraulics.density_slope`, `gallery.gravity_m_s2` | Subtract slope times temperature in K from the intercept to obtain kg/m³. The support and thermal screens retain their two-decimal gravity convention. |
| Crossover pressure | [P&ID gas pressure control](../design/pids/coolant-system/coolant-gallery.toml) | The pressure study reads the gauge reference. The shared case records the adopted result. |
| Pump ports | `gallery.suction_z_m`, `gallery.discharge_z_m` above the original floor and `pump_geometry` for the inlet length and outlet reach | Compute the relative rise from the two elevations. Blender supplies the row X, pitch and site datum. Compare with the saved endpoints. |
| Rotor and shaft | `pump_geometry` for nominal rpm and shaft diameters in mm. The input reader defines the hub and tip profiles. | Pump geometry, shaft, bearings and coastdown. The impeller sizing estimate remains independent of nominal speed. |
| Pedestal | `pump_geometry` for spacer count, pitch radius, height, diameters and stud size | Pump hardware, installed counts, support and bearing studies |
| Main and branch losses | `hydraulics.main_k` and `hydraulics.branch_k` | [Duty](../heat-transport/coolant-pump/calculations/modular-pump/study.py), [pressure allocation](../heat-transport/coolant-circuit/calculations/coolant_pressure_profile.py) and [installed gallery](../heat-transport/steam-generator-gallery/calculations/modular-generator/gallery_check.py) |

## Coolant inventory and TK-401

| Input | Owner | Checks |
|---|---|---|
| Channel count and bore | [Core loss results](../reactor/core/calculations/core-coolant-loss-results.json) from the [core study](../reactor/core/calculations/core_coolant_loss.py) | Compare the calculated flow area with the saved inventory. |
| Core and reflector heights, plenums, downcomer and nozzle diameter | `geometry/models/wistr_reactor.py` | The [inventory script](../heat-transport/coolant-storage/calculations/coolant_inventory.py) reads the layout. Check the core and reflector heights against the core study. |
| Bare dimensions, radial insulation and cladding | [Storage record](../heat-transport/coolant-storage/parameters.toml), `equipment.TK-401` | Check the inventory envelope and silo fit. Sheet 2 reads bare dimensions and radial insulation and reports the working capacity. |
| Wall, ends, heel, freeboard and uncertainty | Storage record, `capacity_screen` | Compare the working volume with the hot drain including its allowance. Blender divides the total end allowance equally between the ends. |
| Fill and storage temperature | Storage record, `temperatures.fill_and_storage_K` | Both use the same assumption. The earlier flooded-weight check retains its own reference temperature. |

For a [tank change](storage-impact.md), review the [D-096 installed case](../heat-transport/steam-generator/calculations/installed-hydraulics/README.md) and [INC-001](inconsistencies.md#inc-001). To reproduce the D-092 tee reference, run `python3 heat-transport/coolant-storage/calculations/coolant_inventory.py --output calculations/reactor/outputs/inventory-review`. Compare the trial JSON with the [saved inventory](../heat-transport/coolant-storage/calculations/coolant-inventory-results.json) before adopting results. A capacity allowance alone leaves the physical envelope unchanged. Refresh the pressure source hashes and [installed study](../heat-transport/steam-generator/calculations/installed-hydraulics/README.md#reproduce) before rebuilding the storage section and P&ID. Run the tracker again for the downstream users of the published inventory.

## Review a change

1. Run `python3 systems/register.py impact changes` to identify edited parameters. Compare the [shaft](shaft-impact.md) and [main bore](bore-impact.md) examples or [select a field](tracking.md#check-a-single-parameter).
2. Review the [inventory](../heat-transport/coolant-storage/calculations/coolant-inventory-check.md), [pump studies](../heat-transport/coolant-pump/calculations/modular-pump/README.md), [pressure balance](../heat-transport/coolant-circuit/calculations/coolant-pressure-check.md), [Julia check](../heat-transport/coolant-pump/calculations/modular-pump/julia-trial/README.md) and P&ID as indicated. The pressure result records a fingerprint of the shared inputs. It excludes result pins so the shared file can pin the pressure result in return.
3. Run `python3 systems/register.py --check` to compare the inputs, archived route geometry, published values and source hashes. A changed input can invalidate a saved result. Review the difference before replacing a worksheet or adopting a new hash. Regenerate the pump, circulation and gallery in `geometry/` when their geometry changes.
4. Run `python3 systems/register.py --local` and open **Parameter checks**. When a standalone TK-401 export exists, check its diameter, height, insulated envelope and volumes. A local circulation export adds a check of its catalog hash, main pipe dimensions and endpoints of the nine main runs. The full Blender comparison checks meshes separately.

## Records kept for comparison

The [inventory](../heat-transport/coolant-storage/calculations/coolant-inventory-results.json) and [27 routes](../heat-transport/coolant-pump/calculations/modular-pump/routes.json) retain their original provenance. The inventory references the pump at [c2833be](https://github.com/FastSaltSystem/fastSaltModels/blob/c2833be/scripts/build_salt_pump.py). The [pressure results](../heat-transport/coolant-circuit/calculations/coolant-pressure-results.json) preserve individual pump rises and port pressures. The shared normal case retains adopted cold density and gas bias for the P&ID and comparison. Motor rating, calculated electrical demand and coastdown motor inertia have separate purposes.

The stepped generator headers, vessel nozzles, historical reference cases, sensitivity cases and regression expectations remain separate from the main and branch specifications. Detailed clearances and check fixtures still require review if a dimension changes. The [D-108 check](../heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md#maintenance-access) uses an angled approach at the end modules.
