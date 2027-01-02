# Reactor core

[Design](design/README.md) · [Calculations](calculations/README.md) · [Geometry](geometry/README.md) · [Verification](verification/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Six fuel sectors |
| 02 | Core and reflectors |
| 04 | Sector 1 tank and tubing |
| 05 | Coolant passages and six absorber tanks |
| 07 | Installed tubing supports |
| 08 | Sector 1 with six fuel regions |
| 09 | Tube wall, bore and triangular pitch |
| 10 | 61.15 mm absorber tank and both 3 mm gaps |
| 11 | Published positions in red and replacements in green |
| 12 | Sector 1 hardware intersections |
| 13 | Single divider between the inner primary and outer secondary chambers |
| 14 | Six 60 mm inner ends and the central channel |
| 15 | Six absorber tanks with top and radial reflectors |

The standalone core shows 4,096 tubes per sector at 22 mm pitch with a 16 mm OD and a 14 mm bore. See [placement and fit](geometry/docs/reactor-core.md#interfaces) before using it with the existing hardware.

[Model details](geometry/docs/reactor-core.md) · [Subsystem register](../../systems/README.md#reactor-core) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py reactor-core --run
```
