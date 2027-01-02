# Gas services

[Design](design/README.md) · [Calculations](calculations/README.md) · [Verification](verification/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | D-096 gas services |
| 02 | Nitrogen tank and vaporizer |
| 03 | Distribution and returns |
| 04 | Room feeds |

[Model details](geometry/docs/gas-services.md) · [Subsystem register](../../systems/README.md#gas-services) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py gas-services --run
```
