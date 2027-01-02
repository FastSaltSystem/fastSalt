# WISTR fuel-maintenance P&ID

[30 December review PDF](../../../../results/2026-12-30/drawings/WISTR-fuel-maintenance-PID.pdf) · [15 October review snapshot](../../../../results/2026-10-15/README.md#fuel-maintenance). Links into `outputs/` below refer to local builds and are not hosted on GitHub.

Revision D-working, 30 December 2026. The October snapshot preserves the three-sheet B3 draft. This revision separates selector positions from operating modes and adds a control and protection review. The original drawing remains a reference; the owner's subsequent descriptions control the additions and clarifications.

- [Four-sheet P&ID PDF](outputs/current/WISTR-fuel-maintenance-PID.pdf)
- [Sheet 1: fuel transfer and pressure valves](outputs/current/FS-FM-001.svg)
- [Sheet 2: gas services and metering pumps](outputs/current/FS-FM-002.svg)
- [Sheet 3, selector positions and operating modes](outputs/current/FS-FM-003.svg)
- [Sheet 4, control and protection functions](outputs/current/FS-FM-004.svg)
- [Operating mode register](outputs/current/operating-modes.csv)
- [Equipment](outputs/current/equipment.csv), [instruments](outputs/current/instruments.csv), [valves](outputs/current/valves.csv), [lines](outputs/current/lines.csv), [signals](outputs/current/signals.csv) and [sector tag schedule](outputs/current/sector-tag-schedule.csv)

## Operating modes and protection review

**Normal inventory.** Maintain Operation requires all 18 compartments in the six maintenance tanks to be empty of fuel. Add Fuel is the only mode for adding fuel during normal operation. Fill Core is a separate return of stored inventory after maintenance. Sheet 4 assigns **Indicated empty** to each compartment’s existing level transmitter (LT-FM-01 through LT-FM-18). A valid reading below the empty threshold gives this indication. An invalid reading leaves the status unknown. Some fuel may remain below the threshold. The threshold, low-level accuracy and allowable residual inventory remain under review. This indication is separate from the US/LT transfer completion assessment.

**High-point ultrasonic sensing.** Sheet 1 shows one proposed ultrasonic sensor at the high point of each fuel transfer line. The [sector tag schedule](outputs/current/sector-tag-schedule.csv) pairs US-FM-01 through US-FM-18 with the corresponding F-FM lines. Sheet 4 lists two indications from each sensor, flow and local liquid presence. Zero flow can occur with stationary liquid. Loss of signal leaves liquid presence unknown. A local reading cannot confirm a clear line or a broken siphon. Sensor performance in this application remains unverified.

**Empty Core.** Sheet 3 lists six operating modes. Empty Core covers bulk transfer to storage. Remove Fuel covers metered withdrawal. Sheet 4 keeps potential emergency use under Empty Core for [engineering review](emergency-removal-review.md). Emergency performance and completion criteria remain unverified.

**Transfer line assumptions.** The owner prefers to avoid mechanical isolation valves in the fuel lines. Maintain Operation assumes an unfrozen transfer path. Emergency response time remains unverified.

**Maintain Storage.** The [Sheet 1 inset](outputs/current/FS-FM-001.svg) shows pressure equalization between the core gas space and the corresponding storage gas space. The proposed source of gas at the high point is the core gas space via the fuel transfer line. There is no separate high-point gas connection. The inset applies separately to each of the 18 circuits. It depicts a functional relationship and leaves hardware, port selection and timing open.

The gas break at the high point serves the proposed anti-siphon function in Maintain Storage. Protection against pressure-driven return remains an open question. The ultrasonic sensor provides a local indication only.

**Sector tank removal.** [D-105](../../../../decisions/index.md#d-105--fuel-storage-elevation-and-sector-removal) permits the stored fuel surface to be above the active core base. With the sector connected, the storage assumptions above still apply. When a sector tank is removed, the design calls for temporary plugs in its fuel lines to prevent return flow from the maintenance tank toward the core. These plugs are specific to maintenance and are not shown on the current sheets. [INC-024](../../../../systems/inconsistencies.md#inc-024) tracks verification of shutdown margin and isolation.

**Backflow detection during Maintain Storage.** Sheet 4 pairs the ultrasonic flow direction with the level trend in the same circuit's maintenance tank compartment. For example, US-FM-01 and LT-FM-01 cover circuit 01. Flow toward the core together with a falling compartment level indicates possible backflow. An unavailable flow reading leaves the comparison inconclusive. The proposed indication does not initiate an automatic action.

**Transfer completion.** The original statements in `fuel-maintenance.toml` preserve the earlier instrumentation concept. Sheet 4 proposes a combined US/LT indication for Fill Core, Empty Core and Add Fuel. Each circuit pairs high-point flow and liquid presence with the level trend in its storage compartment. The indication does not confirm an empty compartment or trigger a selector change. Sheet 3 leaves the completion criteria open. The selector positions at completion remain unchanged.

Sheet 3 retains the four gas selector positions. **Maintain** is position 2. **Maintain Operation** and **Maintain Storage** describe where the fuel is intended to remain. Sheet 3 takes the entry command from the preceding transfer. Fill Core leads to Maintain Operation and Empty Core leads to Maintain Storage. Both descriptions end with the paired selectors in position 2. The internal connections in position 2 and any sustained hold assignment remain undecided. Off-gas venting remains a selector function.

Sheet 4 lists the existing measurements for all 18 circuits and matches each shared controller to its two vessel pressure measurements and compressor. The protection review covers retention, unintended return, shared equipment failures and proposed emergency removal. The level and pressure indicators on Sheet 1 refer to the storage compartments. The controller on Sheet 2 compares the two vessels of the shared gas unit. Neither sheet shows a direct core inventory measurement. Core-to-storage pressure equalization is shown only for Maintain Storage. No automatic emergency action or shutdown credit is assigned. See [D-084](../../../../decisions/index.md#d-084--fuel-maintenance-operating-modes).

The Sheet 1 and 2 process drawings retain their B3 connections. Their reference to the off-gas room denotes the existing room in the Gas Management and Treatment Building. The sector tag schedule maps each of the 18 transfer lines to its high-point ultrasonic sensor and corresponding storage compartment.

## Arrangement shown

Sheet 1 shows one representative sector's R1/R2, R3/R4 and R5/R6 circuits and the corresponding A/B/C storage regions in TK-FM-01. Each storage region has level and pressure sensing, and each transfer line has a high-point ultrasonic sensor. Core and storage selectors each have four positions, including Vent to off-gas. The storage-side off-gas position is used only when selected by the operator and is excluded from automatic fuel-transfer sequences. The selector circle denotes the complete multiport selection function; it does not show a fixed open path between all ports.

Matching HP, HS and OG markers connect to the pressure vessel, surge vessel and off-gas connection on sheet 2. PCV-FM-01 is removed. Each shared unit uses its two tank pressure measurements to start/stop its compressor and control their pressure difference. Sheet 2 details unit 3 (V-FM-05/06, K-FM-03, PDC-FM-03 and PT-FM-95/96), because sector 1 belongs to that existing 3D tank pair. Both pressure and surge headers branch to TK-FM-01 and TK-FM-06 valve banks. Dashed lines show the control signals. G-FM-94 supplies the surge vessel from the existing supply interface in the off-gas treatment room through the modeled common supply header and unit branch. The separate off-gas header returns to the treatment room through the same shared duct. FA brings measured fuel addition to the R5/R6 storage side. FR takes measured removal from the **R1/R2 core fuel line**, as explicitly clarified on 15 October. Sheet 2 records the [curved tank layout](../../../../decisions/index.md#d-085--vessel-mounted-tank-air-connections). The separate inlet and exhaust shown for the earlier rectangular tanks no longer apply. The [installed geometry review](../../../../calculations/geometry-reconciliation.md#fuel-maintenance) accounts for 12 vertical air tubes per tank. Heat removal, airflow control and freeze protection remain open.

The six-sector schedule expands the three circuits to 18 core selectors, 18 storage selectors and 18 each of storage level, storage pressure and high-point ultrasonic sensing. One pressure vessel, surge vessel and controller/compressor unit serves two maintenance tanks: three units total. The 3D server pairs and existing provisional sector-to-tank mapping are retained:

| Gas unit / 3D server | 3D tanks | P&ID tanks | Core sectors |
| --- | --- | --- | --- |
| 1 / P1 | F1, F2 | TK-FM-02, TK-FM-03 | 2, 3 |
| 2 / P2 | F3, F4 | TK-FM-04, TK-FM-05 | 4, 5 |
| 3 / P3 | F5, F6 | TK-FM-06, TK-FM-01 | 6, 1 |

The [pressure-unit schedule](outputs/current/pressure-unit-schedule.csv) assigns each unit its own vessel, controller, compressor and pressure-sensor tags. The [3D interface register](outputs/current/3d-interface-register.csv) records the existing model objects: `site.fuel_pressure.supply_common`, `site.fuel_pressure.offgas_common`, each server supply/return branch and `equipment.fuel_pressure_server_1..3`. The supply-room enclosure is `site.offgas_gas_supply.enclosure`, separate from the treatment train. References: [D-035 sector/tank mapping](../../../../design/interfaces.md#sector-to-maintenance-tank-services--d-035) and [existing 3D pressure servers](../../../../site/service-buildings/geometry/docs/site-study.md#fuel-pressure-servers-and-nitrogen-relocation--d-047).

This is a cross-reference to existing modeled interfaces, not a claim that the server interiors or all instrumentation are modeled in detail. Metering-pump sharing remains unspecified.

## Editable sources

| File | Purpose |
| --- | --- |
| `fuel-maintenance.toml` | Owner statements, operating states, instrumentation requirements and provenance |
| `pid.toml` | Document metadata, tags, shared units, operating modes and control review |
| `layout.toml` | Page dimensions, circuit-column offsets and header elevations |
| `build.py` | Connected drawing templates, vector PDF/SVG rendering, registers and checks |

Run `python3 reactor/fuel-maintenance/design/pid/build.py` from the repository root using Python 3.11+ with ReportLab. The PDF has native vector lines and selectable text, sized for A2 landscape; SVGs are editable. Generated outputs remain ignored by Git. The renderer no longer needs Node or Sharp.

The build checks unique tags, declared route endpoints, orthogonal routes, sector counts, recorded valve-position counts and original-source identity. `outputs/current/pid-checks.json` records input hashes and the resolved routes. Visual review checks the PDF after generation.

## Notation and open details

The sheets use conventional tagged equipment, instrument bubbles, piping, connection markers and a title block. [ISA5.1 public guidance](https://www.isa.org/standards-and-publications/isa-standards/isa5-1) is the notation reference. LT and PT denote level and pressure sensing functions. US is the project designation for an ultrasonic sensor. SEL is the multiport selector function. This draft does not claim full compliance with the purchased standard.

Solid heavy lines are process piping; solid thin instrument connections identify the measured process location. A dot means a junction. Other crossings do not connect. Dashed signal lines show the owner-specified compressor start/stop function, using the two existing pressure measurements. They do not specify wiring or a controller implementation. Core boxes are functional paired-region boundaries, not detailed internal geometry.

Compressor pressure-difference setpoint and switching band, detailed gas-interface hardware, equipment ratings, pipe specifications, fail positions, detailed controls, external fuel source/destination tie-ins, and distribution specifically to R6 within the R5/R6 pair remain TBD. The open completion criteria are recorded in `pid.toml`. The 3D model and numerical calculations are unchanged.

## Earlier draft

The previous seven-sheet source-transcription generator, TOML and reference SVG are preserved under [revisions/source-transcription-A5](revisions/source-transcription-A5/). That historical generator can be run separately from this current P&ID. The supplied original SVG is unchanged under `sources/`.
