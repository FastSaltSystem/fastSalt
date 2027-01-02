# Project status and next work

**[Outstanding inconsistencies](systems/inconsistencies.md)** · [D-101 policy](decisions/index.md#d-101--resolving-design-inconsistencies)

[D-108](decisions/index.md#d-108--inspection-access-at-the-end-modules) retains the gallery frame. The [control room location](systems/inconsistencies.md#inc-008) is deferred. See the [remaining support checks](systems/inconsistencies.md#inc-003). The register separates corrections, owner decisions and evidence gaps. Keep the [v0.1 review log](collaboration/review-log-v0.1.md) for external comments.

[D-105](decisions/index.md#d-105--fuel-storage-elevation-and-sector-removal) retains the current fuel maintenance tanks and specifies temporary fuel-line plugs during sector tank removal. [Shutdown margin and sector isolation](systems/inconsistencies.md#inc-024) remain to be verified.

## WISTR core layout

[The standalone core](reactor/core/README.md) uses the 22 mm triangular lattice with 24,576 tubes. The existing hardware has [fit conflicts](systems/inconsistencies.md#inc-025). [D-117](decisions/index.md#d-117--wistr-core-tube-layout) records the scope. The v0.2 snapshot is unchanged.

[D-118](decisions/index.md#d-118--absorber-tank-width) brings all six installed absorber tanks to 61.15 mm overall width. [Core scenes 05 and 10](reactor/core/README.md) show the nominal 3 mm gaps.

[D-119](decisions/index.md#d-119--single-absorber-tank-divider) adds one vertical divider per tank and moves the inner pair of connections into the primary chamber. Open [absorber scene 05](reactor/absorber/README.md) or [core scene 13](reactor/core/README.md).

[D-121](decisions/index.md#d-121--absorber-tanks-and-reflectors) retains the 60 mm inner radius and ends the six absorber tanks at the active core boundary. [Core scene 15](reactor/core/README.md) shows the attached top and radial reflector pieces. The [capacity comparison](reactor/absorber/calculations/README.md#chamber-volume-comparison) gives 158.66 L primary and 197.48 L secondary. [INC-026](systems/inconsistencies.md#inc-026) is closed for geometry. The core and absorber exports are current. The full plant export predates this change.

## Outside review v0.2 - 2 January 2027

The [v0.2 baseline](results/2027-01-02/README.md) records D-096 through D-116 at [f33748a](https://github.com/FastSaltSystem/fastSalt/tree/f33748aec6243348502a38a0b1cbc04aa165d8b7). The [release](https://github.com/FastSaltSystem/fastSalt/releases/tag/v0.2) provides the offline review and the Compact models separately. The [review log](collaboration/review-log-v0.2.md) tracks responses to the 14 verification items and the open control room decision.

## Subsystem register and D-096 rebuild

All 16 subsystem records now have working folders. [Buildings and services](site/README.md) owns the remaining site builders. [Fuel conversion and recycling](fuel-cycle/README.md) share the service buildings view. The [migration checks](site/verification/README.md) cover the four site models, both D-096 builds and all FirstLook scenes.

The [Power Plant](power-plant/README.md) now owns the cycle studies, steam and feedwater piping, turbine layout and gallery connections. The [migration checks](power-plant/verification/README.md) cover the six views, both gallery connections and the complete D-096 build. The October pipe study still represents three branches. Use the gallery model for the installed six-generator routing.

The five [Reactor subsystems](reactor/README.md) now own their working files. [Sector caps](reactor/vessel/sector-caps/README.md) and [insulated covers](reactor/vessel/insulated-covers/README.md) have separate views under the vessel. See [D-114](decisions/index.md#d-114--reactor-subsystem-ownership).

All five [Heat transport subsystems](heat-transport/README.md) own their working files. The [circuit](heat-transport/coolant-circuit/verification/README.md) and [storage](heat-transport/coolant-storage/verification/README.md) checks compare their standalone models with the installed plant. The [Compact build](geometry/docs/plant-rebuild.md#first-look) creates 18 local `FirstLook.blend` files. See the [subsystem register](systems/README.md).

The [D-096 salt balance](heat-transport/steam-generator/calculations/installed-hydraulics/README.md) uses [the shared dimensions](heat-transport/steam-generator/parameters.toml) for the removable covers and curved elbows. The [D-102 tank](decisions/index.md#d-102--tk-401-storage-diameter) measures **12 m × 16 m** and provides 1,337.47 m³ of working capacity, leaving **102.75 m³** beyond the target including the 10% allowance. It fits the existing silo. [V-402 access](systems/inconsistencies.md#inc-023) remains to be checked. The [D-103 pump schedule](decisions/index.md#d-103--nominal-coolant-pump-power) uses **3.05 MW electrical** across three pumps. [INC-002](systems/inconsistencies.md#inc-002) tracks the liquid level, local losses and effective flow area. The [D-096 mass comparison](heat-transport/steam-generator/calculations/installed-mass/README.md) gives 844.3 t dry and 1,034.4 t flooded per generator, up 1.05% flooded. Brace sections and actual post engagement remain open.

The [register](systems/README.md) maps the engineering sources and model build stages in this repository. Follow the [steam generator](systems/README.md#steam-generator) and [gallery](systems/README.md#steam-generator-gallery) entries together for D-096. The independent ten-module bank matches D-096 in both installation views. The register covers 29 current plant stages and 49 earlier stages in [geometry](geometry/README.md). A [clean rebuild](geometry/docs/consolidation.md) reproduced the Compact and Full D-096 geometry records. The `gallery-d096` target builds all six generators independently in ten stages. Its 39 gallery collections agree with D-096 within 0.008 mm. The `install-gallery` stage connects the result to the site. The [inclined inspection check](heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md#maintenance-access) clears all 80 positions per bank with the original end supports and floor shoes.

The [change tracker](systems/tracking.md) reads engineering and geometry changes in the same Git checkout. The [tube dimensions example](systems/steam-generator-impact.md) follows 14 build stages and separates input checks, recalculations and reviews. The [pump](systems/pump-impact.md) and [circulation](systems/circulation-impact.md) examples trace changes through the pump studies, seal gas, pressure results and P&ID. The [parameter register](systems/coolant-parameters.md) lists the consolidated pump and circulation inputs in [coolant circuit parameters](heat-transport/coolant-circuit/parameters.toml) and the saved results used to check them. The tracker compares selected values and source hashes. Run `python3 systems/register.py --local` to refresh the browser report.

The tracker distinguishes [shaft](systems/shaft-impact.md), [main bore](systems/bore-impact.md) and [TK-401](systems/storage-impact.md) edits. It follows reactor dimensions and core channel data into the inventory and checks TK-401 against the saved balance and optional local Blender layout. The checks distinguish the D-092 tee reference from the D-096 installed inventory used for the section drawing. All 111 installed storage objects matched the standalone model in Compact and Full.

The [reactor core](systems/README.md#reactor-core) builds independently from Python. All 228 meshes matched the historical reactor study. D-096 includes only the six tubing support frames from this assembly. All 36 frame parts matched, and the 36 service tube ends aligned with the plug axes within 0.002 mm in plan.

[Vessel cooling](systems/README.md#vessel-cooling) supplies the fins and baffles. The site generates its remaining 19 shared parts directly. [Gas Services](systems/README.md#gas-services) builds independently from Python and the coolant P&ID. The [installed branches](site/gas-services/geometry/docs/gas-services.md#verification) now include N-601 to gas treatment, N-602 to fuel recycling and N-603 to coolant preparation. All 73 shared objects match the Compact and Full installations. The control room location remains open.

The [insulation covers and lifting hardware](systems/README.md#reactor-vessel) build independently with the fixed exhaust jacket. All 375 installed objects matched D-096, and the 29 lifting-head objects matched the earlier pickup study. The installed covers cleared the surrounding equipment at all 29 sampled lift heights. Rebuilding the six affected stages reproduced both plant geometry records.

The [vessel and well](systems/README.md#reactor-vessel) now build in one stage without attached equipment. All 61 fixed structural objects matched D-096. The site checks the baffle crossings and bracket clearances against the installed equipment. Both plant geometry records matched after rebuilding the six affected stages.

The [reactor building](systems/README.md#reactor-building) includes the [circular crane](site/reactor-building/structure/geometry/docs/reactor-building.md#circular-crane). Scene 20 shows it above the vessel and pumps. The [equipment doorway and laydown jambs](site/reactor-building/structure/geometry/docs/reactor-building.md#equipment-entrance-and-laydown-jambs) now match in the exterior and open views. All 544 building objects and 3,385 assembled site objects match the Compact and Full installations. [INC-012](systems/inconsistencies.md#inc-012) remains open for support and lift checks. The [service buildings](systems/README.md#site) still exclude the earlier control annex.

The [clean rebuild](systems/README.md#plant) at `eafa77a` completed all 58 stages from empty outputs, resuming after fixes. The TK-401 tank-bay stage took 23 seconds. Compact and Full retained the same 37 scenes and both installation reports matched.

The [coolant preparation and storage](systems/README.md#coolant-storage) revision builds TK-401, the silo and the attached room in one stage. Run `python3 scripts/rebuild_plant.py coolant-storage --run` from `geometry/` in fastSalt. Six former gallery stages remain available for historical comparisons. D-102 changes the tank geometry relative to the original D-096 checkpoint.

The [turbine plant](systems/README.md#power-plant) builds in one stage with `turbine-d096`. All 863 objects and both gallery connections matched D-096. The five affected stages reproduced the Compact and Full plant geometry fingerprints.

The [coolant circulation system](systems/README.md#coolant) builds from empty outputs in two stages with `circulation`. All 99 assembly objects and 725 shared pump parts matched the D-096 clean build. All 42 interface checks passed. Rebuilding the five affected stages reproduced both plant geometry fingerprints.

## Engineering calculations and reports — 1 January 2027

[D-097](decisions/index.md#d-097--engineering-calculations-and-reports) adopts Julia with Unitful and Quarto for new engineering studies. The [pump power example](heat-transport/coolant-pump/calculations/modular-pump/julia-trial/README.md) shows how an optional Pluto notebook shares the calculation with the report. The original D-091 comparison and v0.1 review remain available.

## Preferred steam generator module — 31 December 2026

D-096 retains [welded water and steam manifolds](decisions/index.md#d-096--welded-water-and-steam-manifolds) with two additional inspection ports each. The [comparison studies](heat-transport/steam-generator/calculations/secondary-access/README.md) give 9.13 t per module for this hardware including sheets, versus 56.84 t with removable hemispheres. Tool reach and pressure details remain open.

D-095 selects [removable lower salt manifold covers](decisions/index.md#d-095--removable-lower-salt-manifold-covers) with integral elbows and 64 removable M18 bolts per cover. The [saved model and assembly movie](https://github.com/FastSaltSystem/fastSaltModels/tree/90db52498aded8e79af6af9212cc1f122d20e68b/baselines/sg-lower-covers-2026-12-31) show how the covers clear the fixed supports.

D-094 selects [paired removable upper salt covers](heat-transport/steam-generator/calculations/modular-generator/upper-covers/README.md) with retained M18 studs for the five-section module. The long-term tapped joint check remains open. The [installed D-096 gallery](heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md) now includes the covers. The v0.1 package preserves D-093.

## Outside review v0.1 — 30 December 2026

[One-page overview](results/2026-12-30/WISTR-review.pdf) · [Review guide](results/2026-12-30/README.md) · [Offline package](results/WISTR-review-v0.1.zip) · [Review log](collaboration/review-log-v0.1.md) · [Next work](#next-work-in-order)

The package follows the D-093 geometry, with six model views, 16 drawing sheets and 71 worksheet previews. [Fuel maintenance D-working](results/2026-12-30/fuel-revision.md) updates the tank cooling notes. The source patch accompanies the drawing.

## Insulation fit — D-093

[End panels](calculations/geometry-reconciliation.md#generator-end-insulation) now accommodate 450 mm of wool. The [six covers](calculations/geometry-reconciliation.md#removable-vessel-covers) clear 500 mm of calcium silicate at the service channels. [D-104](decisions/index.md#d-104--steam-generator-insulation-thickness) retains 400 mm on the generator sides and shoulders. Pickup loads and local thermal bridges remain open.

## Geometry reconciliation — 30 December 2026

[December comparison](calculations/geometry-reconciliation.md) · D-092. The earlier tee case left 11.6 m³ after the hot charge and allowance. The D-096 calculation above replaces that inventory estimate. The six-bank natural draft estimate is 20.57 MW. Each curved maintenance tank has 3.859 m³ net for 3.087 m³ assigned. The stored level exceeds the earlier elevation objective.

## Modular steam generator studies — 30 December 2026

[Three historical studies](heat-transport/steam-generator/calculations/modular-generator/README.md) preserve the shipping comparison, side-opening reinforcement and open-plenum supports. They document earlier layouts. The updated gravity check includes the solid ends and inspection tees. Shipping fixtures, tee reinforcement and bracing connections remain open.

## Coolant pump studies — 30 December 2026

The [normal pressure profile](heat-transport/coolant-circuit/calculations/coolant-pressure-check.md) and [coolant P&ID I-working](design/pids/coolant-system/README.md#normal-pump-duty) use 209.5 kPa mean pump rise and 3.05 MW total electrical input under D-103. At the assumed 1 bar(g) crossover reference, suction and discharge average 2.28 and 4.23 bar(g). Review branch flow sharing and adverse bearing cooling.

The [pump coastdown study](heat-transport/coolant-pump/calculations/modular-pump/README.md#pump-coastdown-after-loss-of-power) estimates 0.90 s to half mean shaft speed and 2.51 s to half total flow after simultaneous loss of drive torque. Motor inertia and pump curves remain provisional.

## Coolant pump seal gas — 30 December 2026

[Revision G-working](design/pids/coolant-system/README.md#coolant-pump-seal-gas) shows three mechanical differential-pressure regulators on Sheet 6 and their control function on Sheet 7. G-404 and G-403 use separate B-404 inlets. Setpoints, reference hardware and pump start/stop analysis remain open.

## Coolant storage for the six-generator gallery

The earlier [D-092 inventory check](heat-transport/coolant-storage/calculations/coolant-inventory-check.md) gave 1,044.8 m³ and 1,216.3 m³ required working capacity. The former 11.5 m × 16 m TK-401 provided 1,227.9 m³ before D-102. The widened silo retains its original roof elevation.

## Counterflow steam generator studies — 29 December 2026

[Eight studies and five Hurmet worksheets](heat-transport/steam-generator/calculations/counterflow/README.md) record the earlier 7 m structural trials, 50-section sizing, bottom air entry, circulation, exhaust options and enclosure heat loss. The 400 mm panel lies close to the 60 °C comparison target. Check the 10 m supports, contact conductance and widened gallery routes before applying the estimates to the complete installation.

## Six-generator coolant P&ID — 28 December 2026

[Revision E-working](design/pids/coolant-system/README.md#six-steam-generators-in-three-circuits) maps the three pairs to the [gallery pump study](heat-transport/steam-generator-gallery/calculations/gallery-reflow.md). D-091 updates the normal gauge pressures. Per-branch flow distribution remains open.

## Vessel-mounted tank air connections — 27 December 2026

[Sheet 2](reactor/fuel-maintenance/design/pid/README.md) and the [well model](reactor/vessel-cooling/geometry/docs/storage-well.md#tank-cooling-in-the-curved-layout) omit the former separate tank air ducts. Cooling passages, airflow control and freeze protection remain open under [D-085](decisions/index.md#d-085--vessel-mounted-tank-air-connections).

## Fuel maintenance operating modes — 26 December 2026

[Fuel maintenance Sheets 3 and 4](reactor/fuel-maintenance/design/pid/README.md#operating-modes-and-protection-review) separate four gas selector positions from six system modes. Maintain Operation requires empty maintenance tanks. Add Fuel is the only mode for routine additions. Sheet 4 proposes a combined US/LT transfer completion indication for Fill Core, Empty Core and Add Fuel. Each compartment’s level transmitter provides a proposed Indicated empty status. The threshold, low-level accuracy, allowable residual inventory and transfer acceptance criteria remain open. Sheets 1 and 4 show one proposed ultrasonic sensor per transfer-line high point with flow and liquid presence indications. In Maintain Storage, only the core and storage gas spaces share the equalization connection. The proposal assumes that core gas reaches the high point through the fuel transfer line. Sheets 3 and 4 describe the proposed anti-siphon function. Sheet 4 pairs ultrasonic flow direction and the corresponding compartment level trend to indicate possible backflow during Maintain Storage. Backflow protection remains unverified. Sheet 4 covers [potential emergency use of Empty Core](reactor/fuel-maintenance/design/pid/emergency-removal-review.md) as a review topic. See [D-084](decisions/index.md#d-084--fuel-maintenance-operating-modes).

## Coolant gas return — 26 December 2026

[Coolant P&ID Sheet 3](design/pids/coolant-system/README.md#coolant-gas-return) and [Blender scene 15](geometry/docs/coolant-pid-3d.md#coolant-gas-return) now show G-403 from coolant preparation to a dedicated receiving point in the Gas Management and Treatment Building. [D-083](decisions/index.md#d-083--coolant-gas-return) leaves treatment and recovery open.

## Coolant control and protection — 26 December 2026

[Coolant P&ID Sheet 7](design/pids/coolant-system/README.md#control-and-protection-functions) groups the instruments, explains the seven operating states and references the coolant relief and absorber trip drawings. [D-082](decisions/index.md#d-082--coolant-control-and-protection-sheet) retains the existing control assumptions and records the worksheet source review.

## Absorber control and protection — 26 December 2026

[Revision E of the absorber P&ID](reactor/absorber/design/pid/README.md#control-and-protection-functions) shows one proposed high-temperature trip per chamber on sheet 1. Sheet 5 lists all twelve switch and valve pairs, the supervisory commands and the proposed response to loss of valve power. See [D-081](decisions/index.md#d-081--absorber-temperature-switches-and-control-functions).

## Reservoir maintenance connections — 26 December 2026

D-080 moves all twelve maintenance lines to the bottoms of the hot-plenum reservoirs. See [absorber P&ID Revision D](reactor/absorber/design/pid/README.md) and [Blender scenes 13 and 14](reactor/absorber/geometry/docs/plenum-reservoirs.md#individual-maintenance-ports). The 50 mm lines still connect to the chamber bottoms. The capacity worksheet excludes maintenance line inventory.

## Absorber salt maintenance connections — 26 December 2026

D-079 adds twelve individual chamber-bottom lines through the spider plugs to external valves and fill/drain ports in [absorber P&ID Revision C](reactor/absorber/design/pid/README.md). These connections are for major maintenance. D-080 supersedes the chamber-bottom maintenance connections. The capacity worksheet still uses Revision B.

## Absorber reservoir relocation — 26 December 2026

D-078 updates the [absorber P&ID and Hurmet worksheet](reactor/absorber/design/pid/README.md) to match the Blender bottom-feed variant. The twelve reservoirs are inside the hot plenum. Their gas modules remain on the catwalk. The revised capacity screen exceeds the lower module cylinder in all four cases. Module fit remains open. The October review snapshot is unchanged.

## MSU faculty presentation — 4 November 2026

The [MSU faculty presentation](presentations/msu-2026-11-06/Fast-Salt-System-MSU-2026-11-06-outline.pptx) and [speaking outline](presentations/msu-2026-11-06/outline.md) follow the current 33-slide sequence. The coolant P&ID is on slide 17, the building flythrough on slide 21, Michigan’s station-blackout result on slide 26, and the EI pump-sizing example on slide 30. Speaker notes allow 58 minutes of prepared material in the 90-minute session.

## Workshop presentation with Michigan safety analysis — 25 October 2026

The [latest workshop deck](presentations/molten-salt-workshop-2026/README.md) incorporates the supplied Michigan safety-analysis title, SAM model, two wall-temperature plots and conclusions. The scenario table and heat-balance plots are backups. The 19 main slides retain a 17-minute rehearsal allocation, including four minutes for Michigan and the embedded reactor-building movie. Original research content and author attribution are preserved. This is a presentation update, with no changes to engineering models or calculations.

## Hurmet units and compact display — 20 October 2026

The 29 working Hurmet worksheets now use explicit dimensional quantities, readable pressure units, an early `format = "h3"` cell and `%%` result display. Generators and numerical checkers preserve this convention. High-precision before/after comparisons and the existing worksheet checks confirm unchanged numerical results after unit conversion. Archived revisions and published study snapshots remain unchanged. See the [display check](calculations/hurmet-display-check.md).

## Auxiliary Brayton study preserved - 19 October 2026

[RS-008, Revision A](research/auxiliary-brayton-cooling/README.md) preserves the four-case comparison as a five-page PDF, editable Markdown, browser report and 36 source files. SHA-256 manifests and a historical source-hash audit document the uncommitted working-copy basis. Packaging checked source copies, 24 comparison cells, document links and all five PDF pages; it did not rerun the thermodynamic solvers. Indexed under Research Studies and Viewable Results. Saved locally; no new engineering selection or GitHub publication.

## Auxiliary cooler overview — 19 October 2026

The [Brayton overview](power-plant/calculations/power-cycle/brayton-overview.md) now brings the existing steam, nitrogen, open-air and supercritical CO₂ results together at 30 MW per train, with links to the detailed worksheets. It preserves the historical generator-loss-plus-50% pump allowance and distinguishes working-fluid compactness from total heat-rejection equipment size. This documentation update adds no new cycle calculations or equipment selection.

## Public starting pages and review results — 15 October 2026

D-077 adds public reader paths to both repositories: selected [P&ID PDFs and SVGs](results/README.md), the preserved motor-BFP cycle diagram, a dated model gallery and Blender checkpoint downloads. The 15 October snapshots copy existing results with SHA-256 manifests and source revisions; they do not change design geometry, equations or operating states. Cross-repository links use GitHub URLs, and the hub's model preview is pinned to its publication commit. Local-only calculation renders and publication source files are labeled explicitly. Changes are proposed through separate documentation pull requests under the new `main` protection rules.

## Fuel-maintenance P&ID redraw — 15 October 2026

D-073 replaces the annotated reference illustration with a [three-sheet conventional P&ID draft](reactor/fuel-maintenance/design/pid/README.md): connected fuel/pressure circuits, gas-service and metering equipment, and a separate valve-position/state table. Tags, instrument bubbles, connection markers, native vector PDF/SVGs and CSV registers are generated from TOML-backed Python templates. One sector is drawn completely; a tag schedule covers all six sectors and 18 region pairs.

The owner confirms the measured-removal pump connects to the R1/R2 **core fuel line**. R5/R6 storage receives metered addition. All specified sensors and the fourth core-valve off-gas position are included. Revision B3 adds operator-selected off-gas venting to all storage-side selectors; automatic transfer sequences retain their existing positions. Revision B2 records three gas-pressure units, each shared by two maintenance tanks, matching 3D servers P1/F1-F2, P2/F3-F4 and P3/F5-F6. Sheet 2 details unit 3, which serves sector 1 and sector 6 under the retained D-035 tank mapping. Existing supply/off-gas headers and room interfaces are now referenced by model object names. Compressor start/stop controls the two-vessel pressure difference. Control settings, detailed interface hardware and metering-pump sharing remain open. The former source-transcribed draft is preserved separately. 3D and calculations are unchanged. Revision B3 is accepted as the fuel-maintenance P&ID source checkpoint.

## Absorber analysis record for Michigan team — 15 October 2026

The [Hurmet worksheet](reactor/absorber/calculations/Absorber%20capacity%20and%20gas%20modules%20-%20Hurmet.md) now contains an input, assumptions, results and review record for the Michigan team. Entries remain pending; no injection-time equations or new numerical results were added. The original dimensioned drawing from the supplied Word document is included as a historical reference, with source and image hashes; it has not been updated to current 3D geometry. The worksheet generator preserves this manually maintained section.

## Absorber gas charging and discharge — 15 October 2026

D-071 adds separate nitrogen-charging and gas-treatment-return headers with two service lines per module. Module isolation valves and charging nonreturn functions are shown; the surge-vessel connection is provisional. The [four-sheet P&ID](reactor/absorber/design/pid/README.md) keeps treated discharge separate from clean nitrogen. Normal-duty service isolation preserves the current gas-volume calculation; module-side dead-leg volumes, service pressures, treatment receiving conditions and 3D routing remain to develop. Saved as a draft checkpoint.

## Absorber P&ID and capacity screen — 15 October 2026

D-070 starts the [absorber P&ID and Hurmet capacity review](reactor/absorber/design/pid/README.md). The owner confirms six primary/secondary chamber pairs, separate reservoirs/modules, external bottom-feed routing, and chamber bottoms at the active-core bottom, excluding the bottom reflector. The [Blender review](reactor/absorber/geometry/docs/absorber-system-review.md) raises all six absorber tank bottoms; external bottom routes and revised supports remain to model.

The source 158.9/193.8 litre charges fit the current absorber tank and reservoir space in a preliminary capacity screen. The two ideal gas-vessel volumes total about 522/624 litres per primary/secondary module with provisional upper gas space. The secondary is tight within the 643 litre lower-cylinder gross envelope; module internals must be arranged before claiming adequate size. Injection time is not recalculated because hydraulic and gas-flow inputs remain incomplete. No pressure settings or final valve arrangement are adopted. Saved as a draft checkpoint.

Absorber work is paused at the owner's request. The 3D checkpoint is `fastSaltModels` commit `f565700`; the separate stacked illustration remains unscaled. No additional physical gas routing or injection-time calculation was added.

## Attached control annex — draft, 14 October 2026

D-069 adds a 20 × 25 m, 5.5 m-high control annex at the turbine hall's southeast corner, with 4 m of shared reactor-facing boundary. It reserves 180 m² for operators, separate control-equipment/UPS/ventilation rooms, an outside entrance and second exit, and a two-door vestibule to the turbine hall. The separate slab and 0.60 m control-side barrier are visual allowances; the single/double-wall and structural details are unresolved.

The draft clears modeled piping and turbine maintenance reservations. The nearest reactor-shell gap is approximately 1.63 m, not a vehicle-access route. [Complete model, exterior/interior/site views and checks](site/service-buildings/geometry/docs/control-annex.md). Existing coolant/nitrogen tag associations and main circulation are retained. This is a spatial study; habitability, protection, ventilation, cable routes, foundations and egress remain to design. Accepted for versioning on 14 October 2026. Model sources: fastSaltModels `8bcc2e8`.

## Exterior nitrogen supply to three service areas — draft, 14 October 2026

D-068 retains the existing outdoor nitrogen skid and adds a common exterior wall header, with separate branches to off-gas treatment, fuel refining/recycling and coolant preparation. Branch isolation and control/protection functions are reserved outside each room. The revised N-600 feed rises at the skid, crosses to the off-gas west wall, then follows the wall around to the front; its freestanding service-area run is removed. Clean nitrogen enters a separate makeup port at the coolant pressure-control station; G-400/H-401 process-gas returns remain separate.

The coolant P&ID now includes sheet 6 for this shared utility and a cross-reference on sheet 3. The 3D coverage expands to 90 tagged items. [Draft model, views and checks](geometry/docs/coolant-pid-3d.md). Pipe dimensions are visual reservations; demand, pressure, regulation/backflow hardware, supports and penetration seals remain unresolved. Main hydraulics and existing operating-state definitions are unchanged. Accepted for versioning on 14 October 2026.

## Coolant P&ID in 3D and lowered transfer piping — draft, 14 October 2026

D-067 adds the missing coolant-only gas vessels, header, SG/tank gas branches and valve reservations to the current layout. All 79 tagged P&ID items are accounted for, including proposed valve/instrument locations and explicitly unresolved relief interfaces. The three relief destinations remain local marked stubs, not selected discharge facilities. [Current scene, detailed views and coverage audit](geometry/docs/coolant-pid-3d.md).

The unused fresh-air arc between the door and SG-102 inlet is removed and capped; all ten equipment branches and three inlets are retained. The raised L-401 crossing is lowered to the 0.40 m under-vessel/pump level. J-401 sits 0.20 m above the floor, with L-402/L-403 falling toward it. L-401 remains level, so complete gravity drainage is not established. Engineering dimensions/pressure-control hardware remain unresolved where previously unresolved. Main circulation geometry, adopted hydraulics and operating states are unchanged. Accepted as a visual draft for versioning on 14 October 2026.

## Compact shared-wall tank enclosure — draft, 14 October 2026

D-066 moves TK-401 2.83 m toward the reactor and uses the reactor wall as the enclosure's inner boundary. The owner confirms a radial straight wall parallel to a tank tangent; a curved outer wall completes the enclosure. Coolant preparation shares approximately 9.53 m of the fuel-recycling room's east wall. Its equipment and receiving opening shift with the room. P-401 and insulated low-level transfer routes move to fit; the existing raised internal-header crossing remains.

Fresh-air intake 2 moves to 125°, near the main hot-air stack and nitrogen skid. [Current scene, views and geometric checks](site/service-buildings/geometry/docs/compact-services-draft.md). Main coolant circulation and calculations, off-gas/fuel process placeholders and the three-item laydown are retained. Structural, heat-loss, access and intake/exhaust recirculation assessments remain open. This supersedes D-065's freestanding cylindrical silo for current layout review. The owner accepted the layout for versioning on 14 October 2026; model sources are committed in fastSaltModels `bb1b5f4`.

## Shared-wall service annex and coolant silo — draft, 14 October 2026

D-065 combines off-gas and fuel refining/recycling in a divided 5 m building against the reactor's existing curved wall. The nearby air inlet moves to 33°, clear of the doorway approach. A cylindrical 12.5 m OD enclosure replaces the square tank bay; coolant preparation occupies a separate 5 m building on its +Y side. Existing process placeholders are relocated and their interfaces rerouted. The three-item laydown and main circulation paths remain unchanged.

[Current Blender draft, views and scope](site/service-buildings/geometry/docs/attached-services-draft.md). The shape reduces wall perimeter, but heat-loss performance is not calculated. Room segregation/ventilation, structural/support design and complete operational access remain to develop. This supersedes the square-bay layout below for current visual review; D-066 is the latest layout.


## Attached coolant tank bay and expanded laydown — draft, 14 October 2026

D-064 records the owner-selected attached bay beside coolant preparation. The [layout draft](geometry/docs/tank-bay-draft.md) moves the selected 8.2 × 16 m tank and reversible transfer pump out of the reactor building, shortens the preparation route, and uses the agreed shared bottom tee. A local raised crossing clears the existing internal headers; high-point gas handling and drainability remain to review. The bay is provisionally 11 × 11 × 19.5 m. The earlier saved interior tank arrangement remains a source snapshot.

The expanded catwalk-level laydown has room for the insulation cover, cap and top reflector together. The cap and reflector share a larger tray, with the reflector reversed in plan. Current checks address geometric fit only; access, supports and loaded handling remain provisional. Main-loop hydraulic calculations are unchanged. Draft outputs and source are linked in the guide; D-066 is the latest layout.


## Newer SG workbook adopted — D-063, 14 October 2026

D-063 adopts the newer `counterSG.xlsx` geometry: **4,902 salt tubes per SG, 20 mm ID / 24 mm OD and 11.920866 m calculated active length**, provisionally used as straight hydraulic length. The 6,536 steam tubes are a separate bank. The 17 m casing, 18,500 kg/s total flow, 810–890 K temperatures and 3.4 m active core remain unchanged. Salt inlet/outlet labels were corrected to 890/810 K; numeric cells and formulas are unchanged.

At the retained flow, mean SG tube velocity is 2.451 m/s. SG tube friction is **70.491 kPa**, or **87.004 kPa including tube ends and collector allowances**. Full-loop pump rise is **172.162 kPa** (10.599 m cold-salt head). Per pump: **801.2 kW shaft / 834.6 kW electrical**; three-pump total **2.504 MW electrical**. Fitting sensitivity is 2.241–3.065 MW, not a certified range. The prior D-061 total was 3.355 MW.

With 1 bar(g) at SG tops, suction is **2.246 bar(g)**, discharge **3.823 bar(g)**, and reactor bottom-plenum midpoint **4.254 bar(g)**. Lower SG resistance raises suction and reduces required pump rise by matching amounts; downstream pressures stay unchanged in this fixed-flow, mean-density screen.

The revised inventory is approximately **452.3 m³**, including **55.1 m³ in all three SG tube banks**. At 890 K, the fixed cold-fill charge requires 478.7 m³, or 526.5 m³ including 10% inventory allowance. The already-selected 8.2 × 16 m storage reservation provides 622.1 m³ working acceptance under existing allowances, leaving 95.6 m³. Tank placement remains pending; the smaller saved Blender tank remains a historical layout envelope.

The shared TOML, P&ID and resolved graphics duty metadata use the checked revision. Existing 2 MW motor reservations and physical equipment/pipe envelopes are retained. Actual SG contact conductance, hydraulic extensions, local coefficients, roughness and pump curves/NPSH remain provisional. No protection setpoints, relief capacity or SG-failure assessment are established. Older Generator sizing and Brayton worksheets remain explicitly historical cases.


Updated 14 October 2026. This is the working handover for the **Fast Salt System** project. Update it when a workstream changes status; keep technical values in the [design basis](design/design-basis.md) and cross-component decisions in the [decision record](decisions/index.md).

## High-level SG relief connections — 14 October 2026

14 October 2026. The owner selects one dedicated high-level coolant-side emergency relief connection on each SG, separate from the normal gas-collection/pressure-control piping. Add shared ports `SG-101/102/103.relief_high`, lines L-101R/102R/103R, and rupture-disc concepts RD-101/102/103. No intervening isolation valves are included. Discs are normally intact and remain open after actuation; they are not operable valves in the normal state table.

The requirement is to preserve reactor coolant inventory and prevent continued gravity drainage or siphoning after relief. A high takeoff alone does not prove retention during pressure-driven two-phase discharge. B-501 is an unresolved receiving-system interface with three separate terminations; it does not select a common header, number of receivers, pit, or vent route. No cold-leg downward dump is adopted.

Exact elevations, burst differential pressure at actual disc temperature, flow area/capacity, expelled salt volume, receiving/venting arrangement, backpressure, freeze protection, burst detection/response and subsequent cooling remain unresolved. Detailed SG-failure/transient assessment remains deferred. P&ID sheet 5 records the concept; sheet 1 cross-references it. Physical 3D nozzles/routing remain pending; no Blender rebuild or pressure-calculation change.

## Shared coolant basis adopted — 14 October 2026

**Historical D-061 values below; D-063 supersedes the SG geometry, pump duty and suction pressure.**

D-061 adopts the UM hydraulic case into the shared engineering model, P&ID equipment register and graphics duty metadata: **18,500 kg/s total**, three equal 6,166.67 kg/s legs, **810–890 K**, and **3.4 m active core height**. At 810 K, pump-inlet density is 1,656.3245 kg/m³ and volume flow is **3.7231 m³/s per pump**. Full itemized loop loss is **230.681 kPa** (14.202 m cold-salt head), with **1.074 MW shaft / 1.118 MW electrical per pump**, **3.355 MW electrical total**. No SG-loss multiplier remains in the active adapter.

Normal station pressures retain the checked mean-density screen: SG tops 1 bar(g), pump suction/discharge 1.660/3.823 bar(g), reactor bottom-plenum midpoint 4.254 bar(g). Pump differential head is distinct from the static-pressure difference between ports at different heights. These values are not design pressures or relief settings.

The **2 MW motor reservations**, casing dimensions, pipe dimensions/insulation and building layout remain unchanged. Existing saved Blender scenes remain snapshots; the resolved coolant document is updated without a full Blender rebuild. SG tube geometry is retained and its 500 MW per-generator duty remains a target; SG thermal rerating, fitting losses, roughness, supplier pump curves/efficiency and NPSH remain provisional. Insulation/wall worksheets retain their earlier screening cases and need review against 890 K; adoption does not requalify them. Tank relocation and SG-failure/relief assessment remain deferred.

## Updated normal coolant pressure profile — 14 October 2026

The [active Hurmet pressure worksheet](heat-transport/coolant-circuit/calculations/Normal%20coolant%20pressure%20profile%20-%20Hurmet.md) now uses the UM flow and allocated itemized losses: at 1 bar(g) SG-top reference, base suction/discharge are 1.66/3.82 bar(g), reactor cold inlet 3.78, bottom-plenum midpoint 4.25 and hot outlet 2.77. Base pump head remains equivalent to 230.7 kPa; the 0.90 m rise between pump ports explains its smaller static-pressure difference. Fifty-three Hurmet outputs, all three case loop closures and datum/hydrostatic sensitivities pass. Mean-density screening only; no relief/SG-failure work. [Checks and preserved earlier revision](heat-transport/coolant-circuit/calculations/coolant-pressure-check.md). Shared P&ID/graphics duty is now adopted under D-061 above.

## Itemized coolant pump power — 14 October 2026

The [new Hurmet pump estimate](heat-transport/coolant-pump/calculations/Itemized%20coolant%20pump%20estimate%20-%20Hurmet.md) combines the UM flow/temperature case, recalculated SG friction, checked core loss and modeled piping with explicit provisional fitting terms. Working duty is 230.7 kPa / 14.2 m cold-salt head, 1.074 MW shaft and 1.118 MW electrical per pump: **3.355 MW electrical for three pumps**. Fitting-only sensitivity is 3.10–3.91 MW; not a certified operating envelope. Sixty-two Hurmet comparisons and sensitivities pass. D-061 now adopts the shared graphics/P&ID duty while retaining 2 MW motor reservations; no failure/relief work. [Checks and itemization](heat-transport/coolant-pump/calculations/coolant-pump-itemized-check.md).

## Core coolant pressure loss — 14 October 2026

D-060 records owner selection of UM's 18,500 kg/s core flow and correction of the report's 3.8 m height typo to 3.4 m. The [Hurmet core worksheet](reactor/core/calculations/Core%20coolant%20pressure%20loss%20-%20Hurmet.md) estimates 44.5 kPa active-core friction, or 62.7 kPa including same-bore reflector passages and provisional entrance/exit losses. Exact 24,576 × 14 mm bores give 2.993 m/s mean velocity and 3.035 m/s at the hot outlet; the report's 3.86 m² area differs by 2%. Thirty-five Hurmet comparisons and sensitivities pass. The itemized pump and active pressure profile reconcile this case; D-061 adopts it across the shared views. [Checks and scope](reactor/core/calculations/core-coolant-loss-check.md). No geometry, relief or SG-failure work.

## Earlier normal pressure screen — superseded 14 October 2026

The original higher-flow, unallocated-loss envelope is [preserved here](calculations/reactor/revisions/pressure-before-itemized-2026-10-14/README.md). It is superseded by the itemized pressure revision above; its broad suction and reactor-pressure ranges should no longer be used as the current normal case. SG failure assessment and tank relocation remain deferred.

## Coolant pressure and level basis — 14 October 2026

D-059 records approximately 1 bar(g) at the SG tops, TK-401 normally nearly empty, and P-401 inventory transfers setting accumulator levels independently of gas-pressure control. Steam-side leaks are intended to enter the SG air side, not coolant. Relief return to TK-401 is a proposal requiring an available path and tank gas/backpressure review; no relief hardware or setpoints are adopted. P&ID notes and source metadata updated; building rearrangement remains deferred.

## Coolant storage size selected; placement pending — 14 October 2026

D-058 adopts an 8.2 m diameter × 16 m high bare tank as a provisional planning envelope (8.902 m insulated diameter; approximately 622 m³ working capacity with current allowances). The saved 42 m building has sufficient gross height/diameter, but the existing bay conflicts with the laydown platform, internal fresh-air duct/branch and hot coolant pipe. The [fit study](heat-transport/coolant-storage/geometry/docs/coolant-storage-fit.md) records the conflicts. The saved 3D tank remains 4 × 8 m pending coordinated relocation/rerouting; no building enlargement is selected.

## Coolant inventory and storage capacity — 14 October 2026

The [new Hurmet inventory worksheet](heat-transport/coolant-storage/calculations/Coolant%20inventory%20and%20storage%20capacity%20-%20Hurmet.md) estimates 508.5 m³ in the current reactor/SG/piping circuit, versus 72.6 m³ provisional working acceptance in the modeled 4 × 8 m TK-401. A 450°C cold-fill case yields 19.6–25.5 m³ expansion: expansion-only storage appears feasible with an initially low tank level, but full drainage does not fit. Hot full-drain inventory is about 535 m³; a 10% inventory allowance plus 20% freeboard/5% heel gives approximately 785 m³ internal geometric storage. The equivalent 11.3 m diameter × 8 m external-height cylinder is a space comparison, not a selected replacement. Gross reactor spaces, SG tube length, collector/pump cavities and storage internals remain provisional. Sixty-four Hurmet comparisons and temperature/diameter sensitivities pass. No Blender or P&ID changes. Next: choose the storage arrangement and reconcile the detailed inventory before transfer controls. [Calculation notes](heat-transport/coolant-storage/calculations/coolant-inventory-check.md).

## Consolidated coolant-gas draft — 14 October 2026

D-057 supersedes the D-056 gas draft with three SG-top gas vessels, pressure/level indication and one common pressure-control station at coolant preparation. G-401 is removed; G-400 / H-401 / G-402 supply and receive TK-401 gas. The four-sheet P&ID separates the gas diagram from agreed operating states, including intermittent expansion/contraction transfers through reversible P-401. P-401 is now explicitly stopped during tank-to-preparation transfer and gas sweep; V-401 is closed in those states. Numeric vessel sizes, pressure band, transfer triggers, storage capacity and protection remain unresolved. Draft consolidation only: no Blender rebuild or commit. See [working states](design/pids/coolant-system/operating-states.md).

## Coolant-system P&ID draft — 13 October 2026

A [two-sheet preliminary coolant P&ID](design/pids/coolant-system/README.md) now records the three circulation legs, bottom-suction main pumps, reactor-to-storage transfer and preparation-to-storage supply. Amber symbols distinguish 20 proposed measurements and nine candidate isolation valves from established process connections. Editable SVGs, a printable PDF, registers and source hashes are retained. Detailed refill/drain states, pressure/expansion/vent arrangements, SG tube-failure response and instrumentation technologies remain open. This is a discussion document; no automatic protection logic or new graphics design is adopted.

The coolant drawing now uses separate engineering and layout TOML sources, a Python renderer and Markdown review notes. The owner selected explicit TOML tables for clearer hierarchy and easier cut/paste. Earlier YAML sources are archived; eleven validation/regression checks pass; model edits drive the drawings and registers. Routine builds go to ignored `outputs/current/`; the original Revision A deliverables and renderer are preserved. See the [editing and revision workflow](design/pids/coolant-system/README.md#working-source-and-draft-history). No engineering arrangement changed in this refactor.

D-054 records the owner's clarification: P-401 is a reversible positive-displacement pump. The B-working P&ID shows L-401/L-402 in both directions, resolving the intended reactor refill connection through the same piping. Complete low-point/SG drainage and valve/vent states remain to define. Original Revision A is preserved.

D-055 adds preparation-to-TK-401 pressure gas, a common low-point tee and one bottom tank branch. The owner confirms tank emptying followed by a gas sweep back to preparation through L-403; reactor/SG drainage remains separate. The [working flow-state table](design/pids/coolant-system/operating-states.md) records the sequence. Gas sizing/controls and 3D routing are pending.

## Python assembly authoring and TOML exchange — 13 October 2026

[D-052](decisions/index.md#d-052--python-authored-assemblies-with-resolved-toml-exchange) implements the PMS-style authoring structure for the three main coolant legs: Python assembly rules → detached resolved document → Blender, with optional TOML export/import. Eight plain-Python checks, Blender direct/TOML geometry checks and a full installation build from TOML pass. P&ID tags, flow paths and dimensions agree for the migrated subset. Existing geometry and baselines are retained; the remaining systems still use their existing builders. See [the working guide](geometry/docs/assembly-models.md).

## Shared coolant engineering source — 13 October 2026

[D-053](decisions/index.md#d-053--shared-coolant-engineering-source-for-multiple-views) moves the main coolant identities, ports, topology, pipe dimensions and operating-case inputs into [one shared model](design/engineering/README.md). Both P&ID and graphics consume it, with view layouts retained separately. Worksheet hashes require explicit review when calculation sources change. Six cross-view checks pass, including one edited source updating both views. The P&ID remains byte-identical and resolved graphics geometry is unchanged. Blender direct/TOML checks and the full installation build (4,332 meshes) pass. Hurmet equations remain authoritative in the worksheets; automatic Hurmet exchange and simulation adapters are still future work.

## Auxiliary cooling estimate — 13 October 2026

The [balanced fan/pump Hurmet sheet](power-plant/calculations/power-cycle/Brayton%20fan%20and%20salt%20pump%20balance%20-%20Hurmet.md) compares scalable 30 and 50 MW-per-leg Brayton cooling trials. For 2:1, a chosen 10 K salt drop and 500 Pa / 100 K air-side case leave 432 and 412 kW electrical margin after fan and pump demands. The approximately 69.6 MW zero-reserve power boundary is conditional, not an exchanger rating. Heat-transfer sizing, actual steam pressure losses, machine maps and startup remain open; no cooling architecture is adopted.

A [nitrogen-versus-steam comparison](power-plant/calculations/power-cycle/Nitrogen%20versus%20steam%20Brayton%20-%20Hurmet.md) now finds nearly identical 2:1 power balances at equal pressures. A 4:1 nitrogen trial at 10→40 bar gives 944 kW shaft surplus per 10 MW and positive air-cooling approach, but needs about twice the ideal-counterflow cooler UA of steam at 2:1. The fixed-temperature 8:1 nitrogen case requires subambient cooling and is rejected; a warmer heater-inlet variant is documented. Pressurization reduces gas volume, not the required heat rejection. No fluid selection is adopted.

An [open-air Brayton comparison](power-plant/calculations/power-cycle/Open-air%20Brayton%20cooler%20-%20Hurmet.md) removes the secondary cooler and fan. At 30°C outside air, a 6.832:1 trial reproduces the 287/557°C heater endpoints and yields 1.484 MW shaft surplus per 10 MW heat. At 30 MW, electrical margin after the provisional salt pump is 4.10 MW, but atmospheric inlet and hot-exhaust volumes are substantially larger than those of pressurized nitrogen. Intake/exhaust losses, exchanger separation and heat-transfer performance remain provisional; no architecture is adopted.

A [size comparison](power-plant/calculations/power-cycle/Brayton%20cooler%20size%20comparison%20-%20Hurmet.md) now separates calculated flow areas/shaft powers from judgment-based equipment reservations for one 30 MW train. Initial plots are approximately 500–600 m² per train, excluding the existing salt heater and unselected remote/redundant facilities. Open-air ducts are approximately 2.75/3.66 m at 15 m/s; closed-loop working-fluid pipes are smaller but require outdoor coolers. These are not vendor envelopes, and the footprint ranking is unresolved. No geometry is changed.

A [simple CO₂ comparison](power-plant/calculations/power-cycle/Simple%20CO2%20Brayton%20cooler%20-%20Hurmet.md) now targets compact heat removal with no recuperators. At 10–20 MPa and matched 287/557°C heater endpoints, a 30 MW trial has 0.75 m³/s compressor-inlet flow and nominal 655 kW electrical margin after the fan and salt pump. The separate outdoor cooler still needs roughly 82 m² airflow face under the existing assumptions. A same-pressure nitrogen comparison and warmer/near-critical CO₂ cases distinguish pressure effects from fluid choice; lower machine efficiencies nearly eliminate the matched case's margin. **The students' steam-generator emergency air-passage calculation remains untouched.** No equipment footprint or cooling architecture is selected.

## Current materials

Accepted turbine equipment checkpoint: fastSaltModels `094d4a3`, preserved with the complete Blender site, three inspection views, checked reports and hash manifest in [the turbine equipment baseline](https://github.com/FastSaltSystem/fastSaltModels/tree/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/turbine-equipment-2026-10-12/). It adds D-051 machinery detail to the retained layout.

Earlier site checkpoint: fastSaltModels `a6bbc77`, preserved with its Blender scene, key views, checked reports and hash manifest in [the 12 October site baseline](https://github.com/FastSaltSystem/fastSaltModels/tree/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/fast-salt-site-2026-10-12/). It includes D-043–D-050 and the final 1.35 m generator-inlet elevation. Routine outputs remain ignored.

| Area | Current state | Start here |
| --- | --- | --- |
| Project organization | Two local Git repositories: `fastSalt` for the project hub, `fastSaltModels` for graphics; no public remote configured | [Repository map](README.md#repository-organization) |
| Detailed reactor graphics | Checkpoint `a99002f` preserves six fitted insulation cassettes and side supply/return plenums; pressure caps retained; earlier 0d981f2 baseline preserved | [Reactor integration](reactor/core/geometry/docs/reactor-study.md#insulation-covers-and-side-air-connections--11-october-2026) |
| Installation graphics | Accepted maintenance/utility checkpoint `06a13ef`, saved in [the named baseline](https://github.com/FastSaltSystem/fastSaltModels/tree/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/wistr-maintenance-2026-10-12/); earlier service checkpoint `8ec6833` includes provisional 100 mm hot-air insulation and 1 mm cladding; 42 m insulated-pipe layout: separate metal and insulation meshes use conditional Hurmet sizes; generators/storage spread outward; raised cold-salt suction and feedwater routing; reactor side ducts connected to exterior rings, with fresh air routed directly along the floor; D-034 replaces paired absorber stands with a shared expanded-metal catwalk, six distributed modules and 24 dedicated service tubes; D-036 doubles module tank volumes; D-037 adds 12 separate heated reservoirs and doubles the modules to 12; D-038 lowers the catwalk 1.10 m from that draft, replaces service boxes with insulated bundles below liftable channelled covers, preserves falling salt drains and adds local insulation strips; D-035 adds 36 separate sector-to-maintenance-tank lines through core-service inserts and beneath the catwalk; D-039 adds a three-flight catwalk stair; D-040 replaces the exterior hot-air ring with a large internal insulated header and aligns the stack for a separate direct reactor exhaust; D-041 centres/doubles generator exhausts, adds the heated coolant transfer line/pump, insulates coolant storage and adds a provisional outdoor nitrogen supply; D-042 replaces fixed sector storage with a mobile canister/cart and adds cover/cap laydown at catwalk level; doorway and 5 m hoist clearance retained; selective interference checks | [Installation guide](site/reactor-building/geometry/docs/installation.md#insulated-process-piping--11-october-2026) |
| Site layout | Motor-BFP working draft: D-031 rotates BFPs side by side, reducing the turbine hall to 60 × 40 × 28 m (240 m² less main-hall floor area), 20 × 10 × 7 m BFP electrical annex, external withdrawal aprons and 30 equipment boxes (HP/IP now shown separately); D-030 groups reheaters at steam entry, shifts LP/condenser train left, puts BFPs between heater banks and aligns generators alongside each other; condensate pumps now along the west wall before the shifted LP heater bank; selected box/service checks pass. D-043 now uses 15 × 12 × 5 m fuel/coolant preparation at (11.5, 32) m and an adjacent 10 × 11 × 5 m off-gas building at (−1, 31.5) m; both footprints are quartered and share one elevated service duct, with a separate release stack and provisional process equipment/connections. The site now imports the current reactor maintenance/utility arrangement. D-032 aligns building centres and perpendicular turbine-wall entry; D-033 replaces the offset with two 45° bends per pipe plus a separate 20° reactor outlet alignment turn. 59 main pipe sections now routed with explicit HP → reheaters → IP → LP connections; east feedwater bay has 4.70 m clearance versus 5 m reservation; long crossovers and crane/rotor access need review. Extraction/drain circuits, structure and auxiliaries remain open | [Site guide](site/service-buildings/geometry/docs/site-study.md) |
| Fuel handling and recycling layout | Presentation reviewed: separate SNF-conversion and liquid-salt refining/recycling buildings. D-044 horseshoe retained as an observation/access concept only; 28 m / 8 m dimensions and seven bays withdrawn as sizing basis. Current converter/refiner reports reviewed and indexed as W15/W16; no dimensioned facility schedule found. D-045 adopts rectangular layout placeholders (converter 20 × 15 × 8 m; refiner 15 × 12 × 5 m) and adds separate fuel supply/return in the shared duct | [Floor-plan study](reactor/fuel-maintenance/geometry/docs/fuel-handling-study.md) |
| Steam-generator estimate | Calca converted to Hurmet; pump allowance worksheet supports three provisional 2 MW motors; steam/feedwater bore and wall worksheet added with explicit provisional pressure/stress inputs; insulation worksheets add conditional 350 mm steam / 175 mm feedwater and 400 mm hot-salt / 350 mm return-salt radial allowances | [Calculation conventions and worksheet](calculations/README.md) |
| Rankine-cycle plant | Motor-BFP equipment basis D-029: 697.1 MW gross / 671.6 MW after BFP + condensate loads at 5 kPa, other loads excluded; 282 MW reheater, 550/350 MVA generator allowances, revised pipe bores and three 15 MW BFP motor trains. Original steam-drive calculation retained; preliminary equipment and dimensional checks complete | [Current equipment](power-plant/calculations/power-cycle/Motor-BFP%20equipment%20sizing%20-%20Hurmet.md) |
| Earlier rectangular tank volume | Historical geometric check: 11.81 m³ per tank after 50% cooling-pipe occupancy, versus 6.43 m³ gross core-sector envelope (1.84×). No enlargement indicated at this stage; clear internal dimensions, freeboard and connected-pipe inventory remain open | [Hurmet worksheet](reactor/fuel-maintenance/calculations/Maintenance%20fuel%20tank%20capacity%20-%20Hurmet.md) |
| Reactor top insulation | No-hood-flow thermal estimate: conditional 500 mm calcium silicate, about 5 kW through the top; room-condition sensitivity and 6.4 t insulation mass documented; six fitted covers now replace the hood in the graphics; local service wells and thermal bridges need an updated heat balance | [Hurmet worksheet](reactor/vessel/insulated-covers/calculations/Reactor%20top%20insulation%20-%20Hurmet.md) |
| Removable insulation cover | Five grids, bottom grooves and flat upper bearing retained; six fitted covers with hook pockets and removable service inserts are in the reactor. Earlier source cassette ~2.16 t; earlier fitted estimate 2.10 t excludes separate thermal inserts. D-038 installation copies add open-bottom channels, local insulation strips and extended pickups; revised mass/strength/thermal checks pending | [Cover and integration](reactor/vessel/insulated-covers/geometry/docs/tgrid-insulation-cover.md) |
| Research evidence | Sixteen indexed work groups, including historical designs and manuscripts; later UM accident work reported but not yet documented here | [Publication library](publications/index.md), [study register](research/studies.md) |
| MSU collaboration | Initial component brief prepared; current student work, repository, contacts, and agreed inputs still to collect | [Student project brief](heat-transport/steam-generator/design/msu-project.md) |
| Workshop presentation | October 27–29, 2026; working title “Fast Salt System - Progress”; ten-slide outline drafted for 14 minutes plus margin and 5 minutes for questions; working visuals refreshed; annotated Rankine-cycle diagrams delivered as editable PowerPoint and PNG, now including the motor-driven BFP alternative with revised heater paths; research figure and final slide composition pending | [Presentation preparation](presentations/README.md) |

D-046 adds low insulated salt-storage distribution in the composed site: a fuel valve-box reservation with six supply/return pairs to the maintenance tanks, plus coolant supply to the storage-tank bottom. Long fuel/coolant runs are centred 0.20/0.40 m above floor. [Floor-routing view and limits](site/service-buildings/geometry/docs/site-study.md#low-insulated-salt-distribution--d-046).

D-047 adds three fuel pressure servers, twelve 25 mm tank gas tubes and paired supply/off-gas headers through the shared duct. The nitrogen skid now feeds the off-gas building from beside its west wall. [Current arrangement](site/service-buildings/geometry/docs/site-study.md#fuel-pressure-servers-and-nitrogen-relocation--d-047).

D-050 completes the reactor-building columns and adds three outdoor fresh-air inlets plus horizontally centered generator-side valve boxes, subsequently lowered to 1.35 m above floor with short level duct connections. Inlet bores give 75% of exhaust clear area; selected route/equipment checks cover the enlarged connections. [Current air layout](site/service-buildings/geometry/docs/site-study.md#generator-air-inlets-and-complete-column-layout--d-050).

The accepted turbine-hall visual checkpoint adds [recognizable machinery exteriors and inspection views](power-plant/geometry/docs/turbine-equipment.md) (D-051), retaining the equipment reservations and all main pipe terminals. Upper-level structures and supplier geometry remain to develop.

An exploratory [steam Brayton cooler calculation](power-plant/calculations/power-cycle/Steam%20Brayton%20cooler%20-%20Hurmet.md) now retains the generator's 287/557°C endpoints at a separate, lower auxiliary pressure. The base 2:1 trial has a modest positive shaft margin after an assumed fan load; machine efficiencies and exchanger pressure losses materially affect feasibility. An 8:1 comparison requires vacuum operation to retain dry steam at the same temperature endpoints, with much larger volume flow. Continuous 24 MPa throttling would require a separate return-pressure balance. No cooling architecture or graphics change is adopted. A [salt pony-pump Hurmet estimate](power-plant/calculations/power-cycle/Brayton-driven%20salt%20pump%20-%20Hurmet.md) now applies 1.5 × generator loss: the surplus from each 10 MW trial supports 2.08 m³/s (2:1) or 4.10 m³/s (8:1) in one salt leg after assumed alternator/motor/pump losses. Heat-transport capacity is distinguished from the 10 MW cooler duty, and pump heat return is included. Salt-side heat transfer/freezing, actual machinery performance, startup and required duty remain open.

## Next work, in order

1. Check tube restraint assumptions, inventory volumes and the applicability of Michigan transient cases. Use the [review questions](results/2026-12-30/README.md#questions-for-independent-review) and record feedback from email or the [comment form](results/2026-12-30/review-comments.csv) in the [v0.1 review log](collaboration/review-log-v0.1.md).
2. Review [remaining differences](calculations/geometry-reconciliation.md), including the maintenance tank fill elevation, tank cooling, insulation details, cover lifting loads and outstanding station loads.
3. Record accepted changes in the [decision log](decisions/index.md) and update the corresponding drawings, models and studies together. Retain the reviewed versions for comparison.

The earlier handling and access checks also remain open. Confirm platform and receiving-frame loads, canister and cart dimensions, crane transfer paths and access around equipment against the current layout.

The [coolant pipe-wall worksheet](heat-transport/coolant-circuit/calculations/Molten-salt%20coolant%20pipe%20wall%20-%20Hurmet.md)
now records the conditional 25 mm nominal wall case (1.425 m bore, 1.475 m bare OD).
Pressure, alloy, effective allowable stress and structural checks remain provisional.

## Inputs still to collect

- UM: identify the corrected peak-temperature cases, source model revisions and results approved for citation. See [RS-006](research/studies.md).
- MSU: inventory final calculations and models and compare their input basis with the modular generator. See [IF-001](design/interfaces.md#if-001-reactor-and-steam-generator).
- Publications: preferred manuscript versions and outstanding citation questions in the [curation notes](publications/curation-notes.md).
- Shared engineering basis: the installation now uses a conditional 1.425 m bore / 25 mm salt wall with 400/350 mm insulation; confirm design pressure, salt-compatible alloy, allowable stress and generator internals before pipe selection.
- Publication: confirm reuse terms for external reports and identify public copies for references that still point to local files.

## Continuing in focused chats

Use this chat for project coordination. Start focused chats as needed for reactor modeling, installation layout, steam-generator calculations, and the workshop deck. A chat may touch both repositories. Each handover should identify the objective, relevant files and revisions, decisions made, checks performed, and next action. Save durable information in the repositories rather than relying on a chat transcript.

### Paired fuel insulation — D-048

Fuel in/out now share a continuous heated and insulated jacket from refining to the distributor and on each of its six tank branches. The draft uses two 50 mm OD tubes at 80 mm spacing, 50 mm minimum insulation and 1 mm cladding (236 mm overall). Long fuel runs are centred 0.18 m above floor; coolant remains at 0.40 m. These are visual allowances; heater duty and thermal/pressure/support qualification remain open. See [the current routing and cutaway](site/service-buildings/geometry/docs/site-study.md#common-heated-fuel-bundles--d-048). This supersedes the separate fuel envelopes and 0.20 m fuel elevation recorded in D-046.

### Internal cold-air distribution — D-049

The current site moves fresh-air distribution into a floor-level steel duct inside the reactor wall. Ten equipment branches connect internally; the outdoor intake and a sealed 5.5 m doorway gap remain. Nominal clear area is retained at 6.25 m², with local offsets around columns. Airflow, effective area through offsets, pressure loss and structural/support design remain provisional. See [the current layout](site/service-buildings/geometry/docs/site-study.md#internal-fresh-air-duct--d-049).
