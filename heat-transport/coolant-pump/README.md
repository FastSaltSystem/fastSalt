# Coolant pumps

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 02 | Complete drive and casing |
| 01 | Pump section and bearings |
| 03 | Impeller and diffuser |
| 07 | Graphite seal and gas connections |
| 10 | Pedestal and thermal break |
| 14 | Spring-loaded stud section |

[Model details](../../geometry/docs/salt-pump.md) · [Subsystem register](../../systems/README.md#coolant-pump) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py pump --run
```
