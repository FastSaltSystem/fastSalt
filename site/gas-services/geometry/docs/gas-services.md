# Gas Services

[Compact Blender model](../../../../geometry/outputs/gas-services/WISTR-gas-services.blend) · [Annotated plan](../../../../geometry/outputs/gas-services/distribution.png) · [Interface checks](../../../../geometry/outputs/gas-services/checks.json)

The shared nitrogen source, distribution piping and two separate return routes build in plant coordinates. The [builder](../build_gas_services.py) starts with an empty Blender session. It reads the coolant P&ID from `../design/pids/coolant-system/coolant-gallery.toml` alongside local Python sources. No earlier Blender scene is required.

## Where to look

| Scene | Contents |
| --- | --- |
| [01 · D-096 gas services](../../../../geometry/outputs/gas-services/services.png) | All 73 installed objects at modeled scale. Use this scene to measure the geometry. |
| [02 · Nitrogen tank and vaporizer](../../../../geometry/outputs/gas-services/source.png) | B-601 skid, tank, vaporizer and guards. |
| [03 · Distribution and returns](../../../../geometry/outputs/gas-services/distribution.png) | Plan with enlarged lines. Blue indicates nitrogen, magenta the coolant return and purple the seal return. Dots locate the six branch connections. |
| [04 · Room feeds](../../../../geometry/outputs/gas-services/rooms.png) | Follow H-601 to gas treatment (N-601), fuel recycling (N-602) and coolant preparation (N-603). |

[D-106](../../../../decisions/index.md#d-106--installed-nitrogen-branches) restores the two room feeds from the earlier utility study to installation scenes 10 and 11. The blue boxes at B-602 and B-603 mark the incoming nitrogen connections. The B-602 envelope sits below the existing B-700N interface. The 25 mm outside diameters are illustrative. Sheet 6 leaves branch sizes and pressures open.

## Ownership and interfaces

| Collection | Scope |
| --- | --- |
| `Pump service \| nitrogen source and coolant receiver` | 71 parts including B-601, the run through J-600 to H-601, supports, all three room feeds and their terminals and the G-403 return to the top of B-404. |
| `Gas services \| pump headers` | Two continuous routes for N-604 / H-604 from J-600 and H-404 / G-404 to the side of B-404. |

The [interface definitions](../gas_interface.py) check P&ID endpoints and pump assignments. [Pump installation](../../../../heat-transport/coolant-pump/geometry/docs/gallery-pumps.md) joins the headers to P-101 through P-103. It owns the six local branches, three PDCV-604 regulators and sensing hardware. The fuel maintenance and absorber systems retain their dedicated lines. The pump installation cuts the two new openings through the north wall at the branch centerlines.

The model preserves the installed B-401 position, 2.60 m north of the earlier study. It also retains the inactive, tool-free Boolean modifier on the nitrogen pad and the original tank-head face order for comparison with the D-096 records.

## Rebuild

Run from `geometry/` with Blender 5.2. The first command checks inputs. The second generates Compact and Full files and the JSON report. The optional third command also renders all four local previews.

```sh
python3 scripts/rebuild_plant.py gas-services --check
python3 scripts/rebuild_plant.py gas-services --run
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../site/gas-services/geometry/build_gas_services.py
```

To refresh an existing installation after a Gas Services edit, run `python3 scripts/rebuild_plant.py plant --from gas-services --run`. This rebuilds Gas Services, the pump installation, insulation and the plant. A change to the shared [pump row location](../../../../heat-transport/coolant-pump/geometry/pump_row.py) also affects circulation. Use a complete [plant rebuild](../../../../geometry/docs/plant-rebuild.md) in that case.

## Verification

Compare the current Full files after rebuilding the installation. For Compact, omit `-full` from both filenames.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../site/gas-services/geometry/check_gas_services.py -- outputs/gas-services/WISTR-gas-services-full.blend outputs/sg-gallery-d096/WISTR-gallery-D096-full.blend
```

Both Compact and Full matched all 73 shared objects in scenes 10 and 11. The comparison checks geometry, transforms, materials, visibility, modifiers and scene membership. The [interface report](../../../../geometry/outputs/gas-services/checks.json) checks the three takeoffs against H-601 and the terminal faces against Sheet 6 assignments. All 12 measured offsets were below 0.002 mm.

The [installation report](../../../../geometry/outputs/gallery-pumps/checks.json) records the two north wall openings. Each has a 45 mm modeled radius and is centered 1.60 m above the floor. The builder checked the evaluated wall for a clear path along each pipe with solid wall 70 mm to the side. The interference check found no unintended contacts for either feed. All 28 service building objects and all 3,370 site objects matched the installation after accounting for the service openings.

Before D-106, a clean 27-stage build matched the original Compact and Full plant records with 37 scenes, 9,412 objects and 7,643 meshes. The pump, insulation, gallery and frame reports matched the previous installation byte for byte. The frame report flagged eight straight approaches at the end modules. See the later [angled approach](../../../../heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md#maintenance-access). These are geometry and interface checks only. Gas flow, pressure regulation and support adequacy require separate engineering analysis.
