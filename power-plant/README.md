# Steam power plant

[Design basis](design/README.md) · [Calculations](calculations/README.md) · [Geometry](geometry/README.md) · [Verification](verification/README.md)

The turbine hall receives steam from the generator gallery and returns feedwater. Start with the [motor-driven boiler feed pumps](calculations/power-cycle/motor-equipment-sizing.json) for the equipment layout and the [plant power balance](../calculations/geometry-reconciliation.md#power-and-external-evidence) for electrical output.

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | Turbine plant |
| 02 | Plan |
| 03 | Shaft train and upper equipment |
| 04 | Floor equipment |
| 05 | Steam and feedwater circuits |
| 06 | Building and gallery connections |

[Model details](geometry/docs/turbine-equipment.md) · [Subsystem register](../systems/README.md#power-plant) · [Blender guide](../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py turbine-d096 --run
```
