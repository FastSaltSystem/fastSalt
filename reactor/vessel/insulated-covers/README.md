# Insulation covers and lifting hardware

[Design](design/README.md) · [Calculations](calculations/README.md) · [Geometry](geometry/README.md) · [Verification](verification/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Seated covers |
| 02 | Sector 2 lift |
| 03 | Fixed exhaust insulation |
| 04 | Two-bar pickup |
| 05 | Underside |

[Model details](geometry/docs/insulation-fit.md#standalone-covers) · [Subsystem register](../../../systems/README.md#reactor-vessel) · [Blender guide](../../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py insulated-covers --run
```
