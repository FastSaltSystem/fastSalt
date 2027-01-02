# Reactor building

[Design](design/README.md) · [Calculations](calculations/README.md) · [Verification](verification/README.md)

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Reactor building |
| 02 | Plan |
| 03 | Shell and dome |
| 04 | Vessel and catwalk |
| 05 | North services |

[Model details](geometry/docs/reactor-site.md) · [Subsystem register](../../systems/README.md#reactor-building) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look) · [Building structure](structure/README.md)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py reactor-site --run
```
