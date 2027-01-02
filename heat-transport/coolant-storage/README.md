# Coolant preparation and storage

TK-401 sits beside the coolant preparation room. Open scene 03 to compare the hot charge, heel, allowance and available space in the 12 m diameter tank.

[Design and interfaces](design/README.md) · [Parameters](parameters.toml) · [Calculations](calculations/README.md) · [Verification](verification/README.md) · [Heat transport](../README.md)

## First look

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 01 | TK-401 in the open silo |
| 02 | Plan |
| 03 | Installed inventory and remaining capacity |
| 04 | Connections |
| 05 | Preparation and storage |
| 06 | Enclosed unit with roofs |
| 07 | bare vessel |

[Model details](geometry/docs/coolant-storage-fit.md) · [Subsystem register](../../systems/README.md#coolant-storage) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py coolant-storage --run
```
