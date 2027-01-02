# Coolant inventory and storage capacity

Use the [installed generator study](../../steam-generator/calculations/installed-hydraulics/README.md) for the current charge. It accounts for the removable salt covers and curved elbows. The [capacity review](coolant-inventory-check.md) compares that charge with the [D-102 tank](../parameters.toml).

| Quantity | Volume |
| --- | ---: |
| Cold charge at fill | 1,060.58 m³ |
| Hot charge at 890 K | 1,122.47 m³ |
| Required working volume including 10% allowance | 1,234.72 m³ |
| Available working volume after heel and freeboard | 1,337.47 m³ |
| Remaining capacity above the target | **102.75 m³** |

The [inventory calculation](coolant_inventory.py) and [Hurmet worksheet](Coolant%20inventory%20and%20storage%20capacity%20-%20Hurmet.md) preserve the D-092 inspection-tee reference. The installed calculation replaces the generator contribution. Scene 03 in the [tank model](../README.md) uses the installed result.

[Verification](../verification/README.md) · [Installed results](../../steam-generator/calculations/installed-hydraulics/results.json)
