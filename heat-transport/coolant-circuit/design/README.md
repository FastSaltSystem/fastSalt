# Coolant circuit design

The [circuit record](../parameters.toml) sets the three pairs of steam generators and their pumps. Follow the [coolant P&ID](../../../design/pids/coolant-system/README.md) for equipment tags and instruments. The [model guide](../geometry/docs/coolant-circulation.md) identifies the corresponding Blender scenes.

| Interface | Source |
| --- | --- |
| Reactor connections, hot and cold mains | [Vessel ports and routes](../geometry/coolant_routes.py) |
| Pairs of generators and their branch connections | [Shared header geometry](../geometry/coolant_headers.py), also used by the [gallery](../../steam-generator-gallery/design/README.md) |
| Pumps | [Row and nozzle alignment](../../coolant-pump/design/README.md) |
| Transfer and storage | [TK-401 and the preparation room](../../coolant-storage/design/README.md) |

The [circulation builder](../geometry/build_coolant_circulation.py) shows the complete flow paths. During installation the gallery supplies the collectors and branches so they appear once. The [interface checker](../geometry/coolant_interface.py) measures alignment.

Review the [routing dependencies](../../../systems/circulation-impact.md) before moving a connection. Use the [parameter register](../../../systems/coolant-parameters.md) for dimension changes.

[Coolant circuit](../README.md) · [Pressure and piping](../calculations/README.md)
