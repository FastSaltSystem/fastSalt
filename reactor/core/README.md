# Reactor core

[Design](design/README.md) · [Calculations](calculations/README.md) · [Geometry](geometry/README.md) · [Verification](verification/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Six fuel sectors |
| 02 | Core and reflectors |
| 04 | Sector 1 tank and tubing |
| 05 | Coolant passages |
| 07 | Installed tubing supports |

[Model details](geometry/docs/reactor-core.md) · [Subsystem register](../../systems/README.md#reactor-core) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py reactor-core --run
```
