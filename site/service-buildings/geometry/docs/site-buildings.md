# D-096 site and service buildings

[Open Compact](../../../../geometry/outputs/site-buildings/WISTR-site-buildings.blend) · [Open Full](../../../../geometry/outputs/site-buildings/WISTR-site-buildings-full.blend) · [Object counts](../../../../geometry/outputs/site-buildings/checks.json)

Build the shared gas treatment and fuel recycling building, receiving apron, air exhaust stack and off-gas release stack in plant coordinates. The curved edge in scenes 02 and 03 follows the reactor building wall. The shell remains in the [reactor building](../../../reactor-building/structure/geometry/docs/reactor-building.md), so the assembled site has only one wall there.

| Scene | What to inspect |
| --- | --- |
| [01 · Service buildings and stacks](../../../../geometry/outputs/site-buildings/site.png) | Both stacks and the enclosed building from the receiving side |
| [02 · Rooms and receiving apron](../../../../geometry/outputs/site-buildings/rooms.png) | Roof hidden to show the partition and two door openings |
| [03 · Shared wall plan](../../../../geometry/outputs/site-buildings/plan.png) | Curved floor edge and divider at the reactor drum |
| [04 · Receiving doors](../../../../geometry/outputs/site-buildings/doors.png) | North face and apron with the roof in place |

## Build

Run these commands in `geometry/`. The one-stage target needs local Python sources and Blender. It works with empty outputs and no sibling checkout.

```sh
python3 scripts/rebuild_plant.py site-buildings --check
python3 scripts/rebuild_plant.py site-buildings --run
```

For both Blender models and the four preview images, run the [builder](../build_site_buildings.py) directly.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../site/service-buildings/geometry/build_site_buildings.py
```

The builder reads the [room footprint and stack position](../wistr_attached_services_draft.py), [release stack dimensions](../../../../geometry/models/wistr_site.py) and [building and air stack layout](../../../reactor-building/structure/geometry/reactor_building_layout.py). It compares the shared radius with the reactor drum before generating the floor, partition and roof. The historic draft scene is unnecessary.

The [site assembly](../../../reactor-building/geometry/docs/reactor-site.md) imports the four [Full collections](../site_buildings_interface.py) into the existing north services collection. After a change confined to this model, run `python3 scripts/rebuild_plant.py plant --from site-buildings --run` with the other inputs current. Rebuild the full plant for shared layout changes. The [storage silo and preparation room](../../../../heat-transport/coolant-storage/geometry/docs/coolant-storage-fit.md), [gas equipment](../../../gas-services/geometry/docs/gas-services.md) and service pipe connections remain separate.

## Verification

Compare against a preserved Full D-096 installation. Repeat with the standalone `-full.blend` file for the other detail level.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../site/service-buildings/geometry/check_site_buildings.py -- \
  outputs/site-buildings/WISTR-site-buildings.blend \
  /path/to/reference/WISTR-gallery-D096-full.blend
```

The [checker](../check_site_buildings.py) matched 28 objects in both Compact and Full against scene 11 of D-096. Ten objects form the rooms and apron, one forms the roof, 14 form the air stack and three form the release stack. Checks cover collection and scene membership, geometry, names, transforms, visibility, modifiers and finishes. The pump installation adds the return entry in the roof and three north wall openings for G-403, N-601 and N-602. The checker requires all four in the installed reference.

The original model has 14 inactive Boolean modifiers without cutting objects. These labels do not represent open penetrations. The earlier control annex is absent from D-096. The two active nitrogen cuts are checked against the [installed branches](../../../gas-services/geometry/docs/gas-services.md#verification). This comparison covers model geometry only.

The isolated build used only the model source tree with no existing outputs or sibling checkout. The ten-stage site comparison matched 3,370 objects. Rebuilding from `site-buildings` through `plant` with the other components unchanged reproduced both tracked D-096 geometry records. The site, pump, insulation, gallery and frame reports remained byte-identical. See the [subsequent angled tool check](../../../../heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md#maintenance-access).
