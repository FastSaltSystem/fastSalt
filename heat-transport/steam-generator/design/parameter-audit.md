# Steam generator engineering parameters · D-096

[Subsystem register](../../../systems/README.md) · [Change impact](../../../systems/steam-generator-impact.md) · [Coolant parameters](../../../systems/coolant-parameters.md) · [Installed gallery][installed]

**The six 50-section generators have 10 m contact legs.** The [D-096 calculation](../calculations/installed-hydraulics/README.md) now includes the four cover openings per module, curved upper crossovers and integral lower elbows. The earlier pump, inventory and support worksheets retain the tee case.

This audit compares the [design record][decisions], [installed geometry][installed], shared inputs and calculation sources at [9c9ed25](https://github.com/FastSaltSystem/fastSalt/tree/9c9ed2559375477f639c35d36309fcbcdbf48619). It leaves the design and saved results unchanged. In this document **bank** means one complete steam generator. Dimensions are in millimetres unless shown otherwise.

**After consolidation.** Edit [parameters.toml](../parameters.toml) for the shared generator inputs. The [reader](../../../design/engineering/fast_salt_engineering/steam_generator.py) also uses the existing coolant and insulation records. The tables below document where values were repeated at the audited revision. The affected builders and calculations now consume shared inputs. Historical study cases and independent checks retain their own values.

## What needs attention first

| Question | Current evidence | Where the earlier assumption survives |
|---|---|---|
| Where is the upper pressure reference? | The curved crossover centerline is 14.126 m above the module datum, or **17.016 m above grade**. | The [D-103 profile][pressure] assumes 1 bar(g) at that axis. Confirm the actual liquid level. |
| How much salt is in one bank? | **78.039 m³** with 30 curved upper crossovers, 20 lower elbows and 40 cover openings. The plant holds 1,060.58 m³. D-102 gives TK-401 a 102.75 m³ surplus above the target. | The [D-092 inventory][invresults] and [support loads][loads] use 75.407 m³ per bank. |
| What resistance and inertance do the fittings contribute? | With full chamber flow the generator loses 109.65 kPa. Half flow follows a trip at 2.549 s. Confirm effective flow area and local coefficients. | The [pressure allocation][pressure] uses the installed losses. The original [pump duty][pump], [gallery circulation][gallery] and [coastdown][coast] scripts supply historical comparisons. |
| What load reaches the supports? | The [installed takeoff](../calculations/installed-mass/README.md) gives 1,034.4 t flooded and 2.00 t per hot upper assembly. | The [weight export][massgeo] and [earlier calculation][gallery] retain the [1,023.7 t reference][review]. |
| Does the frame leave room for an inspection tool? | The [D-108 check](../../steam-generator-gallery/geometry/docs/sg-gallery-d096.md#maintenance-access) clears all 80 positions per bank for a 160 mm tool body with a 2.5° tilt at the eight outer end ports. The minimum modeled gap is 25.1 mm at a floor shoe. | A vertical approach overlaps the end braces by 5 mm. The [earlier 35 mm clearance][access] used different bracing. The 180 mm downward plug stroke cleared at 30 mm increments. |

### Why apparently matching calculations can disagree with Blender

- **Elevation.** The [original crown][components] gives 13.580 + 0.189 + 0.072 + 0.165 = 14.006 m. The [upper cover][upper] adds 0.120 m. In the Full D-096 Blender scene, the sampled crossover has an outer top at 14.233 m and a 0.107 m outside radius. Its axis is therefore 14.126 m. The [installed bank][installation] sits at site Z = −6.210 m and grade is −9.100 m. The gas header axis is a different point at 14.493 m locally. Neither axis establishes the operating liquid level.
- **Volume versus flow length.** The old 1.5998 m volume equivalent includes two 104 mm blind pockets. The old 1.0298 m through path excludes the pockets and uses a different length convention. The studies also retain a 2.204 m lower flow path and assumed loss coefficients of 3 for the upper connection and 2 for the lower. D-096 uses wall-to-wall lengths of 0.888 m and 1.616 m respectively, with separate intersection integrals for the salt volumes.
- **Weight.** The [secondary comparison][secondarymass] gives about 9,128 kg per module for the welded water and steam assembly with its sheets, versus 9,006 kg previously. This is a component comparison. Adding 122 kg per module to the old bank total would omit the salt-side changes.

## Which record takes precedence?

1. Use the [normal coolant case][normal] and [gallery P&ID][pid] for operating targets and equipment identity. Use [insulation.toml][ins] for the insulation basis.
2. Use [D-094 through D-096][decisions] for the selected hardware and the [installed gallery][installed] for placement. The original decisions describe standalone modules at the time of selection. The gallery subsequently adopted them.
3. Preserve the [earlier installation snapshot][snapshot], [geometry review][review] and v0.1 review as dated evidence. The snapshot still counts 60 upper and 20 lower salt plugs per bank. Some dimensions carry forward unchanged.
4. Treat study alternatives, solver defaults, material properties and calculated results according to their stated cases. A repeated number is not always a second design input.

## Operating basis and tube field

| Parameter | Current value or role | Primary record and duplicate uses |
|---|---|---|
| Arrangement | Three circuits, two banks per circuit. A1/A2, B1/B2 and C1/C2 correspond to SG-101A/B, SG-102A/B and SG-103A/B. | [Coolant record][normal] and [P&ID][pid]. [Thermal sizing][thermal] divides circuit flow by two. |
| Heat and flow | 250 MW thermal target per bank, 1,500 MW thermal total. Plant flow 18,500 kg/s gives 3,083.33 kg/s per bank at equal split. | [Normal case][normal]. [Thermal sizing][thermal] repeats 250 MW as a literal. [Sizing worksheet][worksheet] repeats totals. Derive the split from circuit membership. |
| Temperatures | Salt 890 → 810 K. Water/steam 560 → 830 K in the sizing study. | [Shared salt temperatures][normal] feed the [thermal model][thermal]. Keep the computed salt outlet separate from the specified outlet. |
| Pressures | Crossover gas bias 1 bar gauge. Secondary basis 24 MPa absolute. The mechanical comparison uses 30 MPa gauge. | [P&ID][pid], [normal case][normal] and [manifold worksheet][twin]. Preserve the pressure references and distinct cases. |
| Repetition | 5 sections per module × 10 modules per bank = 50 sections. Six banks give 60 modules and 300 sections. | [Five-section builder][five], [bank][bank], [gallery][installation]. Counts also appear in [sizing][sizing], [inventory][inventory] and [gallery checks][gallery]. |
| Tube counts | Each section has 126 water/steam U-tubes, 144 individual salt legs and 64 air passages. Each module has 630 / 720 / 320. Each bank has **6,300 / 7,200 / 3,200**. | [Bundle assembly][components] and [thermal counts][thermal]. Each salt pass has 3,600 parallel legs. Use both passes for inventory. A water U-tube counts once. |
| Row counts | 8 salt rows × 9 legs per side per section, 9 water rows × 14 U-tubes, 32 air passages on each side. 400 salt rows per side per bank. | [Repeated geometry][repeat] and [thermal counts][thermal]. The [stock geometry][stock] and solver default still say 364 rows. |
| Contact length | 10.000 m per leg, local Z 2.372 to 12.372 m. The lower end is 5.262 m above grade. | [Initial bend geometry][top] and [bundle assembly][components] extend the 7 m source by 3 m. [Inventory][inventory] and [coastdown][coast] repeat the extension and 490.864 mm² formed internal area. |
| Tube shapes | Round water tubes and round salt ends 24 OD / 20 ID. Oval transition 31 × 15 outside, 27 × 11 inside. Dimpled salt and air profile uses 0.835 inner scale. | [Tube profile][detail], [transitions][cs], [upper bends][top]. [Thermal sizing][thermal] repeats the 24.6 pitch, 12.23 saddle radius, 12.03 half-width and 2.9 / 1.55 blends. Keep area and perimeter derived from the profile. |
| Drilling and spacing | Sheet pitches 42 across and 49.2 along, holes 24.7. Section pitch 442.8 = 9 × 49.2. Module pitch 2,360. | [Repeated fields][repeat], [stock][stock], [five-section assembly][five], [row layout][row] and [snapshot][snapshot]. |
| Length conventions | 2.214 m active per module, 22.140 m summed active per bank, 23.300 m stepped header run, 23.600 m enclosure run. A 2,334 mm flange leaves 26 mm between modules. | [Bank assembly][bank], [cover][upper] and [gallery][installation]. Keep pitch, active length, header length and outer envelope distinct. |

### Repeated fluid properties

[The thermal solver][thermal] and [natural circulation][prop] each define salt specific heat as `1437.88 − 0.5 T` J/(kg·K) and dynamic viscosity as `0.00070645 exp(1204.1/T)` Pa·s, with T in K. [Gallery reporting][gallerycp] repeats the specific heat coefficients. Density already has a [shared definition][density], but [support loads][loads] and [thread engagement][threads] still repeat 2,112.68 and 0.5635. Share the relation while retaining each study’s own temperature.

The [counterflow study][counter] estimates 9.61 m at an assumed contact conductance of 3,700 W/(m²·K) and 11.30 m at 2,000 W/(m²·K). Those are sensitivity results. The installed leg is 10 m. The [older interface description][legacy] of three generators with 4,902 tubes and 11.92 m legs belongs to a different layout.

## Salt manifolds and gas collection

| Item | D-096 geometry | Where it repeats or differs |
|---|---|---|
| Main, branch and bank headers | 1,425 main bore, 1,000 gallery branch. Bank bores step through 1,000 / 900 / 800 / 650 / 450, two drops per diameter, 400 long reducers. Local header axes at ±1.650 m, Z 2.110 m. | [Shared mains and branch][normal]. [Header builder][headers] stores **radii in metres**. [Inventory][inventory], [pump][pump], [coastdown][coast], [support loads][loads] and [circulation][gallery] each repeat the diameter series. |
| Shells and sheets | Two upper and two lower half shells per module. Upper 362 ID × 8 wall, lower 358 ID × 10 wall, both 378 OD. Salt sheets 30 thick. | [Assembly][components], [upper][upper] and [lower][lower] builders. [Gallery calculation][gallery] uses the two bores, [loads][loads] uses radii. Distinguish the 30 mm sheets from the cover flanges. |
| Salt closures | Per cover, 478 × 2,334 flange, 60 thick, 55 rim, 64 M18 fasteners, 36 nominal engagement in 43 blind depth. Upper retained studs, lower removable bolts. Spring-energized C-ring 3/16 inch (4.7625 mm), groove 6.35 × 3.91. | [Cover study][coverstudy], [engagement][threads], [upper][upper] and [lower][lower]. Share the seal and pattern dimensions. Keep the two fastening arrangements distinct. |
| Upper crossover | 3 per module at −885.6 / 0 / +885.6 along its length. **30 per bank, 180 plant-wide.** Bore 200, OD 214, bend radius 165, span 539.8. | [Five-section cut][five] and [curved connections][upper]. The pitch resets each module. The 25-station blank and [earlier natural circulation case][oldnatural] do not define installed spacing. |
| Lower connections | 2 integral elbows per module. 325 ID, 355 OD, bend radius 205. Shell face 1,250 from center, sheet plane 1,130, axis Z 247. Header flange 490 OD × 42 with 16 bolts. | [Lower builder][lower] and [bank header][headers]. [Inventory][inventory] and [support loads][loads] still use the former 500 horizontal allowance. Distinguish the header flange from the 64-bolt cover. |
| Gas removal | One 25 OD / 19 ID tap per crossover. Common line 50 OD / 42 ID, offset 665 toward negative gallery Y. Nine jumpers per bank. Six receiver branches to H-401. | [Upper cover][upper], [bank][bank], [services][services], [gallery][installation] and [P&ID][pid]. Use the current side header position for routing and penetrations. |

## Water and steam, supports and enclosure

| Item | D-096 geometry | Where it repeats or differs |
|---|---|---|
| Welded manifolds | Two feedwater and two steam half shells per module, each 305 clear bore with solid ends. Water sheet 214.4, wall 44.4. Steam sheet 284.6, wall 73.7. | [Manifold study][twin], [tube layout][detail], [repeated fields][repeat], [secondary builder][accessbuild] and [weight comparison][compare]. Shell ODs 393.8 and 452.4 follow from bore and wall. |
| Service and inspection | Transverse distances 335 / 815 from center. Service ID/OD 65/90 water, 75/116 steam. Original plugged tee at −221.4 inner or +221.4 outer. Two extra downward bores per manifold at ±615, diameter 63 water or 73 steam. | [Five-section assembly][five], [reinforcement][reinforce] and [access builder][accessbuild]. Each manifold serves 315 tube mouths. Plant total 240 manifolds with 240 original tee plugs and 480 additional plugs. |
| Bundle support | One 193 × 414.6 × 8 box per section, height 12,889. Seven bands at 2,872 through 11,872 on 1,500 pitch. | [Bundle geometry][components] and [bundle check][bundle]. Review the assumed upper load with the new covers. |
| Gallery support | 500 deep beams, 26 flanges, 20 center web and 16 side webs. 210 square posts with 16 wall in the study. Six stations at ±11.40, ±7.08 and ±2.36 m. | [Frame][frame], [support study][loads] and [installation snapshot][snapshot]. Outside dimensions alone do not verify wall thickness or current loads. |
| Placement | Site X −38.8692 m, Y +16, +9.6, +3.2, −3.2, −9.6 and −16 m. Deck Z −7.0 m. | [Coolant headers][coolheaders], [gallery][installation] and [snapshot][snapshot]. Derive positions from bank count, center and 6.4 m pitch. |
| Air path | Slots 0.7409 and 0.7702 m wide × 23.4 m long. Duct clear square 2.13 m, stack flue clear square 2.03 m. Lip 45 m above grade. Three 185 kW fans. | [Air geometry][air], [frame][frame] and [gallery study][gallery]. The two square dimensions apply to different components. The revised study removes the earlier under-manifold dampers. |
| Insulation | 400 mineral wool on sides. Ends 450 wool plus 6 total skins. Enclosed length 23.600 + 2 × 0.456 = 24.512 m. | [Insulation record][ins] feeds the [gallery calculation][gallery]. [Frame][frame] and [installed end panels][installation] independently encode the dimensions. |
| Turbine interface | Cross-header axes (site X, Z) in metres are (−54.542, 2.650) steam and (−56.032, −5.450) feedwater. | [Turbine interface][turbine] already defines the shared endpoints. The [change tracker][tracking] now covers both buildings. |

## Consolidation and remaining work

The shared record supplies the tube field, generator assembly, gallery and thermal assumptions. The [tracker](../../../systems/tracking.md#steam-generator-inputs) follows individual numeric inputs, including the mass review after an inspection-port edit. The turbine interface reaches both buildings.

The gallery rebuild matched all 39 compared D-096 collections. The saved inventory and pressure data reproduced with updated source hashes. The older tee case remains in `[reference]`. Agreement with the saved case establishes reproducibility only.

**Next review.** Confirm chamber participation and local losses, and verify the pressure reference for D-103. Confirm brace sections and load paths against the revised gravity case. Confirm handling and reach inside the manifold when the inspection tool is selected.

For a repeat check, compare the bank and gallery `checks.json` files after the [standalone rebuild][rebuild]. In `frame-checks.json`, compare the straight approach with `maintenance_access`, which includes the floor shoes. In the Full scene, measure the top of `Crossover 13.001` in module coordinates and subtract half the OD. Compare the result with the [saved pressure elevations][presresults] using the same grade datum.

The [current impact report][impact] lists review steps. Passing the register checks confirms consistency of the tracked records only. The original audit preceded the rebuild and calculation comparisons above.

[installed]: ../../steam-generator-gallery/geometry/docs/sg-gallery-d096.md
[decisions]: ../../../decisions/index.md
[pressure]: ../../coolant-circuit/calculations/coolant_pressure_profile.py
[inventory]: ../../coolant-storage/calculations/coolant_inventory.py
[loads]: ../../steam-generator-gallery/calculations/modular-generator/sg-open-plenum/study.py
[pump]: ../../coolant-pump/calculations/modular-pump/study.py
[gallery]: ../../steam-generator-gallery/calculations/modular-generator/gallery_check.py
[coast]: ../../coolant-pump/calculations/modular-pump/coastdown.py
[massgeo]: ../../steam-generator-gallery/calculations/modular-generator/sg-open-plenum/geometry.json
[access]: ../calculations/secondary-access/access-checks.json
[components]: ../geometry/sg_components.py
[upper]: ../geometry/build_sg_removable.py
[installation]: ../../steam-generator-gallery/geometry/build_sg_gallery_standalone.py
[secondarymass]: ../calculations/secondary-access/skirtless-mass/results.json
[normal]: ../../coolant-circuit/parameters.toml
[pid]: ../../../design/pids/coolant-system/coolant-gallery.toml
[ins]: ../../../design/engineering/insulation.toml
[snapshot]: ../../steam-generator-gallery/calculations/modular-generator/installed-geometry.json
[review]: ../../../calculations/geometry-reconciliation.md#steam-generator-gallery
[thermal]: ../calculations/counterflow/counterflow-sizing/thermal.py
[worksheet]: ../calculations/counterflow/Counterflow%20sizing%20-%20Hurmet.md
[twin]: ../calculations/Twin%20semicircular%20manifolds%20-%20Hurmet.md
[five]: ../geometry/build_sg_five.py
[bank]: ../geometry/build_sg_bank.py
[sizing]: ../calculations/counterflow/counterflow-sizing/study.py
[repeat]: ../geometry/build_sg_repeat.py
[stock]: ../geometry/sg_dimensions.py
[top]: ../geometry/build_sg_top.py
[detail]: ../geometry/build_sg_detail.py
[cs]: ../geometry/build_sg_cs.py
[row]: ../geometry/sg_row.py
[counter]: ../calculations/counterflow/README.md
[legacy]: ../../../design/interfaces.md
[headers]: ../geometry/sg_headers.py
[lower]: ../geometry/build_sg_lower_covers.py
[coverstudy]: ../calculations/modular-generator/upper-covers/geometry.json
[threads]: ../calculations/modular-generator/upper-covers/engagement.py
[oldnatural]: ../calculations/counterflow/counterflow-natural/circulation.py
[services]: ../../steam-generator-gallery/geometry/sg_gallery_services.py
[accessbuild]: ../geometry/build_sg_secondary_access.py
[compare]: ../calculations/secondary-access/skirtless-mass/compare.py
[reinforce]: ../calculations/modular-generator/sg-five-reinforcement/estimate.py
[bundle]: ../../steam-generator-gallery/calculations/modular-generator/bundle_check.py
[frame]: ../../steam-generator-gallery/geometry/sg_gallery_frame.py
[coolheaders]: ../../coolant-circuit/geometry/coolant_headers.py
[air]: ../../steam-generator-gallery/geometry/sg_gallery_air.py
[turbine]: ../../../power-plant/geometry/turbine_interface.py
[tracking]: ../../../systems/tracking.md
[impact]: ../../../systems/steam-generator-impact.md
[prop]: ../calculations/counterflow/counterflow-natural/circulation.py
[gallerycp]: ../../steam-generator-gallery/calculations/modular-generator/gallery_check.py
[density]: ../../coolant-circuit/parameters.toml
[invresults]: ../../coolant-storage/calculations/coolant-inventory-results.json
[presresults]: ../../coolant-circuit/calculations/coolant-pressure-results.json
[rebuild]: ../../../geometry/docs/plant-rebuild.md
