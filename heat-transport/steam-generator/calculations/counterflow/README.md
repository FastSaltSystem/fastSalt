# Counterflow steam generator studies

**Study history.** The [modular gallery review](../../../../calculations/geometry-reconciliation.md#steam-generator-gallery) updates the routes, 30 crossovers, intake openings, insulation area and 10 m bundle restraint estimates. The comparisons below retain their earlier geometry.

29 December 2026 · Six generators in three pairs · [Model revision 145d7ba](https://github.com/FastSaltSystem/fastSaltModels/tree/145d7ba0f14697bd8bf2f8e032f2c956744e58e7)

The proposed 50-section generator has 10 m of active height and a 22.14 m bank. At 250 MW per unit the calculated requirement is **9.61 m** with the assumed contact conductance of 3,700 W/(m² K). At 2,000 W/(m² K) it rises to **11.30 m**. The tube contact assumption can therefore change whether the proposed height works.

[Open the local reports after rebuilding](../outputs/counterflow/index.html). The five Hurmet files below carry saved results. The source directories hold the numerical methods, input snapshots and report generators.

## Heat transfer and air paths

| Study | Result and scope | Source |
| --- | --- | --- |
| [Counterflow sizing](Counterflow%20sizing%20-%20Hurmet.md) | Six units share 18,500 kg/s of salt. Each has 3,600 parallel salt paths, 6,300 water U-tubes, 3,200 air tubes and 25 crossovers. | [Sizing](counterflow-sizing/study.py) and [thermal integration](counterflow-sizing/thermal.py) |
| [Air inlet resistance](Air%20inlet%20resistance%20-%20Hurmet.md) | At the two earlier comparison flows, the difference between steam-side and feedwater-side inlet losses is 0.58% and 0.50% of tube friction. These percentages measure the difference between banks. | [Parallel inlet paths](air-inlet-resistance/resistance.py) |
| [Natural circulation](Counterflow%20natural%20circulation%20-%20Hurmet.md) | The original 2.02 × 1.12 m ducts give 641.5 kg/s salt, 31.17 kg/s air and 18.37 MW across six units with fans, pumps and steam duty off. | [Coupled solver](counterflow-natural/circulation.py) |
| [Exhaust duct area](Exhaust%20duct%20area%20-%20Hurmet.md) | Doubling area at the same aspect ratio gives 20.59 MW. The added 2.13 m square case gives 20.60 MW with 664.0 kg/s salt and 35.17 kg/s air. | [Fourteen cases](counterflow-duct-area/study.py) |

The natural circulation comparison uses 890 K entering salt, 25 °C intake air, flooded paths, open louvres and a 45 m stack. The square case changes the section only. All cases retain the earlier gallery routes, including 11.85, 22.85 and 33.85 m duct lengths. The modular review uses the 43.5 m gallery. The steady calculation does not establish transient cooling performance. The casing heat loss below has a different boundary condition and should not be added to these results.

## Insulation and handling

[Enclosure insulation — Hurmet](Enclosure%20insulation%20-%20Hurmet.md) · [Independent heat balance](enclosure-insulation/insulation.py) · [Panel model](https://github.com/FastSaltSystem/fastSaltModels/blob/145d7ba0f14697bd8bf2f8e032f2c956744e58e7/docs/sg-wool-panels.md)

The [earlier pipe study](../../../coolant-circuit/calculations/molten-salt-insulation-check.md) supplies the room assumptions and the 60 °C comparison target. The new calculation uses a flat mineral wool panel with a uniform 890 K inner face. The air and surroundings are at 40 °C, the convection coefficient is 4 W/(m² K) and the metal jacket emissivity is 0.20. The outer face radiates to the room. Nearby hot panels can reduce that exchange.

| Dry panel assumption | Thickness for 60 °C | Surface at 400 mm |
| --- | ---: | ---: |
| Constant 0.080 W/(m K) | 403 mm | 60.12 °C |
| Integrated catalogue curve | 399 mm | 59.96 °C |
| Constant 0.100 W/(m K) | 503 mm | 64.79 °C |
| Constant 0.080 W/(m K), convection 3 W/(m² K) | 491 mm | 64.22 °C |

The first case gives 111 W/m² over approximately 853 m² of panels per generator, or 95 kW per unit and 570 kW across six. A 450 mm panel gives 58.0 °C in that case. The [ProRox SL 980 catalogue](https://cdn1.npcdn.net/userfiles/19090/attachment/946935/20160511_af470fec52f39d5c5320b4fe73d61e1f/product_catalogue_sa.pdf#page=12) supplies the comparison curve. Treating mean-temperature measurements as local conductivity is an approximation. Confirm installed properties, seams, hot spots and available clearance before changing the 400 mm model. A 2.234 × 1.76 m lower panel would contain 228 kg of wool at an assumed 145 kg/m³, before adding metalwork.

## Structural studies on the earlier 7 m geometry

These studies record successive layouts. Their loads and restraints differ. The longer bundle, additional supports and current panel loads require a separate structural assessment.

| Study and source | Observation |
| --- | --- |
| [Lower salt bends](lower-bend-gravity/lower_bends.py) | The floating-band calculation predicts 122 mm peak elbow displacement and 585 MPa peak root bending stress. Predicted travel exceeds available gaps, so the linear result flags a restraint problem. |
| [Water and steam legs](water-leg-gravity/screen.py) | With the split fluid inventory and no transferred salt load, the floating-band model gives a 26.8 MPa lower-leg peak and a 0.837 out-of-plane gravity multiplier. The latter flags a global mode before full gravity load. |
| [Straight support stability](straight-support-stability/study.py) | The standard pair's longitudinal gravity multiplier changes from 0.512 with gaps open to 9.73 with all five guides engaged. The separate gap solution examines which contacts develop. Full engagement is an idealization. |

## Reproduce the studies

Run from the fastSalt root. Tested with Python 3.13.15, NumPy 2.5.4, SciPy 1.18.1 and Node 24.21.0. Set HURMET_RUNTIME to the directory containing hurmet.cjs and temml.mjs. The calculation uses the repository's [Hurmet display helper](../../../../calculations/hurmet_display.cjs).

```sh
export HURMET_RUNTIME=/path/to/hurmet-runtime
python3 heat-transport/steam-generator/calculations/counterflow/rebuild.py
```

The [runner](rebuild.py) assembles working copies in the ignored outputs/counterflow directory beside this folder. It runs the solvers, generates local HTML and CSV files, checks the results and compares regenerated worksheets with the five published copies. Use `--only enclosure-insulation` for the panel check. Use `--refresh` to update the published worksheets after reviewing changed inputs. Edit the sizing and insulation templates in their respective worksheet.txt files. The other three templates live in report.py. Keep personal Hurmet edits in a separate file before refreshing.

The [worksheet check](worksheet.cjs) evaluates each sheet twice at high precision against Python results before saving compact h3 displays. The coupled solver supplies the flow and heat-transfer solutions. Hurmet checks the stated balances. The structural checks use beam benchmarks, equilibrium and mesh refinement. Migration checks compared 17 result files with the seven local studies from 29 December. The original cases agreed within numerical tolerance.

### Input provenance

- Base calculations came from [fastSalt 0fbdb0c](https://github.com/FastSaltSystem/fastSalt/tree/0fbdb0c7c4684d4cfbcc8e9496fadea2060b64c9/calculations/steam-generator). The model revision above contains the successive Blender builders.
- The first two export scripts sample sg-top. The straight support export samples sg-repeat. The runner shares the resulting [tube paths](straight-support-stability/inputs.json) with sizing and circulation. Sizing uses its own earlier gallery snapshot. Circulation uses the 50-section snapshot and the bottom-entry air geometry. The inputs allow a rebuild without Blender.
- The [water property table](counterflow-sizing/water.csv) preserves the cached numerical values from Michigan State University ME 481 Team 10, November PR5.xlsx, sheet 9, B5:G1385. The header records the workbook hash. [Extraction code](counterflow-sizing/extract.py) and [earlier equations](../WISTR%20Steam%20Generator%20%20Best-Estimate%20Equations.md) retain the source trail.
- The [prior pump and air study](../../../steam-generator-gallery/calculations/gallery-reflow.md) supplies comparison flows. The inlet and circulation cases share the bottom openings, air profile and loss model. The exhaust comparison reruns the circulation baseline.
