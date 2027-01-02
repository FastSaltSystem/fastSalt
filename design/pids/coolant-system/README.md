# WISTR coolant system: preliminary P&ID

[30 December review PDF](../../../results/2026-12-30/drawings/WISTR-coolant-PID.pdf) · [15 October review snapshot](../../../results/2026-10-15/README.md#coolant). Links into `outputs/` below refer to local builds and are not hosted on GitHub.

## Normal pump duty

Sheet 1 uses the full chamber area and curved elbows from the [installed study](../../../heat-transport/steam-generator/calculations/installed-hydraulics/README.md). [INC-002](../../../systems/inconsistencies.md#inc-002) tracks confirmation of local losses, effective area and liquid level.

**Revision I-working, 1 January 2027.** [Sheet 1](outputs/current/FS-CS-001.svg) · [Seven-sheet PDF](outputs/current/WISTR-coolant-PID.pdf) · [Equipment register](outputs/current/equipment.csv) · [D-103](../../../decisions/index.md#d-103--nominal-coolant-pump-power)

The [installed study](../../../heat-transport/steam-generator/calculations/installed-hydraulics/README.md) gives a mean 209.5 kPa rise, 12.90 m head and **3.05 MW nominal electrical input** across the three drives. Sheet 1 gives each circuit's head, differential and electrical input. Values beside the pressure transmitters are normal gauge estimates from the [pressure balance](../../../heat-transport/coolant-circuit/calculations/coolant-pressure-check.md). The 0.90 m lift consumes 14.62 kPa of the rise. The bottom-plenum label is the mean of the three paths. The model assumes equal flows and 1 bar(g) at the crossover axis 17.016 m above the building floor. Operating states, protection settings and the 2 MW motor space allowance remain unchanged.

## Coolant pump seal gas

**Revision G-working, 30 December 2026.** [Sheet 1](outputs/current/FS-CS-001.svg) identifies both ports at each circulation pump. [Sheet 6](outputs/current/FS-CS-006.svg) traces the paths from the nitrogen vaporizer to the [three installed pumps](../../../heat-transport/coolant-pump/geometry/docs/gallery-pumps.md) and back to gas treatment. [Seven-sheet PDF](outputs/current/WISTR-coolant-PID.pdf) · [Line register](outputs/current/lines.csv) · [D-089](../../../decisions/index.md#d-089--coolant-pump-seal-gas)

J-600 tees off N-600 downstream of the vaporizer. N-600A continues to the existing room header H-601. N-604 feeds the pump header H-604.

| Pump | Nitrogen to cushion below graphite seal | Mechanical regulator | Leakage from above seal to H-404 |
| --- | --- | --- | --- |
| P-101 | N-604A | PDCV-604A | G-404A |
| P-102 | N-604B | PDCV-604B | G-404B |
| P-103 | N-604C | PDCV-604C | G-404C |

G-404 leaves H-404 for a separate inlet on B-404. G-403 remains the coolant preparation return on Sheet 3. The 50 mm common lines and 25 mm branches are illustrative outside diameters from Blender. Each self-operated differential-pressure regulator compares downstream nitrogen pressure with local coolant pressure at the same pump. Dashed connections on Sheet 6 show the two sensing functions. The reference pickup and its hardware remain open. [Sheet 7](outputs/current/FS-CS-007.svg) records the control function. The [valve register](outputs/current/valves.csv) lists the three references and leaves the differentials TBD.

The seven operating states are unchanged. The regulators control makeup only. No depressurization performance is assumed for the leakage return. The review of running, stopped and transient conditions is deferred along with sizing, isolation and treatment. See [D-090](../../../decisions/index.md#d-090--mechanical-pump-seal-regulation).

## Six steam generators in three circuits

**Revision E-working, 28 December 2026.** Open the [seven-sheet PDF](outputs/current/WISTR-coolant-PID.pdf) or [circulation sheet](outputs/current/FS-CS-001.svg). The [gallery study](../../../heat-transport/steam-generator-gallery/calculations/gallery-reflow.md) supplied the earlier pump estimates, superseded by H-working. See [D-087](../../../decisions/index.md#d-087--paired-steam-generator-gallery).

| Blender units | Reactor ports | Pump | Hot / cold headers | Generators |
| --- | --- | --- | --- | --- |
| A1, A2 | H1, C1 | P-101 | H-101, H-201 | SG-101A, SG-101B |
| B1, B2 | H2, C2 | P-102 | H-102, H-202 | SG-102A, SG-102B |
| C1, C2 | H3, C3 | P-103 | H-103, H-203 | SG-103A, SG-103B |

Each pair shares a 1,425 mm hot header and a 1,425 mm cold header. The twelve 1,000 mm branches carry suffixes A and B. Both cold branches join before the pump suction. The 250 MWth per generator is an equal allocation of the 500 MWth circuit target. Pump loads use the normal steam case. H-working adds the normal gauge estimates.

**D-102 · Gallery storage.** TK-401 has a bare diameter of 12 m, a height of 16 m and a working capacity of 1,337.47 m³. The [installed inventory](../../../heat-transport/steam-generator/calculations/installed-hydraulics/README.md) and [storage record](../../../heat-transport/coolant-storage/parameters.toml) supersede the D-088 tank dimensions. Sheet 2 reads the bare dimensions, insulation and working volume inputs from the storage record. The build manifest records its hash.

Each generator retains its own top gas vessel, isolation valve, level and pressure indication on Sheet 3 and dedicated relief path on Sheet 5. The six gas valves follow the same position in each existing mode on Sheet 4. Sheet 7 lists both vessels per pump. FT-101 through FT-103 measure total flow per pair. The six cold salt outlet transmitters (TT-101AC, TT-101BC and their counterparts for circuits 102 and 103) measure temperature upstream of the return headers. TT-101C through TT-103C still measure mixed return temperatures at pump discharge. Sheet 7 groups the two outlet measurements by pump. A temperature difference alone does not quantify flow sharing. Individual branch balancing, isolation and relief destinations remain open. Steam and feedwater arrows mark the boundary with the power cycle.

The modular gallery is the sole working design. The build uses [coolant-gallery.toml](coolant-gallery.toml) and [gallery-layout.toml](gallery-layout.toml). The layout contains all seven sheets, including the storage and transfer drawing. For a comparison against an existing Blender export, run the following from this directory.

```sh
python3 build.py --check --gallery-routes ../../../geometry/outputs/sg-gallery-branches/routes.json \
  --pump-routes ../../../geometry/outputs/gallery-pumps/checks.json
```

## Previous revisions

### Coolant gas return

**Revision D-working, 26 December 2026.** [Sheet 3](outputs/current/FS-CS-003.svg) shows G-403 in purple from B-401 in coolant preparation to B-404 in the Gas Management and Treatment Building. G-400 still carries coolant gas in either direction. [Sheet 6](outputs/current/FS-CS-006.svg) shows the separate clean nitrogen supply. [Sheet 7](outputs/current/FS-CS-007.svg) identifies each connection.

B-404 marks the end of the modeled return. Treatment equipment, recovery, line sizing and insulation remain open. Fuel off-gas, absorber discharge and emergency relief have separate paths. See the [seven-sheet PDF](outputs/current/WISTR-coolant-PID.pdf), [D-083](../../../decisions/index.md#d-083--coolant-gas-return) and [Blender review](../../../geometry/docs/coolant-pid-3d.md#coolant-gas-return). The model now covers 92 tags.

## Control and protection functions

**Revision C, 26 December 2026.** [Sheet 7](outputs/current/FS-CS-007.svg) groups the 26 instruments by coolant leg, gas collection vessel, storage tank and transfer line. It ties each of the seven operating states on [Sheet 4](outputs/current/FS-CS-004.svg) to its purpose. Revision C retained the existing piping and registers.

Gas pressure control at B-401 and salt inventory adjustment by P-401 serve different purposes. Expansion and draining use the same equipment positions. Their objectives differ. Sheet 7 distinguishes the relief connections on coolant Sheet 5 from the proposed [absorber trip functions](../../../reactor/absorber/design/pid/README.md#control-and-protection-functions). Transfer triggers, trip inputs, setpoints and interlocks remain open.

The `[control_review]` table stores the purpose of each state and the protection references. The renderer reads the names and P-401 entries from `[operating_states]` and checks the instrument and relief tags against the same model used by Sheets 1–6. See [D-082](../../../decisions/index.md#d-082--coolant-control-and-protection-sheet).

## Earlier revisions

**Nitrogen update, 14 October 2026 — D-068:** Sheet 6 adds the shared exterior nitrogen header and independent branches to off-gas treatment, fuel refining/recycling and coolant preparation. N-603 enters the makeup side of B-401; returning coolant gas is separate from clean nitrogen supply. Exterior branch isolation and regulation/backflow-protection functions remain provisional hardware reservations. [Current PDF](outputs/current/WISTR-coolant-PID.pdf), [nitrogen sheet SVG](outputs/current/FS-CS-006.svg), and [3D draft guide](../../../geometry/docs/coolant-pid-3d.md). The D-068 draft covered 90 tags; the 79-tag count below records the preceding D-067 draft.

**3D update, 14 October 2026 — D-067:** [Current coverage audit and Blender views](../../../geometry/docs/coolant-pid-3d.md) now represent all 79 tagged items, including coolant-gas vessels/header/valves and measurement reservations. This supersedes the historical “Blender pending” notes below. Relief destinations remain explicitly unresolved interface stubs. The lowered transfer route has its common tee beneath TK-401; full gravity drainage is not established. P&ID topology and operating-state definitions are unchanged.

Revision B, 14 October 2026 (original Revision A preserved). This is a discussion drawing based on the current coolant arrangement, with proposed measurement and isolation locations added for review. It is not an issued piping specification or an operating procedure.

## Preserved Revision A drawing package

- [Two-sheet A3 landscape PDF](WISTR-coolant-PID-rev-A.pdf).
- [FS-CS-001: circulation, editable SVG](FS-CS-001-rev-A.svg).
- [FS-CS-002: storage and transfer, editable SVG](FS-CS-002-rev-A.svg).
- [Instrument register](instruments.csv), [candidate valve register](valves.csv), and [line register](lines.csv).
- [Original Revision A build source](revisions/rev-A/build.py). The original PDF, SVGs and registers above remain unchanged.
- [Current working preview](outputs/current/WISTR-coolant-PID.pdf), regenerated from TOML; this ignored local file exists after a build.

The PDF and SVGs are deliberate review snapshots retained with their source. Temporary render images and font caches are not part of the package. The source manifest records hashes of the local references actually used; the references may include uncommitted working documentation. No research result is inferred from a Blender envelope.

## Working source and draft history

The gallery P&ID view source is [coolant-gallery.toml](coolant-gallery.toml). It imports main circulation equipment, connections and quantities from the [shared engineering model](../../engineering/README.md). Storage/transfer, instrumentation and valve proposals remain local. The independent [gallery-layout.toml](gallery-layout.toml) holds page coordinates, routes, label positions and explanatory captions. [build.py](build.py) validates both files and generates the PDF, SVGs and CSV registers. Markdown remains the explanation and review record. No engineering arrangement changed during this migration.

| Edit | File |
| --- | --- |
| Main circulation equipment, ports, connections, case inputs and dimensions | [Circuit parameters](../../../heat-transport/coolant-circuit/parameters.toml) |
| Storage/transfer, measurement intent, proposal status and shared item sheet assignments | `coolant-gallery.toml` |
| Symbol locations, route points, drawing captions and label placement | `gallery-layout.toml` |
| Reasons, assumptions, open decisions and reviewer notes | `README.md` |
| Milestone history | `REVISIONS.md` |
| Rendering or validation behavior | `build.py` |

The TOML uses explicit units in field names. TOML has no `null`, so unresolved values are omitted and listed in that table's `unresolved_fields` array. The loader restores them as unresolved internally; zero must not be used to mean unknown. For example:

```toml
[lines.L-403]
od_mm = 50.0
heated = true
unresolved_fields = ["bore_mm", "wall_mm", "temperature_C"]
```

An assigned field cannot also appear in `unresolved_fields`; the loader rejects that conflict. This convention is specific to our model, not a TOML language feature. An endpoint such as `SG-101A.salt_outlet` identifies equipment and its declared port. A line's `via = ["P-101"]` means the route enters the pump suction and leaves its discharge. This is connectivity, not a hydraulic solver. No Hurmet calculation has been translated or replaced.

Instrument `on` fields reference a line or equipment item; their descriptive `location` and `purpose` remain reviewable text. Valve and instrument status is `proposed` or `accepted_for_concept`. Neither means installed or qualified. Proposal symbols are amber; accepted concept symbols use the normal drawing color.

Layout labels can bind to model data, for example `${lines.L-101.temperature_C:.0f}`. Temperatures, SG duties and the displayed numerical basis use those bindings. Explanatory captions remain manually maintained, as does the Revision A numerical table below. Editing a topology requires updating the associated route and port anchors in the layout; this initial renderer does not automatically arrange or route equipment. It checks coolant endpoints, line-mounted instrument taps and valves against the referenced routes. It does not qualify physical geometry or automatically assess the prose.

### Build and check

Use Python 3.11 or newer, which includes the TOML parser. The dependencies are recorded in [requirements.txt](requirements.txt).

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python build.py --check
.venv/bin/python build.py
.venv/bin/python -m unittest -v test_build.py
```

Run these commands from this directory. Builds default to `outputs/current/`, already excluded by the repository's `outputs/` ignore rule. Each build includes a manifest with hashes of its model, layout, renderer, shared engineering model/adapter and referenced worksheets. Use `--model`, `--layout` and `--output` for a separate experiment; `--check` validates without writing anything. The root output directory is rejected to protect the existing Revision A files.

Validation rejects duplicate TOML tables/keys, unknown equipment ports, missing required line fields, inconsistent bore/wall/OD values, omitted instruments or valves, and coolant routes or taps that disagree with the model. Regression checks exercise those editing risks and confirm that an edited temperature reaches both the SVG and CSV.

### Review milestones

1. Edit TOML and Markdown, rebuild, and visually inspect the affected PDF pages. Review the Git diff to see exactly what changed.
2. Keep ordinary working builds in `outputs/current/`. Git tracks the source; there is no need to keep every exported PDF.
3. When a draft is ready to preserve, set its revision/date in the model and create a new `revisions/rev-B/` (or subsequent revision) directory. Keep copies of the view and shared model TOML, shared loader, layout TOML, renderer, requirements, review notes, calculation revisions/recoverable references, reference manifest and generated drawings/registers together. Never overwrite an earlier named revision.
4. Record the revision and change summary in `REVISIONS.md`, then commit the reviewed source and deliberate snapshot together when requested.

The existing Revision A deliverables remain at the package root for stable links. Their original renderer and a hash manifest are retained in `revisions/rev-A/`. The current source is labeled **I-working** to distinguish a regenerable working draft from that preserved package. The earlier YAML model, layout, renderer and dependencies are archived in [the YAML source snapshot](revisions/yaml-source-2026-10-13/README.md). The working renderer now uses TOML only. No engineering values or drawing contents changed, and no commit was made by this format migration.

## How to read the drawing

Solid lines are established process connections. Red identifies hot circulating coolant, blue the cool return, and dark lines storage/service salt. Arrows show the intended flow direction. Amber symbols identify proposed valves and measurements, rather than installed equipment. Dashed amber lines identify the measurement association; they do not prescribe impulse tubing, electrical wiring or a control signal.

Instrument letters are defined in the sheet legend. The public [ISA5.1 scope and purpose](https://www.isa.org/standards-and-publications/isa-standards/isa-standards-committees/isa5-1) provides background on consistent instrument identification. This drawing uses simplified project notation and does not claim compliance with the full standard. It assigns no control loops, interlocks, alarm/trip settings, safety classification, actuator selection or valve fail positions.

The reactor rectangle is a functional boundary. Alternating hot and cold ports down its right edge do not represent nozzle elevations. H1-H3 connect to the shared internal hot plenum; C1-C3 connect to the shared downcomer. Each external salt header serves just one pair. The internal route is downcomer, bottom plenum, bottom reflector/core coolant tubes/top reflector, hot plenum. Fuel is separate from this coolant.

Each common cold leg runs from the pair’s return header into the bottom of its main pump and from the pump discharge to the reactor. L-201/202/203 each cover the complete cold route, on both sides of a pump; a later line-class/pressure-boundary issue should split these into segments. SG secondary connections identify the power-cycle boundary only. Secondary instrumentation, air passages and emergency cooling circuits are outside this first sheet's scope.

Sheet 2 now shows P-401 as an owner-specified reversible positive-displacement pump (D-054). The same L-401/L-402 connection drains reactor coolant to storage and returns it during refill. Its physical pump ports are named `reactor_side` and `storage_side`: suction/discharge roles exchange with direction. Paired opposing arrows show bidirectional lines; `PD` labels the pump concept. G-402 connects the tank top to H-401. A single bottom branch L-404 joins L-402 and reversible L-403 at J-401, the intended low-point tee. Tank pressure sends coolant back to preparation; after the tank empties, gas follows that same bottom branch and L-403. See [the operating-state record](operating-states.md). This does not establish complete SG/low-point drainage, venting or isolation/protection arrangements. PT-401D retains its existing tag but observes the storage-side port, which is suction during refill.

## Historical compact layout and earlier engineering decisions

The following records describe the earlier three-generator configuration. For current assignments see the gallery table above.

### Equipment identification

These stable shared IDs leave Blender object names intact. SG/P-101, 102 and 103 map to graphics pairs 1, 2 and 3 at 180°, 60° and 300°. Main circulation data now feeds both views (D-053); changes appear after rebuilding. Other systems remain outside this migration.

| Drawing tags | Established equipment / source correspondence |
| --- | --- |
| R-101 | WISTR reactor assembly, imported through `models/wistr_installation.py` REACTOR configuration |
| SG-101, SG-102, SG-103 | Three steam generators; one per coolant leg, 500 MWth target each |
| P-101, P-102, P-103 | Three main cold-leg circulation pumps; configuration in `models/wistr_installation.py` |
| TK-401 | `equipment.coolant_storage`, built in `src/textual_graphics/installation_utilities.py` |
| P-401 | `equipment.coolant_transfer_pump`, same source module |
| L-401 / L-402 | `connections.coolant_transfer`, routes `reactor_to_pump` / `pump_to_storage` |
| L-403 | Preparation supply/return to J-401; existing site route awaits this tee revision |
| J-401 / L-404 / G-401 | Common low-point tee, tank-bottom branch, preparation-to-tank-top pressure gas; 3D routing pending |

## Numerical basis

| Item | Carried into this drawing | Status / reference |
| --- | --- | --- |
| Three-leg duty | 1500 MWth total; 500 MWth per generator | Existing design target |
| Salt temperature | 875 / 810 K, rounded to 602 / 537 C | Existing generator and pipe-wall worksheets |
| Circulation | 4.619533 m3/s per leg | Existing pump worksheet |
| Pump rise | 286.3092 kPa | 1.5 times preliminary generator loss; not system design pressure |
| Main pump | 1.653 MW shaft, provisional 2 MW motor | Existing pump worksheet; no supplier selection |
| Main pipe | 1425 mm bore / 25 mm nominal wall / 1475 mm bare OD | Conditional pipe-wall screening case |
| Main insulation | 400 mm radial hot / 350 mm radial return | Existing insulation estimate and installation interface |
| Transfer/supply tube | 50 mm OD, heated, 50 mm radial insulation | Visual allowances; transfer line has provisional 3 mm wall; preparation line wall unselected |
| Storage insulation | 350 mm | Current visual allowance; no revised tank heat balance |

The 1.0 MPa(g) case in the wall worksheet is a screening input, not an established design pressure. D-059 sets an approximate normal target of 1 bar(g) at the SG tops. The owner specifies that a steam-side leak enters the SG air side, not the coolant; air-side pressure response and discharge remain unresolved interfaces for the 24 MPa(a) secondary operating basis. The current pump estimate uses counterSG's 11.920866 m straight-tube length (D-063); the 17 m visual casing does not establish that internal design or validate pressure drop. The installation main pipe bore also needs harmonizing with the isolated reactor's older 1.4 m nozzle envelope.

## Review questions for the next revision

1. **Fill and drain states:** P-401 returns salt through the same connection in reverse. Resolve what empties each generator and low point, what salt remains trapped, and the valve/vent states for each transfer mode.
2. **Pressure and expansion:** establish operating/transient pressure profiles, coolant expansion accommodation, storage gas/vent arrangements, relief destinations, and response to secondary tube failure. Include thermal expansion of salt trapped by any proposed isolation.
3. **Isolation strategy:** decide whether the proposed hot/cold branch valves are practical and sufficient, whether pumps need separate maintenance isolation, and what remote actuation and position indication are needed. No valve technology or credited safety function is selected.
4. **Measurement feasibility:** choose high-temperature salt-compatible methods and maintainable locations for flow, pressure, temperature and storage level. Point symbols do not imply wetted probes or conventional impulse lines. Determine additional reactor level/pressure and heat-trace temperature coverage after the pressure/operating concept is established.
5. **Thermal and hydraulic states:** define preheat, transfer rate, heat-trace coverage and power, freezing/recovery, available suction head, reverse flow through idle legs, and shared-plenum flow distribution.
6. **Equipment interfaces:** reconcile SG internals with MSU, nozzle bores with the reactor model, and coolant inventory with usable storage capacity and freeboard.

For the next discussion, walk through normal circulation, filling, draining, loss of one pump, and a steam-generator leak on these sheets. Record desired behavior before assigning automatic actions or setpoints.

## Sources

- [Coolant pump estimate](../../../heat-transport/coolant-pump/calculations/Coolant%20pump%20estimate%20-%20Hurmet.md).
- [Coolant pipe-wall estimate](../../../heat-transport/coolant-circuit/calculations/Molten-salt%20coolant%20pipe%20wall%20-%20Hurmet.md).
- [Coolant insulation estimate](../../../heat-transport/coolant-circuit/calculations/Molten-salt%20coolant%20insulation%20-%20Hurmet.md).
- [Current interface history](../../interfaces.md), including D-014 main piping, D-041 transfer/storage and D-046 preparation supply.
- [Model configuration](../../../geometry/models/wistr_installation.py), [utility piping](../../../geometry/src/textual_graphics/installation_utilities.py), and [preparation supply](../../../geometry/src/textual_graphics/site_salt_distribution.py).

Revision A verification: both PDF pages rendered and visually inspected; flow traced from reactor through each SG and pump back to reactor, and through the common low-point tee and the single storage-bottom branch. Registers checked against drawing tags. These checks establish document consistency, not component performance or system qualification.


### D-055 working revision

The original Revision A and older Blender snapshots retain two tank-bottom connections. The current P&ID replaces these with a shared tee and adds the pressure-gas path. Gas identity, pressure and line dimensions are unresolved. This change is presently recorded in the P&ID and operating states; the 3D tee/pressure-line routing has not yet been rebuilt.


### Consolidated coolant-gas draft — 14 October 2026

D-057 replaces the earlier D-056 draft. That draft had four sheets: circulation; storage and transfer; gas collection and pressure control; and operating states. The preserved Revision A still has two sheets.

AC-101–103 remain continuously connected to the SG tops through L-101G–103G, on the SG side of V-101G–103G. Each vessel has pressure and level indication. A common pressure-control station at coolant preparation supplies and receives coolant gas through G-400 / H-401. TK-401 connects through G-402 / V-402G; the redundant G-401 line is removed. Fuel off-gas remains separate.

Normal operation holds SG gas valves open and the tank gas valve closed. Intermittent P-401 transfers use TK-401 for most expansion/contraction capacity. Agreed liquid/gas valve and pump states are in TOML and drive sheet 4; see [operating states](operating-states.md). Vessel volumes, pressure bands, transfer triggers and protection remain unresolved; D-059 sets an approximate normal target of 1 bar(g) at the SG tops. Black symbols show accepted concept items; amber retains earlier proposals. No technology or fail position is selected.

Draft workflow: collect changes and consolidate affected sources/views together. This batch updates the P&ID, registers and state record. Gas equipment and pressure-control functions remain P&ID-only; Blender regeneration and full-installation checks are deferred. Locations are schematic, not a physical piping layout.

### Storage-capacity screening — 14 October 2026

The [inventory worksheet](../../../heat-transport/coolant-storage/calculations/Coolant%20inventory%20and%20storage%20capacity%20-%20Hurmet.md) indicates that the currently modeled TK-401 can accept estimated thermal expansion if initially near its reserved heel, but cannot receive the complete circuit inventory. Approximately 509 m³ circuit volume compares with 73 m³ provisional tank working acceptance. The existing drain path/state expresses intended routing, not established receiver capacity. D-058 subsequently selects a provisional 8.2 m diameter × 16 m bare tank; placement is deferred and Blender still shows the earlier tank. The worksheet retains its original geometry baseline.

## D-061 normal-duty adoption — 14 October 2026

**Historical D-061 values below; D-063 supersedes the SG geometry, pump duty and suction pressure.**

D-061 adopts the UM hydraulic case into the shared engineering model, P&ID equipment register and graphics duty metadata: **18,500 kg/s total**, three equal 6,166.67 kg/s legs, **810–890 K**, and **3.4 m active core height**. At 810 K, pump-inlet density is 1,656.3245 kg/m³ and volume flow is **3.7231 m³/s per pump**. Full itemized loop loss is **230.681 kPa** (14.202 m cold-salt head), with **1.074 MW shaft / 1.118 MW electrical per pump**, **3.355 MW electrical total**. No SG-loss multiplier remains in the active adapter.

Normal station pressures retain the checked mean-density screen: SG tops 1 bar(g), pump suction/discharge 1.660/3.823 bar(g), reactor bottom-plenum midpoint 4.254 bar(g). Pump differential head is distinct from the static-pressure difference between ports at different heights. These values are not design pressures or relief settings.

The **2 MW motor reservations**, casing dimensions, pipe dimensions/insulation and building layout remain unchanged. Existing saved Blender scenes remain snapshots; the resolved coolant document is updated without a full Blender rebuild. SG tube geometry is retained and its 500 MW per-generator duty remains a target; SG thermal rerating, fitting losses, roughness, supplier pump curves/efficiency and NPSH remain provisional. Insulation/wall worksheets retain their earlier screening cases and need review against 890 K; adoption does not requalify them. Tank relocation and SG-failure/relief assessment remain deferred.

Sheet 1 now displays per-leg itemized duty, total UM flow and corrected core height. The equipment register records pump hydraulic, shaft and electrical powers separately from the retained motor reservation, together with selected normal pressures. Other sheets retain their existing topology and operating states.

## Dedicated high-level relief — D-062

14 October 2026. The owner selects one dedicated high-level coolant-side emergency relief connection on each SG, separate from the normal gas-collection/pressure-control piping. Add shared ports `SG-101/102/103.relief_high`, lines L-101R/102R/103R, and rupture-disc concepts RD-101/102/103. No intervening isolation valves are included. Discs are normally intact and remain open after actuation; they are not operable valves in the normal state table.

The requirement is to preserve reactor coolant inventory and prevent continued gravity drainage or siphoning after relief. A high takeoff alone does not prove retention during pressure-driven two-phase discharge. B-501 is an unresolved receiving-system interface with three separate terminations; it does not select a common header, number of receivers, pit, or vent route. No cold-leg downward dump is adopted.

Exact elevations, burst differential pressure at actual disc temperature, flow area/capacity, expelled salt volume, receiving/venting arrangement, backpressure, freeze protection, burst detection/response and subsequent cooling remain unresolved. Detailed SG-failure/transient assessment remains deferred. P&ID sheet 5 records the concept; sheet 1 cross-references it. Physical 3D nozzles/routing remain pending; no Blender rebuild or pressure-calculation change.

Checks: 15 P&ID workflow tests and eight shared-view tests pass. Updated sheets 1 and 5 visually checked; disc sizing is explicitly TBD in the register. Normal operating states and main-circulation geometry/duty remain unchanged.

## D-063 — Updated steam-generator and normal hydraulic basis

D-063 adopts the newer `counterSG.xlsx` geometry: **4,902 salt tubes per SG, 20 mm ID / 24 mm OD and 11.920866 m calculated active length**, provisionally used as straight hydraulic length. The 6,536 steam tubes are a separate bank. The 17 m casing, 18,500 kg/s total flow, 810–890 K temperatures and 3.4 m active core remain unchanged. Salt inlet/outlet labels were corrected to 890/810 K; numeric cells and formulas are unchanged.

At the retained flow, mean SG tube velocity is 2.451 m/s. SG tube friction is **70.491 kPa**, or **87.004 kPa including tube ends and collector allowances**. Full-loop pump rise is **172.162 kPa** (10.599 m cold-salt head). Per pump: **801.2 kW shaft / 834.6 kW electrical**; three-pump total **2.504 MW electrical**. Fitting sensitivity is 2.241–3.065 MW, not a certified range. The prior D-061 total was 3.355 MW.

With 1 bar(g) at SG tops, suction is **2.246 bar(g)**, discharge **3.823 bar(g)**, and reactor bottom-plenum midpoint **4.254 bar(g)**. Lower SG resistance raises suction and reduces required pump rise by matching amounts; downstream pressures stay unchanged in this fixed-flow, mean-density screen.

The revised inventory is approximately **452.3 m³**, including **55.1 m³ in all three SG tube banks**. At 890 K, the fixed cold-fill charge requires 478.7 m³, or 526.5 m³ including 10% inventory allowance. The already-selected 8.2 × 16 m storage reservation provides 622.1 m³ working acceptance under existing allowances, leaving 95.6 m³. Tank placement remains pending; the smaller saved Blender tank remains a historical layout envelope.

The shared TOML, P&ID and resolved graphics duty metadata use the checked revision. Existing 2 MW motor reservations and physical equipment/pipe envelopes are retained. Actual SG contact conductance, hydraulic extensions, local coefficients, roughness and pump curves/NPSH remain provisional. No protection setpoints, relief capacity or SG-failure assessment are established. Older Generator sizing and Brayton worksheets remain explicitly historical cases.
