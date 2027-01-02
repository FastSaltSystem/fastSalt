# Salt inventory and hydraulics for the installed steam generators

[D-096 inputs](../../parameters.toml) · [Results](results.json) · [Local Quarto report](outputs/index.html) · [Parameter audit](../../design/parameter-audit.md)

Use this study for the removable salt covers, upper crossovers and lower integral elbows in the six-generator gallery. It supersedes the old tee geometry for engineering comparisons. Both inventory columns use the [D-102 tank](../../../../decisions/index.md#d-102--tk-401-storage-diameter) to isolate the effect of the generator changes. D-103 adopts the [full-area pressure schedule](../../../coolant-circuit/calculations/coolant-pressure-check.md).

**TK-401 provides 1,337.47 m³ working capacity, leaving 102.75 m³ above the target including the 10% allowance.** The 12 m × 16 m tank has 19.15% capacity above the full hot charge. For the colder 698.15 K fill, the margin after the allowance is 92.55 m³. Final fill inventory and internal displacements still need confirmation. The full-area hydraulic case gives **3.047 MW** for the three drives. The P&ID shows 3.05 MW. Local losses and effective chamber area still need confirmation.

| Quantity | Previous tees | D-096 geometry |
|---|---:|---:|
| Salt per generator (m³) | 75.407 | 78.039 |
| Six generators (m³) | 452.44 | 468.24 |
| Plant fill (m³) | 1,044.79 | 1,060.58 |
| Charge at 723.15 K (t) | 1,781.56 | 1,808.49 |
| Normal expansion into TK-401 (m³) | 43.14 | 43.80 |
| Full drain at 890 K (m³) | 1,105.76 | 1,122.47 |
| Target with 10% allowance (m³) | 1,216.33 | 1,234.72 |
| Margin with 1,337.47 m³ working (m³) | +121.14 | +102.75 |
| Crossover axis above grade (m) | 16.896 | 17.016 |
| Generator loss (kPa) | 114.54 | 109.65 |
| Mean pump rise (kPa) | 214.36 | 209.47 |
| Head (m of cold salt) | 13.20 | 12.90 |
| Combined electrical input (MW) | 3.118 | 3.047 |
| Time to half total flow after trip (s) | 2.514 | 2.549 |
| Natural circulation, salt / air (kg/s) | 677.13 / 35.099 | 680.40 / 35.098 |
| Heat transferred to air (MW) | 20.573 | 20.576 |

## Basis

- [Upper rims](../../geometry/build_sg_removable.py) add 5 + 55 + 60 mm between the sheet and the shell. The [lower covers](../../geometry/build_sg_lower_covers.py) reuse the 362 mm opening above a 358 mm bore. Forty openings add 3.847 m³ per generator. The [crossovers](../../geometry/sg_components.py) and [lower connections to the headers](../../geometry/sg_headers.py) remove 0.657 and 0.558 m³ respectively, including corrections for intersections. Net salt mass at fill rises by 4.49 t per generator. Updated metal weights and support loads remain open.
- Use the nominal fluid boundary. Count neither blind pockets nor a second bore through the flange. Integrate the radial intersections of the passages with both cylinders. The original tube profiles include the tube sheets. The sealed rim outside the opening and the gas service are excluded. Retain the [D-092 balance](../../../coolant-storage/calculations/coolant-inventory-results.json) for the rest of the circuit and the [TK-401 deductions](../../../coolant-storage/parameters.toml) for walls, freeboard and heel.
- For friction use 0.888 m per bridge and 1.616 m mean per lower passage, measured between inside walls. The earlier lower length ended on the header axis. Charge each junction once through the local coefficient. Apply the 120 mm elevation increase to the existing crossover pressure convention. The gas header and actual liquid level are separate elevations.
- Keep combined K = 3 for a complete upper bridge and K = 2 for each lower connection pending measurements. Halving and doubling only these coefficients gives 2.852 and 3.436 MW. With the old effective chamber area and the new bends the result is 3.114 MW. The 3.047 MW estimate assumes the whole enlarged cross section participates in distributed flow. The chamber area assumption accounts for 4.64 kPa of the 4.89 kPa change. These are sensitivity cases.
- The [D-091 pressure balance](../../../coolant-circuit/calculations/coolant-pressure-tee-reference.json) supplies unaffected terms. The [gallery](../../../steam-generator-gallery/calculations/modular-generator/gallery_check.py) and [coastdown](../../../coolant-pump/calculations/modular-pump/coastdown.py) solvers preserve their historical defaults. The new calculation supplies revised passages, inertance and duty. The circulation result assumes a prescribed hot inlet. The transient screen retains the original pump curves and inertia.

## Reproduce

Run from fastSalt with [the shared Julia environment](../../../coolant-pump/calculations/modular-pump/julia-trial/Project.toml). Tested with Julia 1.12.6, Quarto 1.11.10, Python 3.13.15, NumPy 2.5.4 and SciPy 1.18.1. Set QUARTO to the executable if it is outside PATH and the repository's local tools.

```sh
envdir=heat-transport/coolant-pump/calculations/modular-pump/julia-trial
study=heat-transport/steam-generator/calculations/installed-hydraulics
julia --project="$envdir" -e 'using Pkg; Pkg.instantiate()'
julia --project="$envdir" "$study/test.jl"
julia --project="$envdir" "$study/report.jl"
```

The report repeats the tests. Open `outputs/index.html` offline. Compare `outputs/results.json` with the checked-in results before updating the snapshot. Each run checks the pressure and inventory source hashes, the earlier Julia pump balance and the live thermal profile. A source mismatch requires reviewing the baseline. Keep historical snapshots reproducible.

[Study.jl](Study.jl) uses Unitful for the dimensions, volume, mass and pressure balance. [profile.py](profile.py) checks the intersection volumes independently by integrating Cartesian strips. [normal.py](normal.py) checks local losses and closes all three pressure loops to 0.00001 Pa. [coupled.py](coupled.py) checks the steady solver at 128 and 512 cells to 0.01% and run-down at 0.05 and 0.01 s maximum steps to 1 microsecond. These tolerances check numerical consistency. Both geometry calculations use the same nominal dimensions. Neither verifies manufacturing tolerances, flow distribution or the physical loss coefficients.
