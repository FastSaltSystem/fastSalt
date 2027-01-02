# Coolant storage design

The [TK-401 record](../parameters.toml) gives the tank dimensions, insulation, fill temperature and capacity deductions. The [standalone builder](../geometry/build_coolant_storage.py) creates the tank, silo, transfer connections and preparation room in site coordinates.

The [installation code](../geometry/storage_installation.py) joins seven collections to the site. The bare tank and inventory section are review views. The [shared site code](../../../geometry/scripts/site_collections.py) owns the building collection names and the Blender import helper.

See the [model guide](../geometry/docs/coolant-storage-fit.md) for local clearances and the historical bay study. Use the [coolant P&ID](../../../design/pids/coolant-system/README.md) for the transfer and gas connections. The [storage change report](../../../systems/storage-impact.md) identifies downstream checks for a diameter change.

[Coolant preparation and storage](../README.md) · [Capacity](../calculations/README.md)
