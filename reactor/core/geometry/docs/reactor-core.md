# Reactor core

[Open the Compact model](../../../../geometry/outputs/reactor-core/WISTR-reactor-core.blend) · [Full model](../../../../geometry/outputs/reactor-core/WISTR-reactor-core-full.blend) · [Geometry checks](../../../../geometry/outputs/reactor-core/checks.json)

The six seated sectors build from local Python sources in plant coordinates. The [historical reactor study](reactor-study.md) retains the old 257-hole presentation pattern for lifting and extraction comparisons. The installed D-096 plant shows only the tubing support frames from this assembly.

## Views

| Scene | What to look for |
| --- | --- |
| [01 · Six fuel sectors](../../../../geometry/outputs/reactor-core/sectors.png) | Fuel tank envelopes, upper lifting attachments, service tubes and frames with the reflectors hidden |
| [02 · Core and reflectors](../../../../geometry/outputs/reactor-core/assembled.png) | Complete seated assembly with the stationary supports below |
| [03 · Sector 1 with reflectors](../../../../geometry/outputs/reactor-core/sector.png) | Radial edge of one sector and the service passages |
| [04 · Sector 1 tank and tubing](../../../../geometry/outputs/reactor-core/tank.png) | Sector walls, partitions, coolant tubes, services and frame |
| [05 · Coolant passages](../../../../geometry/outputs/reactor-core/plan.png) | Six tube banks, two-color absorber tanks, dividers and central channel |
| [06 · Sector 1 service tubes and frame](../../../../geometry/outputs/reactor-core/tubes.png) | Three tube pairs and the frame leading to the plug |
| [07 · Installed tubing supports](../../../../geometry/outputs/reactor-core/frames.png) | The six frame collections imported by the site |
| [08 · Sector plan](../../../../geometry/outputs/reactor-core/regions.png) | Six regions separated by five thin sheets |
| [09 · Tube detail](../../../../geometry/outputs/reactor-core/detail.png) | Tube walls and one divider |
| [10 · Absorber interface](../../../../geometry/outputs/reactor-core/interface.png) | 61.15 mm tank and 3 mm clearance to each adjacent sector |
| [11 · Outer rows](../../../../geometry/outputs/reactor-core/edge.png) | Red shows the two original positions and green shows their replacements |
| [12 · Hardware intersections](../../../../geometry/outputs/reactor-core/conflicts.png) | Sector 1 service tubes in coral, lifting attachments in yellow and remaining frame hits in violet |
| [13 · Absorber divider](../../../../geometry/outputs/reactor-core/divider.png) | Gold shows the 1 mm divider between the teal primary and blue secondary chambers |
| [14 · Inner tank ends](../../../../geometry/outputs/reactor-core/inner-ends.png) | Six tank ends at 60 mm radius around the 82.2 mm channel |
| [15 · Absorber tanks](../../../../geometry/outputs/reactor-core/absorbers.png) | All six tanks and their two reflector pieces per tank |

## Sources and geometry

[W11](../../../../publications/index.md#w11) Table 1 specifies a 3.8 m active diameter and 3.4 m active height. Each 60° tank has 3 mm walls and 1 mm partitions. The 82.2 mm across-flats central channel is shown as a reference volume. A 57.15 mm internal absorber width, two 2 mm walls and two 3 mm gaps give 67.15 mm between adjacent fuel sectors. The straight side approximation omits corrugations and the eleven spacer grids.

The [layout](../coolant_lattice.py) uses 16 mm OD tubes on 22 mm triangular pitch. The [loss study](../../calculations/core-coolant-loss-check.md) supplies 24,576 passages and a 14 mm bore. A tube continues through the 300 mm bottom and 250 mm top reflector layers. The bores have 16 straight facets for display. Use nominal circles for calculations. [INC-013](../../../../systems/inconsistencies.md#inc-013) remains open.

[W10](../../../../publications/index.md#w10) Figure 81 on printed page 96 gives 82 rows totaling 4,096 markers in the complete sector. Read each horizontal row from the slanted side toward the circular edge, starting with the bottom row. Use the marker counts, since the two plot axes have different scales. The divider stations are approximate, placed halfway between adjacent diagonal rows. The manuscript and report do not give a drilling schedule.

## Interfaces

Scenes 05, 10, 13 and 14 show sections of the [absorber tank](../../../absorber/geometry/docs/absorber-system.md). The divider is centered at about 880 mm radius from Figure 81. The 57.15 mm inside width and two 2 mm walls leave a 3 mm gap on each side in the 67.15 mm slot. The chamber overlay runs from the 60 mm inner face to the 1,900 mm outer face and includes both 2 mm end walls. Scenes 02 and 15 use the [same hollow bodies and reflector pieces](../../../absorber/geometry/absorber_bottom_feed.py) as the absorber builder. The site imports those parts only from the absorber assembly. The nominal clearances are 7.04 mm between adjacent inner corners and 18.9 mm to the channel flats. These checks exclude fabrication tolerances and thermal displacement. The absorber assembly shows the full length and fittings. See [INC-025](../../../../systems/inconsistencies.md#inc-025) for outstanding interfaces.

The model uses a 45 mm first-row center offset measured from each absorber midplane. This is an assumed origin for the 22 mm lattice. Counting rows and columns from one, row 2 column 83 and row 9 column 79 extend roughly 5.0 and 3.3 mm into the 3 mm outer wall or beyond. The working model moves just those two positions to available lattice sites in R6. The other 4,094 positions are unchanged in each sector. The red comparison markers in Scene 11 are separate from the tube geometry.

| Figure 81 row, column | Working row, column |
| --- | --- |
| 2, 83 | 34, 61 |
| 9, 79 | 41, 55 |

The 45 mm origin and the divider locations are modeling assumptions. The revised tubes clear the modeled outer wall by at least 0.31 mm, the straight walls by 0.42 mm and the dividers by 1.02 mm. These are geometric gaps in the drawing. The plotted markers establish row populations. Manufacturing coordinates remain unconfirmed.

In Sector 1 the static mesh check found 536 distinct coolant tubes touching or crossing existing hardware. It flagged 284 for service tubes, 250 for sector pickups, 58 for top reflector pickups and 29 for the frame. These groups overlap. Scene 12 gives precedence to services, then lifting attachments, then the frame. The [report](../../../../geometry/outputs/reactor-core/checks.json) lists zero-based indices in the original row order. Surface intersections can include contact at a tube end. The count is not a count of blocked bores. Only Sector 1 hardware is screened. The comparison markers and channel reference stay out of the assembled view.

## Assembly boundary

The [builder](../build_reactor_core.py) uses the same sector, pickup and tubing routines as the reactor study. Each sector contains one tank envelope, four reflector and separator pieces, six service tubes, 16 pickup parts and six tubing support parts. Thirty stationary parts complete the original 228 objects. The new tube bank and wall meshes are shared by six rotated instances. The solid envelope and open tank interior are alternate views. The [interface](../core_interface.py) names each collection. The [caps and plugs](../../../vessel/sector-caps/geometry/docs/sector-caps.md) and [absorber system](../../../absorber/geometry/docs/absorber-system.md) remain separate. Linkages, locks, removal tools and motion are in the reactor study.

The [site](../../../../site/reactor-building/geometry/docs/reactor-site.md) takes only the six support collections from the Full core model. They replace the copies previously supplied by the caps model. The historical object names retain the sector plug prefix. The cap review still shows the frames for context. No duplicate enters the plant.

## Rebuild

Run from `geometry/` with Blender 5.2. No sibling repository, checkpoint, vessel model or previous output is required. The first command builds the models and report. The second also renders the review views.

```sh
python3 scripts/rebuild_plant.py reactor-core --run
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../reactor/core/geometry/build_reactor_core.py
```

After a local core edit, `python3 scripts/rebuild_plant.py plant --from reactor-core --run` rebuilds the six affected stages using the existing upstream products. Changes to shared dimensions may also require regeneration of the caps, vessel and other assemblies. Use a complete [plant rebuild](../../../../geometry/docs/plant-rebuild.md) for shared edits.

## Verification

The [comparison](../check_reactor_core.py) requires a preserved Full D-096 installation and the working reactor study. These are comparison inputs only.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../reactor/core/geometry/check_reactor_core.py -- \
  outputs/reactor-core/WISTR-reactor-core.blend outputs/reactor-core/WISTR-reactor-core-full.blend \
  --plant outputs/sg-gallery-d096/WISTR-gallery-D096-full.blend \
  --study outputs/reactor-study/wistr-reactor-study.blend
```

The comparison seats the historical study and checks all 210 retained parts by source ID. It checks the 18 replacement layers separately, along with the saved tube ring dimensions, centers, length, sector rotations, 36 installed frame parts and 36 plug weld axes. The builder checks that the three sector layers have open axes and records intersections separately in the geometry report. These are static geometry checks.
