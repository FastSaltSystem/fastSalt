# Power Plant verification

## D-096 comparison

The 29-stage build from empty outputs matched the D-096 Compact and Full plant fingerprints. The [standalone comparison](../geometry/check_turbine_plant.py) matched all 863 turbine objects and both connections against a separately saved full plant from before the move. The [layout check](../geometry/README.md#inspect-the-inputs) reproduced the tracked JSON byte for byte. The routing check covers 59 internal routes.

All 18 FirstLook files opened with their expected initial views and 150 scenes in total, including the six turbine views. See the [plant rebuild guide](../../geometry/docs/plant-rebuild.md) for the complete build and the [equipment guide](../geometry/docs/turbine-equipment.md) for the standalone comparison.

## Calculations

The 13 cycle and auxiliary results files reproduced their numerical values within floating-point roundoff. Three trial bleed percentages differed by less than 10⁻¹⁵ percentage points. Saved study files retain their original source paths and hashes. Regeneration records current paths and source hashes.

The 13 cycle worksheet checks and both steam and feedwater checks passed. The independent Python scripts check 80 pipe sizing results and 41 insulation results. They allow the displayed rounding of three significant digits. The two Node checks also pass unrounded results to Python for a tighter comparison. The October studies retain their [original branch assumptions](../design/README.md).

From the repository root, use a disposable checkout for the Node checks because some republish worksheets. Set `HURMET_ENGINE` and `TEMML_ENGINE` to absolute paths to the local Hurmet and Temml bundles. The [cycle guide](../calculations/power-cycle/README.md#reproduction-and-checks) describes the runtime.

```sh
python3 systems/register.py --check
python3 -m unittest discover -s systems
cd power-plant/calculations
python3 steam-water-piping/checks/verify_pipe_sizing.py
python3 steam-water-piping/checks/verify_insulation.py
for check in power-cycle/check*.cjs steam-water-piping/checks/check*.cjs
do
  node "$check" || exit 1
done
node power-cycle/publish_brayton_overview.cjs
```

[Power Plant](../README.md) · [Reproduce the cycle](../calculations/README.md#reproduce-the-equipment-basis)
