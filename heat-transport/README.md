# Heat transport

Start with the [coolant circuit](coolant-circuit/README.md) to follow the three loops from the reactor to the six steam generators. For the complete installation, open the [plant overview](../geometry/docs/plant-rebuild.md#first-look).

| Subsystem | What to look for | Working files | Blender target |
| --- | --- | --- | --- |
| [Coolant circuit](coolant-circuit/README.md) | Main piping, three loops and paired branches | [Pressure profile](coolant-circuit/calculations/README.md) · [Checks](coolant-circuit/verification/README.md) | `circulation` |
| [Coolant pumps](coolant-pump/README.md) | One pump, its drive, seal and pedestal | [Pump studies](coolant-pump/calculations/README.md) · [Checks](coolant-pump/verification/README.md) | `pump` |
| [Steam generator](steam-generator/README.md) | A five-section module and a ten-module bank | [Generator studies](steam-generator/calculations/README.md) · [Checks](steam-generator/verification/README.md) | `bank` |
| [Steam generator gallery](steam-generator-gallery/README.md) | Six banks, supports, air paths and headers | [Gallery studies](steam-generator-gallery/calculations/README.md) · [Checks](steam-generator-gallery/verification/README.md) | `gallery-d096` |
| [Coolant preparation and storage](coolant-storage/README.md) | TK-401, preparation room, transfer connections and usable capacity | [Inventory](coolant-storage/calculations/README.md) · [Checks](coolant-storage/verification/README.md) | `coolant-storage` |

## Open the five models

After [installing Blender and Python](../geometry/docs/plant-rebuild.md), run these commands from the repository root. Each command builds its prerequisites. Together they create the five local `FirstLook.blend` files beside the subsystem guides.

```sh
python3 geometry/scripts/rebuild_plant.py circulation --run
python3 geometry/scripts/rebuild_plant.py gallery-d096 --run
python3 geometry/scripts/rebuild_plant.py coolant-storage --run
```

Use the Scene selector in Blender to change views. Save edits under another name before rebuilding. For all systems and their installed connections, run `python3 geometry/scripts/rebuild_plant.py plant --run`.

## Shared inputs

The [circuit record](coolant-circuit/parameters.toml) supplies the common flow conditions, piping dimensions, pump data and equipment connections. The [generator record](steam-generator/parameters.toml) supplies the module and bank geometry. The [storage record](coolant-storage/parameters.toml) supplies TK-401 dimensions and allowances.

The [coolant P&ID](../design/pids/coolant-system/README.md) covers several subsystems. Use the [change tracker](../systems/tracking.md) to identify the models, calculations and drawings affected by an edit.
