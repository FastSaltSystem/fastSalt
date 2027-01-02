# Turbine hall geometry

Run from the repository root. The standalone build reads the [layout](turbine-layout.json), [equipment sizing](../calculations/power-cycle/motor-equipment-sizing.json) and [site placement](../../geometry/models/wistr_site.py). It requires no existing Blender files.

```sh
python3 geometry/scripts/rebuild_plant.py turbine-d096 --check
python3 geometry/scripts/rebuild_plant.py turbine-d096 --run
```

Open `power-plant/FirstLook.blend` and use the six [scene descriptions](../README.md). The runner writes full-detail assembly inputs and reports under `geometry/outputs/turbine-d096/`. The earlier `turbine` build stage uses [build_site.py](build_site.py) to reproduce a historical site.

## Inspect the inputs

```sh
python3 power-plant/geometry/turbine_layout.py
cmp power-plant/geometry/outputs/layout/turbine-layout.json power-plant/geometry/turbine-layout.json
python3 power-plant/geometry/turbine_piping.py power-plant/geometry/outputs/piping
```

The layout command writes a candidate JSON and drawing under the ignored outputs folder. Review changes before replacing the tracked layout. The piping command checks the internal routes and writes a schedule. The [interface module](turbine_interface.py) checks the two additional mains in both the hall and gallery builds.

[Equipment and views](docs/turbine-equipment.md) · [Piping study](docs/turbine-piping.md) · [Verification](../verification/README.md)
