# Coolant storage verification

The standalone TK-401 model matched all 111 objects in seven storage collections in both the previous and rebuilt D-096 plants. This checks the geometry and placement. The [capacity calculation](../calculations/README.md) checks usable volume separately.

Run from the repository root with [Blender available](../../../geometry/docs/plant-rebuild.md). The comparison requires a [Full plant](../../../geometry/docs/consolidation.md#repeat-the-check).

```sh
python3 -B geometry/scripts/rebuild_plant.py coolant-storage --run
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  -P heat-transport/coolant-storage/geometry/check_coolant_storage.py -- \
  geometry/outputs/sg-gallery-d096/WISTR-gallery-D096-full.blend
```

## Inventory

The D-092 calculation reproduced every saved numerical value. The worksheet passed 56 comparisons. With `HURMET_RUNTIME` set to the directory containing `hurmet.cjs` and `temml.mjs`, use a separate output folder to compare a fresh calculation with the published result.

```sh
study=heat-transport/coolant-storage/calculations
python3 -B "$study/coolant_inventory.py" --output "$study/outputs/reference"
cmp "$study/outputs/reference/coolant-inventory-results.json" "$study/coolant-inventory-results.json"
node "$study/check_coolant_inventory.cjs"
python3 -B systems/register.py --check
```

Then rerun the [installed hydraulic and inventory checks](../../steam-generator/calculations/installed-hydraulics/README.md#reproduce). The resulting JSON matched the published D-096 file byte for byte.

[Coolant preparation and storage](../README.md) · [Tank model](../geometry/docs/coolant-storage-fit.md)
