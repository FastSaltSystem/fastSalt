# Coolant circuit verification

The standalone circuit matched 99 circulation objects and 725 shared pump parts in both the previous and rebuilt D-096 plants. All 42 connection checks passed. The largest measured offset was 0.0039 mm. These checks compare geometry.

Run from the repository root with [Blender available](../../../geometry/docs/plant-rebuild.md). Use a previously verified Full plant as the reference for an independent comparison.

```sh
python3 -B geometry/scripts/rebuild_plant.py circulation --run
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  -P heat-transport/coolant-circuit/geometry/check_coolant_circulation.py -- \
  geometry/outputs/coolant-circulation/WISTR-coolant-circulation-full.blend \
  geometry/outputs/sg-gallery-d096/WISTR-gallery-D096-full.blend
```

## Calculations and drawings

Follow the [pressure instructions](../calculations/coolant-pressure-check.md#reproduce) with the [Hurmet runtime](../../coolant-pump/calculations/modular-pump/README.md#reproduction-and-checks). The two pressure cases reproduced their saved results apart from source paths and hashes. The worksheet passed 47 checks on two evaluations.

From the repository root, run the following with `HURMET_ENGINE` set to the Hurmet bundle. The checks compare the saved three-significant-digit display and the high-precision calculation separately.

```sh
checks=heat-transport/coolant-circuit/calculations/checks
for study in wall insulation
do
    python3 -B "$checks/verify_salt_$study.py" || exit 1
    node "$checks/check_salt_${study}_hurmet.cjs" || exit 1
done
python3 -B -m unittest discover -s design/pids/coolant-system
python3 -B systems/register.py --check
```

[Coolant circuit](../README.md) · [Full plant comparison](../../../geometry/docs/consolidation.md#repeat-the-check)
