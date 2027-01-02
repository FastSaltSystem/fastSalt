# Absorber system

[Design](design/README.md) · [Calculations](calculations/README.md) · [Geometry](geometry/README.md) · [Verification](verification/README.md) · [P&ID](design/pid/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views. See [core scenes 05, 10 and 14](../core/README.md) for the tank clearances.

| Scene | View |
| --- | --- |
| 01 | Absorber system |
| 02 | Internal tanks and reservoirs |
| 03 | Complete services |
| 04 | One tank and two reservoirs |
| 05 | One divider and two chambers with salt and gas connections |
| 06 | Top and radial reflectors and tube braces |
| 07 | Gas lines through the top reflector |

[Model details](geometry/docs/absorber-system.md) · [Subsystem register](../../systems/README.md#absorber) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py absorber-system --run
```
