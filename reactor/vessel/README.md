# Reactor vessel

[Design](design/README.md) · [Calculations](calculations/README.md) · [Geometry](geometry/README.md) · [Verification](verification/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Vessel and well |
| 02 | Vessel |
| 04 | Supports |
| 05 | Spider |
| 06 | Section |

[Model details](geometry/docs/vessel-well.md) · [Subsystem register](../../systems/README.md#reactor-vessel) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look) · [Sector caps and plugs](sector-caps/README.md) · [Insulation covers and lifting hardware](insulated-covers/README.md)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py vessel-well --run
```
