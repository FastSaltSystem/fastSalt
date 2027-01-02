# Installed steam generator mass

[Offline comparison](outputs/index.html) · [Results](results.json) · [Geometry](../../geometry/docs/sg-bank-d096.md) · [Open checks](../../../../systems/inconsistencies.md#inc-003)

**1 January 2027 · D-096**. A flooded generator gains 10.77 t (1.05%). The increase comprises 5.98 t of modeled hardware, 0.30 t of detail allowance and 4.49 t of salt. The comparison uses the [earlier gallery](../../../steam-generator-gallery/calculations/modular-generator/gallery-check.json) and [installed salt inventory](../installed-hydraulics/results.json).

| Scope | Earlier (t) | Current (t) |
|---|---:|---:|
| Five-section module before allowances | 58.74 | 59.88 |
| Module with 5% detail allowance | 61.67 | 62.88 |
| Module with additional 8% shipping frame | 66.61 | 67.91 |
| Generator dry, before floor girders | 838.05 | 844.33 |
| Salt at 723.15 K | 128.58 | 133.07 |
| Secondary side flooded | 57.03 | 57.03 |
| Generator flooded | 1,023.66 | 1,034.43 |
| Six flooded generators | 6,141.99 | 6,206.60 |

[Measured volumes](measured.json) count 33,170 placements plus the separate gas links. The module includes integral elbows, covers, their attachments and inspection hardware. Header mating flanges and through bolts travel with the site piping. Ten unframed modules plus 51.04 t of common hardware give 649.89 t before cross-row links, casing, jacket and 5% detail allowance. Shipping frames do not enter installed loads. The [historical quantities](reference.json) preserve the prior full interior-bank allocation of cross-row links, water allowance and enclosure estimates. The calculation retains the extra end insulation and excludes old dampers, common secondary mains, floor girders and later plenum bracing.

Use 7,850 kg/m³ for modeled hardware. Two half shells and the side collector have open mesh ends, so the calculation uses nominal wall sections. Small gas fittings, seals, joint details and graphical overlaps remain approximate. Confirm weights and lifting fixtures with fabrication data.

## Load comparison

The separate upper load case at 890 K increases from 1.578 to 2.002 t per module with two upper cover cavities and three crossovers. It includes the full top assembly on the salt legs. The transverse buckling multiplier changes from 7.10 to 6.97 with all seven bands engaged, and from 0.25 to 0.24 without post contact. The [existing gravity cases](../../../../calculations/geometry-reconciliation.md#tube-supports-and-gravity-loads) give 84.6% center web shear utilization, 80.7% steam girder bending and 91.6% center post utilization at effective length factor 2. The check adds 10% to module loading. Actual hot contact, brace sections, connections and seismic loads remain open. These figures are for comparison.

## Reproduce

From this folder use the [shared Julia environment](../../../coolant-pump/calculations/modular-pump/julia-trial/README.md#reproduce), Python with NumPy and SciPy, and Quarto. Tested with Julia 1.12.6, Quarto 1.11.10 and Blender 5.2.2. The first command uses saved measurements. The second reproduces the original weights and gravity checks, reruns them at the new loads, and creates the offline report.

```sh
julia --startup-file=no --project=../../../coolant-pump/calculations/modular-pump/julia-trial -e 'include("Study.jl"); println(Mass.weights())'
julia --startup-file=no --project=../../../coolant-pump/calculations/modular-pump/julia-trial report.jl
```

After a geometry change, rebuild the [standalone bank](../../geometry/docs/sg-bank-d096.md#build-and-open), then refresh the measurements. Compare the output before adopting changed values. The export follows the [earlier mesh method](../../../steam-generator-gallery/calculations/modular-generator/sg-open-plenum/export.py). Check the grouping and shipping boundary if the assembly changes.

```sh
blender -b --factory-startup --disable-autoexec ../../../../geometry/outputs/sg-bank-d096/WISTR-bank-D096-full.blend --python-exit-code 1 -P export.py
python3 -B measure.py outputs/geometry.json > outputs/measured.json
diff measured.json outputs/measured.json
```
