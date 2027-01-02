# Vessel cooling

[Design](design/README.md) · [Calculations](calculations/README.md) · [Geometry](geometry/README.md) · [Verification](verification/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Vessel cooling |
| 02 | Fins |
| 03 | Baffles and divider |
| 04 | Bottom turn |
| 05 | Rim collector and exhaust |
| 06 | Vessel cooling section |

[Model details](geometry/docs/vessel-cooling.md) · [Subsystem register](../../systems/README.md#vessel-cooling) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py vessel-cooling --run
```
