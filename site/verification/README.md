# Site comparison with D-096

The clean build used the tracked Python sources and empty output folders. Each comparison below used a saved Full D-096 plant from before the move as its reference.

| Standalone model | Objects matched | Additional service cuts in the installed plant |
| --- | ---: | ---: |
| [Building structure](../reactor-building/structure/verification/README.md) | 544 | 2 |
| [Service buildings](../service-buildings/verification/README.md) | 28 | 4 |
| [Reactor site](../reactor-building/verification/README.md) | 3,385 | 6 |
| [Gas services](../gas-services/verification/README.md) | 73 | Checked in both installed views |

The reactor site includes the building structure and service buildings. Their counts overlap. Pump installation adds the service cuts after the standalone stages.

## Reproduce the checks

From the repository root with Blender on PATH, build Compact first to create the local viewing files, then repeat the final stage at Full detail.

```sh
python3 geometry/scripts/rebuild_plant.py plant --run
python3 geometry/scripts/rebuild_plant.py plant --from plant --detail full --run
cd geometry
for suffix in '' '-full'; do
  blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/check_plant_geometry.py -- "outputs/sg-gallery-d096/WISTR-gallery-D096$suffix.blend"
done
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/check_first_looks.py
```

Both builds matched the [D-096 fingerprints](../../geometry/models/plant-d096-geometry.json). The overview check covered 18 files and 150 scenes. These checks establish that the move preserved the modeled geometry and viewing files. The [inconsistency register](../../systems/inconsistencies.md) tracks remaining engineering questions.
