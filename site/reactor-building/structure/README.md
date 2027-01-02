# Building structure

[Design](design/README.md) · [Calculations](calculations/README.md) · [Verification](verification/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Building structure |
| 02 | Plan |
| 03 | Exterior |
| 04 | Catwalk and access |
| 05 | Circular crane |

[Model details](geometry/docs/reactor-building.md) · [Subsystem register](../../../systems/README.md#reactor-building) · [Blender guide](../../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py reactor-building --run
```
