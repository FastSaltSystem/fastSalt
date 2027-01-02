# Sector caps and plugs

[Design](design/README.md) · [Calculations](calculations/README.md) · [Geometry](geometry/README.md) · [Verification](verification/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Six seated caps |
| 02 | Caps and plugs from below |
| 03 | Cap and plug 1 |
| 04 | Sector 1 plug detail |
| 06 | Six fuel tank sector supports |

[Model details](geometry/docs/sector-caps.md) · [Subsystem register](../../../systems/README.md#reactor-vessel) · [Blender guide](../../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py sector-caps --run
```
