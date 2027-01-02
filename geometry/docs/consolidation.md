# Rebuilding D-096 from fastSalt alone

[Subsystem register](../../systems/README.md) · [Build targets](plant-rebuild.md) · [Model guides](../README.md)

The working model now lives under `geometry/`. Its shared engineering inputs come from [design/engineering](../../design/engineering/). Change both in the same checkout. Start in a fresh clone with Python 3.11 or later and Blender 5.2 available. The comparison below used Blender 5.2.2 LTS.

## Repeat the check

From the root of fastSalt, run these commands in a shell with Blender on the search path. On macOS, add `/Applications/Blender.app/Contents/MacOS` to PATH if needed. Leave `FAST_SALT_HUB` unset.

```sh
cd geometry
python3 scripts/rebuild_plant.py plant --run
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  -P scripts/check_plant_geometry.py -- outputs/sg-gallery-d096/WISTR-gallery-D096.blend
python3 scripts/rebuild_plant.py plant --from plant --detail full --run
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  -P scripts/check_plant_geometry.py -- outputs/sg-gallery-d096/WISTR-gallery-D096-full.blend
```

The first command builds the 29 stages from an empty output directory. The Full export reuses the full-detail intermediate scenes created by that run. Open the Compact file for routine viewing. All generated scenes stay under the ignored `geometry/outputs/` directory.

## Migration results

Both exports matched the existing object and mesh fingerprints in the [D-096 geometry record](../models/plant-d096-geometry.json). Each installed gallery and full installation view contained 60 modules.

| Export | Scenes | Objects | Meshes | Vertices | Matched record |
| --- | ---: | ---: | ---: | ---: | --- |
| Compact | 37 | 9,412 | 7,643 | 1,983,235 | absorber-interiors-compact |
| Full | 37 | 9,412 | 7,643 | 4,842,099 | absorber-interiors-full |

The separate [gallery comparison](plant-rebuild.md) against the historical installation covered 39 collections. The largest measured difference was 0.00763 mm. The checkpoint served only as a comparison after generation. These checks establish geometry consistency. They do not validate engineering performance.

## Earlier revisions

The import starts at [fastSaltModels revision 44548ce](https://github.com/FastSaltSystem/fastSaltModels/tree/44548ceb2e3e746eb6014bde1f9eafc1625df706). Earlier commits and [saved checkpoints](https://github.com/FastSaltSystem/fastSaltModels/tree/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines) remain there. For an older study that explicitly reads a checkpoint, copy the required baseline directory under `geometry/baselines/` locally. The current plant build needs neither that directory nor a second repository. The v0.1 release remains the historical D-093 review package.
