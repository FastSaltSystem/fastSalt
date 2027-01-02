# D-096 reactor building structure

[Compact model](../../../../../geometry/outputs/reactor-building/WISTR-reactor-building.blend) · [Full model](../../../../../geometry/outputs/reactor-building/WISTR-reactor-building-full.blend) · [Object counts](../../../../../geometry/outputs/reactor-building/checks.json)

Use `reactor-building` for the empty building. Use [reactor-site](../../../geometry/docs/reactor-site.md) for the same building with its vessel, well, covers, fixed equipment and ducts.

## Build and inspect

From `geometry/`, run

```sh
python3 scripts/rebuild_plant.py reactor-building --check
python3 scripts/rebuild_plant.py reactor-building --run
```

This single stage needs Python, Blender and the local source files. It works with empty outputs, without a sibling fastSalt checkout or a saved model. The default produces both Blender files. For the five PNG previews as well, run

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../site/reactor-building/structure/geometry/build_reactor_building.py
```

| Scene | What to inspect |
| --- | --- |
| [01 · Structure](../../../../../geometry/outputs/reactor-building/structure.png) | Open floor, access platforms and cutaway wall |
| [02 · Plan](../../../../../geometry/outputs/reactor-building/plan.png) | Gallery opening, equipment entrance and laydown area |
| [03 · Exterior](../../../../../geometry/outputs/reactor-building/exterior.png) | Drum, dome, gallery portal and wall openings |
| [04 · Access](../../../../../geometry/outputs/reactor-building/access.png) | Three stair flights, bridge, catwalk, railings and laydown pads |
| [05 · Circular crane](../../../../../geometry/outputs/reactor-building/crane.png) | Runway, bridge, trolley and raised hook above the access platforms |

## Assembly boundary

The [layout](../reactor_building_layout.py) specifies the shell and access dimensions. Six laydown pads use the tray contact points recorded from the earlier equipment study. The [builder](../build_reactor_building.py) creates the deck openings, module seats and knee braces without loading any equipment. Recheck the pads and deck openings if their mating parts move. The [building interface](../building_interface.py) defines the collection names and wall crossing coordinates used by the site ducts.

The site imports six collections from the Full model. They contain 271 access and floor objects, 238 stair objects, 12 exterior shell objects, four cutaway wall objects, two hidden air opening tools and 17 crane objects. The [site buildings](../../../../service-buildings/geometry/docs/site-buildings.md) supply the 28 north service objects separately. The pump installation adds two openings in the drum and four in the service building. To rebuild the six affected stages with the other inputs already current, run

```sh
python3 scripts/rebuild_plant.py plant --from reactor-building --run
```

## Verification

Compare the building with the current plant. For Compact, omit `-full` from both filenames.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../site/reactor-building/structure/geometry/check_reactor_building.py -- \
  outputs/reactor-building/WISTR-reactor-building-full.blend \
  outputs/sg-gallery-d096/WISTR-gallery-D096-full.blend
```

The [checker](../check_reactor_building.py) checks scene membership, geometry, object and mesh names, transforms, finishes, visibility, modifiers and the two installation cuts in the drum. Both detail levels matched all 544 reactor building objects in the installation.

## Equipment entrance and laydown jambs

The equipment entrance is 4.50 m wide and 6.50 m high at 18°. The exterior wall now uses the same opening tool as the frame. The cutaway leaves the jambs visible. In both views the checker samples three positions across the opening at five heights, including the cutaway trim and points 10 mm inside the edges. It also checks for exterior wall material above and on both sides. Vehicle turning and equipment travel inside the building remain separate checks.

The laydown entry has two jambs on 1.30 m centers. Removing a coincident copy at each position left both original posts in place. The Compact and Full comparisons found only the two deletions and the change to the lower wall mesh. The [access checks](../building_interface.py) run in the standalone build and during the installed comparison.

## Circular crane

Open [scene 20](../../../../../geometry/outputs/gallery-pumps/building.png) in the [installed model](../../../../../geometry/outputs/sg-gallery-d096/WISTR-gallery-D096.blend) for a cutaway with the pump lines. Scene 11 includes the roof and walls. The crane has its own collection, **Reactor | circular crane**, so it can be hidden without hiding the catwalk.

The original end trucks intersected the cylindrical concrete wall. Moving the runway radius from 19.70 to 19.35 m shortens the bridge to match. The runway elevation stays at 12.605 m in building coordinates. The bridge center remains at Y = 4.40 m and the trolley at X = −2.80 m.

The [building check](../../../../../geometry/outputs/reactor-building/checks.json) leaves at least 108 mm between the outermost crane mesh corner and the concrete wall, allowing for the flat faces of the modeled cylinder. The parked crane passed the surface intersection check against visible mesh and curve objects in scene 11. The check excludes collection instances and motion under load.

## Earlier comparison

Before separating the service building, the six-stage installation test used unchanged component inputs from a clean build. The site matched all 3,196 objects. Compact and Full matched their existing [plant geometry records](../../../../../geometry/models/plant-d096-geometry.json). The pump, insulation, gallery and frame reports were byte-identical. These checks establish geometric agreement only.

## Items preserved for review

- [INC-012](../../../../../systems/inconsistencies.md#inc-012) covers runway support, lift loads and travel to the laydown area. The runway is shown schematically without its wall supports.
- The earlier control annex remains outside the installation.
