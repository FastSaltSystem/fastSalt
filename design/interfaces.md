# Component and analysis interfaces

Use the [subsystem register](../systems/README.md) to find the relevant engineering and model sources before changing an interface.

**D-102 · Gallery storage.** TK-401 has a bare diameter of 12 m, a height of 16 m and a working capacity of 1,337.47 m³. The [installed inventory](../heat-transport/steam-generator/calculations/installed-hydraulics/README.md) and [storage record](../heat-transport/coolant-storage/parameters.toml) supersede the D-088 tank dimensions.

Interface definitions are initial coordination records. No cross-solver exporter or coupled simulation is implemented here.

## IF-001: Reactor and steam generator

Participants: project owner, UM analysis team, and MSU steam-generator team. Named reviewers remain to be recorded.

Inputs to agree: system operating cases; heat duty and allocation among coolant legs; coolant and steam-side conditions; material-property sources and temperature ranges; allowed pressure losses; transient cases relevant to the component; connection sizes and coordinate convention.

Outputs expected from the component study: calculation basis, performance estimates and limits, equipment envelope, connection positions and directions, mass estimates where available, access requirements, and uncertainties.

**28 December 2026.** [D-087](../decisions/index.md#d-087--paired-steam-generator-gallery) keeps the three reactor legs and places two steam generators in parallel on each. Each pair connects to its own 1,425 mm ID headers by four 1,000 mm ID branches. A single pump receives both returns. The 250 MWth per unit is a target under an equal split. See the [gallery tag map](pids/coolant-system/README.md#six-steam-generators-in-three-circuits).

[D-103](../decisions/index.md#d-103--nominal-coolant-pump-power) applies the modular gallery [normal pressure profile](../heat-transport/coolant-circuit/calculations/coolant-pressure-check.md). [D-092](../calculations/geometry-reconciliation.md) updates the nozzle lengths. Three drives draw 3.05 MW at a mean rise of 209.47 kPa. With the crossover reference at 1 bar(g), suction averages 2.278 bar(g) and discharge 4.226 bar(g). The 0.90 m port lift accounts for the difference between static pressure change and pump rise.

### Historical interfaces for the retired compact layout

For the current 10 October single-floor draft, generator casings are rotated
90°: hot/cold salt manifolds face the reactor; water/steam manifolds face the
building wall. Generator bottoms now rest on the sub-floor at Z=−9.1 m.
Cold manifolds and level suction runs are at Z=−7.9 m; two bends lead to the
pump bottom inlet at Z=−6.7 m. Pump side outlets remain at Z=−5.8 m and return
salt to the reactor. This supersedes the earlier manifold/discharge alignment.
Pumps retain the [preliminary allowance](../heat-transport/coolant-pump/calculations/Coolant%20pump%20estimate%20-%20Hurmet.md).
The 17 m casing, nozzle positions, internal distribution and pressure losses
still need agreement with the generator team.

## IF-002: Shared design and analysis models

Each model should identify the design revision, component names, geometry scope, units, materials, operating state, simplifications, software version, and its source repository or input-file location.

| Representation | Information to exchange |
| --- | --- |
| Neutronics models | Geometric/material-region definitions and documented simplifications; study outputs with their provenance |
| SAM/system analysis | Component topology, agreed parameters, boundary conditions, cases, and relevant result summaries |
| Local CFD | Modeled domain, boundary conditions, heat-source basis, property sources, mesh/case versions, and scope of any derived quantities |
| Mechanical models | Physical parts and assemblies, material assignments, operating state, and eventual mass-property results |
| Blender graphics | Component geometry, reference frames, display detail, and deliberate presentation changes |

First establish traceable inputs and outputs. Automated coupling is a separate development decision with an identified use case.

## IF-003: Components and installation layout

The graphics project currently uses metres and Z-up. A shared project coordinate system is to be agreed rather than assumed for university inputs.

Each placed component should supply an envelope, connection coordinates and directions, orientation, support interfaces, and access/removal envelopes. Every exported geometry must declare units and its origin.

The installation baseline should identify the exact revisions of the reactor, steam generator, and system assumptions used.

Current draft: 5 m vertical clearance from generator top covers to the underside
of the hoist body; the displayed hook is raised. Stack base bottoms share floor
elevation. See [D-007](../decisions/index.md#d-007--lower-generators-stacks-and-crane).

## IF-004: Equipment cooling air and installation headers

**Vessel-mounted tank update, 27 December 2026.** [D-085](../decisions/index.md#d-085--vessel-mounted-tank-air-connections) removes the six tank-specific inlet and exhaust pairs in the curved layout. Reactor and steam-generator air connections remain. Air space around the tanks does not establish a cooling path through them. The [30 December drawing revision](../results/2026-12-30/fuel-revision.md) identifies twelve vertical air tubes per tank. Airflow control and thermal performance remain open. The original installation records follow.

The 36 m installation draft connects ten air-cooled equipment envelopes to
separate hot and fresh headers: reactor, three generators and six fuel
maintenance tanks. Reactor endpoints come from the preserved hood-stub geometry.
Other equipment air ports represent provisional cooling spaces, not process
fluid connections. Generator/fuel cooling passages remain undefined.

Current visual route: hot ring at Z=10 m inside the wall to one rear stack;
fresh C-header at Z=−8 m outside the wall, with an exterior intake. Reactor
crossovers are removable and must be disconnected for hood/sector maintenance.
Confirm heat loads, air temperatures, pressure losses, flow sharing, operating
and maintenance states, supports and extraction clearances before adopting
these routing envelopes as engineered interfaces. No airflow calculation has
been added in this visual revision. See [D-008](../decisions/index.md#d-008--widen-installation-and-combine-cooling-air-headers).

IF-004 update: [D-009](../decisions/index.md#d-009--draft-exterior-concrete-air-plenums)
supersedes the round-duct header geometry above with exterior hollow concrete
rings. Fresh ring Z=−9.1 to −6.1 m; hot ring Z=11.705 to 14.705 m. The hot
reactor crossover remains at Z=10 m and rises into the ring outside the wall.
All ten equipment interfaces and the existing reactor hood flow remain. A floor
plenum would be a separate interface revision requiring new bottom connections
and reconsideration of the current outer cold hood's cooling function.

IF-003/IF-004 routing correction: the hot ring now spans Z=8.5–11.5 m. All twenty
equipment air routes stay inside the wall until a horizontal crossing directly
into the corresponding ring. Equipment exhaust risers use radius 16.5 m; the
2 m reactor supply riser uses radius 16.3 m. Wall entries are at Z=10 m (hot)
and Z=−7.6 m (fresh). The feedwater external connection rises at radius 16 m to
Z=−5.35 m and crosses above the lower ring; the low distribution header remains
unchanged. See [D-010](../decisions/index.md#d-010--keep-air-risers-inside-and-clear-the-cold-ring-with-feedwater).

IF-001/IF-004 generator detail update: the four process-side manifolds are now
half-pipe collectors directly against the casing, with short D-to-round end
transitions at the unchanged external pipe terminals. The former branch stubs
are removed. Hot-air outlets start vertically at the top of a provisional
roof butterfly-valve box, Z=8.63 m. IF-003 clearance now uses this equipment top:
hoist underside Z=13.63 m, giving 5 m. This is geometry only; valve internals and
collector hydraulic behavior are undefined. See [D-011](../decisions/index.md#d-011--generator-top-air-valves-and-half-pipe-collectors).

Generator inlet/collector revision: fresh air enters a perpendicular casing
face, 90° from the salt and secondary faces and opposite the pump. Collector
diameters are now 2.1 m salt, 1.2 m steam and 0.75 m water (50% enlargement).
Pipe diameters and connection positions are retained, with smoothly blended
transitions matching pipe axes. These are visual envelopes, not hydraulic
sizing results. See [D-012](../decisions/index.md#d-012--enlarge-generator-collectors-and-separate-fresh-air-inlets).

Equipment access/support update: three absorber pairs share 1.8 × 4.2 m braced
platforms at vessel-top elevation. An open 4.5 m-wide, 6.5 m-high doorway at
18° provides straight access beside sector storage, through a 5.5 m minimum
gap in the fresh-air ring. Its ends are sealed, retaining a connected C-shaped
supply passage. The apron is level with the sub-floor; the existing coolant
tank clears this lane. Dimensions remain provisional visual choices. See
[D-013](../decisions/index.md#d-013--shared-absorber-supports-and-equipment-access-beside-sector-storage).

11 October piping estimate: the [Hurmet secondary-piping worksheet](../power-plant/calculations/steam-water-piping/Steam%20and%20feedwater%20pipe%20sizing%20-%20Hurmet.md)
provides conditional bore / nominal wall / bare OD envelopes (mm): steam branch
425 / 115 / 655; steam header 725 / 195 / 1115; feedwater branch 375 / 75 / 525;
feedwater header 650 / 120 / 890. Inputs include 30 MPa gauge design pressure,
unselected-material stress assumptions of 80 MPa steam and 120 MPa water,
and provisional flow/loss criteria. These are calculation cases, not adopted
piping specifications. Existing Blender diameters are unchanged. See the
[verification record](../power-plant/calculations/steam-water-piping/steam-water-pipe-check.md).

## 11 October insulated installation interface revision

[D-014](../decisions/index.md#d-014--apply-calculated-pipe-and-insulation-envelopes-to-the-installation)
supersedes the earlier uninsulated connection envelopes for the current graphics.
Salt bore/wall/insulation are 1.425 m / 25 mm / 400 mm hot or 350 mm return;
steam branch/header insulated OD is 1.355 / 1.815 m; feedwater is 0.875 / 1.240 m.
These are conditional worksheet cases, not approved material/pressure specifications.
Generator centres are now radius 14 m in a provisional 42 m shell. Cold salt
collector/suction centreline is Z=−7.2 m, pump suction Z=−5.49 m and discharge
Z=−4.59 m. Feedwater collector/header is Z=−5.6 m; hot salt and steam remain
Z=+6.4 m. Reactor terminals retain positions/orientation with installed sleeves
adapted to the salt bore/wall. The isolated baseline remains unchanged. Collectors,
supports and full lifting/extraction paths require separate design review.


## Reactor removable insulation-cover interface — 11 October 2026

The [six-sector cover concept](../reactor/vessel/insulated-covers/design/reactor-insulation-cover.md) is a distinct thermal
and handling subassembly above the pressure caps. Its straight sliding pickups
reuse the common head's 750 mm bar pitch and external hook profile. Cassette
seams align with spider-leg centrelines. The independent model has an 8.24 m
nominal footprint and 500 mm wool allowance; 40 mm hook take-up interrupts the
main frame contact at rest. Final vessel/spider supports, service penetrations,
thermal bridges and complete extraction routes are unresolved. The existing
reactor and installation hood/air interfaces remain in place until that system
revision is developed. See [D-015](../decisions/index.md#d-015--develop-a-separate-six-sector-insulation-cover-with-sliding-pickups).

The revised cassette transfers its resting load through four Ø50 × 75 mm
zirconia blocks in fixed shallow seats. No metal fastener spans the break.
An upper frame carries individually framed wool grids on tension hangers.
Lower seat attachments, post-side insulation and operational clearances remain
open; the separate cover does not yet replace the installed hood. See
[D-016](../decisions/index.md#d-016--zirconia-seating-with-an-upper-frame-and-tension-hangers).

A separate rigid-block comparison keeps the footprint, 500 mm insulation and
common lifting interface but raises the enclosure top by 240 mm. Its guide/hook
heights and support-post positions differ from the wool cassette. This envelope
has not been installed in the reactor/building model. Retain both candidates
until a selection is made. [Comparison](../reactor/vessel/insulated-covers/geometry/docs/rigid-insulation-cover.md).

Current cover revision: the recessed T-grid has no tray or floor-standing posts.
Its 2 mm assumed bonded facing rests directly on the sector cap reference; the
upper frame bears through shoes on top of the blocks. Ceramic breaks move to the
hanger attachments. Top enclosure elevation is 0.699 m above the block underside.
The old point-supported seated calculation is withdrawn for this revision.
Actual cap hardware and service reliefs remain to integrate.
[Current draft](../reactor/vessel/insulated-covers/geometry/docs/tgrid-insulation-cover.md).


Five-level update (D-019): footprint, upper frame, cap reference and hook interface
are retained. Five recessed grids now slide on common rods, with one provisional
crimp stop at each level. The five nominal 100 mm layers contact at rest, retaining the 500 mm envelope.
Five embedded grids and aligned main joints require thermal review; collar
setting and suspended-layer load sharing require mechanical review. Actual cap seating
and hardware reliefs remain unintegrated. See the current cover guide above.


### Upper layers on flat T-bar flanges — D-020

Retain all five grids. Only the bottom block layer has recessed grooves; upper
blocks sit directly on their T-bar flanges with webs between blocks. Retaining
five full 100 mm block layers and four 3 mm flanges makes a 512 mm stack. Frame,
ceramic attachments, shell and hooks rise 12 mm; exterior top is now 0.711 m.
At rest the flange strips transfer load into blocks below, so local strip-bearing
compression needs checking. Collar adjustment and cumulative rod loads still
apply. The previous all-grooved study is preserved; installed reactor geometry
is unchanged. [Current guide](../reactor/vessel/insulated-covers/geometry/docs/tgrid-insulation-cover.md).


## Reactor hood replaced by fitted insulation covers — D-021

Six cassettes now cover the pressure caps, with blind hook pockets, service wells,
removable thermal inserts and local hollow frame collars. Existing short service
terminals remain disconnected beneath the inserts; operating extensions remain
to route. Standalone cassette mass/grillage results do not qualify the fitted
cover. Separate side plenums connect to the existing well/baffle and vessel/baffle
annular passages. The hot connection has a sealed crossover through the cold
passage; neither air connection penetrates the reactor pressure vessel.

The installation uses the revised working reactor and side ducts. Absorber pairs
move outward while keeping vessel-top platform elevation. Historical baselines
are preserved. Airflow, well-opening structure, fitted cover strength and thermal
bridges remain unqualified. [Geometry and checks](../reactor/core/geometry/docs/reactor-study.md#insulation-covers-and-side-air-connections--11-october-2026).


The 11 October floor-routing refinement keeps the reactor cold-air interface at
its side manifold but feeds it directly from the lower ring along the floor,
with one rise at the reactor. The provisional 2 m duct centreline is 1.5 m above
the slab (0.5 m beneath its envelope). It replaces the elevated crossover; the
hot-air interface is unchanged. See the installation guide for geometry checks.


## Hot-air insulation — provisional visual allowance

Following the owner's request to insulate all hot-air ducts, the working graphics
use 100 mm generic insulation and 1 mm cladding on the reactor collector and
crossover, ten hot branches, stack connector and barrel. The upper concrete ring
has an internal liner; its outer radius grows by 202 mm and height by 404 mm to
accommodate the liner and wrapped connection. Cold-air routing remains at floor
level. These values are visual coordination allowances, not calculated material
or insulation selections. Temperature cases, heat loss, surface temperature and
natural-draft performance remain to evaluate. See the
[model guide](../site/reactor-building/geometry/docs/installation.md#hot-air-insulation-allowance--11-october-2026).


## Site building interfaces — provisional layout, 11 October 2026

The [site model](../site/service-buildings/geometry/docs/site-study.md) retains the current reactor
installation and places the turbine building beside its 200° secondary outlets.
Straight coaxial extensions retain the report's steam jacket OD of 1.815 m and
feedwater jacket OD of 1.240 m. They terminate inside a provisional turbine pipe
bay; turbine inlet, feedwater plant, condenser and heat rejection are not connected
or sized. Source terminal coordinates and input hashes are in the generated site
report. Pipe supports shown are placement envelopes, not a stress/support design.

Fuel preparation is a separate envelope across the east/northeast service yard,
with its receiving opening facing the existing reactor access approach. Its
process, throughput, inventories and material-handling interfaces remain to agree.
No fuel process or transfer pipe is invented in this draft. The common pad datum
is illustrative; future civil grading must reconcile the reactor sub-floor with
site access. Both footprints and heights are provisional under D-023.


## Preliminary Rankine-cycle interface — 11 October 2026

The [first cycle case](../power-plant/calculations/power-cycle/README.md) retains 24 MPa,
830 K steam and 560 K feedwater at the generator interface. Current water properties
give 711.67 kg/s total versus the older 711.56 kg/s worksheet value; no pipe
geometry changes have been made. The main-steam-reheat branch is inside the power
plant boundary, so its flow is part of the existing steam-header duty. No extra
salt connection is introduced. The 5 kPa condenser rejects about 793 MW in this
conditional case. Turbine wetness, pressure-loss budgets, station auxiliaries,
heat sink and equipment dimensions must be resolved before validating the
provisional turbine-building envelope. About 690 MW is gross generation, not net
export and not a replacement for the project's 600 MWe design target.


## Selected reheat interfaces — 11 October 2026

The selected cycle (D-026) preserves the steam-generator main-steam/feedwater
interfaces but changes the internal power-plant arrangement: HP exhaust at
2.8 MPa, hot reheat at 2.66 MPa and 510°C, and about 26.28% of main flow diverted
to the reheater heating side. Its 24 MPa heating return is 380°C before throttling
to HP heater 4. Reheater duty is about 252.5 MW. No new salt route is required.

The 20/30/35°C cooling cases give condenser duties about 804.5/826.5/837.6 MW.
These supersede the first-cycle thermal loads for subsequent equipment sizing;
the original results remain historical comparisons. Cooling control must support
the provisional 5 kPa pressure floor. Reheater/LP exhaust ducts, heater shells,
condenser geometry, cooling control and maintenance envelopes remain to size
before validating the turbine building. See [selected cycle](../power-plant/calculations/power-cycle/README.md#selected-working-cycle--11-october-2026).


## IF-007: Power-cycle equipment and building layout

11 October 2026. [D-027 equipment sizing](../power-plant/calculations/power-cycle/equipment-sizing-notes.md)
provides conditional equipment envelopes, pipe bores and storage elevations for
the next turbine-building arrangement. Keep bores distinct from metal/insulated
ODs, heat-transfer area distinct from footprint, and blade-tip diameter distinct
from casing size. No geometry has been changed from these results.

The proposed BFP pressure budget requires a generator steam outlet above the
previous 24 MPa interface to preserve 24 MPa at the turbine after piping loss.
Reclose the cycle and reconcile the MSU steam-generator pressure-drop allocation
before changing IF-001 or the displayed performance. A 14 m deaerator level also
requires more condensate-pump pressure than the former 0.72 MPa discharge.

## Turbine-hall internal routing — 11 October 2026

The [first routing draft](../power-plant/geometry/docs/turbine-piping.md) keeps the
existing steam/feedwater terminal coordinates and conditional jacket dimensions.
Internal nozzles, collector sizes, walls and insulation are geometric allowances.
The below-floor condensate collector requires civil/NPSH review. Existing east
feedwater piping leaves 4.70 m underside clearance against a 5 m aisle reservation;
this is an open interface constraint. IP–LP routes of 71.6/56.3/41.3 m require
revisiting the earlier 40 m pressure-loss screen, and overhead turbine-maintenance
paths need review. This routing does not update the thermodynamic calculation.

HP/IP graphics correction: the combined train reservation is now divided into
labeled HP and IP sections. Main admission and cold-reheat outlets connect to HP;
hot-reheat returns and LP crossover outlets connect to IP. This fixes ambiguous
stage-port placement in the first piping graphic without changing the cycle basis.

D-032 supersedes the retained diagonal site-terminal coordinates above. The reactor
outlet positions/tangents stay fixed; external bends turn both lines onto the same
wall-normal approach. Turbine centre is (−66, 0) m; both internal-interface world
positions are X=−39 m, Y=−4.19484 m, at the existing elevations (steam Z=6.4 m,
feedwater Z=−3.78 m). Position and tangent matching is asserted during site build.
The wall bay is shifted within the turbine east wall to suit the aligned approach.

D-033 refines the D-032 external approach with two 45° offset bends per pipe.
Parallel westward end runs require a separate 20° alignment turn at the original
reactor-side outlet, just outside the reactor. Only the site copy of each building
connection is extended; upstream routes and the existing reactor wall penetration
are retained. Building positions, turbine interfaces, elevations and pipe dimensions
are unchanged. Bend intersections are approximately (−27.2, −8.89252) and
(−31.89768, −4.19484) m; these are control intersections, rounded by the model.

## Reactor catwalk and absorber services — D-034

The 12 October 2026 installation draft uses a shared expanded-metal annular deck,
radii 4.95–7.15 m, at Z=−1.20 m (7.90 m above the equipment floor). Six modules at
radius 6.60 m align with absorbers 1–6 at 45° + 60° increments. Four external tubes
per absorber retain two 25 mm and two 50 mm ODs, provisionally 2 mm walls, and
connect the actual spider stubs to the module base. The route rises through bored
removable insulation inserts, turns down inside the catwalk and continues beneath
the deck. Visible coupling allowances identify removable spider-side jumpers;
detailed remote disconnects and thermal treatment are unresolved. This revises
the former three paired platforms. Structural load rating, access stairs and
complete lifting clearances remain to establish. Site snapshots still reference
the previous installation until explicitly refreshed.

## Sector-to-maintenance-tank services — D-035

The 12 October 2026 layout connects each sector's three 25/50 mm service pairs
to one dedicated fuel-maintenance tank. Provisional assignment: sectors 1–6 to
tanks 6, 1, 2, 3, 4, 5 respectively. All 36 lines start at the existing plug stubs;
tank roof nozzles are new layout allowances. Bored removable thermal inserts and
cap-side disconnect allowances retain the intended maintenance sequence. Routes
sweep under the catwalk before turning down to tank roof connections. Tube sizes
are inherited from the core model, including provisional 2 mm walls; fuel-transfer
operation, thermal treatment, valves, supports and tank internals are not resolved
by these graphics. The earlier site scene remains unchanged until refreshed.

D-036 doubles absorber tank envelope volumes to 0.643398 m³ each (0.806349 m
diameter × 1.259921 m cylinder height). Tank bottom connections, module positions
and catwalk footprints stay fixed; control boxes rise 0.259921 m. Account for the
increased eventual tank/salt loads when sizing module supports; usable capacity
is not established by this geometric revision.

## Paired absorber reservoirs and gravity-drain routing — D-037

Owner-approved 12 October 2026: two reservoirs and two independent modules per
absorber (12 of each). Large 50 mm spider lines connect to reservoir bottoms;
reservoir tops and the separate 25 mm spider lines connect to their matching
modules. No shared absorber-salt manifold is introduced. Catwalk Z rises from
−1.20 to +0.50 m; outer radius grows to 7.35 m, inner radius stays 4.95 m.
Reservoir bottom Z=1.05 m provides 2.70 m fall to the existing spider terminals.
External drains have continuously descending rounded paths; internal inherited
paths are checked for no upward step. Pressure/gas displacement and drainage
rates are not established by that geometric check.

Reservoir dimensions reuse 0.80635 m diameter × 1.25992 m height provisionally;
capacity is not sized against required absorber inventory. Existing module tanks
retain D-036 dimensions. New reservoir insulation is a provisional 100 mm with
1 mm cladding and electric heating allowances; individual service insulation
is provisionally 50 mm, with a removable common enclosure around close-pitch
spider tubing. These values reserve space, not thermal performance. Structural
ratings, access stairs, supports, heater duty, controls and handling sweeps remain
open. See the [installation guide](../site/reactor-building/geometry/docs/installation.md).

## D-038 — Compact heated bundles beneath liftable insulation

Owner-approved 12 October 2026: replace bulky service enclosures with compact
insulated tubes and open-bottom channels under the removable insulation covers.
Only the large absorber salt lines are heated; paired gas lines share insulation.
Tank-top gas lines are insulated but unheated. All 36 fuel-maintenance lines are
heated, arranged in six insulated bundles retaining independent tube pairs.
Twelve reservoirs and twelve modules remain. Catwalk Z=−0.60 m is 1.10 m below
D-037; tank bottom Z=−0.05 m retains 1.60 m fall to spider terminals. No external
salt drain has an uphill segment. Fifty-millimetre bundle insulation remains a
visual allowance, not a thermal sizing result.

The intended mechanical access sequence lifts insulation before disconnecting
cap-side services. Installation cassette copies have open-bottom channels,
480 mm local top-up insulation strips, upper headers and channel-edge webs.
Nominal insulation depth above channels remains 512 mm; pickup heads/guides
extend 550 mm upward. New structural, mass and thermal assessment is required.
Pressure parts are unchanged. Selective tube, envelope and sampled cover-lift
checks do not qualify the full maintenance/operating sequence. Isolated reactor,
cover study and site snapshots are not automatically refreshed. D-037 remains
historical; its boxes and elevations are superseded by this decision.
See the [installation guide](../site/reactor-building/geometry/docs/installation.md).

### Removable cover interface with the rim collector

In the [current building model](../reactor/fuel-maintenance/geometry/docs/tank-air.md#removable-covers), all six covers lift within a radius of 4.390 m. The outlet insulation stays on the collector. The 750 mm two-bar interface and 40 mm pickup travel remain. [D-093](../calculations/geometry-reconciliation.md#removable-vessel-covers) raises the six moving tops by 260 mm, leaving 514 mm over the highest service recess. The pickup shoulders sit above the skin. The D-038 raised strips and extended guides describe an earlier installation. The standalone T-grid weight and thermal results require reassessment for the installed shapes.

## D-039 — Add stair access to the reactor catwalk

Owner requested a stairway on 12 October 2026. The draft uses three switchback
flights in the clear bay at radius 14 m and installation angle 210°. An
approximately 8.2 m bridge with two bends avoids the hot-salt riser and joins
the catwalk at 195° through a 1.30 m rail
opening between module stations. Independent columns carry the stair; no support
is attached to the vessel. The 8.50 m rise uses 48 equal 177.1 mm risers, 280 mm
going, at least 1.20 m clear width and two 1.20 m deep intermediate landings.
These dimensions and framing are provisional layout choices. Actual stair solids and 52 walking/headroom volumes reserve 2.10 m clearance
and are screened against existing equipment and services with all collections
evaluated. Side trusses indicate the provisional bridge support arrangement. Complete egress, strength, foundations, handrail
detail and operational access remain unresolved. The earlier D-038 checkpoint
is preserved; the site composition is not automatically refreshed.
See the [installation guide](../site/reactor-building/geometry/docs/installation.md#catwalk-stairway--12-october-2026).

## IF-004 update — Internal header and direct reactor exhaust (D-040)

Nine hot branches (three generators, six fuel tanks) now terminate in an internal
insulated header at Z=10 m. The reactor hot port remains unchanged, with a
straight 2 m duct from Z=−2.77 m to the aligned stack at angle 135°, radius 27 m.
The header uses a separate 2.4 m stack connection. Its provisional clear section
is 2.50 × 2.702 m, retaining the previous area for the generators' maximum heat
load. The two hot building-wall penetrations replace the former ten individual
hot branch crossings. Fresh-air interfaces are unchanged. Header metal,
insulation and cladding are separate inspectable geometry. Stack junctions,
flow sharing, support loads and natural-draft performance remain to qualify.
See [D-040](../decisions/index.md#d-040--internal-hot-air-header-and-direct-reactor-to-stack-exhaust).

## Auxiliary-service update — D-041, 12 October 2026

The working installation has three centred 1.8 m generator exhausts, a heated
50 mm OD reactor-bottom → pump → coolant-storage-bottom transfer line, and
350 mm provisional coolant-tank insulation with a 1 mm jacket. The tank is
raised 0.9 m for bottom access. The nitrogen subsystem is a provisional outdoor
liquid tank, ambient vaporizer, regulator panel and common 50 mm gas header;
three future takeoffs are capped. No consumer demands, storage capacity or
pump/vaporizer ratings are yet selected. See
[D-041](../decisions/index.md#d-041--larger-centred-generator-exhausts-and-auxiliary-supplies)
and the [geometry guide](../site/reactor-building/geometry/docs/installation.md#generator-exhausts-coolant-transfer-and-nitrogen-supply--12-october-2026).

## Maintenance handling interface — D-042, 12 October 2026

Fixed sector storage is removed in favour of a mobile upright canister/cart.
A separate platform at catwalk elevation provides one cover bay and one cap bay,
with a clear connecting aisle. The draft canister includes the modeled attached
core tubes and plug; its 6.33 m overall cart height has only 0.17 m clearance
under the existing door. Keep the loading station, door lane and vertical crane
approach available. Receiving frame loads, demountable access to tanks below,
canister shielding/cooling/containment and cart capacity remain unresolved.
See [D-042](../decisions/index.md#d-042--catwalk-level-laydown-and-mobile-sector-removal)
and the [installation guide](../site/reactor-building/geometry/docs/installation.md#maintenance-laydown-and-mobile-sector-canister--12-october-2026).

## Process-building interfaces — D-043, 12 October 2026

The owner requests attached off-gas treatment and adjacent fuel/coolant salt
preparation, with a separate off-gas release stack. Incoming salt canisters and
separate heated/insulated liquid fuel and coolant supplies are represented.
Both buildings are 5 m tall. The owner halved their plan dimensions to
10 × 11 m and 15 × 12 m (110 and 180 m²), and requested one shared service
duct for their separate gas/fuel/coolant lines. The duct clears the fresh-air
ring by 0.3 m underneath and remains below the 5 m roofs. Reactor gas collection and
liquid-supply terminals are reserved interfaces, not completed internal
manifolds. The displayed 150 mm gas line, 50 mm liquid tubes with 50 mm radial
insulation, equipment boxes, melting vessels and 0.8 m × 22 m release stack are
unsized visual allowances. Process chemistry, throughput, gas treatment,
monitoring/release criteria, shielding and containment remain to establish.
See [D-043](../decisions/index.md#d-043--attached-off-gas-and-fuelcoolant-salt-preparation-buildings)
and the [site guide](../site/service-buildings/geometry/docs/site-study.md#attached-off-gas-and-salt-preparation-buildings--12-october-2026).

## Fuel supply and radioactive return interfaces — D-044, 12 October 2026

The owner requests a horseshoe fuel-handling area around a central observation
post, with outer observation/manipulation areas, and adds removal of radioactive
fuel for recycling. The [floor-plan study](../reactor/fuel-maintenance/geometry/docs/fuel-handling-study.md)
reserves separate fuel-supply and radioactive-return connections in the shared
service passage. Return-line size, inventory, shielding, containment and remote
maintenance are unresolved; the prior supply-line allowance must not be treated
as return-line sizing.

The proposed 28 m span / 8 m height fuel building and separate 12 × 12 × 5 m
coolant annex are layout-study dimensions only. The 1.5 m shielding bands are
reference-inspired placeholders. D-043 remains the saved Blender geometry;
D-044 records the next design direction and floor-plan option.

### D-044 clarification after presentation review

Conversion of incoming spent fuel belongs in a separate building. The building
under discussion refines converter-produced crude salt and recycles returned
WISTR fuel. Its liquid-processing arrangement does not inherit EBR-II equipment
stations or dimensions. The 28 m / 8 m horseshoe and seven bays remain a
reference-only comparison; replacement building sizes are unresolved. See the
[presentation review](../fuel-cycle/design/conversion-refining-review.md).

## Rectangular layout reservations and paired fuel lines — D-045

The owner accepts simple, revisable envelopes: converter 20 × 15 × 8 m;
refining/recycling 15 × 12 × 5 m; off-gas 10 × 11 × 5 m. Camera observation is a
working concept; the horseshoe and window arrangement are no longer requirements.
Separate fuel supply and used-fuel return are shown through the shared duct.
D-046 extends the reactor-side tie-ins to storage; the refiner return endpoint remains reserved. The new return's jacket envelope is borrowed for visibility, not calculated or qualified.
See [D-045](../decisions/index.md#d-045--rectangular-process-building-reservations-and-fuel-supplyreturn).

## Low storage interfaces — D-046

The shared-duct fuel supply/return now connects to an insulated valve-box reservation, then six individually routed pairs to low inner-end ports on the six maintenance fuel tanks. Existing sector-to-tank bundles are retained. The coolant supply connects to a separate bottom nozzle on the coolant tank, adjacent to the existing reactor-transfer port. All new routes are shown insulated and heat traced; long fuel/coolant runs are centred 0.20/0.40 m above floor, with raised duct/header transitions.

The 50 mm tube and 50 mm radial insulation are inherited visual allowances. The valve-box envelope is 1.6 × 3.0 × 1.14 m; internal valves, operating sequence, transfer duty and pressure/thermal qualification are not specified. See [D-046](../decisions/index.md#d-046--low-insulated-storage-distribution) and the [model guide](../site/service-buildings/geometry/docs/site-study.md#low-insulated-salt-distribution--d-046).

## Fuel pressure and supply-gas interfaces — D-047

Three pressure servers serve maintenance-tank pairs F1/F2, F3/F4 and F5/F6. Each tank has one 25 mm OD supply/off-gas pair to its server. Common supply/off-gas headers run through the shared duct and branch three ways. The draft retains the prior off-gas trunk envelope, uses provisional 25 mm radial insulation on new gas tubes, and leaves the gas tubes unheated. Server proportions follow the absorber-module visual envelope; no gas duty, pressure rating or internal control design is selected.

The nitrogen tank and vaporizer now stand beside the off-gas building at (−10, 30) m. Their gas outlet feeds a separate supply-interface enclosure in that building, then the supply header to the pressure servers. The old reactor feed/header and its wall sleeve are removed from the site copy. See [D-047](../decisions/index.md#d-047--fuel-pressure-servers-and-nitrogen-supply-through-off-gas-building) and the [current graphics](../site/service-buildings/geometry/docs/site-study.md#fuel-pressure-servers-and-nitrogen-relocation--d-047).

### Paired fuel insulation — D-048

Fuel in/out now share a continuous heated and insulated jacket from refining to the distributor and on each of its six tank branches. The draft uses two 50 mm OD tubes at 80 mm spacing, 50 mm minimum insulation and 1 mm cladding (236 mm overall). Long fuel runs are centred 0.18 m above floor; coolant remains at 0.40 m. These are visual allowances; heater duty and thermal/pressure/support qualification remain open. See [the current routing and cutaway](../site/service-buildings/geometry/docs/site-study.md#common-heated-fuel-bundles--d-048). This supersedes the separate fuel envelopes and 0.20 m fuel elevation recorded in D-046.

### Internal cold-air distribution — D-049

The current site moves fresh-air distribution into a floor-level steel duct inside the reactor wall. Ten equipment branches connect internally; the outdoor intake and a sealed 5.5 m doorway gap remain. Nominal clear area is retained at 6.25 m², with local offsets around columns. Airflow, effective area through offsets, pressure loss and structural/support design remain provisional. See [the current layout](../site/service-buildings/geometry/docs/site-study.md#internal-fresh-air-duct--d-049).

### Generator air-inlet revision — D-050

12 October 2026. The owner requests columns on both sides, three outdoor air intakes near the generators, centered generator-side butterfly-valve boxes, and inlet area equal to 75% of exhaust area. D-050 completes all 18 column positions (20° spacing) while retaining the cutaway wall, and replaces the single south inlet with short inlets at 190°, 70° and 310°. The owner subsequently requested lowering the three valve boxes: centers are now **1.35 m above floor**, horizontally centered on the side, with approximately 0.37 m clearance beneath each box. Short level branches replace the tall risers.

The area ratio uses clear bores: 1.794 m exhaust bore → 1.55365 m inlet bore (1.55965 m OD with provisional 3 mm wall). Outdoor intakes use the same diameter as a layout allowance. Air paths clear selected piping and stair envelopes; the coolant supply drop shifts to (3.8, 16.5) m. Both headers recess around columns. A local cold-header outer-wall pocket at 340° preserves coolant-tank clearance but reduces local passage below the 6.25 m² nominal section. Airflow, local losses, support/structural design and complete access remain unqualified. See [the current model guide](../site/service-buildings/geometry/docs/site-study.md#generator-air-inlets-and-complete-column-layout--d-050).


## Resolved coolant assembly interface — D-052

13 October 2026. The three main coolant legs now resolve from Python authoring into a detached, literal static-graphics document. Components declare parents, local metre/degree transforms and named ports; resolved data carries world transforms, connected route endpoints and fluid direction separately from curve ordering. The same document can pass directly to Blender or round-trip through TOML. The P&ID's directly authored TOML remains a separate schema with shared identifiers.

The first mapping uses SG/P-101, 102 and 103 for the existing graphics pairs 1, 2 and 3 (180°, 60°, 300°). Reactor H/C aliases follow these legs; native terminal mappings are recorded in the generated document. An optional comparison checks seven equipment identifiers, six main-line dimensional specifications and each represented flow segment against the P&ID. It does not infer engineering properties from a mesh or overwrite disagreeing inputs.

See [the authoring and exchange contract](../geometry/docs/assembly-models.md) and [D-052](../decisions/index.md#d-052--python-authored-assemblies-with-resolved-toml-exchange). This is graphics interoperability, not a SAM/OpenMC/CFD coupling or a qualified common engineering model. Unmigrated systems retain their current interfaces.


## Shared engineering source — D-053

The [main coolant engineering model](engineering/README.md) now supplies seven equipment identities, six process connections, conditional main-pipe dimensions and normal-case inputs to both the P&ID and the Python graphics author. This replaces the D-052 independent-source relationship for that subset. View adapters retain their own geometry/layout and reject incompatible topology. The shared source and adapter hashes accompany generated outputs; worksheet hashes pin the reviewed calculation revision. Existing Hurmet documents remain the calculation sources. Automatic calculation exchange and SAM/OpenMC/CFD adapters are not implemented.


## Reversible coolant transfer — D-054

P-401 is an owner-specified reversible positive-displacement pump. Existing L-401/L-402 connects reactor bottom ↔ pump ↔ coolant-storage bottom for drain and refill. Stable ports `reactor_side` and `storage_side` replace fixed suction/discharge naming in the P&ID. PT-401D remains on the storage side and changes functional role with flow direction. Storage/transfer has not yet migrated into the shared main-circulation model. Pump duty, detailed construction, full-loop drainage and valve/vent/protection arrangements remain open.


## Coolant tank pressure and common tee — D-055

Preparation provides G-401 pressure gas to TK-401 top. L-402 and reversible preparation line L-403 meet at low-point tee J-401, with one L-404 branch into the tank bottom. Tank pressurization returns coolant to preparation; after emptying, gas sweeps the same bottom branch and L-403. Reactor/SG drainage remains a separate P-401 operation. New line sizes and gas pressure/control functions remain open. P&ID topology now supersedes the old two-bottom-port drawing; Blender routing has not yet been updated.


## Coolant gas interface — D-056

SG-101/102/103 top gas ports connect through G-101/102/103 and valves V-101G/102G/103G to common H-401; G-400 links the header to coolant preparation. Bidirectional flow vents displaced gas during fill and admits replacement gas during drain. TK-401 has a separate valved G-402 return to this same header. G-401 remains its separate pressure supply. This system is independent of fuel off-gas treatment. Gas dimensions, pressures and detailed gas-valve state sequencing are open; these additions are currently schematic only. Agreed liquid-transfer states are in the P&ID source and operating-state record.

## Coolant gas and expansion interface — D-057, 14 October 2026

The current P&ID replaces D-055/D-056's G-401 with the common preparation gas path G-400 / H-401 / G-402. Three nominal SG gas-collection vessels remain continuously connected upstream of their gas isolation valves, with pressure and level indication. One common pressure-control station at coolant preparation supplies and receives gas; fuel off-gas remains separate. Normal circulation keeps SG gas valves open and the TK-401 gas valve closed. Intermittent P-401 transfers to/from TK-401 accommodate most expansion/contraction; transfer triggers, usable storage capacity, pressure settings and independent protection remain unresolved. See the [current operating states](pids/coolant-system/operating-states.md). This gas/expansion revision is P&ID-only pending physical layout; no Blender rebuild is included.


## Coolant pressure and SG leak interface — D-059, 14 October 2026

Approximate normal coolant pressure is 1 bar(g) at the SG tops; lower operation may be considered. P-401 adjusts circuit inventory to set SG accumulator levels, while the common gas station controls pressure. TK-401 is normally nearly empty for expansion. The SG design intends steam-side leakage into the air side, not directly into coolant; air-space response and discharge remain to be developed. Return of coolant overpressure to TK-401 is a proposal only: the normal closed transfer valves preclude crediting the existing route. Tank gas displacement/backpressure and an available return path require review. No new relief hardware, setpoints or graphics routing are adopted.


## Normal coolant pressure screen — 14 October 2026

The [pressure screen](../heat-transport/coolant-circuit/calculations/coolant-pressure-check.md) reads current assembly port elevations and shared duty inputs, retaining 1 bar(g) at a provisional casing-top reference. The actual accumulator salt level and SG-top pressure connection must be reconciled. Unknown loss allocation gives pressure ranges; neither these nor the older 1 MPa(g) pipe-wall screen establish design/relief pressure. Tank pressure is separate while isolated. The owner defers SG failure assessment; no failure protection, geometry change or relocation is added.


## Core loss and SG flow reconciliation — D-060, 14 October 2026

The owner-selected UM case is 18,500 kg/s total through the core at 810–890 K, with confirmed 3.4 m active height. The [core estimate](../reactor/core/calculations/core-coolant-loss-check.md) gives approximately 62.7 kPa passage-plus-end loss under its stated assumptions. The previous shared main-coolant case and SG/pump/profile sheets use 22,699 kg/s total at 810–875 K. Reconcile these before inserting core resistance into the loop pressure balance or resizing pumps. Tube count/bore area also differs from the report's stated total area; no geometry change is adopted.


## Itemized coolant pump duty — 14 October 2026

The [itemized hydraulic estimate](../heat-transport/coolant-pump/calculations/coolant-pump-itemized-check.md) reconciles pump-power arithmetic to the D-060 UM case without a blanket 50% multiplier: 18,500 kg/s total, 810–890 K, approximately 230.7 kPa per circulation path and 3.355 MW total electrical at assumed efficiencies. SG internal tube geometry is retained; its thermal performance at this case remains unresolved. The shared engineering normal case and graphics/P&ID adapter now adopt these values under D-061 below. No new motor rating or pressure rating is adopted.


## Itemized normal pressure profile — 14 October 2026

The [current pressure calculation](../heat-transport/coolant-circuit/calculations/coolant-pressure-check.md) now imports the UM-flow itemized loss budget and assigns each loss once around the loop, with three case closures checked. At the 1 bar(g) SG-top reference, base pump suction/discharge are 1.66/3.82 bar(g) and reactor bottom-plenum midpoint is 4.25 bar(g). Mean-density hydrostatics and unresolved reference-level/collector geometry remain explicit. Previous broad loss-allocation pressure bounds are archived. Shared P&ID/graphics numerical duty has not been updated; no pressure rating or protection function is adopted.

## Adopted normal coolant hydraulics — 14 October 2026

**Historical D-061 values below; D-063 supersedes the SG geometry, pump duty and suction pressure.**

D-061 adopts the UM hydraulic case into the shared engineering model, P&ID equipment register and graphics duty metadata: **18,500 kg/s total**, three equal 6,166.67 kg/s legs, **810–890 K**, and **3.4 m active core height**. At 810 K, pump-inlet density is 1,656.3245 kg/m³ and volume flow is **3.7231 m³/s per pump**. Full itemized loop loss is **230.681 kPa** (14.202 m cold-salt head), with **1.074 MW shaft / 1.118 MW electrical per pump**, **3.355 MW electrical total**. No SG-loss multiplier remains in the active adapter.

Normal station pressures retain the checked mean-density screen: SG tops 1 bar(g), pump suction/discharge 1.660/3.823 bar(g), reactor bottom-plenum midpoint 4.254 bar(g). Pump differential head is distinct from the static-pressure difference between ports at different heights. These values are not design pressures or relief settings.

The **2 MW motor reservations**, casing dimensions, pipe dimensions/insulation and building layout remain unchanged. Existing saved Blender scenes remain snapshots; the resolved coolant document is updated without a full Blender rebuild. SG tube geometry is retained and its 500 MW per-generator duty remains a target; SG thermal rerating, fitting losses, roughness, supplier pump curves/efficiency and NPSH remain provisional. Insulation/wall worksheets retain their earlier screening cases and need review against 890 K; adoption does not requalify them. Tank relocation and SG-failure/relief assessment remain deferred.

## High-level SG coolant relief interface — D-062

14 October 2026. The owner selects one dedicated high-level coolant-side emergency relief connection on each SG, separate from the normal gas-collection/pressure-control piping. Add shared ports `SG-101/102/103.relief_high`, lines L-101R/102R/103R, and rupture-disc concepts RD-101/102/103. No intervening isolation valves are included. Discs are normally intact and remain open after actuation; they are not operable valves in the normal state table.

The requirement is to preserve reactor coolant inventory and prevent continued gravity drainage or siphoning after relief. A high takeoff alone does not prove retention during pressure-driven two-phase discharge. B-501 is an unresolved receiving-system interface with three separate terminations; it does not select a common header, number of receivers, pit, or vent route. No cold-leg downward dump is adopted.

Exact elevations, burst differential pressure at actual disc temperature, flow area/capacity, expelled salt volume, receiving/venting arrangement, backpressure, freeze protection, burst detection/response and subsequent cooling remain unresolved. Detailed SG-failure/transient assessment remains deferred. P&ID sheet 5 records the concept; sheet 1 cross-references it. Physical 3D nozzles/routing remain pending; no Blender rebuild or pressure-calculation change.

## D-063 — Updated steam-generator and normal hydraulic basis

D-063 adopts the newer `counterSG.xlsx` geometry: **4,902 salt tubes per SG, 20 mm ID / 24 mm OD and 11.920866 m calculated active length**, provisionally used as straight hydraulic length. The 6,536 steam tubes are a separate bank. The 17 m casing, 18,500 kg/s total flow, 810–890 K temperatures and 3.4 m active core remain unchanged. Salt inlet/outlet labels were corrected to 890/810 K; numeric cells and formulas are unchanged.

At the retained flow, mean SG tube velocity is 2.451 m/s. SG tube friction is **70.491 kPa**, or **87.004 kPa including tube ends and collector allowances**. Full-loop pump rise is **172.162 kPa** (10.599 m cold-salt head). Per pump: **801.2 kW shaft / 834.6 kW electrical**; three-pump total **2.504 MW electrical**. Fitting sensitivity is 2.241–3.065 MW, not a certified range. The prior D-061 total was 3.355 MW.

With 1 bar(g) at SG tops, suction is **2.246 bar(g)**, discharge **3.823 bar(g)**, and reactor bottom-plenum midpoint **4.254 bar(g)**. Lower SG resistance raises suction and reduces required pump rise by matching amounts; downstream pressures stay unchanged in this fixed-flow, mean-density screen.

The revised inventory is approximately **452.3 m³**, including **55.1 m³ in all three SG tube banks**. At 890 K, the fixed cold-fill charge requires 478.7 m³, or 526.5 m³ including 10% inventory allowance. The already-selected 8.2 × 16 m storage reservation provides 622.1 m³ working acceptance under existing allowances, leaving 95.6 m³. Tank placement remains pending; the smaller saved Blender tank remains a historical layout envelope.

The shared TOML, P&ID and resolved graphics duty metadata use the checked revision. Existing 2 MW motor reservations and physical equipment/pipe envelopes are retained. Actual SG contact conductance, hydraulic extensions, local coefficients, roughness and pump curves/NPSH remain provisional. No protection setpoints, relief capacity or SG-failure assessment are established. Older Generator sizing and Brayton worksheets remain explicitly historical cases.

## Coolant gas return — D-083

[Sheet 3](pids/coolant-system/README.md#coolant-gas-return) and [Blender scene 15](../geometry/docs/coolant-pid-3d.md#coolant-gas-return) use the following connections.

| Line | Connection | Service |
| --- | --- | --- |
| N-603 | H-601 → B-401 | Clean nitrogen makeup to coolant preparation |
| G-400 | H-401 ↔ B-401 | Bidirectional coolant gas connection |
| G-403 | B-401 → B-404 | Dedicated coolant gas return to the Gas Management and Treatment Building |

B-602 remains the building's clean nitrogen distribution point. B-404 identifies a separate receiving point. The model ends there.

## Coolant pump seal connections — D-089

[Coolant Sheet 6](pids/coolant-system/README.md#coolant-pump-seal-gas) uses N-604 from J-600 to H-604. Branches A, B and C feed the seal cushions of P-101, P-102 and P-103, respectively. The matching G-404 branches collect leakage above each seal and join H-404. G-404 ends at B-404.pump_seal_return. G-403 retains B-404.coolant_return. Both connections end at the receiving boundary.

[D-090](../decisions/index.md#d-090--mechanical-pump-seal-regulation) adds PDCV-604A/B/C on the matching N-604 branches. Each mechanical regulator references its own pump's coolant pressure and downstream nitrogen pressure. The drawing shows the sensing functions only. Physical pickups and settings remain open.
