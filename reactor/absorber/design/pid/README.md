# Absorber system draft

[30 December review PDF](../../../../results/2026-12-30/drawings/WISTR-absorber-PID.pdf) · [15 October review snapshot](../../../../results/2026-10-15/README.md#absorber). Links into `outputs/` below refer to local builds and are not hosted on GitHub.

Revision F, 2 January 2027. D-121 updates the tank boundaries, reflector locations and volume comparison on Sheet 3. Revision E, 26 December 2026. D-081 adds one proposed high-temperature switch per chamber and a fifth sheet for control and protection. Revision D (D-080) moved the twelve maintenance connections introduced in D-079 to the bottoms of the hot-plenum reservoirs. Revision B (D-078) updated the D-070 capacity screen and D-071 gas services for the [in-vessel reservoir model](https://github.com/FastSaltSystem/fastSaltModels/blob/b5812b2/docs/plenum-reservoirs.md). The original process and gas service tags are unchanged.

## Review

- [Five-sheet P&ID and capacity review](outputs/current/WISTR-absorber-PID.pdf)
- [Circuit diagram SVG](outputs/current/FS-AS-001.svg), [valves, ports and operating functions](outputs/current/FS-AS-002.svg), [capacity review](outputs/current/FS-AS-003.svg), [separate charging/discharge headers](outputs/current/FS-AS-004.svg), [control and protection functions](outputs/current/FS-AS-005.svg)
- [Hurmet worksheet](../../calculations/Absorber%20capacity%20and%20gas%20modules%20-%20Hurmet.md) and [browser preview](../../calculations/outputs/absorber-capacity/absorber-capacity.html)
- [Calculation results](../../calculations/absorber-capacity-results.json) and [Hurmet checks](../../calculations/absorber-capacity-hurmet-checks.json)
- [Expanded register](outputs/current/register.csv) and [topology checks](outputs/current/checks.json)
- [Blender absorber assembly](../../../../geometry/outputs/absorber-system/WISTR-absorber-system-full.blend), [tank measurements](../../calculations/absorber-tanks-audit.json) and [plenum equipment measurements](../../calculations/absorber-plenum-audit.json)

## Confirmed arrangement

Each of six narrow in-core absorber tanks contains independent primary and secondary chambers, with source salt volumes of 0.1589 and 0.1938 m³ respectively. Each chamber has its own salt reservoir in the hot plenum and a gas module on the catwalk. Absorber salt moves into and out of the chambers; the tanks remain stationary. A identifies the inner primary chamber and B the outer secondary chamber.

Each tank spans Z = −7.27 to −3.87 m. One full-height 1 mm divider separates the chambers. The top reflector extends to the hot plenum floor at −3.62 m, with two gas passages per tank. The tank ends at 1,900 mm radius. A separate 300 mm radial reflector continues to 2,200 mm. Both reflector pieces are excluded from chamber volume.

Each 50 mm OD salt line runs inside the vessel from a reservoir bottom to the underside of a chamber. The low point below the active core is intentional. Two 25 mm OD process gas tubes per circuit cross the spider, one from each gas space. The proposed instrument connections are schematic. Sheet 4 covers separate gas services to the modules.

## Control and protection functions

Sheet 1 shows the proposed TSH-701A high-temperature switch and its functional link to XV-701A in red. TT-701AR continues to monitor reservoir temperature separately. The switch symbol identifies a function in this circuit. Its position on the page does not assign a probe location.

[Sheet 5](outputs/current/FS-AS-005.svg) lists all twelve TSH and XV pairs. Each switch would interrupt power to its own gas-routing valve. The proposed position on loss of valve power is Inject. Sheet 2 describes the powered commands Remove, Hold and Inject. The maintenance isolation valves retain their individual functions.

The `[controls]` section of [the circuit definition](absorber-system.toml) records the proposed response. The register uses `acts_on` for the switch target and `on` for an instrument's measuring point. The sensed medium, sensing point, setpoint, response time, command priority and reset behavior remain open. Separate tags alone do not establish independence or confirm absorber delivery.

## Individual salt maintenance ports

Sheet 1 shows a second connection at the bottom of reservoir RS-701A. Line L-M-701A passes through the spider plug to external isolation valve V-701AM and terminates at MP-701A for filling or draining during major maintenance. The existing 50 mm reservoir line remains separate. Sheet 2 lists all twelve sets of tags, one for each primary and secondary chamber. Each of the six plugs therefore carries four gas tubes and two dedicated maintenance lines. There is no common salt manifold or permanent transfer line to another building.

The drawing assumes normally closed isolation valves. Line size, heat tracing, plug details and remote connection hardware are open. The [Revision D Blender variant](../../../../geometry/outputs/absorber-reservoir-maintenance/WISTR-reservoir-maintenance.blend) shows these connections with a provisional 25 mm OD and illustrative capped ports. The current model uses inner A and outer B. The Revision B worksheet excludes the additional inventory in these lines. The schematic does not establish complete drainage.

## Capacity findings

Each rounded reservoir fits in a 680 mm diameter by 890 mm high cylinder. The bottom is at Z = −3.00 m, 0.62 m above the plenum floor and 0.87 m above the active core. The top is at −2.11 m. The 323.2 L bounding cylinder gives 258.6 L at the trial 80% allowance. Each source charge is smaller than that allowance. Actual internal capacity, line inventory, residual salt and thermal expansion still need review.

Each 61.15 mm wide tank has a 382.55 L exterior envelope. The cavities measure 158.66 L in A and 197.48 L in B before fittings. The [calculation](../../calculations/README.md#chamber-volume-comparison) compares these with the Michigan totals and the earlier injection charges separately. The historical primary charge exceeds the cavity by 0.24 L.

| Combined ideal pressure and surge volumes per module | Primary | Secondary |
| --- | ---: | ---: |
| Historical study charges | 1,022.3 L | 1,182.2 L |

Both results exceed the unchanged 643.4 L lower cylinder. The upper box has 929.5 L gross before equipment. The fit of two gas vessels, compressor and fittings remains open. The worksheet retains the earlier equal-temperature assumption and uses a bounding cylinder for the reservoir. The pressure vessel volume equals the charge. No new module envelope or pressure setting has been adopted.

These are equal-temperature isothermal balances with density inferred from the report's pressure/head, zero heel and initially filled salt piping. Actual hot/cold gas temperatures, additional gas lines and physical gas volumes require review. Equilibrium at exactly full is not a liquid-carryover protection scheme. Calculated pressures are not selected settings.

## Separate gas charging and discharge

D-071, 15 October 2026: the owner chooses a pair of service lines per absorber module. **H-700N** carries clean nitrogen from the gas-treatment-area distribution to twelve **N-701A through N-706B** branches. Each has its own **V-…N** isolation valve and a provisional **NRV-…** nonreturn function. Twelve separate **G-701A through G-706B** branches, each with **V-…R** isolation, collect into **H-700R** and return via **G-700** to **B-700T**, a receiving interface before treatment. Discharge has no direct route into the clean nitrogen header.

The charging supply boundary **B-700N** refers to the existing **B-602** nitrogen distribution in the gas-treatment area, downstream of the clean supply. It reserves pressure/flow conditioning and supply isolation without selecting devices or settings. The dedicated return is not connected to that nitrogen distribution. Treatment capacity, receiving pressure, hold-up and final release arrangements remain unspecified.

The draft provisionally connects both module service ports to the surge vessel. The existing recovery compressor supplies the pressure vessel. This internal choice is for review: it does not establish how every isolated gas space can be depressurized or purged. Module valve types, actuation, fail positions and pressure limits are unresolved. Each charging branch reserves backflow prevention, with hardware and protection design still open.

Both module isolation valves are closed during normal absorber duty in the draft, preserving independent circuit gas volumes. Charging uses the supply connection with return isolated; discharge uses the return with supply isolated. These describe intended connections, not an operating procedure. Module-side dead-leg volumes must be added to the final gas balance; shared headers are excluded while isolated. Service discharge does not replace an overpressure protection system.

The five-sheet P&ID expands to 330 unique tags covering 88 equipment and boundary records, 122 lines, 72 instrument proposals including twelve high-temperature switches, 36 gas service valve functions and 12 salt maintenance valves. All endpoints, valve-line associations and discharge/clean-supply separation are checked. The charging and return headers remain unmodeled in Blender.

## Source discrepancies and timing

In the Word document, Eq 5 omits the hydrostatic term from the printed denominator; its reported results are consistent with including that term. Eq 14 has a sign inconsistency with the physically consistent Eq 17. Equal volume flow does not imply equal velocities through different cross-sections. These are recorded in the worksheet without editing the original.

The reported 18.2/22.2 s times are preserved as historical results. No updated time is claimed: the report lacks numerical pipe bore, hydraulic length, viscosity and roughness, and the 3D route shows geometry only. Gas restrictions, temperature changes, valve performance and required insertion time remain unresolved.

## Sources and generation

[Engineering basis](../../parameters.toml) stores source hashes, measured geometry, owner changes and calculation assumptions. [System TOML](absorber-system.toml) defines a reusable circuit and six-by-two repetition. [Layout TOML](layout.toml) places it independently. The builder reuses the coolant drawing primitives without modifying the coolant system.

After rebuilding the Full absorber model, run `blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python reactor/absorber/calculations/audit_absorber_tanks.py` from the repository root. The tank audit replaces the six historical tank dimensions. The plenum audit remains the source for the unchanged reservoirs, module cylinders and control enclosures.

Run `python reactor/absorber/calculations/absorber_capacity.py` from the hub, then `node reactor/absorber/calculations/check_absorber_capacity.cjs` with `HURMET_ENGINE` and `TEMML_ENGINE` set to the project bundles. The pinned Hurmet engine is commit `8e82edefe91f1fff5d79df046880fcb5375ed1c4`, with the hash recorded in the check report. Run `python reactor/absorber/design/pid/build.py` with ReportLab available to recreate PDF, SVGs and registers. Working outputs remain ignored.

The module routing block shows remove (P-A/R-S), inject (P-R/A-S), and a proposed blocked hold state. Physical valve selection, verification of the proposed de-energized position, detailed control logic, instrumentation technology and compressor duty remain open. Separate absorber discharge is routed to a receiving interface before gas treatment; the specific treatment train and its relationship to fuel off-gas equipment remain unresolved. This is a discussion P&ID, not an operating procedure.
