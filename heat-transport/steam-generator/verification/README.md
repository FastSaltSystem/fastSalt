# Steam generator verification

[Subsystem guide](../README.md) · [D-109](../../../decisions/index.md#d-109--steam-generator-subsystem-folder) · [D-096 reference fingerprints](../../../geometry/models/plant-d096-geometry.json)

## Reorganization comparison

The prototype started from fastSalt `a020538` with empty Blender output directories. The comparisons cover file ownership and reproducibility. They leave the engineering findings and design decisions unchanged.

| Check | Result |
| --- | --- |
| Plant build | All 29 current stages completed. Compact and Full matched their respective D-096 building-access fingerprints, with 37 scenes, 9,433 objects and 7,659 meshes each. |
| Standalone bank | All 33,170 mesh placements per bank matched at A1 through C2 in both installation views. The largest gas connection coordinate difference was 0.00167 mm. |
| Gallery | All 39 standalone gallery collections matched the installed gallery with a maximum difference of 0 mm. |
| Installed mass | The measurement file regenerated from the Full bank matched `measured.json` byte for byte. |
| Julia and Quarto | Both reports rendered. The hydraulic and mass results matched the two saved JSON files byte for byte. |
| Coolant interfaces | The inventory, tee pressure reference and installed pressure files matched in every field except the source lists and checksums. The two Hurmet checks covered 56 and 47 numerical comparisons respectively. |
| Earlier studies | Rebuilt eight counterflow studies, three module studies, the modular gallery comparison, upper cover engagement and the ten inspection alternative worksheets. The default inspection rebuild uses saved mesh and solver inputs. |

## Repeat from the repository root

Follow the [shared setup](../../../geometry/docs/consolidation.md) for Blender and the [study setup](../calculations/installed-hydraulics/README.md#reproduce) for Julia, Python and Quarto.

```sh
python3 -B systems/register.py --check
python3 -B -m unittest discover -s systems
python3 -B geometry/scripts/rebuild_plant.py plant --check
python3 -B geometry/scripts/rebuild_plant.py frame --check
```

The first build plan checks the current plant. The second also checks paths in the historical build chain. The following commands regenerate the two reports in each study’s ignored `outputs/` directory. Open either `index.html` with a browser.

```sh
sg=heat-transport/steam-generator
envdir=heat-transport/coolant-pump/calculations/modular-pump/julia-trial
for study in installed-hydraulics installed-mass
do
    julia --startup-file=no --project="$envdir" "$sg/calculations/$study/report.jl" || exit 1
    cmp "$sg/calculations/$study/results.json" "$sg/calculations/$study/outputs/results.json" || exit 1
done
```

Run the [plant rebuild and comparison](../../../geometry/docs/consolidation.md#repeat-the-check) for both detail levels. Then return to the repository root to compare the generated bank and gallery with the installation.

```sh
plant=geometry/outputs/sg-gallery-d096/WISTR-gallery-D096-full.blend
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P heat-transport/steam-generator/geometry/check_sg_bank.py -- "$plant" geometry/outputs/sg-bank-d096/WISTR-bank-D096-full.blend
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P heat-transport/steam-generator-gallery/geometry/check_sg_gallery.py -- "$plant"
```

For measurements, follow the [mass export procedure](../calculations/installed-mass/README.md#reproduce). For earlier options see the [counterflow](../calculations/counterflow/README.md), [module](../calculations/modular-generator/README.md) and [access](../calculations/secondary-access/README.md) rebuild instructions.
