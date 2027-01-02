# Coolant circuit

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Coolant circulation |
| 02 | Plan |
| 03 | Loop A and P-101 |
| 04 | Loop B and P-102 |
| 05 | Loop C and P-103 |
| 06 | Pump frames and drives |

[Model details](../../geometry/docs/coolant-circulation.md) · [Subsystem register](../../systems/README.md#coolant) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py circulation --run
```
