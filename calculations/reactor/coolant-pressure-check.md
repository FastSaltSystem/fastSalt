# Normal coolant pressure profile for the modular gallery

**[D-096 with curved crossovers](../steam-generator/installed-hydraulics/README.md)** places the 1 bar gauge reference at 17.016 m above grade and gives 209.47 kPa mean pump rise with full chamber flow. The adopted pressure schedule below remains in effect pending review.

## D-091 reference with inspection tees

30 December 2026 · [Hurmet worksheet](Normal%20coolant%20pressure%20profile%20-%20Hurmet.md) · [Local preview](outputs/coolant-pressure/coolant-pressure.html) · [Pump study](../steam-generator/modular-pump/README.md) · [P&ID](../../design/pids/coolant-system/README.md#normal-pump-duty) · [D-091](../../decisions/index.md#d-091--modular-gallery-pump-duty-and-pressures)

At 18,500 kg/s and 810–890 K, the three drives draw **3.118 MW electrical** at 80% pump efficiency and 96% motor efficiency. Mean pump rise is **214.36 kPa** or **13.20 m** of return salt. The previous paired-gallery estimate was 159.82 kPa and 2.324 MW.

| Normal duty | P-101 · A | P-102 · B | P-103 · C |
|---|---:|---:|---:|
| Pump rise (kPa) | 214.66 | 213.75 | 214.67 |
| Head (m of cold salt) | 13.22 | 13.16 | 13.22 |
| Shaft power (kW) | 999.1 | 994.8 | 999.1 |
| Electrical input (kW) | 1,040.7 | 1,036.3 | 1,040.7 |

| Station | Elevation (m) | A (bar gauge) | B (bar gauge) | C (bar gauge) |
|---|---:|---:|---:|---:|
| SG crossover reference | 16.896 | 1.000 | 1.000 | 1.000 |
| SG cold outlet | 5.000 | 2.341 | 2.341 | 2.341 |
| Pump suction | 4.970 | 2.235 | 2.235 | 2.233 |
| Pump discharge | 5.870 | 4.235 | 4.226 | 4.234 |
| Reactor inlet | 4.510 | 4.412 | 4.408 | 4.413 |
| Bottom-plenum midpoint | 1.155 | 4.910 | 4.907 | 4.911 |
| Reactor outlet | 6.280 | 3.415 | 3.412 | 3.416 |
| SG hot inlet | 5.000 | 3.462 | 3.462 | 3.462 |

**Why the gauges differ by about 2.00 bar.** Both pump connections have the same bore. The discharge is 0.90 m higher, so 14.62 kPa of the pump rise goes into elevation. The pressure difference between the ports averages 199.74 kPa. The static bottom-plenum pressure is higher because the midpoint sits below the ports. It is a representative location, not a peak pressure or a rating. Extra digits document the reconciliation.

## Basis and limits

The [geometry review](../geometry-reconciliation.md) updates the D-091 calculation with 5.448 m of vessel nozzles per circuit. The operating case is unchanged.

- Use the [27 archived paths](../steam-generator/modular-pump/routes.json) from fastSaltModels 64fcd9f. The [installed pumps](https://github.com/FastSaltSystem/fastSaltModels/blob/c2833be/docs/gallery-pumps.md) retain their port centers. Elevations reference the [floor at −9.10 m](https://github.com/FastSaltSystem/fastSaltModels/blob/c2833be/models/wistr_installation.py). The [bank datum](https://github.com/FastSaltSystem/fastSaltModels/blob/c2833be/scripts/build_sg_modular_gallery.py) at −6.21 m plus the [14.006 m crossover height](https://github.com/FastSaltSystem/fastSaltModels/blob/c2833be/docs/sg-upper-tees.md) gives 16.896 m above that floor. The crossover represents the nominal 1 bar(g) reference pending actual liquid levels. A 0.5 bar reduction in bias shifts every gauge pressure down 0.5 bar at unchanged duty.
- Use the [modular losses](../steam-generator/modular-pump/study.py) for one path through a pair. Split the 114.542 kPa generator total at mid-crossover. The formed-tube profile, end geometry, fittings, headers, drops and chambers give 57.046 kPa downstream and 57.496 kPa upstream. Each receives half the crossover loss. Both lower connections are at 5 m. The thermal profile runs from the cold end back to the hot end in the sizing data. Normalize its temperature increments to the 810–890 K endpoints. The correction to cold-density descent is the sum of each cold-leg increment's fraction of total temperature change times its distance below the crossover. The integrated loop recovers the pump study's 3.011 kPa buoyancy credit exactly once. See the [DOE fluid flow handbook](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1012-92_VOL3.pdf) for the energy balance and thermal driving head.
- Allocate straight runs and branch losses by service and route. Assign the combined main fitting allowance 50% to hot supply, 25% to suction and 25% to discharge. Split the combined nozzle loss equally. These provisional splits affect individual pressures. The sum remains fixed. The pump study includes no extra downcomer term. The core loss is 62.817 kPa and the effective heating elevation is 3.53 m.
- Fixed equal flows give a 0.45 kPa spread in calculated bottom pressure at the shared plenum. Sheet 1 reports the mean of 4.91 bar(g). A network solution would determine actual flow sharing. Local velocity-head changes at area transitions, gas levels, pump curves, suction margin and transient pressures remain open. Neither seal regulator setpoints nor relief settings follow from these operating pressures. The 2 MW motor reservation per pump remains a layout allowance.

## Fitting sensitivity

| Generator and branch local coefficients | Mean suction (bar g) | Mean discharge (bar g) | Mean rise (kPa) | Three drives (MW) |
|---|---:|---:|---:|---:|
| Half | 2.404 | 4.058 | 180.02 | 2.618 |
| Nominal | 2.234 | 4.232 | 214.36 | 3.118 |
| Double | 1.895 | 4.579 | 283.05 | 4.117 |

The cases change local losses together at fixed flow. These are sensitivities, not independent pressure limits.

## Reproduce

From the repository root, use the [pump study environment](../steam-generator/modular-pump/README.md#reproduction-and-checks) with HURMET_RUNTIME set. The Python step stages outputs and checks the upstream pump sheet. The Node step publishes after checking the worksheet. Review the new files and update the adopted gallery quantities and source hashes in [shared TOML](../../design/engineering/coolant-system.toml) before rebuilding the P&ID.

```sh
python3 -B calculations/reactor/coolant_pressure_profile.py
node calculations/reactor/check_coolant_pressure.cjs
cd design/pids/coolant-system
python3 -B -m unittest test_build.py
python3 -B build.py
```

[Modular gallery results](coolant-pressure-results.json) include all nine circuit balances and input hashes. [Hurmet checks](coolant-pressure-hurmet-checks.json) cover 47 results on two passes, compact save/reopen, the reference pressure and elevation shifts and an efficiency perturbation. Agreement checks arithmetic and data transfer. The [14 October method and notes](https://github.com/FastSaltSystem/fastSalt/blob/df7c564/calculations/reactor/coolant-pressure-check.md) remain in Git.
