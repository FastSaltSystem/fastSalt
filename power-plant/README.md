# Steam power plant

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Turbine plant |
| 02 | Plan |
| 03 | Shaft train and upper equipment |
| 04 | Floor equipment |
| 05 | Steam and feedwater circuits |
| 06 | Building and gallery connections |

[Model details](../geometry/docs/turbine-equipment.md) · [Subsystem register](../systems/README.md#power-plant) · [Blender guide](../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py turbine-d096 --run
```
