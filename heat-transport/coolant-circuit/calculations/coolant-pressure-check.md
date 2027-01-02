# Normal coolant pressure profile for the modular gallery

**D-103 adopts 3.05 MW nominal electrical input across the three coolant pumps.** The [installed generator calculation](../../steam-generator/calculations/installed-hydraulics/README.md) uses the full chamber area, removable covers and curved elbows. The [earlier tee balance](coolant-pressure-tee-reference.json) remains available for comparison.

## Normal duty

1 January 2027 · [Hurmet worksheet](Normal%20coolant%20pressure%20profile%20-%20Hurmet.md) · [Local preview](outputs/coolant-pressure/coolant-pressure.html) · [Pump study](../../coolant-pump/calculations/modular-pump/README.md) · [P&ID](../../../design/pids/coolant-system/README.md#normal-pump-duty) · [D-103](../../../decisions/index.md#d-103--nominal-coolant-pump-power)

At 18,500 kg/s and 810–890 K, the three drives draw 3.046614 MW electrical before rounding at 80% pump efficiency and 96% motor efficiency. Mean pump rise is **209.47 kPa** or **12.90 m** of return salt. The previous tee calculation gave 214.36 kPa and 3.118 MW.

| Normal duty | P-101 · A | P-102 · B | P-103 · C |
|---|---:|---:|---:|
| Pump rise (kPa) | 209.78 | 208.86 | 209.79 |
| Head (m of cold salt) | 12.92 | 12.86 | 12.92 |
| Shaft power (kW) | 976.3 | 972.1 | 976.4 |
| Electrical input (kW) | 1,017.0 | 1,012.6 | 1,017.0 |

| Station | Elevation (m) | A (bar gauge) | B (bar gauge) | C (bar gauge) |
|---|---:|---:|---:|---:|
| SG crossover reference | 17.016 | 1.000 | 1.000 | 1.000 |
| SG cold outlet | 5.000 | 2.384 | 2.384 | 2.384 |
| Pump suction | 4.970 | 2.278 | 2.278 | 2.277 |
| Pump discharge | 5.870 | 4.229 | 4.221 | 4.228 |
| Reactor inlet | 4.510 | 4.406 | 4.403 | 4.407 |
| Bottom-plenum midpoint | 1.155 | 4.905 | 4.901 | 4.906 |
| Reactor outlet | 6.280 | 3.410 | 3.406 | 3.411 |
| SG hot inlet | 5.000 | 3.457 | 3.457 | 3.457 |

**Why the gauges differ by about 1.95 bar.** Both pump connections have the same bore. The discharge is 0.90 m higher, so 14.62 kPa of the pump rise goes into elevation. The pressure difference between the ports averages 194.86 kPa. The static bottom-plenum pressure is higher because the midpoint sits below the ports. It is a representative location, not a peak pressure or a rating. Extra digits document the reconciliation.

## Basis and limits

The [geometry review](../../../calculations/geometry-reconciliation.md) updates the D-091 calculation with 5.448 m of vessel nozzles per circuit. The operating case is unchanged.

- Use the [27 archived paths](../../coolant-pump/calculations/modular-pump/routes.json) and [installed dimensions](../../steam-generator/parameters.toml). The bank datum is −6.21 m and the crossover axis is 14.126 m above it. Relative to the building floor at −9.10 m, the reference is 17.016 m. The actual gas and liquid interface remains to be confirmed. Changing the 1 bar(g) bias shifts all gauge pressures equally at fixed flow.
- The [installed losses](../../steam-generator/calculations/installed-hydraulics/results.json) total 109.654 kPa per generator path, with 54.631 kPa downstream of mid-crossover and 55.023 kPa upstream. Each leg includes half the crossover loss. Both lower connections are at 5 m. The 810–890 K thermal profile weights the hydrostatic terms. The loop includes the 3.011 kPa buoyancy credit once.
- Allocate straight runs and branch losses by service and route. Assign the combined main fitting allowance 50% to hot supply, 25% to suction and 25% to discharge. Split the combined nozzle loss equally. These provisional splits affect individual pressures. The sum remains fixed. The pump study includes no extra downcomer term. The core loss is 62.817 kPa and the effective heating elevation is 3.53 m.
- Fixed equal flows give a 0.45 kPa spread in calculated bottom pressure at the shared plenum. Sheet 1 reports the mean of 4.90 bar(g). A network solution would determine actual flow sharing. Local velocity-head changes at area transitions, gas levels, pump curves, suction margin and transient pressures remain open. Neither seal regulator setpoints nor relief settings follow from these operating pressures. The 2 MW motor reservation per pump remains a layout allowance.

## Fitting sensitivity

| Crossover and lower elbow coefficients | Mean suction (bar g) | Mean discharge (bar g) | Mean rise (kPa) | Three drives (MW) |
|---|---:|---:|---:|---:|
| Half | 2.344 | 4.159 | 196.08 | 2.852 |
| Nominal | 2.278 | 4.226 | 209.47 | 3.047 |
| Double | 2.145 | 4.361 | 236.27 | 3.436 |

Only the crossover and lower elbow coefficients change at fixed flow. Using the earlier effective chamber area at nominal coefficients gives 3.114 MW. [INC-002](../../../systems/inconsistencies.md#inc-002) tracks these assumptions.

## Reproduce

From the repository root, use the [pump study environment](../../coolant-pump/calculations/modular-pump/README.md#reproduction-and-checks) with HURMET_RUNTIME set. The [installed study](../../steam-generator/calculations/installed-hydraulics/README.md#reproduce) supplies the reviewed losses. If the historical inputs change, run the Python command with `--reference` first, review the staged tee baseline, update its snapshot and hash, then refresh the installed study. The normal command compares all station pressures with that study. After the worksheet checks, review the adopted gallery quantities and source hashes in [shared TOML](../parameters.toml) before rebuilding the P&ID.

```sh
python3 -B heat-transport/coolant-circuit/calculations/coolant_pressure_profile.py
node heat-transport/coolant-circuit/calculations/check_coolant_pressure.cjs
cd design/pids/coolant-system
python3 -B -m unittest test_build.py
python3 -B build.py
```

[Modular gallery results](coolant-pressure-results.json) include all nine circuit balances and input hashes. [Hurmet checks](coolant-pressure-hurmet-checks.json) cover 47 results on two passes, compact save/reopen, the reference pressure and elevation shifts and an efficiency perturbation. Agreement checks arithmetic and data transfer. The [14 October method and notes](https://github.com/FastSaltSystem/fastSalt/blob/df7c564/calculations/reactor/coolant-pressure-check.md) remain in Git.
