# Coolant pump verification

## Reproduce the checks

Run from the repository root. The first three commands check inputs and dependencies without launching Blender. The last command creates the [six-scene overview](../README.md) with Blender installed.

```sh
python3 -B systems/register.py --check
python3 -B -m unittest discover -s systems
python3 -B geometry/scripts/rebuild_plant.py plant --check
python3 -B geometry/scripts/rebuild_plant.py pump --run
```

For a complete rebuild, follow the [plant guide](../../../geometry/docs/plant-rebuild.md). The [standalone checker](../geometry/check_salt_pump.py) and [installation checker](../geometry/check_gallery_pumps.py) run against their respective Blender files. Follow the [Julia instructions](../calculations/modular-pump/julia-trial/README.md#reproduce) for the current report and the [worksheet instructions](../calculations/modular-pump/README.md#reproduction-and-checks) for the seven original studies.

## D-112 relocation checks

| Scope | Observed result |
| --- | --- |
| Standalone and installed pumps | 14 standalone views and 10 installation views passed. The installed checks covered six salt faces, six gas connections and three regulators. |
| Integrated plant | The clean Compact and Full builds matched the D-096 reference checks. All 18 local overview files reopened. |
| Power | 13 Julia tests and 48 comparisons passed. The Quarto report rendered and all eight Pluto cells ran. The nominal total remained 3.05 MW. |
| Earlier studies | The modular worksheets passed 131 comparisons on both evaluations. The D-063 estimate reproduced the saved numerical results and passed 62 worksheet comparisons. |

These checks cover file relocation and reproducibility. They do not qualify equipment performance.

[Coolant pumps](../README.md) · [Design and interfaces](../design/README.md)
