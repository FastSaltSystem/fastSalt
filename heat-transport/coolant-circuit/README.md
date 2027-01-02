# Coolant circuit

Three loops connect the vessel to six steam generators. Each loop has one pump and a pair of parallel generators. Scenes 03–05 isolate one loop at a time.

[Design and interfaces](design/README.md) · [Parameters](parameters.toml) · [Calculations](calculations/README.md) · [Verification](verification/README.md) · [Heat transport](../README.md)

## First look

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Coolant circulation |
| 02 | Plan |
| 03 | Loop A and P-101 |
| 04 | Loop B and P-102 |
| 05 | Loop C and P-103 |
| 06 | Pump frames and drives |

[Model details](geometry/docs/coolant-circulation.md) · [Subsystem register](../../systems/README.md#coolant) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py circulation --run
```
