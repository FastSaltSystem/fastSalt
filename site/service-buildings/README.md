# Site and service buildings

[Design](design/README.md) · [Calculations](calculations/README.md) · [Verification](verification/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

Scene 02 shows the fuel recycling room and its partition with gas treatment. It contains no standalone model of conversion or recycling equipment.

| Scene | View |
| --- | --- |
| 01 | Service buildings and stacks |
| 02 | Rooms and receiving apron |
| 03 | Shared wall plan |
| 04 | Receiving doors |

[Model details](geometry/docs/site-buildings.md) · [Subsystem register](../../systems/README.md#site) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py site-buildings --run
```
