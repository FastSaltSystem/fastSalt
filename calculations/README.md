# Calculations

The [Reactor index](../reactor/README.md) links the core, vessel, cooling, absorber and fuel maintenance studies. The [earlier pressure profile](reactor/revisions/pressure-before-itemized-2026-10-14/README.md) remains in the historical archive.

The [Heat transport index](../heat-transport/README.md) links the five subsystems to their studies. See [circuit pressure and piping](../heat-transport/coolant-circuit/calculations/README.md), [TK-401 capacity](../heat-transport/coolant-storage/calculations/README.md) and [pump power](../heat-transport/coolant-pump/calculations/README.md). Shared worksheet tools remain here.

[WISTR v0.1 worksheet register](../results/2026-12-30/worksheets.md) · [Offline review ZIP](../results/WISTR-review-v0.1.zip)

Extract the ZIP and open **index.html** for searchable, static previews. The register includes earlier studies and four archived versions. Check the applicable geometry before comparing results.

[Current geometry, calculations and outstanding differences](geometry-reconciliation.md) · [D-096 salt inventory, storage and hydraulic results](../heat-transport/steam-generator/calculations/installed-hydraulics/README.md)

## New engineering studies

Use **Julia with Unitful** for the calculation and **Quarto** for a self-contained HTML report. Add **Pluto** when interactive comparisons help the reader. [D-097](../decisions/index.md#d-097--engineering-calculations-and-reports) records this choice. The [coolant pump power example](../heat-transport/coolant-pump/calculations/modular-pump/julia-trial/README.md) includes the source, tests, report template, notebook and commands to reproduce them.

### Write and check the calculation

1. Put the study alongside its subsystem. In its README, state the question, scope, assumptions and review status. Link the applicable design revision, inputs and upstream studies. Record which drawings or downstream calculations depend on the result.
2. Put the equations in reusable Julia functions. Read shared inputs from their maintained sources. Attach Unitful units as dimensional values enter the calculation, retain full precision and convert to display units at the end. Label gauge and absolute pressure explicitly.
3. Keep `Project.toml` and `Manifest.toml` with the study or link its shared environment. Record the tested Julia and Quarto versions and exact commands for setup, tests and rendering.
4. Test dimensions, a reference case and useful limiting cases. Explain tolerances and identify any inputs shared with the reference. Document the limits of the comparison. Record a design decision separately when a result changes the adopted design.

### Report and explore

- Generate tables, figures and results from the tested functions. In the Quarto `.qmd` report, explain the method and show source references, assumptions, checks, limitations and review status. Show units on quantities or column headings. Use readable scales such as kPa or MW and generally three significant figures.
- Use `embed-resources: true` under `format.html`. Use MathML or embed the math renderer. Open the finished HTML offline to check equations, figures and tables. Readers only need a browser.
- For sensitivity or trade-off studies, start the Pluto notebook at the report's reference case. Identify what stays fixed as inputs change. Keep the engineering equations in the shared Julia source. Static reports stand on their own without a notebook server.
- Keep routine renders under ignored `outputs/`. Preserve selected review copies with their source revision and checksums following the [publication guidance](../CONTRIBUTING.md#calculations-and-models).

### Existing studies and specialist tools

Keep existing studies and published snapshots in their original formats. Migrate a study when there is a reason to revisit it. Compare the same inputs and units, record any differences and identify which version to maintain. A new Julia study needs no parallel Hurmet worksheet.

For specialist analyses, retain the solver inputs, version, execution instructions and result provenance. Identify imported results in the report and link the source revision.

## Reading existing Hurmet worksheets

Hurmet files are text and can be versioned in Git. Their prose is Markdown, with Hurmet extensions for calculation cells and saved results. A generic Markdown viewer does not execute those cells or reproduce all of Hurmet's mathematical typesetting. Open the worksheet in Hurmet for editing and recalculation; generate HTML or PDF snapshots when a broadly viewable presentation is needed. Treat snapshots as outputs of the versioned worksheet, not independently edited sources.

## Editing existing Hurmet worksheets

Use `format = "h3"` in a Hurmet calculation cell immediately after the title.
Use the unit-aware `%%` result selector, which shows the expression and result
without repeating the expression with substituted numerical values.

- Give every dimensional input and result explicit Hurmet units. Prefer kPa,
  bar or MPa for pressure, and kJ/kg for enthalpy, when those scales are easier
  to read. State whether pressure is absolute or gauge in the surrounding text.
- Keep full input precision. `h3` controls the displayed results, not the
  precision of the calculation. Avoid manual powers-of-ten conversions when
  Hurmet can convert to the requested output unit.
- Counts, ratios, efficiencies, Reynolds numbers and friction factors are
  dimensionless. Percent and percentage-point results must be identified as such.
- Generated worksheets use [hurmet_style.py](hurmet_style.py). Numerical checkers
  use [hurmet_display.cjs](hurmet_display.cjs) to compare high-precision results
  before saving compact `h3` output; existing tolerances remain unchanged.
- Preserve archived revisions and published study snapshots. Apply this
  convention to working sheets and newly published revisions.

The [20 October display check](hurmet-display-check.md) records the conversion
and numerical comparisons for the 29 working worksheets. Locally generated
[browser previews](outputs/worksheet-review/index.html) provide a quick way to
read the current results; these outputs are not committed to Git.

## Coolant pumps for the modular gallery

[Seven Hurmet worksheets and calculation sources](../heat-transport/coolant-pump/calculations/modular-pump/README.md) · [Local review page](../heat-transport/coolant-pump/calculations/outputs/modular-pump/index.html)

The 30 December 2026 studies cover duty, impeller comparison, shaft bending, the seal gas cushion, bearing cooling, the pedestal thermal break and [pump coastdown](../heat-transport/coolant-pump/calculations/modular-pump/README.md#pump-coastdown-after-loss-of-power). D-103 adopts **3.05 MW** across the three pump drives. The 96-fin lower bearing seat reaches 66.1 °C nominally and 98.0 °C in the combined adverse case. D-103 applies the installed hydraulic duty to the gallery pressure profile and P&ID.

## Modular steam generator studies

[Installed mass and gravity checks](../heat-transport/steam-generator/calculations/installed-mass/README.md) · D-096 with removable salt covers and secondary access ports. Use 67.9 t per framed shipment, 844.3 t dry and 1,034.4 t flooded per generator for comparison.

[Study guide and source files](../heat-transport/steam-generator/calculations/modular-generator/README.md) · [Local report index](../heat-transport/steam-generator/calculations/outputs/modular-generator/index.html)

The 30 December 2026 studies compare [shipping five or ten sections](../heat-transport/steam-generator/calculations/modular-generator/Steam%20generator%20shipping%20modules%20-%20Hurmet.md), [reinforcing side openings](../heat-transport/steam-generator/calculations/modular-generator/Side%20opening%20reinforcement%20-%20Hurmet.md) and [supporting a generator over the air plenum](../heat-transport/steam-generator-gallery/calculations/modular-generator/Open%20plenum%20supports%20-%20Hurmet.md). The guide distinguishes each historical calculation from subsequent changes to the manifold ends, inspection tees and frame bracing.

## Counterflow steam generators

[Study guide and results](../heat-transport/steam-generator/calculations/counterflow/README.md) · [Enclosure insulation](../heat-transport/steam-generator/calculations/counterflow/Enclosure%20insulation%20-%20Hurmet.md) · [Local report index](../heat-transport/steam-generator/calculations/outputs/counterflow/index.html)

The 29 December 2026 studies cover the tube supports, 50-section thermal sizing, bottom inlet resistance, natural circulation, larger exhaust ducts and mineral wool panels. The guide separates results for the earlier structural trials from the 10 m gallery layout.

## Current worksheets

| Worksheet | Role and status | Checks |
| --- | --- | --- |
| [Generator sizing — Hurmet](../heat-transport/steam-generator/calculations/Generator%20sizing%20-%20Hurmet.md) | Original published worksheet with preliminary inputs | [Conversion comparison](../heat-transport/steam-generator/calculations/conversion-check.md) |
| [Generator sizing — Pluto](../heat-transport/steam-generator/calculations/Generator%20sizing%20-%20Pluto.jl) | Comparison experiment; not a parallel official worksheet to maintain | [Experiment notes](../heat-transport/steam-generator/calculations/Pluto%20-%20getting%20started.md) |

The source Calca file remains in the project owner's original calculation collection. Its location is recorded in the conversion comparison.

## Installation pump allowance

The [coolant pump estimate](../heat-transport/coolant-pump/calculations/Coolant%20pump%20estimate%20-%20Hurmet.md)
uses the generator worksheet's three-leg case plus the owner's 50% allowance.
It reserves three 2 MW motors and provisional centrifugal-pump envelopes.
[Verification and assumptions](../heat-transport/coolant-pump/calculations/pump-estimate-check.md).

## Power Plant

The [Power Plant calculation guide](../power-plant/calculations/README.md) links the working cycle, machinery, piping and auxiliary cooling studies. It distinguishes the three-branch pipe calculation from the installed gallery.

## Steam and feedwater piping

[Steam and feedwater pipe sizing — Hurmet](../power-plant/calculations/steam-water-piping/Steam%20and%20feedwater%20pipe%20sizing%20-%20Hurmet.md)
sizes branches and common headers by velocity and pressure loss, then calculates
pressure-only nominal walls with allowances and tolerance. Material stresses,
design pressure and routing budgets are provisional; no standard schedules are
selected. [Results, checks and reproduction](../power-plant/calculations/steam-water-piping/steam-water-pipe-check.md).

## Steam and feedwater insulation

[Steam and feedwater insulation — Hurmet](../power-plant/calculations/steam-water-piping/Steam%20and%20feedwater%20insulation%20-%20Hurmet.md)
estimates straight-pipe thermal loss and radial thickness. Conditional layout
allowances are 350 mm steam and 175 mm feedwater, with explicit environmental
assumptions and sensitivity cases. [Verification and reproduction](../power-plant/calculations/steam-water-piping/steam-water-insulation-check.md).

## Molten-salt coolant insulation

[Molten-salt coolant insulation — Hurmet](../heat-transport/coolant-circuit/calculations/Molten-salt%20coolant%20insulation%20-%20Hurmet.md)
extends the thermal estimate to the three coolant loops: provisional 400 mm hot
and 350 mm return insulation, with 400 mm on both as a common-thickness option.
The 1.5 m bare OD remains a thermal envelope pending wall sizing.
[Verification and sensitivities](../heat-transport/coolant-circuit/calculations/molten-salt-insulation-check.md).

## Molten-salt coolant pipe wall

[Molten-salt coolant pipe wall — Hurmet](../heat-transport/coolant-circuit/calculations/Molten-salt%20coolant%20pipe%20wall%20-%20Hurmet.md)
records the conditional 25 mm wall estimate at 1 MPa gauge and 50 MPa effective
stress, including allowances, pressure/stress sensitivities and unresolved design
checks. The calculated 1.475 m bare OD fits inside the earlier 1.5 m thermal envelope.
[Verification and reproduction](../heat-transport/coolant-circuit/calculations/molten-salt-wall-check.md).

## Reactor top insulation without hood cooling

See the [current recessed covers](geometry-reconciliation.md#removable-vessel-covers) before using the earlier mass or insulation results.

[Reactor top insulation — Hurmet](../reactor/vessel/insulated-covers/calculations/Reactor%20top%20insulation%20-%20Hurmet.md)
estimates a conditional 500 mm calcium-silicate top cover at a 602°C hot face
and 40°C room: about 57°C exposed surface and 5 kW top heat leakage. It includes
removable mass and environmental sensitivities, but does not establish vessel,
well or decay-heat cooling. [Verification](../reactor/vessel/insulated-covers/calculations/reactor-top-insulation-check.md).

- [Zirconia cover supports — Hurmet](../reactor/vessel/insulated-covers/calculations/Zirconia%20cover%20supports%20-%20Hurmet.md):
  provisional support contact stress and ceramic-only axial conduction; no material
  allowable, whole-cover heat leak or load rating is established.

- [Rigid cover cassette — Hurmet](../reactor/vessel/insulated-covers/calculations/Rigid%20cover%20cassette%20-%20Hurmet.md):
  block pressure, bottom channel/liner and rod screening, plus explicitly imported
  Python upper-frame deflections for the rigid-block alternative.

- [T-grid cover — Hurmet](../reactor/vessel/insulated-covers/calculations/T-grid%20cover%20-%20Hurmet.md): earlier five-level recessed-grid
  per-layer runner/collar and accumulated hanger/ceramic-bearing screening, direct-seating average pressure,
  and explicitly imported lifted-only upper-frame result. Supersedes the tray/post
  assumptions of the previous rigid-cover sheet for this revision.


## Rankine-cycle power plant

[Rankine cycle - Hurmet](../power-plant/calculations/power-cycle/Rankine%20cycle%20-%20Hurmet.md) presents the
first regenerative main-steam-reheat case from the owner's system diagram,
with a 5 kPa condenser. Steam properties and coupled extraction fractions are
explicitly imported from a versioned Python/CoolProp calculation. Hurmet handles
flow/power scaling and the conditional condenser estimate. See the
[design basis, state table and checks](../power-plant/calculations/power-cycle/README.md).


[Cooling-water cases - Hurmet](../power-plant/calculations/power-cycle/Cooling-water%20cases%20-%20Hurmet.md)
checks the accepted 20/30/35°C inlet-water assumptions against one unchanged
condenser envelope. Coupled pressures and cycle results are explicitly imported;
Hurmet verifies thermal area and water temperature rise.


[Selected reheat and wetness - Hurmet](../power-plant/calculations/power-cycle/Selected%20reheat%20and%20wetness%20-%20Hurmet.md)
is the current preliminary power-cycle basis (D-026). It replaces the initial
4 MPa / 470°C trial for equipment studies, retaining its source/results for
comparison. A single main-steam reheater at revised pressures meets the provisional
moisture and thermal-approach screens with a 5 kPa condenser floor.


[Power plant equipment sizing - Hurmet](../power-plant/calculations/power-cycle/Power%20plant%20equipment%20sizing%20-%20Hurmet.md)
adds preliminary exchanger areas, turbine exhaust passages, generators, pump duties,
deaerator storage and main/extraction pipe bores. [Sizing notes](../power-plant/calculations/power-cycle/equipment-sizing-notes.md)
distinguish calculated requirements from layout allowances. The higher proposed
pump pressures need cycle reclosure before updating performance; no graphics change.


[BFP drive comparison — Hurmet](../power-plant/calculations/power-cycle/BFP%20drive%20comparison%20-%20Hurmet.md)
compares matched steam/electric pump drives with rebalanced heater extractions and
proposed pump pressure budgets. Electric drive has a conditional 4 MW penalty,
with increased reheater capacity; a candidate for review, not a replacement of
the selected equipment or diagram. Python and Hurmet checks are recorded with it.


[Motor-BFP equipment sizing — Hurmet](../power-plant/calculations/power-cycle/Motor-BFP%20equipment%20sizing%20-%20Hurmet.md)
is the current preliminary equipment revision (D-029): revised reheater, generators,
electric pump supplies and pipe bores, with the first dimensional building draft.
Earlier steam-drive schedules remain historical references. Fifty Hurmet numerical
comparisons, two sensitivities and four-case pipe-velocity checks passed.


[Curved maintenance tank capacity — Hurmet](../reactor/fuel-maintenance/calculations/Curved%20maintenance%20tank%20capacity%20-%20Hurmet.md) gives 3.859 m³ per tank after deducting the air tubes and divider plates against 3.087 m³ assigned. The [compartment comparison](geometry-reconciliation.md#fuel-maintenance) replaces the [October rectangular tank estimate](../reactor/fuel-maintenance/calculations/Maintenance%20fuel%20tank%20capacity%20-%20Hurmet.md) for the vessel-mounted layout.


[Steam Brayton cooler — Hurmet](../power-plant/calculations/power-cycle/Steam%20Brayton%20cooler%20-%20Hurmet.md) screens a non-condensing auxiliary heat-removal loop at the existing generator temperature endpoints. Real-steam states are explicitly imported from Python; Hurmet checks duty scaling, shaft-power margin and an illustrative air-fan load. It does not revise the main power cycle or establish a qualified cooling system.

[Brayton-driven salt pump — Hurmet](../power-plant/calculations/power-cycle/Brayton-driven%20salt%20pump%20-%20Hurmet.md) couples the auxiliary cycle surplus to the existing generator salt-flow resistance plus 50%, including electric-drive losses, pump heat return and a shared three-leg case. Flow roots are imported from Python; Hurmet recalculates 32 hydraulic and thermal checks. This remains an exploratory estimate.

[Brayton fan and salt-pump balance — Hurmet](../power-plant/calculations/power-cycle/Brayton%20fan%20and%20salt%20pump%20balance%20-%20Hurmet.md) estimates simultaneous fan and salt-pump power at 30 and 50 MW per leg, with air-side sensitivities and a conditional power-balance boundary. Cooler and machinery sizes scale between cases; heat-transfer capacity remains unverified. Seventeen numerical checks and duty/air-side sensitivity checks pass.

[Nitrogen versus steam Brayton — Hurmet](../power-plant/calculations/power-cycle/Nitrogen%20versus%20steam%20Brayton%20-%20Hurmet.md) compares real-fluid power, volume, air-cooler conductance, charge pressure and fan/pump margin. Thermodynamic states are imported from Python; eleven Hurmet checks pass. A subambient 8:1 nitrogen case is explicitly rejected. This remains a fluid-choice study.

[Open-air Brayton cooler — Hurmet](../power-plant/calculations/power-cycle/Open-air%20Brayton%20cooler%20-%20Hurmet.md) evaluates externally heated once-through air with intake/exhaust losses and no secondary cooler or fan. It includes a matched-temperature case, volume/energy comparison and salt-pump margin. Ten Hurmet checks pass; exchanger and discharge suitability remain unresolved.

[Brayton cooler size comparison — Hurmet](../power-plant/calculations/power-cycle/Brayton%20cooler%20size%20comparison%20-%20Hurmet.md) distinguishes calculated flow-area requirements from tentative equipment boxes and space reservations for 30 MW trains. Existing salt heaters and unselected separate facilities are excluded. Twelve numerical checks pass; layout dimensions remain unverified.

[Simple CO₂ Brayton cooler — Hurmet](../power-plant/calculations/power-cycle/Simple%20CO2%20Brayton%20cooler%20-%20Hurmet.md) screens a compact, unrecuperated high-pressure working loop and its separate dry cooler. It includes same-pressure nitrogen and compressor-temperature comparisons. Twelve Hurmet checks pass. Student emergency-air-passage calculations are excluded.

[Coolant inventory and storage capacity — Hurmet](../heat-transport/coolant-storage/calculations/Coolant%20inventory%20and%20storage%20capacity%20-%20Hurmet.md) records the earlier D-092 tee case of 1,044.8 m³. For the installed covers use the [D-096 inventory and hydraulics](../heat-transport/steam-generator/calculations/installed-hydraulics/README.md). The 12 m × 16 m TK-401 provides 1,337.47 m³ working capacity. [Volume breakdown and checks](../heat-transport/coolant-storage/calculations/coolant-inventory-check.md).


[Normal coolant pressure profile — Hurmet](../heat-transport/coolant-circuit/calculations/Normal%20coolant%20pressure%20profile%20-%20Hurmet.md) follows the three modular gallery circuits from the 1 bar(g) crossover reference. Estimated mean pressures are 2.28 bar(g) suction, 4.23 bar(g) discharge and 4.90 bar(g) at the bottom-plenum midpoint. [Results, assumptions and 47 Hurmet checks](../heat-transport/coolant-circuit/calculations/coolant-pressure-check.md).


[Core coolant pressure loss — Hurmet](../reactor/core/calculations/Core%20coolant%20pressure%20loss%20-%20Hurmet.md) uses owner-selected UM flow and corrected 3.4 m height: approximately 44.5 kPa active-core friction or 62.7 kPa including reflector extensions and provisional end losses. It distinguishes 2.993 m/s mean velocity from 3.035 m/s hot-outlet velocity and documents the report's count/area mismatch. [Checks](../reactor/core/calculations/core-coolant-loss-check.md).


## Modular coolant pumps

Use the [modular pump studies](../heat-transport/coolant-pump/calculations/modular-pump/README.md) for all three circuits. The modular pressure balance supersedes the [October pump estimate](../heat-transport/coolant-pump/calculations/coolant-pump-itemized-check.md). The 2 MW motor reservation per pump remains unchanged.

## Historical SG workbook — D-063

[Source and correction record](../heat-transport/steam-generator/calculations/sources/README.md). Corrected `counterSG.xlsx` labels; independently reproduced 11.920866 m length. The compact October estimates used this geometry. Earlier Generator sizing and auxiliary Brayton calculations remain historical.

## Absorber system

[Absorber capacity and gas modules — Hurmet](../reactor/absorber/calculations/Absorber%20capacity%20and%20gas%20modules%20-%20Hurmet.md) compares the source charges with current 3D envelopes and gas-space balances. See the [P&ID and assessment](../reactor/absorber/design/pid/README.md). Bottom-reflector volume is excluded; updated injection time remains unresolved.
