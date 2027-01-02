# Decision record

## D-001 — Start with a local project hub

Date: 2026-10-10

Context: The project includes a growing publication history, university analysis, mechanical graphics, and a student steam-generator project.

Decision: Establish `fastSalt` locally as the central documentation and coordination repository. Keep TextualGraphics and its approved baselines intact. Record the university repositories when their locations are available. Establish a steam-generator repository after checking for existing student work.

Source: Project-owner agreement in the project conversation and creation of the local fastSalt folder.

Consequences: This initial repository contains Markdown documentation and links to existing sources. It does not publish files or create a GitHub organization.

## D-002 — Markdown is the editable documentation source

Date: 2026-10-10

Decision: Maintain project prose and the curated publication index in Markdown. Generate HTML views only when useful. Keep machine-generated file inventories separate from the curated bibliography.

Source: Project discussion comparing Markdown with the initial HTML publication index.

Consequences: Avoid independently editing duplicate Markdown, JSON, and HTML versions of the same publication record. The earlier HTML/JSON inventory is a historical first-pass aid in TextualGraphics outputs.

## D-003 — Prefer Hurmet for official calculation results

> [D-097](#d-097--engineering-calculations-and-reports) supersedes this choice for new engineering studies as of 1 January 2027.

Date: 2026-10-10

Context: The project owner compared Calca, Hurmet, and Pluto using the same generator-sizing worksheet. Hurmet better fits the preferred workflow for developing and communicating estimates, while its Markdown source can be versioned.

Decision: Use Hurmet Markdown (`.md`) as the preferred official format for calculation results wherever practical. Calca, Python, Julia, and specialist analysis tools remain acceptable working tools. Where Hurmet is unsuitable, retain the reproducible source and link a readable summary rather than requiring a duplicate calculation implementation.

Responsible participant: Thomas Wielenga, project owner.

Source: Project-owner instruction: “I think we should officially have results in Hurmet if possible. It can be versioned and displayed as markdown.”

Affected work: Published project calculation worksheets, including the steam-generator calculation and proposed student deliverables. Existing university solver workflows and original research reports retain their own formats.

Consequences: Version the editable Hurmet source and save recalculated results. Generic Markdown viewers can show prose and source text but do not provide Hurmet's live calculations or full mathematical rendering; use Hurmet or generated HTML/PDF snapshots for those views. Record input provenance, checks, software versions, and preliminary/reviewed status. A format choice does not validate a calculation. See [calculation conventions](../calculations/README.md).

The Pluto conversion is a comparison experiment; there is no requirement to keep it or the Calca and Hurmet versions synchronized as parallel official worksheets.

## D-004 — Rename the graphics repository to fastSaltModels

Date: 2026-10-10

Context: The graphics work has developed from a general Python/Blender experiment into models of WISTR and the Fast Salt System installation.

Decision: Rename the existing local `TextualGraphics` repository folder to `fastSaltModels`, preserving its Git history, tags, approved baselines, and working outputs. Keep `fastSalt` as the documentation and coordination hub and PracticalMechanicalSimulation as a separate project. The internal Python package remains `textual_graphics`.

Source: Project-owner approval to change the graphics repository name.

Consequences: Update sibling documentation links and the app's project-folder setting. Earlier references to TextualGraphics describe this same repository under its former name. No new repository or public remote is created by this rename.

## D-005 — Revise the installation layout and pump allowance

Date: 2026-10-10

Decision: Place the reactor concrete well directly on the sub-floor, use three
17 m steam-generator casings with both salt manifolds on the right and water/steam
manifolds on the lower/upper left, add three cold-leg pumps, common secondary
headers exiting the building, and six external absorber supply/control envelopes.
Right/left are viewed from the reactor toward each generator. Remove building
circumference railings and increase building height to accommodate the generators.

Responsible participant: Thomas Wielenga, project owner. Source: explicit layout
instructions and clarification of viewing convention and external absorber modules.

Affected work: installation graphics and interfaces IF-001/IF-003. The isolated
reactor baseline, original generator worksheet, and historical analyses are retained.

Provisional implementation: raise the building, crane and stacks 7 m; use the
original generator pressure-loss duty plus 50% at unchanged flow, then assume 80%
pump and 96% motor efficiencies. Reserve a 2 MW motor per leg. Physical equipment
envelopes, header diameters and storage relocations remain draft choices for review.
See the [pump estimate](../heat-transport/coolant-pump/calculations/Coolant%20pump%20estimate%20-%20Hurmet.md)
and [installation guide](../site/reactor-building/geometry/docs/installation.md#earlier-layout-revisions).

## D-006 — Use a single-floor equipment layout

Date: 2026-10-10. This revises the placement/orientation portions of D-005.

Source and responsible participant: Thomas Wielenga's explicit request to rotate
the generators 90°, remove the intermediate floor, give pumps bottom suction and
raised supports, support generators from the floor, align lower manifolds and
pump outlets, put storage on the floor, and raise absorber supports to vessel-top
level. Affects installation graphics and interfaces IF-001/IF-003.

Implementation: salt manifolds face inward; water/steam face outward. Generator
centres are at radius 10 m, 0.7 m outward from the preceding draft. Provisional
steel frames raise generator bottoms 2.1 m and pump casing bottoms 2.4 m above
the sub-floor. Pump outlets align with lower manifolds; generator return still
feeds pump suction, preserving circuit direction. Absorber platform tops match
the vessel-top datum. Storage rests on the floor. The existing building envelope,
2 MW motor allowance and approved reactor baseline are retained.

Consequences: updated draft views supersede the previous intermediate-floor
layout. Support member sizing and piping pressure losses remain to develop.
See the [current installation guide](../site/reactor-building/geometry/docs/installation.md).

## D-007 — Lower generators, stacks and crane

Date: 2026-10-10. Revises the generator supports and building elevations in
D-005/D-006; their records remain as earlier layout decisions.

Source and responsible participant: Thomas Wielenga requested floor-level stack
bases, 5 m generator-to-hoist clearance (clarified as underside of hoist body),
and then floor-mounted generators to simplify pump inlet connections. Affects
installation geometry and interfaces IF-001/IF-003.

Implementation: remove 2.1 m generator frames; casing bottoms meet Z=−9.1 m.
Cold manifolds feed level suction runs at Z=−7.9 m with two bends into the raised
pumps. Side discharge still returns salt to the reactor. Generator top covers
are Z=8.03 m and hoist body underside Z=13.03 m; the crane runway is Z=12.005 m.
Roof and crane are lowered 9.295 m relative to D-005/D-006, giving a 31.905 m
building envelope including the lower level. Stack base bottoms meet the floor;
the 35 m tubes stand on 1 m bases. The hook is depicted raised.

Checks: world-space mesh bounds verify generator/stack floor placement and 5 m
hoist-body clearance; pipe endpoints and two-bend suction topology are checked.
These are visual layout checks; pumping duty and equipment ratings are unchanged.

## D-008 — Widen installation and combine cooling-air headers

Date: 2026-10-10. Source and responsible participant: Thomas Wielenga requested
more space, one large exhaust stack, a high hot-air manifold, and fresh-air
connections to the reactor, fuel maintenance tanks and steam generators. He
explicitly approved a **36 m** building diameter for the draft.

Implementation choices for review: generator radius 12 m; fuel tank pair radius
10.8 m; pumps moved outward 2 m; secondary header radius 15 m. The hot-air ring
is inside the wall at Z=10 m, above generators and below the crane. A fresh-air
C-header sits low outside the wall to free the equipment aisles and leave space
around the single rear stack. Reactor crossovers attach to the actual hood
stubs and are marked removable. All ten items have hot and fresh connections.
Provisional diameters: stack 3.6 m, hot ring 2.4 m, fresh header 2 m. The existing
5 m generator-to-hoist-body clearance and floor-level equipment remain.

Affects IF-001/IF-003 and introduces IF-004. The new generated folder is
`outputs/installation-air-layout`; preceding drafts are preserved. Geometry
checks cover connection topology and selected clearances; no air-flow, thermal,
natural-draft, structural or complete maintenance-path analysis is implied.

## D-009 — Draft exterior concrete air plenums

Date: 2026-10-10. Source: Thomas Wielenga requested exterior concrete rings for
fresh air at the bottom and hot air at the top, with the upper ring connected
to the stack. He also raised an under-floor supply plenum as an alternative.

The draft implements full hollow exterior rings, each with provisional 3 × 3 m
gross section and 0.25 m skins, attached to the 36 m building shell. Their outer
diameter is 42 m. The fresh ring rests at the floor; the hot ring ends at the
roof springline. Stack radius becomes 24 m. Air branches remain connected to
the reactor, three generators and six maintenance tanks. The reactor's current
hood flow and removable connections are retained. Affects IF-003/IF-004.

The rings are architectural envelopes; structural action, reinforcement,
thermal protection and airflow performance remain unverified. Strengthening
is not an adopted calculation result. The floor-plenum alternative remains
unimplemented pending comparison of access, drainage, foundations and revised
reactor/outer-hood airflow. Earlier round-duct drafts are preserved.

## D-010 — Keep air risers inside and clear the cold ring with feedwater

Date: 2026-10-10. Source: Thomas Wielenga requested the hot manifold below the
crane, equipment air connections rising inside the wall and penetrating only at
the ring, and the cold-water inlet crossing above the cold-air manifold.

The hot concrete ring is lowered to Z=8.5–11.5 m, leaving 0.205 m below the crane
runway underside. Both sets of equipment air routes now cross the wall
horizontally through their rings' inner webs: Z=10 m hot and Z=−7.6 m fresh.
The former external risers and ring-floor/roof entries are removed. Feedwater
rises inside before its external connection, placing the pipe underside 0.5 m
above the lower ring roof. Its distribution header and generator ports stay at
the existing low elevation. Affects IF-001/IF-003/IF-004 and supersedes these
placement/routing portions of D-009.

Checks cover twenty connected air routes, inside-wall riser envelopes,
ring-level penetrations, hot-ring crane clearance, and the raised feedwater
crossing. This remains a visual draft with provisional clearances.

## D-011 — Generator top air valves and half-pipe collectors

Date: 2026-10-10. Source: Thomas Wielenga requested hot-air outlets at generator
tops, boxes representing butterfly valves with ducts leaving their tops, and
half-pipe side manifolds replacing the series of right-angle branch pipes.

Implementation: each generator carries one 1.2 × 1.2 × 0.6 m valve-box envelope
on its roof and an upward hot-air outlet. Four D-section half-pipe collectors
attach directly to the casing. Short end transitions join the unchanged round
pipe terminals. The three branch stubs formerly on each collector are removed.
The crane and roof rise 0.6 m to retain the prior 5 m hoist-body clearance above
the new valve-box tops. The hot ring remains at Z=8.5–11.5 m, now 0.805 m below
the runway underside. Affects IF-001/IF-003/IF-004.

Checks verify twelve collectors, casing attachment, absence of old stubs,
terminal continuity, three roof valve boxes, upward air outlets and hoist
clearance. Internal manifolding, valve mechanism, wall thickness and losses
remain outside this visual draft.

## D-012 — Enlarge generator collectors and separate fresh-air inlets

Date: 2026-10-10. Source: Thomas Wielenga requested fresh-air entry on a side
90 degrees from the process manifolds, 50% larger manifold diameters, and
smoother pipe transitions. Affects IF-001/IF-004.

The four collectors per generator now have diameters of 2.1 m (both salt),
1.2 m (steam), and 0.75 m (feedwater). External pipe diameters and terminal
positions are retained. Smooth lofts and short round collars replace abrupt
transitions; secondary connections curve outward to match their radial pipes.
Fresh-air entries move to the perpendicular side opposite the pump, with an
initial approach normal to that casing face, then route to the low supply ring.

Geometry checks cover enlargement, terminal radii and tangents, floor clearance,
and perpendicular air entry. This is a visual revision; pressure losses,
collector internals and fabrication remain to be designed.

## D-013 — Shared absorber supports and equipment access beside sector storage

Date: 2026-10-10. Source: Thomas Wielenga requested larger combined supports
for each absorber pair and a building doorway near sector storage, interrupting
the fresh-air ring for floor-level passage. Affects IF-003/IF-004.

Three provisional 1.8 × 4.2 m braced steel platforms replace six separate
frames, keeping the module/deck elevation at Z=−2.02 m. A provisional open
4.5 × 6.5 m equipment doorway is placed at plan angle 18°. The wall and its
intersecting pilaster are cut. A 5.5 m minimum sealed-end gap in the fresh-air
plenum aligns with the door and a level apron. The fresh passage becomes a
continuous C shape connecting all existing branches; the hot ring is unchanged.

The straight access lane clears the existing coolant tank, so relocation is
unnecessary. Selective geometry checks do not establish vehicle swept paths,
site grading, door containment performance or support capacity.

## D-014 — Apply calculated pipe and insulation envelopes to the installation

Date: 2026-10-11. Source: Thomas Wielenga requested the Blender reactor-building
model be redone using the calculated pipe sizes and insulation, with building
resizing as needed. Affects IF-001, IF-003 and IF-004. Status: implemented draft
for review; the specific 42 m dimension is a provisional fit choice.

Use the four Hurmet wall/insulation worksheets as conditional visual inputs.
Keep distinct bore, nominal wall, bare OD and insulation OD, with separate metal
and insulation meshes. Enlarge the equipment shell from 36 to 42 m and exterior
ring envelope from 42 to 48 m. Move generators/storage outward, raise low salt
and water ports and pump frames, and route reactor fresh air underneath the
raised feedwater header. Retain the floor-mounted generators, exterior plenums,
open doorway and 5 m hoist-body clearance. The detailed source reactor is
preserved; adapt nozzle sleeves only in its installation copy.

The build records worksheet hashes and selective interference/connection/access
checks. It does not establish approved pressures/materials, structural span or
supports, thermal performance, complete lifting paths or pipework fabrication.
[Dimensions and checks](../site/reactor-building/geometry/docs/installation.md#insulated-process-piping--11-october-2026).

## D-015 — Develop a separate six-sector insulation cover with sliding pickups

Date: 2026-10-11. Source: Thomas Wielenga's cover and remote-lifting proposals,
followed by his choice to return from pivoting catches to straight sliding hooks
and authorization to proceed. Status: concept implemented for review.

Develop a removable thermal-cover subassembly in fastSaltModels, with its
requirements and interfaces in fastSalt. Keep the six pressure-retaining caps
separate. Cassette boundaries follow spider-leg centrelines. Reuse the common
two-bar lifting interface, with four captive shoulders that contact an internal
frame only during load take-up. A 40 mm stroke and 500 mm stone-wool allowance
are provisional model choices. Record stem positions visibly; do not treat them
as load confirmation. Reactor service penetrations, final seating and replacement
of the hood cooling circuit remain to be designed. No new repository is created.

[Assembly brief](../reactor/vessel/insulated-covers/design/reactor-insulation-cover.md) and
[model/checks](../reactor/vessel/insulated-covers/geometry/docs/insulation-cover.md).

## D-016 — Zirconia seating with an upper frame and tension hangers

Date: 2026-10-11. Owner: Thomas Wielenga. Source: user direction to use tension
rods, lateral wire bracing and zirconia thermal breaks. Status: visual concept
implemented; material grade and dimensions provisional. Extends D-015.

Move the carrying frame near the cassette top. Suspend each grid tray and the
bottom liner independently on tension hangers; use separate compression posts
for the resting load. Put four zirconia blocks under those posts, with shallow
fixed lower cups and removable upper feet. Keep metal retainers from bridging
the ceramic. Preserve straight sliding hooks and their 40 mm resting gap.

The draft uses Ø50 × 75 mm ceramic blocks. This is a layout choice, not a
qualified ceramic specification. Record contact stress and axial conduction in
[Hurmet](../reactor/vessel/insulated-covers/calculations/Zirconia%20cover%20supports%20-%20Hurmet.md).
Recheck the actual cassette mass, CM and common-tool interface. Lower attachment,
post insulation, hot properties, contact stresses and complete thermal/structural
qualification remain open. [Assembly brief](../reactor/vessel/insulated-covers/design/reactor-insulation-cover.md).

## D-017 — Compare a rigid-block insulation cassette before selecting the cover

Date: 2026-10-11. Owner: Thomas Wielenga. Source: concern about apex sag and
request to explore rigid calcium silicate with tension supports. Status:
preliminary alternative authorized; no material or assembly selection made.

Preserve D-015/D-016 and the wool model. Develop a separate rigid-block cassette
with blocks stacked in compression, one bottom retaining tray, distributed ties
to an upper lifting frame, and the existing common-hook interface. Compare mass,
envelope and approximate seated/lifted deflection. Do not credit block joints
with composite bending strength or treat published compression at 5% strain as
an allowable. [Comparison](../reactor/vessel/insulated-covers/geometry/docs/rigid-insulation-cover.md)
and [Hurmet](../reactor/vessel/insulated-covers/calculations/Rigid%20cover%20cassette%20-%20Hurmet.md).

## D-018 — Develop the recessed T-grid cover with assumed bonded facing

Date: 2026-10-11. Owner: Thomas Wielenga. Source: direct-seating, recessed T-bar,
ceramic-washer and coating proposals, followed by explicit direction to assume
the coating works and design the assembly. Status: current preliminary direction.

Remove compression posts and the full bottom tray from the rigid-block candidate.
Support grooved bottom blocks with a recessed T-grid hung from the upper frame.
Use zirconia washers and sleeves at rod/frame attachments. Rest the coated bottom
on the sector cap; distribute the upper frame's resting load onto the upper blocks.
Preserve independent sector removal and the common four-hook lifting interface.

Use 2 mm refractory facing and joint cement with provisional density and assume
adhesion/handling durability for this study. No specific product is selected and
no block/coating composite structural capacity is credited. Keep prior models
as historical comparisons; their four-post seated solution no longer applies.
Actual cap hardware reliefs, grid connection details and material qualification
remain outside this geometry revision.
[Current model](../reactor/vessel/insulated-covers/geometry/docs/tgrid-insulation-cover.md) and
[Hurmet worksheet](../reactor/vessel/insulated-covers/calculations/T-grid%20cover%20-%20Hurmet.md).

## D-019 — Suspend each rigid insulation layer on its own recessed T-grid

Date: 2026-10-11. Owner: Thomas Wielenga. Source: clarification that assembly
starts with bottom blocks and T-bars, then further grids slide onto the supports
and are crimped at their own levels. Status: current preliminary geometry.
Extends D-018; supersedes its single grid carrying the whole insulation stack.

Provide five grids on shared vertical rods, one for each nominal 100 mm layer.
Model sliding saddles with individual crimp stops beneath them. Each groove and
collar carries its own layer; rod and upper attachment loads accumulate upward.
Retain recessed flanges, ceramic upper connections, assumed underside facing and
the common sliding-hook interface. Preserve the previous model as a comparison.

The Ø12 × 10 mm collars and saddle details are provisional model choices, not
user-selected specifications. Blocks contact at rest; adjust collars to distribute
lifting loads by layer. Recalculate added steel mass and cumulative hanger loads.
Rod stretch and thermal expansion require load-sharing assessment; crimp slip, groove breakout and weld capacities
are unresolved. Open Blender with actual insulation visible to distinguish the
T-grids from the upper frame and gray sector-cap reference.
[Model](../reactor/vessel/insulated-covers/geometry/docs/tgrid-insulation-cover.md) and
[Hurmet](../reactor/vessel/insulated-covers/calculations/T-grid%20cover%20-%20Hurmet.md).

## D-020 — Retain five grids and use plain upper blocks on T-bar flanges

Date: 2026-10-11. Owner: Thomas Wielenga. Source: explicit preference to retain
all five grids for robustness despite added weight, and to use grooves only in
the bottom layer. Status: current preliminary visual arrangement; extends D-019.

Keep the bottom recessed grid and four upper grids on shared rods and individual
crimp stops. Place the upper block undersides on the upper flanges, with the webs
in block joints. Preserve 500 mm total nominal block thickness; four intervening
3 mm flanges increase the stack to 512 mm. Shift frame, shell and hook elevations
by 12 mm. Recalculate mass and load screening. Removal of upper groove lips does
not establish a quantified strength increase: flat-block spanning, strip-bearing
compression, crimp capacity and hot properties remain to check.
[Model](../reactor/vessel/insulated-covers/geometry/docs/tgrid-insulation-cover.md).

## D-021 — Replace the reactor hood with six insulation covers and side air plenums

Date: 2026-10-11. Owner: Thomas Wielenga. Source: explicit direction to replace
the hood with the developed insulation and move hot/cold ducts to side manifolds
connected to the vessel's surrounding air space. Status: working visual integration.

Retain pressure caps and the vessel's downflow/underfloor/upflow air circuit.
Fit six five-grid cassettes above the caps. Close the annular passages at the top
and collect/distribute air through separate side plenums; sleeve the hot crossover
through the cold passage. Retain provisional 2 m side stubs. Local azimuths,
plenum envelopes, hook pockets, service inserts, frame collars and outward
absorber-platform positions are model choices for review, not approved engineering
specifications. Connect the revised reactor to the building air rings.

Preserve earlier approved baselines. Operating service extensions, fitted frame
and insulation strength, local bearing, thermal bridges, draft/pressure drop and
structural well openings require further design. Do not carry the standalone
cassette's grillage results or mass into the fitted assembly without recalculation.
[Reactor guide](../reactor/core/geometry/docs/reactor-study.md#insulation-covers-and-side-air-connections--11-october-2026).

### D-021 refinement — Direct floor route for reactor fresh air

11 October 2026, explicit owner request: remove the fresh-air high crossover.
Run directly along the floor from the lower building ring, rising only at the
reactor side manifold. Retain the 2 m provisional duct and ring-centre elevation
of 1.5 m above the slab. Support and airflow design remain provisional.

### D-021 checkpoint — Accepted insulated installation

11 October 2026: the owner accepted the direct floor-level reactor fresh-air
route and requested a commit. `fastSaltModels` commit `a99002f` preserves the
current reactor, standalone cover and installation, plus draft images, geometry
reports and a hash manifest in
[the dated checkpoint](https://github.com/FastSaltSystem/fastSaltModels/tree/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/wistr-insulated-installation-2026-10-11/).
Earlier baselines remain unchanged. This records acceptance of the visual draft,
not engineering qualification. The model checkpoint and this documentation
checkpoint are separate local Git commits.

## D-022 — Insulate hot-air ductwork in the working model

Date: 2026-10-11. Source: explicit owner direction after checkpoint `a99002f`.
Status: working visual design; thermal sizing pending.

Apply insulation to the hot-air branches, reactor side collector/crossover and
stub, upper manifold, stack connection and barrel. Use a provisional 100 mm layer
and 1 mm metal cladding for space coordination. These thicknesses are model choices,
not owner-specified or thermally qualified values. Enlarge the upper manifold to
fit the liner and wrapped connection, and adjust affected hot routes for clearance.
Retain the floor-level fresh-air route and preserve the committed checkpoint.

## D-023 — Add provisional turbine and fuel-preparation buildings

Date: 2026-10-11. Source: owner requested both buildings and explicitly chose
“Use provisional sizes and locations.” Status: working visual layout.

Create a separate site scene around the current installation. Use a 45 × 24 m,
20 m high turbine envelope beside the west/southwest secondary outlets and a
30 × 24 m, 14 m high fuel-preparation envelope east/northeast across a service
yard. These dimensions and locations are model assumptions approved for drafting,
not equipment or process sizing. Preserve the reactor door approach, air intake
and stack. Continue the existing steam/feedwater jackets to open interface ends
inside the turbine building. Keep fuel preparation at envelope level.

Use a common visual access pad at the existing −9.1 m equipment-floor datum;
actual site grading remains open. No containment, shielding, transport qualification
or fuel-processing capacity is implied. See the
[site guide](../site/service-buildings/geometry/docs/site-study.md). Earlier checkpoints remain unchanged.

## D-024 — Start the Rankine cycle from the supplied system diagram

Date: 2026-10-11. Source: owner supplied Diagram.pdf and confirmed “Yes—use
main-steam reheat as drawn” and “Use that provisional condenser case” for a
water-cooled condenser at 5 kPa absolute. Status: preliminary calculation basis.

Retain the HP/reheat/LP turbine arrangement, regenerative heater banks and
steam-driven feed pump. Carry forward 1,500 MW thermal, 24 MPa, 830 K main steam
and 560 K return feedwater. Extraction pressures, efficiencies, 470°C reheat,
360°C heating-stream return and 20–28°C cooling water are provisional model
choices, not additional owner-specified values. The 500°C reheat trial was
rejected for temperature crossover under the same return assumption.

Publish results in Hurmet with imported water properties and coupled flows clearly
identified. The Python/CoolProp solver remains authoritative for state properties
and coupled balances. LP moisture, equipment adequacy, net export and building fit
remain open. See [cycle basis](../power-plant/calculations/power-cycle/README.md).

## D-025 — Provisional cooling-water design cases

Date: 2026-10-11. Source: owner accepted the proposed 20°C normal reference,
30°C hot-weather design case and 35°C extreme check with “That sounds good.”
Status: accepted preliminary environmental assumptions; no site selected.

These are temperatures of water entering the condenser, not outdoor air
conditions or claimed occurrence percentiles. Use the hot case to guide cooling
system sizing and the extreme case to examine potential reduced output. Normal
operation need not remain at the hot-day condenser pressure. Set the minimum
permitted condenser pressure after checking LP wetness and turbine limits,
including later cooler-than-reference conditions.

The first follow-up holds the existing approximately 38,500 m² condenser area,
U = 2,500 W/(m² K) and 23.76 m³/s cooling flow fixed. It is a screening comparison,
not acceptance of that equipment size or permission to operate at the calculated
pressures. The permissible hot-day pressure/output and final heat sink remain to
choose. See [cooling cases](../power-plant/calculations/power-cycle/Cooling-water%20cases%20-%20Hurmet.md).

## D-026 — Select a preliminary reheat/wetness solution

Date: 2026-10-11. Source: owner directed “OK, let's resolve them” after the
reheat/wetness discussion and acceptance of the cooling-water cases.
Status: analyst-selected working thermal-cycle design, not supplier qualification
or owner-specified numerical inputs.

Use 2.8 MPa HP exhaust, 2.66 MPa hot reheat at 510°C, and a 380°C main-steam
heating return. Shift the feed-pump-turbine heater extractions to 1.6/1.0 MPa to
retain positive heater bleeds. Preserve the single main-steam reheater and the
24 MPa / 830 K steam-generator interface. Use a provisional 5 kPa condenser floor
at these reheat conditions, with cooling control still to design.

The selected case clears the 10% moisture screen for the accepted 20/30/35°C
cooling-water cases and for LP interval efficiencies 0.86–0.90 at 5 kPa. The
minimum reheater approach is about 20.28 K. At exactly 5 kPa it costs approximately
10.82 MW gross relative to the first trial; heating-steam fraction rises from
15.96% to 26.28% and reheater duty from 189.4 to 252.5 MW. This favors thermal and
flow margins over highest calculated output. Old trial results are preserved.

This resolves feasibility within the stated steady-state model. Actual turbine
wetness/exhaust limits, pressure losses, thermal equipment design, cold-weather
controls, startup/transient operation and net station loads remain to establish.
See [selected worksheet](../power-plant/calculations/power-cycle/Selected%20reheat%20and%20wetness%20-%20Hurmet.md).

## D-027 — Develop preliminary power-plant equipment sizes

Date: 2026-10-11. Source: owner requested “Now let's size what we can.” Status:
analyst-selected sizing assumptions and layout candidates for review, not
owner-specified dimensions or supplier-qualified equipment.

Use D-026's selected cycle for the first equipment schedule. Preserve its condenser
thermal basis; divide it provisionally into three modules. Estimate reheater surface
using U=1,000 W/(m² K) and a 20% allowance, with four candidate modules. Seven
heater area proxies use U=2,000 with the same allowance. Record sensitivities.
Screen six LP exhaust flows, generator capacities at 0.90 power factor with 10%
margin, ten minutes usable deaerator storage, and three 50% pumps per water service.
Pipe velocities, packing, pump heads, NPSH and service clearances are explicit
assumptions in the [worksheet](../power-plant/calculations/power-cycle/Power%20plant%20equipment%20sizing%20-%20Hurmet.md).

Propose 26.5 MPa BFP discharge and 1.0 MPa condensate discharge to cover loss and
elevation budgets. Do not promote those values to the coupled operating basis yet:
BFP shaft duty rises 2.28 MW, so pump-turbine extraction flows, heaters, SG states,
reheat approach and performance must be reclosed. Preserve the existing diagram,
performance results and main-pipe wall study. No building or reactor geometry is
changed; check a dimensional plant arrangement before resizing the turbine building.

## D-028 — Evaluate electric boiler-feed-pump drive

Date: 2026-10-11. Source: owner requested examination of electric drive, preferring
simplicity if efficiency loss is not significant. Status: completed preliminary
comparison; analyst recommendation for review, not final drive selection.

Compare both drives at the D-027 proposed 26.5 MPa BFP / 1.0 MPa condensate-pump
pressures. Retain the SG interface and selected reheat conditions. Reclose the
steam-driven reference with LP3 at 0.12186 MPa to use its auxiliary exhaust in the
DA; use the same LP3 pressure for the electric alternative. In the latter, feed
HP2/HP1 from 1.6/1.0 MPa main-IP extractions and the DA from its 0.6 MPa outlet.

With 95% combined electrical-drive efficiency, electric drive costs 4.03 MW or
0.269 percentage points at 5 kPa, about 0.60% of comparison output. The same
condenser in 20/30/35°C water gives 4.12–4.23 MW penalties. This favors electric
drive as a simpler candidate, subject to review of the trade. Its reheater needs
281.6 MW duty versus 250.1 MW in the matched steam case; retain 3 × 50% pumps with
15 MW motor shaft allowances as a candidate only. Reheat/main-IP flow, hot heater
bleeds, pipe sizing, electrical supply and startup steam must be reconciled before
adoption. Full station loads and lifecycle economics are not yet evaluated.

Preserve D-026/D-027 result files, equipment schedule and diagram. The alternative
is isolated in its [Hurmet worksheet](../power-plant/calculations/power-cycle/BFP%20drive%20comparison%20-%20Hurmet.md)
and reproducible coupled calculation. Hurmet imports property/cycle results and
independently checks power, efficiency and capacity arithmetic.

## D-029 — Carry motor BFPs into equipment sizing and the first hall layout

Date: 2026-10-11. Source: owner said “ok, proceed” to update the equipment
schedule/piping and test the turbine-building layout. Status: working preliminary
motor-drive revision; no vendor, pressure-boundary or civil design qualification.

Use D-028's motor case as the current equipment-sizing source. Adopt for layout
four 16 × 3.25 × 3.25 m reheater envelopes (9,122 m² total), 550/350 MVA generator
allowances, three 50% BFPs with 15 MW motors and 20 MVA per-train BFP-only supply
allowances. Revise the five pipe bores identified in the current worksheet and
remove the auxiliary pump-turbine supply service. Retain unchanged pump hydraulic
requirements, condenser surface and deaerator storage; update their operating
loads/flows from the motor cycle. Preserve original steam-drive outputs.

Use a provisional 66 × 40 × 28 m hall, 20 × 10 × 7 m electrical annex and tube
withdrawal aprons for the first dimensional draft. Turbines are at +12 m, minimum
DA water level +14 m and crane underside +25 m. These are analyst reservations,
not new owner-specified dimensions or proof of complete plant fit. The east wall
and steam/feedwater interface remain fixed; the pad expands to accommodate the
westward hall extension and external maintenance areas. The earlier empty 45 ×
24 × 20 m box remains documented; the larger draft is not attributed solely to
the drive change. Fuel-preparation scope remains unchanged.

Verification: all bores pass the retained velocity screens in four cases; Hurmet
save/reopen passes 50 comparisons and two sensitivities; 29 equipment boxes and
16 service reservations pass selected 3D overlap/containment checks. Source,
model and scope are recorded in the [worksheet](../power-plant/calculations/power-cycle/Motor-BFP%20equipment%20sizing%20-%20Hurmet.md)
and [site guide](../site/service-buildings/geometry/docs/site-study.md). Full piping, structure,
installation access, egress, rotor handling and crane adequacy remain open.

## D-030 — Arrange turbine equipment around the steam-entry side

Date: 2026-10-11. Source: owner requested grouped reheaters near steam entry,
LP turbine/condensers to the left, BFPs between HP/LP equipment, and reversal of
the HP/IP train to place both generators together. Status: preliminary layout
implemented; HP/LP equipment interpreted as the feedwater-heater banks.

Keep D-029 equipment sizes and the 66 × 40 × 28 m hall. Group all four reheaters
on the east/right; put three condensers and LP casings on the west/left. Place
BFPs between the LP and HP heater banks, with DA storage above. Reverse HP/IP so
the turbine is near the east steam entry and its generator aligns alongside
the LP generator. Move the electrical annex to the central south frontage,
leaving separate heater withdrawal aprons on either side.

The revised 29 equipment boxes and 16 service volumes pass selected 3D overlap,
wall/vertical clearance, external pull-apron coverage and arrangement checks.
No cycle, equipment capacity or piping size changes. Shorter steam/electrical
connections are a layout intent, not a calculated pressure-loss or cabling result.
Internal piping, structural support, full access and crane coverage remain open.
See the [current plan and model](../site/service-buildings/geometry/docs/site-study.md).

D-030 follow-up: the owner requested checking space for condensate pumps along
the west wall, before the LP heaters. Move the three existing pump envelopes
there and shift the LP heater bank 2.25 m east. Reserve a 1.2 m pump-side access
strip; retain the 3 m cross aisle, condenser locations and hall size. The revised
29 equipment boxes and 17 service volumes pass the selected checks. Outlet
positions, suction head, piping length and pump removal paths remain unresolved.

## D-031 — Rotate BFPs and shorten the turbine hall

Date: 2026-10-11. Source: owner proposed turning the BFPs 90° to reduce building
size. Status: preliminary dimensional draft; full installation fit unresolved.

Rotate each existing 10 × 4 m BFP/motor envelope to 4 × 10 m and arrange the
three side by side with 2 m gaps. Retain a 4 × 10 m laydown area and reserve a
2 m front-access strip leading to the 3 m cross aisle. Move HP heaters and
reheaters inward and shorten the main hall from 66 to 60 m, retaining its 40 m
width and 28 m height. The east steam/feedwater interface remains at X=−36 m;
the hall centre moves to (−66, −10) m. The annex remains 20 × 10 × 7 m.

Main-hall area reduces 240 m², from 2,640 to 2,400 m² (9.1%). Equipment capacities,
envelope dimensions apart from orientation, and cycle results are retained.
Twenty-nine equipment boxes and 18 service reservations pass selected overlap,
containment, apron and vertical-clearance checks. Detailed piping, structure,
transport/rotor handling and crane access remain unresolved. The present turbine
trains limit further shortening without rearrangement; this is not a minimum.
Earlier 66 m drafts remain preserved in outputs/site-study-motor through -v3.

## D-032 — Align the buildings and enter the turbine wall squarely

Date: 2026-10-11. Source: owner requested bends near the reactor and improved
building alignment so steam/feedwater enter the power-plant wall at right angles.
Status: provisional geometry implemented and checked.

Keep the reactor at its established origin and translate the turbine hall, annex,
equipment and maintenance aprons 10 m north, placing the hall centre at (−66, 0) m.
Retain the 60 × 40 × 28 m hall and the east wall at X=−36 m. Bend both pipes near
X=−28 m onto a shared westward approach at Y=−4.19484 m. Shift the wall bay and
pipe-rack frames to suit; update internal terminal tangents to the wall-normal run.
Preserve reactor nozzle tangents and all existing pipe dimensions and elevations.

Check building/air-ring separation, pipe envelopes around the reactor, bend radii,
wall opening, exact internal/site endpoint and tangent continuity, plus existing
internal route/stage checks. The 4.70 m feedwater clearance issue and pressure-loss,
thermal-expansion, support and maintenance-review limitations remain open. Earlier
site/piping outputs are preserved. See the [site guide](../site/service-buildings/geometry/docs/site-study.md).

## D-033 — Gentler interbuilding pipe offsets

Date: 2026-10-11. Source: owner requested two 45° bends between buildings.
Status: provisional geometry; subject to routing review.

Use two opposite 45° bends on both steam and feedwater offsets. The existing
reactor outlet points 20° away from the turbine-wall normal, so the site copy
adds a separate shallow 20° alignment turn just outside the reactor before the
two-bend offset. This is three horizontal direction changes overall, not two.
The original reactor wall penetration, building locations, turbine interfaces,
pipe sizes and elevations remain unchanged. Move the illustrative support frames
under the final straight section. The source installation and prior site drafts
remain preserved. Geometry checks cover bend angles, endpoints/tangents and
selected clearances; pressure loss, flexibility and support design remain open.
See the [site guide](../site/service-buildings/geometry/docs/site-study.md).

## D-034 — Shared reactor catwalk and distributed absorber modules

Date: 2026-10-12. Source: owner requested an expanded-metal catwalk near the
vessel top, replacement of the absorber stands and service connections; owner
selected one module opposite each absorber rather than three pairs.
Status: provisional model generated; connection and selected clearance checks passed.

Use a 4.95–7.15 m annular deck at installation Z=−1.20 m with six modules at
radius 6.60 m. Dedicated steel bearing pads share the catwalk frame. Route each
absorber's four existing 25/50 mm stubs to its own module through removable
spider-side jumpers and under-deck tubing. Add passages to the absorber insulation
inserts in the installation copy. Original reactor source and prior site snapshots
remain preserved. Deck/frame sizing, tube thermal treatment, remote connectors,
access stairs and maintenance qualification remain open. See the
[installation guide](../site/reactor-building/geometry/docs/installation.md).

## D-035 — Connect sector service plugs to maintenance tanks

Date: 2026-10-12. Source: owner requested piping from the fuel-maintenance tanks
to the ports on the sector tops. Status: provisional routing generated; connection and
selected static clearance checks passed.

Retain the three independent 25/50 mm tube pairs per sector and use one dedicated
tank per sector. The layout assignment is S1→T6, S2→T1, S3→T2, S4→T3, S5→T4,
S6→T5, keeping the routes ordered around the building. Route through the existing
removable core-service thermal inserts, outward and beneath the catwalk, then to
six separate roof nozzles on each tank. Show removable cap-side jumpers and tank
connections. The actual sector stub coordinates and diameters are retained;
tank nozzles, wall thickness, unions and routing elevations are provisional.
This adds visual connectivity, not a fuel-transfer sequence, hydraulic/thermal
result, tank-internal design or handling qualification. Tube heating/insulation,
valves, supports and maintenance sweeps remain open. See the
[installation guide](../site/reactor-building/geometry/docs/installation.md).

## D-036 — Double the absorber-module tank volumes

Date: 2026-10-12. Source: owner requested twice the volume with the same or similar
aspect ratio. Scale the six absorber tank envelopes uniformly by 2^(1/3), from
0.640 m diameter × 1.000 m height to 0.80635 × 1.25992 m. Nominal cylinder volume
changes from 0.32170 to 0.64340 m³ each. Preserve tank bottom elevations and existing
connections; raise the unchanged control boxes and panels by 259.9 mm. Existing
module seats accommodate the wider tanks. These are geometric envelope volumes;
usable salt capacity and increased equipment/support loads remain to establish.
Earlier installation snapshots remain preserved. See the
[installation guide](../site/reactor-building/geometry/docs/installation.md).


## D-037 — Add paired absorber reservoirs and raise the catwalk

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

The accepted D-038 checkpoint is fastSaltModels `8ec6833`, with the saved installation under `baselines/wistr-service-bundles-2026-10-12/`. The owner retained spider penetrations after considering the less accessible vessel-side alternative. Stair access will be developed separately.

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

## D-040 — Internal hot-air header and direct reactor-to-stack exhaust

On 12 October 2026 the owner requested replacing the exterior upper concrete
ring with an insulated duct inside the building, aligning the stack with the
reactor exhaust for a direct connection, and retaining a large manifold for the
steam generators because they have the highest maximum heat load. The proposed
smaller manifold is superseded by this final direction.

The working visual header has 2.50 × 2.702 m clear section (6.755 m²), preserving
the previous ring's passage area, at radius 18.75 m and Z=10 m. A provisional
3 mm shell, 100 mm external insulation and 1 mm cladding give 246 mm wall
clearance and 850 mm clearance below the crane runway. The three generator
roof exhausts and six fuel-tank exhausts feed it; it connects independently to
the stack through a 2.4 m duct. The stack moves to angle 135°, radius 27 m.
The reactor's 2 m hot-air duct runs straight at outlet elevation Z=−2.77 m to
the same stack, bypassing the header. The external lower concrete fresh-air
ring remains. Dimensions are provisional geometry, not calculated heat-removal
capacity; maximum duties, airflow, losses, buoyancy, insulation and supports
require assessment. Existing named baselines remain unchanged; site composition
is not automatically refreshed. See the
[installation guide](../site/reactor-building/geometry/docs/installation.md#internal-hot-air-header-and-direct-reactor-exhaust--12-october-2026).

## D-041 — Larger centred generator exhausts and auxiliary supplies

Owner requests of 12 October 2026: centre and double all three generator hot-air
outlets; add a 50 mm line from reactor bottom through a pump near coolant storage
to its bottom; add an outdoor liquid-nitrogen supply; insulate coolant storage.
The owner confirmed 50 mm OD with heating/insulation, and a provisional nitrogen
tank, vaporizer and common header with consumer branches deferred.

The visual draft uses 1.8 m generator exhaust OD (2.002 m insulated), 2.2 m square
valve boxes with unchanged height, a 50 mm OD / provisional 3 mm wall transfer
tube with 50 mm radial insulation, and a small unsized motor-pump envelope.
The coolant tank is raised 0.9 m for bottom entry, with provisional 350 mm
side/top/bottom insulation and 1 mm jacket, borrowing the return-salt allowance.
An outdoor nitrogen vessel envelope of 2.5 m diameter × 6.5 m height is placed
at radius 28.5 m, 330°, with ambient vaporizer, regulator panel and 50 mm gas
header with three capped future takeoffs. Final tank capacity, equipment duties,
thermal performance, pressure boundaries, supports and cryogenic system design
remain open. These are visual layout choices, not selected equipment ratings.
See the [installation guide](../site/reactor-building/geometry/docs/installation.md#generator-exhausts-coolant-transfer-and-nitrogen-supply--12-october-2026).

## D-042 — Catwalk-level laydown and mobile sector removal

**12 October 2026 — owner direction; dimensions provisional.** Remove the fixed
sector-storage facility. Bring a canister on a cart to receive a core sector,
then remove it through the equipment door. Add temporary storage surfaces for
one insulation cover and one sector cap at catwalk level.

The draft uses an independently supported 8.7 × 6.1 m platform at Z=−0.6 m,
above the maintenance fuel tanks, with separate receiving bays and a bridge at
15°. Existing stair access remains at 195°. Receiving supports, deck loading
and demountable framing for future tank access remain to detail. A 3.6 × 3.25 m
cart carries a provisional 2.95 m-ID × 6 m-clear canister. Overall 6.33 m height
leaves 0.17 m beneath the present door; reserve is tight and must be revisited
with shielding, cooling, load capacity and restraints. The envelope accommodates
the modeled core with attached tubes, not an established transport package.
Selected geometry checks and inspection-only cover/cap placement are documented
in the [installation guide](../site/reactor-building/geometry/docs/installation.md#maintenance-laydown-and-mobile-sector-canister--12-october-2026).

The accepted D-039–D-042 checkpoint is fastSaltModels `06a13ef`. The saved scene,
selected review views, geometry report and hash manifest are preserved in
[the maintenance baseline](https://github.com/FastSaltSystem/fastSaltModels/tree/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/wistr-maintenance-2026-10-12/).
Earlier baselines and the site snapshot remain unchanged.

## D-043 — Attached off-gas and fuel/coolant salt-preparation buildings

**12 October 2026 — owner direction; envelopes provisional.** Add an off-gas
treatment building attached to the reactor building. Reactor gas is treated
before release. The owner selected a **separate release stack** for the draft.
Place fuel and coolant salt preparation adjacent to it and also attached to
the reactor building. Salt arrives in canisters, is purified/melted, and is
supplied to the reactor building as liquid through separate pipes.

The owner then requested halving each building's length and width (one-quarter
area), a shared pipe/tube duct, and **5 m height for both buildings**. The current
north-side envelopes are 10 × 11 × 5 m for off-gas at (−1, 31.5) m, and
15 × 12 × 5 m for salt preparation at (11.5, 32) m. They share a boundary at
X=4 m and one enclosed 4 m-wide, 1 m-high service duct across the fresh-air
ring. Its underside clears the ring by 0.3 m and its roof is 4.66 m above the
building floor. Gas, fuel and coolant retain separate lines inside it.
Canister receiving remains on the north side through a 6 × 4.2 m opening;
the existing reactor equipment door and transfer lane remain available.
The separate 0.8 m × 22 m release-stack envelope moves to (−7.5, 35.5) m.
Equipment placeholders shrink in plan to suit; heights and pipe diameters are
retained. These dimensions do not establish process duties or equipment capacity.

The model shows functional equipment reservations, a provisional reactor gas
collection terminal, and insulated liquid fuel/coolant lines ending at reserved
reactor-side tie-ins. It does not select purification chemistry or qualify gas
treatment performance. Detailed reactor-side collection/distribution, process
duties, supports, confinement and handling remain to design. The turbine hall
and its existing cycle/piping definition are retained. See the
[site guide](../site/service-buildings/geometry/docs/site-study.md#attached-off-gas-and-salt-preparation-buildings--12-october-2026).

## D-044 — Horseshoe fuel handling and radioactive fuel return

**12 October 2026 — owner direction; floor-plan study authorized.** Fuel salt
is both supplied and removed for recycling. Arrange remote fuel-handling
equipment in a horseshoe around a central observation post, with shielded
viewing and manipulation areas outside. Use the EBR-II Fuel Cycle Facility
as an architectural reference. Develop a dimensioned plan before rebuilding
the site model.

The proposed study uses a 28 m outer span, 7 m-clear central room, 4.5 m radial
equipment band, 2.5 m outer gallery, and 1.5 m placeholder shielding bands.
An 8 m fuel-building height allows a 6.5 m clear cell plus 1.5 m overhead
reservation. The separate 12 × 12 × 5 m coolant annex and these dimensions are
**proposals, not approved engineering requirements**. Off-gas remains 10 × 11 ×
5 m with a separate stack. Fuel supply and radioactive return are distinct
interfaces within the shared service-entry concept. Return-line sizing and
process operations are not selected.

The existing D-043 Blender geometry remains current until this plan is
reviewed and integrated. The reference values, drawings, checks and limitations
are in the [fuel-handling study](../reactor/fuel-maintenance/geometry/docs/fuel-handling-study.md).

### D-044 clarification — conversion separate from liquid-salt refining

After reviewing Fast Salt System revision 5, the owner clarifies that incoming
spent-fuel conversion occupies a separate building. The horseshoe building
under discussion refines crude converter salt and recycles returned WISTR fuel.
It deals with interconnected liquid-processing equipment, so EBR-II's solid-fuel
station arrangement is not its sizing basis. Retain the horseshoe as an
observation/access preference; mark the 28 m span, 8 m height and seven bays as
reference-only. No replacement facility dimensions are established by the deck.
See the [source review](../fuel-cycle/design/conversion-refining-review.md).

## D-045 — Rectangular process-building reservations and fuel supply/return

12 October 2026. The owner accepts approximate site-layout envelopes: converter
20 × 15 × 8 m; fuel refining/recycling 15 × 12 × 5 m; existing off-gas building
10 × 11 × 5 m. These are revisable visual space reservations, not process sizing.
The horseshoe and leaded-glass observation layout are no longer requirements.
Camera-based observation is a working concept; no viewing/control system is designed.

The owner requests independent fuel-in and fuel-out pipes through the shared
refiner–reactor service duct. Gold indicates refined-fuel supply toward the
reactor; rose indicates used-fuel return toward the refiner. Both terminate at
reserved interfaces. The new return borrows the existing supply line's 150 mm
visible jacket envelope solely for illustration (50 mm tube plus 50 mm radial
insulation); no return-line engineering size or internal extraction circuit is selected.
Existing coolant and off-gas routes remain distinct inside the same duct.

The converter is an empty building envelope at (11.5, 55) m, beyond the refiner
and its receiving apron. No converter/refiner process connection or equipment
train is added. The existing coolant preparation placeholders remain in the
refiner building pending later allocation. The refiner and off-gas retain their
previous footprints. See the [site guide](../site/service-buildings/geometry/docs/site-study.md).

## D-046 — Low insulated storage distribution

12 October 2026. At the owner's request, extend the shared-duct coolant supply to the bottom of the coolant storage tank and take the fuel supply/return to a valve box, then six separate pairs to the six fuel maintenance tanks. Keep all lines insulated and near ground level where possible. This supersedes the reactor-side reserved endpoints in D-045.

The visual draft places the box north of the vessel, with fuel branch centrelines 0.20 m above floor and a coolant floor route 0.40 m above floor. Short raised transitions clear the existing feedwater header; the shared duct stays above the exterior fresh-air ring. Coolant connects to an independent bottom nozzle beside the existing reactor-transfer connection. The fuel pairs connect at low inner tank ends; existing sector service bundles remain.

The 50 mm tube and 50 mm radial insulation (150 mm jacket envelope) are inherited visual allowances, not newly calculated sizes. The insulated 1.6 × 3.0 × 1.14 m valve box reserves space only. Valve internals, transfer sequences, process duty, pressure/shielding requirements and heat-trace design are unspecified. Selected pipe/equipment/support/stair clearance checks and terminal continuity are recorded by the model builder; full access and support qualification remain open.

Affected: composed site model, storage interfaces and [site guide](../site/service-buildings/geometry/docs/site-study.md#low-insulated-salt-distribution--d-046). The isolated installation and named maintenance baseline are preserved.

## D-047 — Fuel pressure servers and nitrogen supply through off-gas building

12 October 2026. The owner requests one pressure server per maintenance-fuel-tank pair, styled like the absorber modules: a control box above a cylindrical tank. Each of the six maintenance tanks receives two 25 mm tubes from its associated server. Supply gas is paired with off-gas through the shared building duct and splits into three server branches.

The draft adopts 25 mm as bare tube OD. New gas tubing has a provisional 25 mm radial insulation allowance and is unheated; the existing 150 mm off-gas trunk envelope is retained. Three absorber-module-sized server envelopes and a separate supply-interface box in the off-gas building are shown. The previous reserved pickup above the reactor is replaced by the three-server collection network. Valve internals, pressure ratings, flow duty, pressure-control logic and operating sequences remain unspecified.

Move the nitrogen tank and its vaporizer together beside the off-gas building, at (−10, 30) m in the site frame. Retain the 50 mm gas-outlet allowance but route it into the off-gas building. Remove the old direct reactor feed, unused capped gas header and its wall sleeve from the composed site. The isolated installation and named baselines are preserved.

The model checks all twelve tank tubes, six common-header tee connections, selected route/equipment clearances and the skid's location. See the [model guide and previews](../site/service-buildings/geometry/docs/site-study.md#fuel-pressure-servers-and-nitrogen-relocation--d-047). These remain visual interfaces rather than a qualified gas-control or radioactive-off-gas system.

## D-048 — Common insulation and heat tracing for each fuel pair

12 October 2026. The owner requests that fuel in/out lines remain together and be heated and insulated from fuel handling to the distributor, and from the distributor to every maintenance fuel tank.

The visual model now uses seven continuous common clad jackets, each containing two 50 mm OD tubes at 80 mm centre spacing with electrical tracing. The existing provisional 50 mm minimum insulation allowance plus 1 mm cladding gives a 236 mm overall envelope. Fuel floor centrelines are lowered 20 mm to 0.18 m for clearance at existing coolant crossings; coolant remains at 0.40 m. The refiner end is a paired reserved interface beside its supply station; internal process connections remain unspecified.

This supersedes the separate colored outer-envelope representation in D-045/D-046. The fourteen fuel members, seven jackets, duct fit and selected clashes are checked by the site builder. Heater duty, thermal sizing, pressure/support design and full access qualification remain open. Gas services from D-047 are unchanged. Affected: composed site geometry, [site guide](../site/service-buildings/geometry/docs/site-study.md#common-heated-fuel-bundles--d-048), and fuel-storage interface records.

## D-049 — Move fresh-air distribution inside the reactor building

12 October 2026. The owner requests moving the outside cold-air duct inside the building. The composed site now uses a closed floor-level steel C-shaped duct with sealed ends around the existing 5.5 m equipment-door gap. Ten existing equipment branches shorten to inside connections; the outdoor intake remains and passes through the wall. The former exterior concrete ring and branch wall holes are removed.

The provisional clear section is 2.45 × 2.551 m (6.25 m² nominal, retained from the previous plenum), with 6 mm steel and a 60 mm support allowance. The duct top is 2.623 m above floor. Its normal outer radius is 20.30 m; the entire section shifts inward at existing wall columns. Local effective area, airflow/pressure loss, steel/support sizing and full access remain unresolved. Equipment and fuel/gas routes retain their positions; the coolant-storage supply drop shifts 0.5 m inward to clear a column recess. This is a visual layout revision, not airflow or structural qualification.

Affected: [site model and guide](../site/service-buildings/geometry/docs/site-study.md#internal-fresh-air-duct--d-049), shared site interface records. The historical source installation remains a retained input, with the revision applied by the site builder.

## D-050 — Complete columns and revise generator fresh-air connections

12 October 2026. The owner requests columns on both sides, three outdoor air intakes near the generators, centered generator-side butterfly-valve boxes, and inlet area equal to 75% of exhaust area. D-050 completes all 18 column positions (20° spacing) while retaining the cutaway wall, and replaces the single south inlet with short inlets at 190°, 70° and 310°. The initial valve centers were 8.5 m above floor. In the subsequent owner-requested revision, lower all three to **1.35 m above floor**, retaining horizontal centering and the bore-area ratio. The boxes have approximately 0.37 m floor clearance; short level branches replace the tall inlet risers.

The area ratio uses clear bores: 1.794 m exhaust bore → 1.55365 m inlet bore (1.55965 m OD with provisional 3 mm wall). Outdoor intakes use the same diameter as a layout allowance. Air paths clear selected piping and stair envelopes; the coolant supply drop shifts to (3.8, 16.5) m. Both headers recess around columns. A local cold-header outer-wall pocket at 340° preserves coolant-tank clearance but reduces local passage below the 6.25 m² nominal section. Airflow, local losses, support/structural design and complete access remain unqualified. See [the current model guide](../site/service-buildings/geometry/docs/site-study.md#generator-air-inlets-and-complete-column-layout--d-050).

## D-051 — Add illustrative turbine-hall machinery detail

12 October 2026. The owner requests more equipment detail in the steam power plant. Replace opaque reservation boxes with recognizable turbine and generator housings, pump/motor sets, condenser shells, reheaters, feedwater heaters and deaerator/storage drums. Retain the existing hall, equipment envelopes, cycle sizing and main pipe terminals. Add local casing connectors, shaft alignment at a provisional 15.2 m above floor, and guarded couplings in the five existing train gaps.

The owner accepted this visual checkpoint and requested commits; fastSaltModels `094d4a3` preserves [the named snapshot](https://github.com/FastSaltSystem/fastSaltModels/tree/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/turbine-equipment-2026-10-12/). Generic casing profiles, bolt patterns, saddles and coupling dimensions do not qualify supplier equipment or structural/pressure design. The model guide records containment and connection checks, preserved routing limitations and omitted upper structures/auxiliary circuits. Source and affected model: [turbine equipment detail](../power-plant/geometry/docs/turbine-equipment.md). The previously accepted site baseline remains preserved separately.

## D-052 — Python-authored assemblies with resolved TOML exchange

13 October 2026. The owner selects the same authoring pattern used in PMS: Python expresses repeated components, nested frames and geometric connections; a detached resolved document can be passed directly to Blender or exchanged as TOML. TOML is the literal exchange format for complex 3D assemblies, while the small P&ID remains directly authored in TOML. Markdown retains explanations and review decisions.

The first implementation migrates the three main coolant legs in `fastSaltModels`: 11 semantic components, 18 ports and nine pipe segments, including three generator and pump assemblies. It retains current graphics parameters, object names, pipe routes and geometry. The resolved document records source hashes when generated by the command-line authoring workflow. It is a separate static-graphics schema, not a PMS simulation input, and no PMS code or solver is changed.

Shared P&ID aliases now map SG-101/P-101 to graphics generator/pump 1 at 180°, SG-102/P-102 to pair 2 at 60°, and SG-103/P-103 to pair 3 at 300°. Reactor H/C aliases follow those legs; the resolved port metadata records their mapping to native reactor terminal names. The optional cross-check agrees for seven equipment tags and six main line specifications and flow paths. These aliases do not change physical nozzle locations.

Eight plain-Python checks and Blender direct-document/TOML comparisons pass. A comparison against the earlier builder preserves 117 mesh topology counts and all route controls within 0.00001 m. The complete installation build from exported TOML passes its existing equipment, route and selected clearance checks. These are software/geometry checks, not physical qualification.

Scope remains incremental: reactor internals, coolant storage/transfer, fuel/absorber, air and turbine systems retain their existing builders. No new thermal, hydraulic, structural, neutronics or safety conclusions follow from this refactor. See [assembly authoring and exchange](../geometry/docs/assembly-models.md) for API, limitations and reproducible commands. Working outputs remain ignored; accepted baseline files are preserved. Responsible: project owner; implementation in `fastSaltModels`, shared interface record here.

## D-053 — Shared coolant engineering source for multiple views

13 October 2026. The owner accepts establishing a common component-and-connection model for graphics, P&ID, calculations and eventual simulation. The first implementation places the three main coolant legs in the hub's [shared engineering model](../design/engineering/README.md). Stable equipment/port/line IDs, adopted dimensions and case inputs now supply both existing views. This supersedes D-052's independently authored main-coolant dimensions and cross-check-only relationship; Python remains the graphics authoring layer and TOML remains the resolved exchange format.

Each quantity carries units, provenance and status. Normal-case data and the conditional wall-pressure screening case remain separate. Existing Hurmet worksheets retain equations/results; their hashes pin the explicitly adopted revision. A changed worksheet requires review before builds proceed. No solver integration or automatic worksheet editing is introduced. P&ID layout/instrumentation and Blender shapes/placements stay in their respective sources; non-migrated systems retain their definitions.

The P&ID import rejects local overrides of shared quantities. Graphics binds equipment identities to placement tags and rejects unsupported topologies. Six cross-view tests cover propagation from one shared edit, source order independence, overrides, units/ports, topology and source freshness. The existing P&ID outputs and resolved coolant geometry are preserved by this migration. No sizing or engineering qualification changes. Responsible: project owner; shared source in `fastSalt`, graphics consumer in `fastSaltModels`.

## D-054 — Reversible positive-displacement coolant transfer pump

13 October 2026. The owner specifies that P-401 between the coolant tank and reactor is a positive-displacement pump capable of operation in both directions. Adopt reactor → P-401 → storage for drain/transfer and storage → P-401 → reactor for refill using the existing L-401/L-402 physical connection. No separate refill line is required by this concept. Pump ports have stable reactor-side/storage-side identities; suction and discharge depend on the operating mode.

The working P&ID advances to B-working with bidirectional arrows and a PD pump label. Registers record pump kind and flow direction. Graphics retains the provisional envelope and routing, with its source metadata updated; no detailed pump mechanism or new sizing is implied. Flow/differential pressure, isolation/vent arrangements, complete generator and low-point draining, and protective functions remain unresolved. This clarifies the previous open refill question, without selecting gear/screw/piston construction or assuming sealing/isolation when stopped. Responsible: project owner; P&ID and graphics configuration.

## D-055 — Tank pressurization and low-point coolant tee

13 October 2026. The owner adds a pressure-gas connection from coolant preparation to the top of TK-401. Pressurization displaces coolant salt back to preparation. A common low-point tee J-401 joins L-402 and L-403 with one tank-bottom branch L-404, replacing two independent bottom connections. G-401 identifies the new gas line; L-403 carries supply and return flow.

The owner explicitly confirms the post-emptying gas sweep: preparation → G-401 → empty tank → L-404 → J-401 → L-403 → preparation. Reactor and steam-generator drainage is handled separately through P-401; this does not establish gas purging of those circuits. “Fuel” in the initial wording is interpreted as coolant salt in this coolant system. Gas species, pressure, new line dimensions, valve/vent/control functions and physical drainage gradients remain unresolved. The P&ID and [operating-state record](../design/pids/coolant-system/operating-states.md) reflect this arrangement; 3D routing remains pending. Responsible: project owner.

## D-056 — Coolant gas header and agreed transfer states

14 October 2026. The owner confirms a coolant gas system separate from fuel off-gas treatment. Each steam generator has a top gas connection and valve. These three branches join a common header to coolant preparation, venting displaced gas during fill and admitting replacement gas during drain. TK-401 also has a valved gas-return connection to this header for tank filling. G-401 remains the separate tank-pressure supply.

Assign draft tags G-101–103 / V-101G–103G, common H-401 / G-400, and tank branch G-402 / V-402G. The owner confirms normal circulation with V-401/402/403 closed and P-401 stopped; reactor drain/refill with V-401/402 open and V-403 closed; tank emptying/sweep with V-402 closed and V-403 open. Remaining positions, including V-401 and P-401 during tank emptying/sweep and gas-valve sequencing, stay unassigned. No new valve technology, failure state or interlock is selected.

Consolidated as a third P&ID sheet plus the [state record](../design/pids/coolant-system/operating-states.md). New SG gas ports share existing component identities; gas routes remain P&ID-only pending geometric design. The user-selected draft workflow batches changes and defers full model regeneration and detailed checks until needed. This consolidation does not change physical sizing or establish complete drainage. Responsible: project owner.

## D-057 — SG gas vessels, common pressure control and intermittent expansion transfer

14 October 2026. The owner selects a nominal gas-collection vessel at each SG top, continuously connected to the SG salt side upstream of the gas isolation valve. Add AC-101–103 with pressure and level indication; numeric volumes remain unresolved. One pressure-control station at coolant preparation provides controlled gas makeup and return through G-400 / H-401. The control band, hardware, receiving arrangements and independent overpressure protection remain open.

Remove G-401: the existing common header and G-402 provide the tank gas path. This supersedes D-055/D-056's separate tank-pressure line. Normal circulation keeps the three SG gas valves open and TK-401 gas valve V-402G closed. Filling/draining and intermittent expansion/contraction transfers open all four gas valves. Tank emptying/sweep closes the SG gas valves and opens V-402G; pressurization settings and transitions remain unresolved.

Most expansion is assigned to TK-401. P-401 transfers salt to storage or returns it as needed, with V-401/V-402 open and V-403 closed. Between transfers, P-401 is stopped and transfer valves closed. Owner clarification, 14 October: P-401 is stopped during both tank emptying to preparation and gas sweep; tank transfer may occur during reactor operation. The owner also specifies V-401 closed in both states. Transfer triggers, capacity, pump duty and protective logic are not selected.

Consolidate a four-sheet working P&ID: circulation, storage/transfer, gas schematic, and operating states. New gas vessels and pressure-control intent remain P&ID-only. Draft-mode checks are limited to affected sources and drawings; no Blender rebuild or commit. Responsible: project owner; accepted discussion recorded in the [working states](../design/pids/coolant-system/operating-states.md).

## D-058 — Provisional full-inventory coolant-storage envelope

14 October 2026. Following the inventory screen, the owner selects **8.2 m bare diameter × 16 m bare height** for the next storage layout, acknowledging that SG internals and inventory may change. Retain 350 mm insulation and 1 mm cladding provisionally: 8.902 m overall diameter. With assumed 25 mm radial wall, 100 mm end allowance, 20% freeboard and 5% heel, the estimate is 829.5 m³ internal and 622.1 m³ working acceptance, versus 588.9 m³ required including the current 10% inventory allowance.

The [draft size](../heat-transport/coolant-storage/parameters.toml) is accepted for planning, not a finalized pressure vessel. A check against the saved current site finds that height and bare building envelope are sufficient, but the existing tank location conflicts with the laydown platform, fresh-air header/SG branch, hot coolant pipe and local transfer-pump envelope. Placement remains unresolved; the current 4 × 8 m Blender tank is not silently enlarged into those clashes. See [fit study](../heat-transport/coolant-storage/geometry/docs/coolant-storage-fit.md). No building enlargement or alternate location is selected. Responsible: project owner.

## D-059 — Coolant normal pressure, level control and intended SG leak path

14 October 2026. The owner specifies approximately **1 bar gauge at the steam-generator tops**, potentially lower. Record 100 kPa with explicit gauge reference and location; this is not a design pressure or relief setting. TK-401 normally remains nearly empty to provide expansion space. P-401 controls circuit inventory to establish accumulator levels; the common coolant-gas station provides separate pressure control. Numerical level targets, pressure band and automatic controls are not selected.

The owner clarifies that the SG design directs a steam-side leak into the air side, not directly into coolant. Update the working P&ID review note accordingly; detailed air-space pressure response, detection and discharge remain unresolved.

Coolant overpressure return to TK-401 remains a proposal. The existing transfer route is not credited for relief with V-401/V-402 normally closed and P-401 stopped. Available routing, tank gas displacement/backpressure, capacity and setpoints require review. No new relief connection or valve state is adopted. Source: owner discussion and explicit gauge-pressure clarification, 14 October 2026. Responsible: project owner. Affected: coolant P&ID TOML, working states and interface record; no Blender change or relocation.

## D-060 — UM coolant flow and corrected core height

14 October 2026. For the core pressure-loss calculation, the owner instructs use of the UM report's value after being shown the mismatch with the higher current generator flow. Adopt 18,500 kg/s total core coolant flow and its 810–890 K case for this estimate. The owner explicitly confirms the appendix's 3.8 m active height is a typo: use 3.4 m. Current 3.8 m core diameter is unchanged.

Use 24,576 tubes and 14 mm clear bore from the report; exact count/bore area is 3.783 m² versus the appendix's 3.86 m². Record that discrepancy explicitly. The [core worksheet](../reactor/core/calculations/Core%20coolant%20pressure%20loss%20-%20Hurmet.md) is preliminary; it uses current 0.30/0.25 m reflector thicknesses and an assumed continuous bore. No revised tube count or diameter is adopted.

Prior generator, pump and pressure-profile calculations retain their original 22,699 kg/s / 810–875 K basis until coordinated reconciliation. This core result must not be combined silently with those cases. Responsible: project owner; source: explicit conversation instructions. SG failure assessment and layout changes remain deferred.

## D-061 — Shared adoption of itemized normal coolant hydraulics

14 October 2026. Owner authorizes the coordinated update following the core, pump-power and normal-pressure calculations. Supersedes D-060’s temporary restriction to the core calculation and the earlier shared normal-duty inputs.

D-061 adopts the UM hydraulic case into the shared engineering model, P&ID equipment register and graphics duty metadata: **18,500 kg/s total**, three equal 6,166.67 kg/s legs, **810–890 K**, and **3.4 m active core height**. At 810 K, pump-inlet density is 1,656.3245 kg/m³ and volume flow is **3.7231 m³/s per pump**. Full itemized loop loss is **230.681 kPa** (14.202 m cold-salt head), with **1.074 MW shaft / 1.118 MW electrical per pump**, **3.355 MW electrical total**. No SG-loss multiplier remains in the active adapter.

Normal station pressures retain the checked mean-density screen: SG tops 1 bar(g), pump suction/discharge 1.660/3.823 bar(g), reactor bottom-plenum midpoint 4.254 bar(g). Pump differential head is distinct from the static-pressure difference between ports at different heights. These values are not design pressures or relief settings.

The **2 MW motor reservations**, casing dimensions, pipe dimensions/insulation and building layout remain unchanged. Existing saved Blender scenes remain snapshots; the resolved coolant document is updated without a full Blender rebuild. SG tube geometry is retained and its 500 MW per-generator duty remains a target; SG thermal rerating, fitting losses, roughness, supplier pump curves/efficiency and NPSH remain provisional. Insulation/wall worksheets retain their earlier screening cases and need review against 890 K; adoption does not requalify them. Tank relocation and SG-failure/relief assessment remain deferred.

Sources: checked core, itemized pump and normal-pressure Hurmet worksheets; SHA-256 revisions pinned in `heat-transport/coolant-circuit/parameters.toml`. Responsible: project owner. Original higher-flow worksheets remain historical calculations. No new equipment selection or geometry change is authorized by this adoption.

## D-062 — Dedicated high-level steam-generator relief

14 October 2026. The owner selects one dedicated high-level coolant-side emergency relief connection on each SG, separate from the normal gas-collection/pressure-control piping. Add shared ports `SG-101/102/103.relief_high`, lines L-101R/102R/103R, and rupture-disc concepts RD-101/102/103. No intervening isolation valves are included. Discs are normally intact and remain open after actuation; they are not operable valves in the normal state table.

The requirement is to preserve reactor coolant inventory and prevent continued gravity drainage or siphoning after relief. A high takeoff alone does not prove retention during pressure-driven two-phase discharge. B-501 is an unresolved receiving-system interface with three separate terminations; it does not select a common header, number of receivers, pit, or vent route. No cold-leg downward dump is adopted.

Exact elevations, burst differential pressure at actual disc temperature, flow area/capacity, expelled salt volume, receiving/venting arrangement, backpressure, freeze protection, burst detection/response and subsequent cooling remain unresolved. Detailed SG-failure/transient assessment remains deferred. P&ID sheet 5 records the concept; sheet 1 cross-references it. Physical 3D nozzles/routing remain pending; no Blender rebuild or pressure-calculation change.

Responsible: project owner; source: explicit discussion and authorization.

## D-063 — Adopt counterSG geometry and revised coolant calculations

14 October 2026. Owner supplies the newer workbook, confirms the swapped salt inlet/outlet labels and authorizes correction and downstream updates. Supersedes D-061 SG geometry and resulting hydraulic quantities. Responsible: project owner.

D-063 adopts the newer `counterSG.xlsx` geometry: **4,902 salt tubes per SG, 20 mm ID / 24 mm OD and 11.920866 m calculated active length**, provisionally used as straight hydraulic length. The 6,536 steam tubes are a separate bank. The 17 m casing, 18,500 kg/s total flow, 810–890 K temperatures and 3.4 m active core remain unchanged. Salt inlet/outlet labels were corrected to 890/810 K; numeric cells and formulas are unchanged.

At the retained flow, mean SG tube velocity is 2.451 m/s. SG tube friction is **70.491 kPa**, or **87.004 kPa including tube ends and collector allowances**. Full-loop pump rise is **172.162 kPa** (10.599 m cold-salt head). Per pump: **801.2 kW shaft / 834.6 kW electrical**; three-pump total **2.504 MW electrical**. Fitting sensitivity is 2.241–3.065 MW, not a certified range. The prior D-061 total was 3.355 MW.

With 1 bar(g) at SG tops, suction is **2.246 bar(g)**, discharge **3.823 bar(g)**, and reactor bottom-plenum midpoint **4.254 bar(g)**. Lower SG resistance raises suction and reduces required pump rise by matching amounts; downstream pressures stay unchanged in this fixed-flow, mean-density screen.

The revised inventory is approximately **452.3 m³**, including **55.1 m³ in all three SG tube banks**. At 890 K, the fixed cold-fill charge requires 478.7 m³, or 526.5 m³ including 10% inventory allowance. The already-selected 8.2 × 16 m storage reservation provides 622.1 m³ working acceptance under existing allowances, leaving 95.6 m³. Tank placement remains pending; the smaller saved Blender tank remains a historical layout envelope.

The shared TOML, P&ID and resolved graphics duty metadata use the checked revision. Existing 2 MW motor reservations and physical equipment/pipe envelopes are retained. Actual SG contact conductance, hydraulic extensions, local coefficients, roughness and pump curves/NPSH remain provisional. No protection setpoints, relief capacity or SG-failure assessment are established. Older Generator sizing and Brayton worksheets remain explicitly historical cases.

The corrected workbook is versioned in `heat-transport/steam-generator/calculations/sources/counterSG.xlsx`; the supplied original and pre-update calculations are archived in `heat-transport/steam-generator/calculations/revisions/before-counterSG-2026-10-14/`.

## D-064 — Attached coolant tank bay and three-item laydown draft

14 October 2026. The owner asks to move coolant storage toward preparation and, after considering conflicts with the preparation-side internal headers, selects **an attached tank bay** for a draft. Responsible: project owner; source: explicit request and option selection. This authorizes a layout study, not final civil construction or equipment design.

The models draft uses the already-selected 8.2 × 16 m bare TK-401 in a provisional 11 × 11 × 19.5 m bay attached to coolant preparation. The preparation liquid route runs directly to the shared low-point tee beneath the tank. P-401 moves beside the tank; its reactor connection uses a local raised crossing over existing headers. Pressure gas, high-point venting, drainage, heating, support loads and tank/bay access remain to develop. Existing main circulation geometry and hydraulic basis are retained.

The laydown platform must hold an insulation cover, sector cap and top reflector simultaneously. A wider shared tray accommodates the cap and top reflector with the reflector reversed 180° in plan; both stay upright. Actual projected mesh fit is checked, but lifting-tool clearance, load capacity and loaded crane movement are not qualified.

See [layout, files and validation scope](../geometry/docs/tank-bay-draft.md). This is a reproducible draft overlay; accepted scenes and historical calculation source files remain unchanged. No new baseline or commit is implied.

## D-065 — Shared-wall annex, cylindrical coolant silo and separate preparation

14 October 2026. Owner requests one off-gas and fuel refining/recycling building, with an internal dividing wall, moved against the reactor and using its wall as the shared boundary. The obstructing fresh-air intake moves near the reactor doorway. A cylindrical enclosure replaces the square tank bay, with separate coolant preparation attached on its +Y side. Responsible: project owner; source: explicit layout instruction.

The draft retains 5 m heights for both low buildings, existing process placeholders and the selected insulated tank. It moves the nitrogen skid and separate release stack with the off-gas area, shortens fuel/gas connections, and routes coolant preparation directly to the existing bottom tee. The three-item laydown and main circulation paths are retained. The round silo is provisionally 12.5 m OD × 19.5 m high to contain TK-401 and P-401; this is not a thermal or structural selection.

See [draft geometry, images and checks](../site/service-buildings/geometry/docs/attached-services-draft.md). D-065 supersedes D-064's square tank bay and separate off-gas/fuel building arrangement for the current layout study. Shielding, ventilation/segregation, process capacity, heat loss, supports and complete operational access remain unqualified. Earlier scenes remain reproducible; no commit or new baseline is implied.

## D-066 — Compact tank enclosure sharing the reactor wall

14 October 2026. Owner requests moving the tank closer to the reactor, using the reactor wall as one side of its enclosure, moving the cold-air vent near the hot-air stack and nitrogen tank, and a common wall between coolant preparation and fuel recycling. Owner explicitly confirms a radial straight enclosure wall, perpendicular to the reactor's curved wall and parallel to a tank tangent. Responsible: project owner.

The draft moves TK-401 to (18.5, 18.5) m, retaining its selected size/insulation and a nominal 0.712 m jacket-to-reactor-wall gap. The enclosure retains 19.5 m height with a curved outer wall and radial tangent wall; the reactor wall forms its inner boundary. Coolant preparation shares the existing fuel building wall at X=13 m for about 9.53 m and remains 5 m high. P-401 moves to the southeast side with rerouted heated/insulated transfers. Intake 2 moves to 125° with its duct and opening tools. Main circulation, analytical basis and maintenance laydown remain unchanged.

[Geometry and scope](../site/service-buildings/geometry/docs/compact-services-draft.md). This supersedes D-065's separate cylindrical enclosure and intake position for visual review. No thermal/structural performance, intake/exhaust separation, complete access or new process design is established. The owner accepted this layout for versioning on 14 October 2026. Earlier scenes are preserved; generated outputs are not added as a new binary baseline.

## D-067 — Coolant P&ID coverage in 3D and lower storage transfer route

14 October 2026. Owner requests accounting for all coolant P&ID elements in the 3D model, identifying missing SG/tank gas lines and valves, and removing the unused fresh-air header between the door and SG inlet so the coolant line can be lowered and the tee beneath the tank become the low point. Responsible: project owner.

The draft imports current P&ID identities/status, adds three nominal SG gas collection vessels, continuously open salt-gas connections, separate gas isolation valves, H-401, G-400 and G-402, and a coolant-preparation pressure-control station envelope. Proposed isolation/measurement items remain tagged reservations. Dedicated high-level relief items are represented by unsized stubs and marked B-501 interfaces; no discharge destination, capacity or new failure assessment is adopted. Fuel off-gas remains separate; G-401 remains removed. Visual gas dimensions are explicitly provisional and do not fill unresolved engineering fields.

Fresh-air header removal spans approximately 27.19–76 degrees, retaining the SG-102 inlet near 81.09 degrees and all other branches. L-401 loses its raised crossing and runs at the existing 0.40 m under-vessel/pump level. The common bottom tee is at 0.20 m; L-402 and L-403 descend toward it. The level inner run and unresolved equipment internals prevent a claim of complete gravity drainage. Existing pressure-assisted sweep intent and operating states are retained.

See [coverage, review files and checks](../geometry/docs/coolant-pid-3d.md). Main circulation geometry and adopted hydraulic calculations remain unchanged. The owner accepted D-067 through D-069 for versioning on 14 October 2026.

## D-068 — Exterior clean nitrogen header and separate service-room branches

Date: 2026-10-14. Source: owner accepts the recommendation to retain the outdoor nitrogen skid and serve all three service areas from an accessible exterior header.

Add H-601, supplied by N-600 from the existing nitrogen tank/vaporizer gas outlet B-601. Independent branches N-601/N-602/N-603 serve off-gas-area gas distribution B-602, fuel refining/recycling B-603 and coolant preparation B-401. Reserve exterior isolation, regulation and backflow-prevention functions; detailed devices remain unresolved. Keep header piping above receiving doors, with short individual room penetrations. The draft uses a wall rack below the roof edges rather than routine roof access. Owner refinement: route N-600 from the vaporizer/regulator on a supported crossing to the west wall, then around the corner to the front; remove the freestanding service-area run and shorten H-601 to the building corner. Support geometry remains illustrative.

N-603 enters B-401.nitrogen_makeup. The bidirectional G-400/H-401 coolant-gas network and fuel off-gas returns do not join H-601. Internal gas-user distribution and coolant return disposition remain unresolved. Nitrogen supply pressure and demand are not selected. Visual 50/25 mm header/branch diameters do not establish capacity or pipe specification. Supports, access/radiation zoning and penetration seals require further design.

Affected: P&ID TOML/layout, sheet 6 and sheet-3 cross-reference, Python/Blender draft and its coverage report. Main circulation geometry and hydraulic basis are unchanged. [Current review guide](../geometry/docs/coolant-pid-3d.md).

## D-069 — Attached control annex at the turbine hall's reactor-facing end

Date: 2026-10-14. Source: owner accepts an attached control annex with its own structural support, a substantial separation boundary, independent ventilation and outside access, linked by a protected-vestibule concept.

Reserve a 500 m² footprint (20 × 25 m), 5.5 m wall height and 180 m² operator area. Place the annex south of the steam/feedwater entrance at the turbine hall's southeast corner. Four metres of the west boundary meet the turbine hall, with a two-door vestibule and a modeled opening in its facade. Include direct outside entrance/exit and envelope spaces for control equipment, UPS and ventilation. Single-wall versus separated-wall construction is not selected; independent foundation/support and a 0.60 m control-side barrier are visual reservations only.

Selected geometry checks preserve all turbine maintenance reservations and existing plant piping. The closest reactor-shell gap is 1.627 m; it does not establish a vehicle route or full maintenance access. Detailed habitability, fire/seismic/missile/shielding provisions, HVAC, electrical separation, egress and a separate supplementary shutdown location remain open. No new control logic, P&ID topology or hydraulic basis is adopted.

Affected: new Python annex parameters/builder, composed Blender draft, model guides and status. [Review package](../site/service-buildings/geometry/docs/control-annex.md).

## D-070 — Absorber chambers and functional P&ID basis

Terminology clarified by owner: six stationary narrow **absorber tanks**, each with two **absorber chambers** and one **absorber module per chamber**. The **absorber salt** moves in and out of the tanks. Do not call these tanks plates.

Date: 2026-10-15. The owner confirms one primary and one secondary chamber in each of six radial assemblies, with separate reservoirs and modules. Retain the injection report's 0.1589/0.1938 m³ per-chamber source volumes for the preliminary capacity check. Use current 3D elevations. Route salt externally to chamber bottoms, not through internal dip tubes. Set chamber bottoms at the active-core bottom, excluding the 0.30 m bottom reflector to avoid filling that region before reaching the core.

[Draft P&ID, calculations and source review](../reactor/absorber/design/pid/README.md). The diagram has separate pressure and surge volumes plus a recovery compressor per circuit; gas-routing hardware, fail position and hold behavior remain unresolved. No new inventory or pressure setting is adopted. The upper region is screened as gas space only. The model's absorber tank bottoms are raised; partitions, supports and external bottom-fed routes remain to detail. Primary/secondary radial placement is unresolved. Historical injection times are not transferred to this geometry.

## D-071 — Separate absorber-module charging and gas-treatment return

Date: 2026-10-15. The owner requests gas charging from nitrogen and discharge routed to the gas-treatment area, then prefers a pair of lines to each module. Adopt separate charging and discharge headers in the draft P&ID, with independent module isolation on each line and charging-branch nonreturn functions reserved. The treatment return is separate from clean nitrogen and terminates before treatment, with no direct atmospheric discharge specified.

The proposed internal service connection is to each surge vessel, with the existing compressor charging its pressure vessel. That connection, other isolated gas spaces, conditioning, nonreturn hardware, valve actuation/fail states, treatment capacity/backpressure and piping dimensions remain unresolved. Both module service isolations are closed in the draft normal-duty condition. Header volumes are therefore outside the current calculation; added module-side gas volume remains to include. Service discharge is not emergency relief. [P&ID, register and limits](../reactor/absorber/design/pid/README.md#separate-gas-charging-and-discharge). New service routing in 3D remains pending.

## D-072 — Fuel regions and maintenance-tank pairing

Date: 2026-10-15. The owner clarifies that each of six core sectors contains six fuel regions. Within each sector, regions R1/R2, R3/R4 and R5/R6 are paired, with one shared valve per pair in each of the two pressure-valve banks shown in the supplied drawing. Their fuel is stored in three corresponding regions in that sector's maintenance tank. There are six associated maintenance tanks; the internal core and storage regions have not yet been represented in the 3D model.

The [source-transcribed draft](../reactor/fuel-maintenance/design/pid/README.md) preserves the supplied illustration's connections and records the sector repetition. It does not assign the drawn pressure/surge vessels, compressor or fuel pumps across sectors. Physical 3D F-number associations remain a separate cross-reference. No geometry, new process circuits or operating instructions are adopted by this documentation step.

## D-073 — Conventional fuel-maintenance P&ID and measured-removal connection

Date: 2026-10-15. The owner requests a conventional connected P&ID using the original sketch as a reference. The subsequent owner-defined states and instruments are retained. One representative sector is shown with three paired core/storage circuits; a tag schedule covers six sectors. Operating states move to a separate matrix.

The owner explicitly confirms that the Remove fuel displacement pump draws from the **R1/R2 core fuel line**, rather than its maintenance-storage region. The Add fuel displacement pump feeds the R5/R6 maintenance-storage region as previously described. Each storage region has level and pressure sensing, each bottom transfer line has gas-presence sensing, and pressure/surge vessels have pressure sensing. The regulator is between compressor and surge vessel to set pressure difference; reference and sensing connections remain unspecified. Core selectors have a fourth Vent to off-gas position.

[Current drawing package and editable sources](../reactor/fuel-maintenance/design/pid/README.md). The previous source-transcription format is archived. Tags are draft identifiers, not a completed 3D cross-reference. Equipment sharing across sectors and unprovided detailed controls remain open. No numerical analysis or 3D geometry is changed.

## D-074 — Compressor pressure-difference control and surge-tank gas supply

Date: 2026-10-15. The owner removes PCV-FM-01 and specifies compressor start/stop control, clarifying that the controlled variable is the pressure difference between the pressure and surge tanks. The P&ID records PDC-FM-01 with inputs from the existing PT-FM-91/PT-FM-92 measurements and a start/stop command to K-FM-01. This supersedes the regulator arrangement in D-073.

Add G-FM-94 as a gas-supply connection into V-FM-02 (surge tank). External source/tie-in and supply details remain TBD. Controller setpoint, switching band, implementation and fail behavior remain unspecified. [Revision B1 drawing package](../reactor/fuel-maintenance/design/pid/README.md). No 3D geometry or calculations change.

## D-075 — Shared fuel pressure units and existing 3D gas interfaces

Date: 2026-10-15. The owner confirms one pressure-tank/controller/surge-tank unit is shared by two maintenance tanks. The associated compressor remains part of the shared pressure unit. There are three units for six tanks, already represented as exterior pressure-server envelopes in 3D.

Retain D-047 pairs: 3D P1 serves F1/F2, P2 serves F3/F4 and P3 serves F5/F6. Retain D-035's provisional sector-to-tank mapping S1→F6, S2→F1, S3→F2, S4→F3, S5→F4, S6→F5. Consequently P&ID unit 3 serves TK-FM-06 and TK-FM-01, and sheet 2 shows this unit to match sheet 1's sector 1. The unit schedule assigns distinct vessel/controller/compressor/sensor tags to all three units.

The gas-supply and off-gas interfaces are existing modeled connections to the off-gas treatment room. Reference `site.fuel_pressure.supply_common`, `site.fuel_pressure.offgas_common`, `site.fuel_pressure.server_N_supply/return` and `site.offgas_gas_supply.enclosure`; retain supply and treatment return as separate lines. Update the [P&ID and cross-reference registers](../reactor/fuel-maintenance/design/pid/README.md). No new 3D routes or detailed server internals are created. Metering-pump sharing and detailed interface hardware remain unresolved.

## D-076 — Operator-selected storage off-gas position

Date: 2026-10-15. The owner adds an off-gas selection to the surge-connected maintenance-storage selector valves, available only when selected by the operator. Each XV-FM-S selector now has four positions: Add pressure, Maintain, Reduce pressure and Vent to off-gas. Its fourth port connects to the existing H-O treatment-return header. This applies to all 18 storage-region selectors across six maintenance tanks.

Revision B3 of the [fuel-maintenance P&ID](../reactor/fuel-maintenance/design/pid/README.md) shows the branches, position schedule and operator-only condition. Existing automatic remove/fill/small-addition sequences do not select this position. Shared pressure units, existing gas-room interfaces and 3D geometry remain unchanged.

## D-077 — Public starting pages and selected review results

Date: 2026-10-15. The owner requests public starting pages and viewable results after publishing both repositories under FastSaltSystem. Keep the project hub and model sources in their existing repositories, with reader-oriented READMEs and a branch/pull-request contribution workflow.

Preserve selected existing P&ID PDFs, SVG sheets, registers and checks in `fastSalt/results/2026-10-15/`. Preserve the existing control-annex site previews and check record in `fastSaltModels/results/2026-10-15/`; reuse already tracked reactor, turbine and insulation checkpoints in the gallery. Record source commit, original paths, sizes and SHA-256 hashes. Keep routine outputs ignored, retain dated snapshots and distinguish snapshot date from drawing revision. The hub links to the pinned model publication commit so its preview remains traceable.

No new engineering analysis, geometry, university-paper redistribution or license selection is introduced. Hurmet worksheets remain editable sources; their interactive local HTML views are not claimed to work on GitHub. See the [public results index](../results/README.md).

## D-078 — Hot-plenum absorber reservoirs and bottom connections

26 December 2026. The project owner accepted the [bottom-feed layout in fastSaltModels b5812b2](https://github.com/FastSaltSystem/fastSaltModels/blob/b5812b2/docs/plenum-reservoirs.md). This replaces the external reservoir location and continuous descent preference of D-037 for the absorber review. The twelve gas modules stay on the catwalk. Twelve reservoirs sit inside the vessel beneath the spider. The gas pairs cross the spider and the salt lines remain inside. The final turns into the chamber undersides intentionally leave low points below the core.

[Revision B](../reactor/absorber/design/pid/README.md) retains the D-070 chamber charges and D-071 gas services. The [Hurmet screen](../reactor/absorber/calculations/Absorber%20capacity%20and%20gas%20modules%20-%20Hurmet.md) now uses the measured reservoir elevations and bounding cylinders. The computed combined gas volumes exceed the existing lower cylinder in each case. Module packaging and the thermal assumptions remain open. No new timing result or equipment sizing decision follows from this geometry change.

## D-079 — Individual absorber salt maintenance connections

26 December 2026. The owner selected separate fill and drain access for major maintenance because the expected quantities are small and servicing is infrequent. [Absorber P&ID Revision C](../reactor/absorber/design/pid/README.md) adds one bidirectional line per chamber through its spider plug to an external isolation valve and an individual connection port. The twelve ports have no common salt manifold.

This changes the gas-only plug depiction in D-078 for the P&ID. The original reservoir line stays inside the vessel. Normally closed is a drawing assumption. The Blender variant and the Hurmet inventory still reflect Revision B.

D-080 supersedes the chamber-bottom location for maintenance.

## D-080 — Reservoir maintenance connections

26 December 2026. The owner requested separate maintenance connections on the twelve hot-plenum reservoir bottoms in the [P&ID](../reactor/absorber/design/pid/README.md) and [Blender model](../reactor/absorber/geometry/docs/plenum-reservoirs.md#individual-maintenance-ports). Each L-M line retains its individual external isolation valve and capped port through the same spider plug. The existing 50 mm lines still connect the reservoirs to the chamber undersides. Revision D removes the extra maintenance sockets at the chambers and their passages in the fixed supports. The capacity screen and operating states are unchanged. Complete drainage remains unverified.

## D-081 — Absorber temperature switches and control functions

26 December 2026. The owner requested a high-temperature switch for each absorber chamber and a separate control and protection sheet. [Absorber P&ID Revision E](../reactor/absorber/design/pid/README.md#control-and-protection-functions) shows the proposed switch interrupting power to its corresponding gas-routing valve, with Inject as the intended de-energized position. Sheet 5 distinguishes this trip from supervisory commands and lists the twelve assignments. Reservoir temperature transmitters remain separate. Sensor placement, trip settings, control implementation and verification of response and independence remain open. This revision leaves the piping, capacity calculations and 3D model unchanged.

## D-082 — Coolant control and protection sheet

26 December 2026. The owner requested a companion to absorber Sheet 5. [Coolant Sheet 7](../design/pids/coolant-system/README.md#control-and-protection-functions) groups monitoring, control and protection functions and explains why similar equipment states serve different purposes. Sheet 4 remains the source drawing for pump and valve positions. The absorber reference assigns no coolant signal to a trip. The [revision record](../design/pids/coolant-system/REVISIONS.md#c-working--control-and-protection-functions--d-082) documents the review of six reformatted worksheets and their refreshed hashes. Adopted engineering values, physical routes and instrument tags remain unchanged.

## D-083 — Coolant gas return

26 December 2026. The owner requested a return from coolant preparation and renamed the Off-gas Treatment Building the **Gas Management and Treatment Building**. [P&ID Revision D](../design/pids/coolant-system/README.md#coolant-gas-return) and the [site model](../geometry/docs/coolant-pid-3d.md#coolant-gas-return) show G-403 from B-401 to B-404. The new receiving point belongs to the coolant system. It shares a building with other gas services but has no modeled connection to nitrogen distribution, fuel off-gas, absorber discharge or emergency relief. The exterior route is a layout assumption. Treatment and recovery equipment remain open.

## D-084 — Fuel maintenance operating modes

26 December 2026. At the owner's request, [fuel maintenance Revision C](../reactor/fuel-maintenance/design/pid/README.md#operating-modes-and-protection-review) distinguishes the physical Maintain position from the Maintain Operation and Maintain Storage objectives. Sheet 3 records the existing end-of-transfer command on entry to each mode. The sustained position is undecided. The owner specified that all six maintenance tanks are empty during Maintain Operation. Only Add Fuel permits a routine addition. Fill Core covers the separate return from maintenance storage. During Maintain Storage, the proposed anti-siphon function uses a gas break at the high point. The owner removed the separate high-point gas connection from the working P&ID. Sheet 1 retains pressure equalization between each core gas space and the corresponding storage gas space. The current proposal assumes core gas reaches the high point through the fuel transfer line. The high-point ultrasonic sensor remains in place. Sustaining the gas break remains unverified. Protection against backflow and emergency removal performance remain unverified.

The owner deferred the proposed freeze valves because of concern about blockage during emergency fuel removal. The working P&ID omits the valves, dedicated trace heaters, Thaw commands, open verification and blockage diagnostics. The owner requested a high-point ultrasonic sensor on each of the 18 transfer lines. Sheets 1 and 4 show separate flow and local liquid presence indications from the same sensor. Signal loss leaves presence unknown. For Maintain Storage, Sheet 4 pairs each ultrasonic flow direction indication with the level trend in the corresponding maintenance tank compartment. Flow toward the core and a falling level indicate possible backflow. No automatic action is assigned. The process routes and 3D geometry are unchanged.

The owner removed the GD-FM bottom-line detectors from the working P&ID. The earlier LT and GD empty indication and the gas-based completion criteria for Fill Core, Empty Core and Add Fuel are superseded. The high-point measurement describes a different location. Sheet 4 now records the proposed US/LT transfer completion indication for Fill Core, Empty Core and Add Fuel. It pairs high-point flow and liquid presence with the storage level trend for the same circuit. Transfer acceptance criteria remain open. The owner assigned the separate Indicated empty status to each compartment’s existing level transmitter. Sheet 4 requires a valid reading below the empty threshold. The threshold, low-level accuracy and allowable residual inventory remain under review. No automatic action is assigned. The historical statements remain in the source record.

The owner consolidated bulk transfer to storage under Empty Core. Sheet 3 lists six modes and retains Remove Fuel for metered withdrawal. Sheet 4 keeps [potential emergency use of Empty Core](../reactor/fuel-maintenance/design/pid/emergency-removal-review.md) as a review topic. This change to the mode list assigns no emergency procedure or safety credit.

## D-085 — Vessel-mounted tank air connections

27 December 2026. The project owner requested removal of separate tank cooling ducts following relocation of the six maintenance tanks inside the vessel air baffle. The [curved well model](../reactor/vessel-cooling/geometry/docs/storage-well.md#tank-cooling-in-the-curved-layout) drops the twelve old branches and closes their header openings. The working [fuel maintenance Sheet 2](../reactor/fuel-maintenance/design/pid/README.md) and [IF-004](../design/interfaces.md#if-004-equipment-cooling-air-and-installation-headers) reflect this layout. Earlier rectangular-tank drawings remain historical references.

The [capacity worksheet](../reactor/fuel-maintenance/calculations/Maintenance%20fuel%20tank%20capacity%20-%20Hurmet.md) reserved half of the rectangular tank volume for cooling pipes. That allowance provides no passage geometry or heat-transfer result. The project still needs to assess both heat removal and freeze protection. No airflow device or through-tank cooling arrangement has been selected.

**30 December review.** The [curved tank study](../calculations/geometry-reconciliation.md#fuel-maintenance) accounts for four vertical air tubes per compartment. [D-working, Sheet 2](../results/2026-12-30/fuel-revision.md) records this geometry. The thermal performance and airflow controls remain open.

## D-086 — Separate insulation at the collector outlet

28 December 2026. The owner requested separate exhaust-side insulation and revised pickups without a thickness change. In the earlier building scene, cover 2 met the catwalk beam after about 206 mm of vertical lift. In the [working model](../reactor/fuel-maintenance/geometry/docs/tank-air.md#removable-covers), the projecting piece stays on the collector when cover 2 lifts. The change concerns the [cover interface](../design/interfaces.md#removable-cover-interface-with-the-rim-collector). Joint and seating details remain illustrative. Thermal and lifting calculations are unchanged.

## Proposals not yet adopted

- Extending the D-052 resolved assembly definition to additional plant systems and qualified analysis adapters.
- Code, documentation, and design-material licensing choices.
- Final student and university repository arrangements.

## Format for subsequent decisions

Use a stable ID, date, context, decision, responsible participants, source, affected models/interfaces, and consequences. Preserve superseded decisions and link to their replacements.

## D-087 — Paired steam generator gallery

28 December 2026. The owner requested the coolant P&ID follow the six-generator gallery in fastSaltModels commit `5cae7a8`. Each of three circuits has two parallel units, one pump and its own hot and cold headers. [Sheet 1 and the tag map](../design/pids/coolant-system/README.md#six-steam-generators-in-three-circuits) use 1,425 mm ID mains and 1,000 mm ID branches. The [gallery calculation](../heat-transport/steam-generator-gallery/calculations/gallery-reflow.md) supplies normal pump estimates.

The draft assumes equal duty and repeats the existing gas and relief concepts for each unit. It retains circuit-level measurement and isolation. Individual branch flow, local pressures, inventory, receiver arrangements and relief capacity remain open.

On 28 December the owner retained one common flowmeter per circuit and added a temperature measurement at each generator’s cold salt outlet before the return header. Sheets 1 and 7 show the six individual measurements alongside the existing mixed return temperatures. No branch flowmeters or new trip functions were added.

## D-088 — TK-401 for six counterflow generators

The owner chose an 11.5 m bare diameter and retained the 16 m height. This supersedes the D-058 size and D-063 inventory for the gallery. The [mass balance](../heat-transport/coolant-storage/calculations/coolant-inventory-check.md) uses 20% freeboard, 5% heel and a 10% allowance on the hot charge. The [storage record](../heat-transport/coolant-storage/parameters.toml) governs the revised Blender layout. Pressure wall, supports and installed capacity remain subject to review.

## D-089 — Coolant pump seal gas

30 December 2026. The owner asked to align the [coolant P&ID](../design/pids/coolant-system/README.md#coolant-pump-seal-gas) with the [installed pump model](https://github.com/FastSaltSystem/fastSaltModels/blob/034019b/docs/gallery-pumps.md). J-600 takes nitrogen from N-600 before H-601. H-604 supplies the three cushions below the graphite seals. H-404 collects leakage above the seals for a separate B-404 connection via G-404. The D-083 return G-403 remains dedicated to coolant preparation. The 50 mm and 25 mm outside diameters reflect the model. Sizing, isolation, pressure regulation and treatment remain open.

## D-090 — Mechanical pump seal regulation

30 December 2026. The owner selected one self-operated mechanical differential-pressure regulator per pump for the [coolant P&ID](../design/pids/coolant-system/README.md#coolant-pump-seal-gas). Each compares downstream nitrogen pressure with local coolant pressure at its own pump. D-089 routing remains unchanged. Reference hardware, setpoints, leakage response and analysis of running, stopped and transient conditions are deferred. The regulators govern makeup only.

## D-091 — Modular gallery pump duty and pressures

30 December 2026. Use the [checked modular duty](../heat-transport/coolant-pump/calculations/modular-pump/README.md) and [station pressures](../heat-transport/coolant-circuit/calculations/coolant-pressure-check.md) for the working gallery [P&ID](../design/pids/coolant-system/README.md#normal-pump-duty). At 18,500 kg/s the mean pump rise is 214.32 kPa or 13.20 m of return salt. Three drives draw 3.117 MW. Retain 1 bar(g) at the generator tops, represented by the crossovers pending liquid levels. Retire the compact D-063 generator layout. Maintain one pressure profile and one seven-sheet P&ID for the six modular generators. [Git history](https://github.com/FastSaltSystem/fastSalt/tree/df7c564/design/pids/coolant-system) preserves the earlier files. The D-087 topology, motor envelopes, protection functions and unresolved D-090 setpoints are unchanged.

## D-092 — Installed geometry and calculation basis

30 December 2026. The [geometry reconciliation](../calculations/geometry-reconciliation.md) updates the quantities under D-088 and D-091 using fastSaltModels 5bd4b5b. Use 30 upper crossovers, 20 lower branches, two 23.30 m stepped headers per generator and the shared 27-route export. At 18,500 kg/s the corrected nozzle lengths give 214.36 kPa mean rise and 3.118 MW electrical. The revised coolant space is 1,044.8 m³. TK-401 retains its 11.5 m × 16 m envelope with 11.6 m³ calculated surplus. Use the three-bay curved tank worksheet for vessel-mounted fuel storage. These updates change the calculation basis only. Restraint engagement, local insulation, tank internals and equipment qualification remain open.

## D-093 — Generator ends and reactor covers

30 December 2026. The [installed comparison](../calculations/geometry-reconciliation.md#generator-end-insulation) found 130 mm generator ends and only 254 mm above the highest vessel service recess. Use the [shared insulation basis](../design/engineering/insulation.toml) for the revised model and worksheet. Allocate 450 mm of wool and 6 mm of facings to the ends. Keep the 400 mm sides pending review of their 60.12 °C estimate. Raise the six cover tops by 260 mm and put the pickup shoulders above the skin to preserve 500 mm of calcium silicate. Keep the stationary outlet, existing service routes and 40 mm pickup stroke. This is a geometric allowance and flat heat balance. Local detailing, handling loads and thermal movement remain open.

## D-094 — Removable upper salt manifold covers

31 December 2026. Prefer the [five-section module with retained studs](../heat-transport/steam-generator/calculations/modular-generator/upper-covers/README.md) in fastSaltModels ed8ed3d. Lift both covers together with the three curved crossovers to expose the tube mouths. Retain the fixed side gas header, three detachable branches and lower inspection tees. The crossovers obstruct top-entry bolts. Tapping 64 M18 studs per cover into the fixed rims avoids loose hardware below and helps locate the covers.

Use the 3/16-inch spring-energized C-ring and reserve 36 mm stud insertion in a 43 mm blind envelope. The [thread comparison](../heat-transport/steam-generator/calculations/modular-generator/upper-covers/Upper%20cover%20studs%20-%20Hurmet.md) leaves long-term hot service unresolved. This decision applies only to the standalone module. The installed assembly and v0.1 review remain unchanged.

## D-095 — Removable lower salt manifold covers

31 December 2026. Select the [five-section module in fastSaltModels 90db524](https://github.com/FastSaltSystem/fastSaltModels/tree/90db52498aded8e79af6af9212cc1f122d20e68b/baselines/sg-lower-covers-2026-12-31) as the preferred standalone design. Each lower salt cover carries an integral elbow that flanges directly to the fixed header drop. Removing the cover exposes the tube mouths. This supersedes the lower inspection tees and plugs retained in D-094 and eliminates the separate disconnect spool. Keep the D-094 upper covers and retained studs, the water and steam inspection fittings and the existing tube-sheet supports.

The cover needs to move inward and upward during assembly. Leaving the rim clear lets both faces align before the 64 removable M18 bolts per cover enter the blind tapped holes from the aisle. The bottom row clears the fixed support in the model. Tool access, handling and long-term joint performance at temperature remain open. The installed bank, gallery calculations and v0.1 review still use the earlier geometry.

## D-096 — Welded water and steam manifolds

31 December 2026. Select the [five-section module in fastSaltModels c29088c](https://github.com/FastSaltSystem/fastSaltModels/tree/c29088c6657b6c03cd63c235c77a313741c5eabc/baselines/sg-secondary-access-2026-12-31). Retain the welded half shells, solid ends and existing plugged tees on both water and both steam manifolds. Add two downward inspection ports per manifold at ±615 mm from the module midplane. Keep the D-094 and D-095 removable salt covers.

The [access and mass studies](../heat-transport/steam-generator/calculations/secondary-access/README.md) show the maximum horizontal distance to an inspection entry falling from 1,309.9 to 484.1 mm. The added ports increase dry manifold mass by 122 kg per module. Including the drilled sheets, the selected set weighs 9.13 t versus 56.84 t for the removable skirtless alternative. Confirm plugging-tool access, local reinforcement and closure performance before carrying the change into the installed bank. The gallery and v0.1 review remain unchanged.

## D-097 — Engineering calculations and reports

1 January 2027. Adopt Julia with Unitful for new engineering calculations. Publish the results as self-contained Quarto HTML. Add Pluto when varying inputs helps answer an engineering question. Both views call the same tested Julia functions so a change to an equation reaches both. Reviewers can read the report offline with a browser.

This supersedes [D-003](#d-003--prefer-hurmet-for-official-calculation-results) for new work. Retain existing studies in their original formats until a deliberate migration includes a comparison against the original results. Python remains in use for geometry, P&IDs and automation. Preserve specialist solver inputs and results in their native formats.

See the [calculation conventions](../calculations/README.md) and [pump power example](../heat-transport/coolant-pump/calculations/modular-pump/julia-trial/README.md). The example uses the existing D-091 pressure losses and checks the power balance. It leaves the design basis unchanged.

## D-098 — Shared coolant circulation inputs

Use [coolant circuit parameters](../heat-transport/coolant-circuit/parameters.toml) for the current pump and circulation inputs across both repositories. Define the common main bore and wall once. Derive circuit flow, port rise and jacket dimensions. Retain individual pressure results, the P&ID gas-bias setting and historical comparisons in their original roles. The [parameter register](../systems/coolant-parameters.md) maps the owners and checks.

The migration preserved the numerical pressure and inventory results and the seven pump worksheets. The Blender comparison matched 99 circulation objects and 725 pump parts. All 39 gallery collections passed the D-096 comparison within 0.01 mm.

## D-099 — Coolant inventory inputs and parameter tracking

The [storage record](../heat-transport/coolant-storage/parameters.toml) owns the tank dimensions, insulation, capacity allowances and common fill and storage temperature. The P&ID derives TK-401 insulation from this record. The inventory reads the engineering channel count and bore from the saved core loss study and vessel dimensions from the model. Preserve the original inventory snapshot and its provenance until a revised result is adopted.

Use [parameter rules](../systems/tracking.md#check-a-single-parameter) for recognized numeric edits. Retain file-level review for other changes. A proposed geometry edit and adoption of revised calculation results are separate review steps.

## D-100 — Keep model sources and engineering together

Maintain the Python builders, model guides, reference inputs and tests in [geometry](../geometry/README.md). Review related geometry and engineering changes in one pull request. The subsystem register reads the build map from the same revision. Use the [D-096 rebuild checks](../geometry/docs/consolidation.md) to verify the transition.

Keep the earlier model history, review releases and Blender checkpoints in fastSaltModels. Routine working scenes remain local. D-100 changes the repository layout and leaves the D-096 geometry unchanged.

## D-101 — Resolving design inconsistencies

1 January 2027. The project owner adopted a common policy for discrepancies between calculations, geometry, drawings and documentation.

1. **Correct clear errors as they are found.** When the accepted intent is unambiguous, fix the source, update affected representations and run the relevant checks in the same change. If a correction cannot be completed, record the reason and next step.
2. **Discuss changes to the adopted design with the project owner first.** Show the evidence and consequences. Preserve the existing design until the owner decides. Record the decision and update affected systems together.
3. **Preserve earlier studies.** Identify their revision, assumptions and scope. Mark superseded results at their points of use and link to the replacement. Retain releases, source data and attribution.
4. **Maintain the [inconsistency register](../systems/inconsistencies.md).** Track outstanding differences and missing evidence by permanent ID, affected subsystems, status, source and closure check. Link related review comments. Keep closed findings with the resolution, date and verification evidence.

Use the [change tracker](../systems/tracking.md) to identify related work. A reproduced baseline can still contain an open discrepancy. This policy leaves the adopted plant design unchanged.

## D-102 — TK-401 storage diameter

1 January 2027. The owner selected a **12 m bare diameter** for TK-401. Keep the 16 m height, tank center, bottom elevation, silo, shared walls and service interfaces. The [storage record](../heat-transport/coolant-storage/parameters.toml) retains 25 mm radial and 100 mm total end deductions, 20% freeboard, 5% heel and a separate 10% inventory allowance.

The [D-096 installed balance](../heat-transport/steam-generator/calculations/installed-hydraulics/README.md) gives a 1,122.47 m³ hot charge and a 1,234.72 m³ target. Working capacity rises from 1,227.89 to 1,337.47 m³, leaving **102.75 m³** beyond the target. The previous 11.5 m diameter left a 6.83 m³ deficit. The D-092 comparison in the worksheet uses the same enlarged tank. The dated v0.1 review retains the previous dimensions.

The [storage model](../heat-transport/coolant-storage/geometry/docs/coolant-storage-fit.md) and [P&ID Sheet 2](../design/pids/coolant-system/README.md) use the shared tank record. Both plant exports match the standalone assembly. This resolves [INC-001](../systems/inconsistencies.md#inc-001) for the adopted inventory assumptions. Check [V-402 access](../systems/inconsistencies.md#inc-023) separately.

## D-103 — Nominal coolant pump power

1 January 2027. Adopt **3.05 MW total electrical input** for P-101 through P-103 at 18,500 kg/s. The [installed generator study](../heat-transport/steam-generator/calculations/installed-hydraulics/README.md) uses the full chamber area, removable covers and curved elbows. With pump and motor efficiencies of 80% and 96%, the calculated input is 3.046614 MW. Retain the unrounded circuit results in the [engineering record](../heat-transport/coolant-circuit/parameters.toml).

The [pressure profile](../heat-transport/coolant-circuit/calculations/coolant-pressure-check.md) and [P&ID Sheet 1](../design/pids/coolant-system/README.md#normal-pump-duty) replace the D-091 tee duty with a mean rise of 209.47 kPa and 12.90 m of cold salt. Keep the 1 bar(g) reference at the installed crossover axis, 17.016 m above the building floor. Motor allowances and protection settings stay unchanged. [INC-002](../systems/inconsistencies.md#inc-002) tracks verification of the liquid level, effective flow area and local losses.

## D-104 — Steam generator insulation thickness

1 January 2027. Retain the [existing mineral wool thicknesses](../design/engineering/insulation.toml) of **400 mm on the sides and shoulders** and **450 mm at both ends**. The owner considers the calculated side temperature of 60.12 °C close enough to the 60 °C comparison target to keep the current thickness. The target remains unchanged.

The [panel calculation](../calculations/geometry-reconciliation.md#generator-end-insulation) gives 58.0 °C at the ends and 97.1 kW of panel heat loss per generator. The [installed enclosure](../reactor/vessel/insulated-covers/geometry/docs/insulation-fit.md) and [mass estimate](../heat-transport/steam-generator/calculations/installed-mass/README.md) already use these thicknesses. This closes [INC-005](../systems/inconsistencies.md#inc-005). Local thermal bridges remain outside the panel calculation.

## D-105 — Fuel storage elevation and sector removal

1 January 2027. Retain the curved fuel maintenance tanks. In **Maintain Storage**, the stored fuel surface may be above the bottom of the active core. This supersedes the earlier below-core objective. The [compartment calculation](../calculations/geometry-reconciliation.md#fuel-maintenance) places the surface 2.08 m above the active core base at the assigned inventory.

The owner’s design premise is that fuel withdrawal leaves the core subcritical. When a sector tank is removed, the design calls for temporary plugs in the associated fuel lines to prevent fuel returning from maintenance storage toward the core. The plugs apply specifically to sector removal. The [normal storage description](../reactor/fuel-maintenance/design/pid/README.md#operating-modes-and-protection-review) assumes the sector remains connected.

This resolves the layout decision in [INC-006](../systems/inconsistencies.md#inc-006). [INC-024](../systems/inconsistencies.md#inc-024) tracks evidence for shutdown margin and sector isolation. [INC-017](../systems/inconsistencies.md#inc-017) covers cooling with fuel in storage.

## D-106 — Installed nitrogen branches

1 January 2027. Restore both [D-068](#d-068--exterior-clean-nitrogen-header-and-separate-service-room-branches) room feeds to the installed plant. N-601 runs from H-601 to B-602 in gas treatment and N-602 to B-603 in fuel recycling. N-603 continues to coolant preparation. The three services match [coolant P&ID Sheet 6](../design/pids/coolant-system/coolant-gallery.toml).

The [model checks](../site/gas-services/geometry/docs/gas-services.md#verification) cover the room connections and the north wall openings. This closes [INC-007](../systems/inconsistencies.md#inc-007). The station boxes represent connection space only. Branch sizing and internal equipment remain open.

## D-107 — Circular crane

1 January 2027. Restore the circular crane to the reactor building and installed plant. The [model](../site/reactor-building/structure/geometry/docs/reactor-building.md#circular-crane) uses a 19.35 m runway radius to clear the concrete wall. The bridge span follows the new radius. The original runway elevation and parked trolley position are unchanged.

The installation check covers the parked geometry. [INC-012](../systems/inconsistencies.md#inc-012) remains open for support, load and travel verification.

## D-108 — Inspection access at the end modules

1 January 2027. Retain the end support rows, transverse X-braces, floor shoes and inspection ports. Maintenance can approach the end ports at a slight angle and work around the shoes. A straight path from the floor is unnecessary.

The [installed geometry check](../heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md#maintenance-access) uses a 2.5° tilt as an example. It closes the frame layout question in [INC-004](../systems/inconsistencies.md#inc-004). Tool selection, handling and reach inside the manifold remain part of maintenance planning.

## D-109 — Steam generator subsystem folder

Keep the [steam generator working files](../heat-transport/steam-generator/README.md) together under `heat-transport/steam-generator/`. This revises the location of the generator sources in [D-100](#d-100--keep-model-sources-and-engineering-together). The five-section module and ten-module bank belong to this subsystem. Gallery integration, circuit instruments, pump studies and the shared build tools retain their existing owners. Use shared inputs directly and review related changes in one pull request.

The [migration checks](../heat-transport/steam-generator/verification/README.md) compare the calculations and geometry with the existing records. D-096 remains the design basis. The other subsystems can move separately after review of this prototype.

## D-110 — FirstLook overviews

Place a self-contained `FirstLook.blend` beside the README for each independently modeled subsystem and at the project root for the integrated plant. Open on the complete assembly, with named scenes for key details. The [subsystem register](../systems/subsystems.toml) identifies each viewing stage and folder. Shared geometry can point to its owner's overview. These guides establish entry points while working files move separately under [D-109](#d-109--steam-generator-subsystem-folder).

The [Compact build](../geometry/docs/plant-rebuild.md#first-look) refreshes local copies. Keep the generators, register and guides in Git. The existing checkpoint policy still applies.

## D-111 — Steam generator gallery subsystem folder

Keep the [gallery working files](../heat-transport/steam-generator-gallery/README.md) together under `heat-transport/steam-generator-gallery/`. The gallery owns the six-bank assembly, its installation, frame and air paths, and the associated studies and comparisons. The [generator](../heat-transport/steam-generator/README.md) continues to own the module, bank and common generator parameters. The shared build plan and final plant assembly stay in `geometry/`.

This extends [D-109](#d-109--steam-generator-subsystem-folder) without changing D-096 geometry or engineering assumptions. The [verification record](../heat-transport/steam-generator-gallery/verification/README.md) describes the checks. Follow [D-110](#d-110--firstlook-overviews) for local Blender overviews.

## D-112 — Coolant pump subsystem folder

Keep the [pump working files](../heat-transport/coolant-pump/README.md) under `heat-transport/coolant-pump/`. The subsystem owns the pump builders, row layout, connection checks, power calculation and supporting studies. The circuit retains the shared pressure profile, the generator retains installed hydraulics and the plant build still coordinates installation.

This continues [D-111](#d-111--steam-generator-gallery-subsystem-folder). The [verification record](../heat-transport/coolant-pump/verification/README.md) covers the move. D-096 geometry and D-103 duty remain unchanged.

## D-113 — Heat transport subsystem ownership

The [Heat transport index](../heat-transport/README.md) covers the circuit, pumps, generation equipment, gallery and storage. Each subsystem owns its design guide, calculations, geometry and verification. The [circuit](../heat-transport/coolant-circuit/parameters.toml) supplies common operating inputs and connections. The [storage record](../heat-transport/coolant-storage/parameters.toml) supplies the tank geometry and allowances. The [generator](../heat-transport/steam-generator/parameters.toml) continues to supply bank and module inputs.

Keep one [coolant P&ID](../design/pids/coolant-system/README.md) across these systems and one [installed hydraulic balance](../heat-transport/steam-generator/calculations/installed-hydraulics/README.md). The core retains its passage loss calculation. Common site collection names and loading code stay with the shared Blender tools. The [circuit](../heat-transport/coolant-circuit/verification/README.md) and [storage](../heat-transport/coolant-storage/verification/README.md) checks document the migration without a design change.

## D-114 — Reactor subsystem ownership

Keep the [five Reactor subsystems](../reactor/README.md) together with their calculations, design records, geometry and verification. The vessel owns the sector caps and insulated covers. The sector tubing support frames belong to the core. The absorber and fuel maintenance drawings live in each owner's `design/pid/` folder.

Keep shared geometry libraries and the plant runner in `geometry/`. The [insulation record](../design/engineering/insulation.toml) serves both the vessel covers and the steam generator gallery. The [coolant P&ID](../design/pids/coolant-system/README.md) remains shared. D-096 geometry and the calculation assumptions are unchanged.

## D-115 — Power Plant subsystem ownership

Keep the [cycle and piping studies](../power-plant/calculations/README.md), turbine equipment, routing, six-view model and checks in [Power Plant](../power-plant/README.md). The Power Plant owns the two mains up to the cross headers. The [gallery](../heat-transport/steam-generator-gallery/README.md) owns the cross headers and generator branches. Both builders use the same [connection checks](../power-plant/geometry/turbine_interface.py).

Retain the earlier site builder for the historical build chain. The shared plant runner, site placement, review snapshots and plant-wide electrical balance remain in their existing locations. This move preserves the D-096 geometry and engineering inputs.

## D-116 — Site and fuel cycle subsystem ownership

Keep the [site builders, interfaces and checks](../site/README.md) alongside their guides. The empty building belongs under the reactor building. Keep the shared layout, plant assembly and build runner in [geometry](../geometry/README.md). Give [conversion and recycling](../fuel-cycle/README.md) separate guides and a single source review. Both use the service buildings view until they have independent models.

All subsystem register paths now start at the repository root. The integrated plant owns the root overview. The [migration checks](../site/verification/README.md) preserve the D-096 baseline.

## D-117 — WISTR core tube layout

Use the [W11](../publications/index.md#w11) sector geometry in the standalone core. Use [W10](../publications/index.md#w10) Figure 81 to reconstruct the rows and the [D-060 inputs](../reactor/core/calculations/core-coolant-loss-results.json) for tube count and bore. Move two conflicting outer sites per sector to vacant positions in R6 and mark both versions in Scene 11. Retain the installed hardware for comparison and track the [fit conflicts](../systems/inconsistencies.md#inc-025). Keep the earlier lifting study as a historical reference. See the [model guide](../reactor/core/geometry/docs/reactor-core.md) for assumptions.

## D-118 — Absorber tank width

Use the [W11](../publications/index.md#w11) inside width of 57.15 mm and two 2 mm walls for all six [absorber tanks](../reactor/absorber/geometry/docs/absorber-system.md). Center each tank between sectors with 3 mm clearance on either side. Keep the existing radial length, height, connections and supports. The [capacity worksheet](../reactor/absorber/calculations/README.md) uses a 1 mm internal partition. See [INC-025](../systems/inconsistencies.md#inc-025) for the collar and hardware review.

## D-119 — Single absorber tank divider

[W11](../publications/index.md#w11) specifies a single 1 mm steel separator between the inner primary and outer secondary chambers. Use approximately 880 mm from the core axis, read from the horizontal scale of [W10 Figure 81](../publications/index.md#w10). Retain the existing 100 mm inner and 2200 mm outer radii. Center the inner gas and salt connections in the primary chamber with the existing spacing. Keep the outer connections fixed. The [chamber volume comparison](../reactor/absorber/design/pid/README.md#capacity-findings) is open under [INC-026](../systems/inconsistencies.md#inc-026).

## D-120 — Absorber tank inner radius

Adopt the 60 mm inner end radius for all six tanks. Keep the 880 mm divider radius, 2,200 mm outer radius, 61.15 mm width and sector locations. The primary connection pair remains centered in its chamber and moves 20 mm inward. The outer pair stays in place. See [core scene 14](../reactor/core/README.md) and the [chamber volume comparison](../reactor/absorber/calculations/README.md#chamber-volume-comparison). [INC-026](../systems/inconsistencies.md#inc-026) remains open for the intended secondary extent. Keep the injection study charges unchanged.

## D-121 — Absorber tanks and reflectors

Adopt the reviewed [absorber assembly](../reactor/absorber/geometry/docs/absorber-system.md) for all six stations. Retain the 60 mm inner end, 880 mm divider center and 61.15 mm width. End the tank at the 1,900 mm active core radius and at the 3,400 mm active height. Replace the former outer and upper spaces with 300 mm radial and 250 mm top reflector pieces. The secondary pair moves inward 300 mm. Both gas lines pass through the top reflector. The braces support the tubes.

This supersedes the outer extent and upper gas allowance in the earlier layouts. [INC-026](../systems/inconsistencies.md#inc-026) closes the geometry question. Keep the historical injection charges separate from the [Michigan volume comparison](../reactor/absorber/calculations/README.md#chamber-volume-comparison). The decision does not set operating charges or establish shutdown performance.
