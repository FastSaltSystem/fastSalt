# Gallery verification

The reorganization moved the gallery sources and preserved the D-096 layout. The tests compare the saved design, the standalone assembly and the installed model.

| Check | Result in the clean checkout |
| --- | --- |
| Plant | Blender 5.2.2 built 29 stages from empty outputs. Compact and Full matched the corresponding D-096 geometry records. |
| Gallery | All 39 standalone collections matched their installed counterparts. The largest measured coordinate difference was 0 mm. |
| Viewing files | Blender reopened 18 `FirstLook.blend` files and checked the cameras in 150 scenes. |
| Earlier designs | The 55-stage `frame` plan passed its source and input check. The historical Blender sequence was not rebuilt. |
| Gallery studies | The nine earlier studies reproduced all 18 result and check JSON files byte for byte. Hurmet evaluated 186 quantities twice. |
| Related studies | The gallery review, three modular studies, eight counterflow studies and inspection comparisons passed. The Julia mass and hydraulics studies reproduced their saved JSON files byte for byte. The inventory and both pressure records changed only in their source references and checksums. |

## Repeat from the repository root

See the [build setup](../../../geometry/docs/consolidation.md#repeat-the-check) and [calculation environment](../../steam-generator/calculations/installed-hydraulics/README.md#reproduce). Use a fresh checkout to test independence from previously generated models.

```sh
python3 -B systems/register.py --check
python3 -B -m unittest discover -s systems
python3 -B geometry/scripts/rebuild_plant.py gallery-d096 --check
python3 -B geometry/scripts/rebuild_plant.py frame --check
```

The [plant comparison](../../../geometry/docs/consolidation.md#repeat-the-check) builds and checks both detail levels. After running it, return to the repository root for the following checks.

```sh
g=heat-transport/steam-generator-gallery
full=geometry/outputs/sg-gallery-d096/WISTR-gallery-D096-full.blend
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P "$g/geometry/check_sg_gallery.py" -- "$full"
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P geometry/scripts/check_first_looks.py
```

## Calculations

Use the same Python, Node and Hurmet setup as the [pump studies](../../coolant-pump/calculations/modular-pump/README.md#reproduction-and-checks). Set `HURMET_RUNTIME` to the directory containing `hurmet.cjs` and `temml.mjs`. The first two commands compare the frame and gallery calculations with their saved results.

```sh
g=heat-transport/steam-generator-gallery/calculations
python3 -B heat-transport/steam-generator/calculations/modular-generator/rebuild.py
python3 -B "$g/modular-generator/gallery_check.py"
```

Follow the [generator report checks](../../steam-generator/verification/README.md#repeat-from-the-repository-root) for the current hydraulic and mass studies. To repeat the nine [earlier studies](../calculations/README.md#earlier-gallery-studies), run the following loop. The `--check` option preserves the saved worksheets while refreshing local previews. Install Pandoc to render the study pages.

```sh
g=heat-transport/steam-generator-gallery/calculations
export HURMET_ENGINE="$HURMET_RUNTIME/hurmet.cjs"
export TEMML_ENGINE="$HURMET_RUNTIME/temml.mjs"
for key in air coupled annex_flow fans pumped 50mw louvres branches reflow
do
    python3 -B "$g/gallery_$key.py" || exit 1
    node "$g/check_gallery_${key%_flow}.cjs" --check || exit 1
done
```

The earlier reflow study uses its saved route data when the optional historical route export is absent. For a path-only change, compare `results.json` and `checks.json` under each `calculations/outputs/gallery-*/` with the same run on the prior revision.
