# Can natural circulation carry the heat to the air tubes?

**At an imposed 120 kg/s of coolant salt, the six generators together transfer about 10.1 MW to 18.4 kg/s of naturally circulating air. The reference calculation finds no steady forward salt flow that can sustain this duty without pumping.** The result depends strongly on where the air picks up the heat. The main uncertainty is the heat transfer along the first few metres of each leg.

The [earlier air calculation](gallery-air.md) held every air wall at 850 K and gave 10.3 MW. Here the incoming salt is held at 890 K (617 °C) and the air enters at 25 °C. Both outlet temperatures follow from the calculation. We chose 120 kg/s to test roughly 10 MW over the familiar 80 K salt temperature drop. The model then varies salt flow to look for a point where buoyancy balances resistance. All flow rates and heat duties below cover the whole plant unless marked otherwise.

## Where the heat leaves the salt

The straight legs rise from 1.42 to 9.51 m above the floor. Their midpoint is 5.46 m, well above the assumed core heating center of 3.53 m. But the incoming air picks up **6.37 MW in the bottom 2.02 m** across all six units. Near the top, the air is already hot. Each column below uses the same imposed 120 kg/s of salt to isolate this effect.

| Elevation above floor (m) | Reference (MW) | Half air film conductance (MW) |
| --- | ---: | ---: |
| 8.50–9.51 | 0.22 | 0.38 |
| 7.49–8.50 | 0.30 | 0.46 |
| 6.48–7.49 | 0.42 | 0.57 |
| 5.46–6.48 | 0.60 | 0.71 |
| 4.45–5.46 | 0.87 | 0.91 |
| 3.44–4.45 | 1.29 | 1.22 |
| 2.43–3.44 | 2.09 | 1.76 |
| 1.42–2.43 | 4.28 | 2.97 |

The [DOE fluid flow handbook](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1012-92_VOL3.pdf#page=62) explains why the relative elevation of the heat source and sink matters. For our linear density fit, the equivalent cooling height is the elevation weighted by the local salt temperature drop. The calculation integrates the density difference over both legs, including the change of flow direction at the crown.

At 120 kg/s, the salt leaves the generator at 807 K. Each metre of effective cooling height above the core heating center provides about 458 Pa. The effective cooling height is **3.39 m**, giving −63 Pa in the forward direction. To overcome 97 Pa of losses, it would have to be **3.74 m** for this particular temperature and flow. The difference of 0.35 m is a diagnostic of this calculation. Changing the geometry would also change the flows and temperatures.

| Pressure balance along one path | Pa |
| --- | ---: |
| Core including reflector passages | 37.0 |
| Straight salt passages in one generator | 29.0 |
| Salt bends, ends and transitions | 24.1 |
| Main piping, nozzles and branch | 5.6 |
| Stopped pump, assumed free passage | 0.95 |
| Total loss | 96.6 |
| Available buoyancy | −63.2 |
| Buoyancy less losses | **−159.8** |

## Two ways heat reaches the air

The reference trial gives **1.68 MW per generator**. Across the six units, 5.06 MW leaves the rising salt legs and 5.01 MW leaves the descending legs. Two separate streams of air rise from the plenum. Their combined outlet temperature is about 548 °C.

- **Directly between adjacent flats, 3.93 MW.** The assumed path spans the salt film, two steel walls and a narrow gap. The drawing leaves 0.54 mm between nominal flats. We assumed two strips 20 mm wide per air passage with gap conductance of 100 W/(m²·K).
- **Through the walls of neighboring steam tubes, 6.14 MW.** Four parallel paths per air passage each include the salt film, the salt and air tube walls, two interfaces at 2,000 W/(m²·K) each and circumferential conduction through a 60° arc of the 24 mm steam tube. We assume 12.6 mm wide contact arcs, 2 mm steel walls and conductivity of 19 W/(m·K). Water and steam carry no heat away in this scenario.

These are trial [interface resistances](https://help.solidworks.com/2024/english/SolidWorks/cworks/c_thermal_contact_resistance.htm). Contact width, pressure, gaps at operating temperature and the actual wall temperature distribution are unknown. Both paths feed a common air film over the full inner perimeter. With the reference assumptions, mean film coefficients are 69 W/(m²·K) for salt and 10.8 W/(m²·K) for air. The mean overall coefficient on inside air area is 8.82 W/(m²·K). Pressing the flats together at 2,000 W/(m²·K) raises their share from 39% to 51%, while total duty changes by only 0.04 MW.

## What changes the circulation result?

The solver checks 23 flows from 35 to 500 kg/s and refines sign changes in net pressure. The first two numerical columns describe **imposed flow**. The last two report **pump-off pressure balances only**. A dash means no forward crossing was found in the scan. The model cannot decide whether stagnant, reversing, unequal or oscillatory flows would develop.

| Case | MW at 120 kg/s | Net Pa at 120 kg/s | Balanced kg/s | Balanced MW |
| --- | ---: | ---: | ---: | ---: |
| Reference | 10.07 | −160 | — | — |
| Pressed flats | 10.11 | −183 | — | — |
| Steam interfaces at 200 W/(m²·K) | 10.02 | −134 | — | — |
| Steam interfaces at 100 W/(m²·K) | 9.98 | −114 | — | — |
| Double salt film coefficient | 10.14 | −200 | — | — |
| No steam wall conduction | 9.70 | −10 | 113† | 9.66† |
| Half effective air film conductance | 8.98 | +65 | 156 | 9.10 |
| Half air film and pump K of 100 | 8.98 | +47 | 141 | 9.06 |
| Both bores scaled to 314 mm² | 6.03 | −197 | — | — |
| Scaled bores and half air film | 5.87 | +29 | 133 | 5.89 |
| Air transition at Re 3,000–5,000 | 10.33 | −3 | 118 | 10.32 |
| Crown loss K of 8 | 8.49 | −66 | — | — |
| Hot salt at 850 K | 9.43 | −172 | — | — |

† The no-bridge solution gives a local salt-side wall estimate of 664 K, below the workbook's 675 K freezing screen. The single-phase model no longer applies there. A warm bulk outlet alone does not establish that all surfaces remain clear.

**Why weaker heat transfer sometimes permits more circulation.** With half the effective air film conductance, the air warms more gradually. At the resulting balance, the effective cooling height reaches 3.93 m and the available 127 Pa matches resistance. Total salt flow is 156 kg/s, or 52 kg/s per loop and 26 kg/s per generator. Salt returns at 832 K and 18.5 kg/s of air leaves at about 497 °C. Simply changing the assumed transition range also changes the conclusion. The positive solutions are examples, with no established minimum cooling capacity.

## What to check first

Ask the MSU team for heat removed per metre along each leg with the steam side inactive, including the formed passage geometry, crown resistance and steel contact paths. Ask Michigan for the axial distribution of heat actually entering the coolant during coastdown. Even a 0.10 m shift in either effective height changes the trial head by about 46 Pa. An integrated heat duty alone cannot settle this question.

## Model and reproducibility

- **Layout.** The [raised gallery](https://github.com/FastSaltSystem/fastSaltModels/blob/35f6d4039c3771c320f1a11a66b43f920546e604/docs/dual-u-study.md#raised-steam-generator-gallery) has three loops with two generators per loop. We assume symmetric flows and a fully primed liquid circuit. Each generator has 273 rows × 3 groups × 3 salt U-tubes, or 2,457 paths, and 819 straight air tubes beside each leg. Heat exchange occurs along 8.085 m per leg. The illustrative formed bore gives 493 mm² and a hydraulic diameter of 23.0 mm. The smaller case preserves a 20 mm round tube's area.
- **Core.** The [core calculation](../../../reactor/core/calculations/core-coolant-loss-check.md) gives 24,576 tubes of 14 mm bore, 3.95 m total length and entrance plus exit K of 1.5. The vessel internal bottom is 0.78 m above the floor. The lower plenum, reflector and half the active height add 0.75, 0.30 and 1.70 m. A uniform axial coolant temperature rise places the heating center at 3.53 m.
- **Salt.** With T in K, the [MSU workbook](../../steam-generator/calculations/WISTR%20Steam%20Generator%20%20Full%20Hurmet%20Workbook.md) gives density 2112.68 − 0.5635 T in kg/m³, specific heat 1437.88 − 0.5 T in J/(kg·K), viscosity 0.00070645 exp(1204.1/T) in Pa·s and conductivity 0.65318 − 0.00026 T in W/(m·K). The solver integrates specific heat. The reference straight salt passages have Reynolds numbers of 121–139. We approximate the formed passages with [laminar round-tube relations](https://web.pdx.edu/~yongkang/main/class/Internal%20Flow.pdf#page=7), Darcy f = 64/Re and Nu = 3.66. Mixed convection, entrance effects and unequal flow among individual salt tubes remain unresolved.
- **Other salt losses.** Of the estimated 20.90 m average salt path, 16.17 m is formed. The remainder is represented by 3.73 m of 20 mm bore with K of 3 and 1 m of 11 × 27 mm oval with K of 2. The equivalent external circuit uses 47 m of 1.425 m main with K of 3.1, 4.53 m of 1.33 m nozzle with K of 1.5 and 6 m of 0.62 m branch with K of 3. The stopped pump K of 5 uses main velocity. These are preliminary allowances. An actual stopped-pump curve and header distribution are missing.
- **Air.** The [air model](gallery_air.py) supplies the property fits, inlet, plenum, 35 m stack and tube dimensions. The coupled solver uses the middle pair's 14.35 m duct for all pairs. It balances the two air streams separately against the common draft, with open dampers, still air and 101.325 kPa. It blends laminar and turbulent correlations between Re 2,300 and 4,000. See the [air study](gallery-air.md) for correlations and loss assumptions.
- **Checks.** The solver compares heat on each side and evaluates the cooling elevation by two equivalent sums. Refining each leg from 128 to 512 cells changes reference duty by less than 0.01% and effective height by less than 1 mm. With NumPy and SciPy installed, run `python3 gallery_coupled.py` for the [solver](gallery_coupled.py) results in `outputs/gallery-coupled/results.json`. Run `node check_gallery_coupled.cjs` with HURMET_ENGINE and TEMML_ENGINE set to the local bundles and Pandoc available to verify the [Hurmet balances](Gallery%20salt%20circulation%20-%20Hurmet.md) and render both pages.

This is a steady calculation at fixed hot inlet temperature. It does not simulate pump coastdown, wall heat storage, changes in decay power, startup of circulation, phase change or competing flow paths. The calculated balances do not establish transient performance or justify adding these duties to the separate vessel cooling result.
