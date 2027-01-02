# Absorber system

[Design](design/README.md) · [Calculations](calculations/README.md) · [Geometry](geometry/README.md) · [Verification](verification/README.md) · [P&ID](design/pid/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Absorber system |
| 02 | Internal tanks and reservoirs |
| 03 | Complete services |
| 04 | One tank and two reservoirs |

[Model details](geometry/docs/absorber-system.md) · [Subsystem register](../../systems/README.md#absorber) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py absorber-system --run
```
