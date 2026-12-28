# Vessel cooling with taller passages, openings and fins

## Current model

The [natural draft worksheet](vessel-air-check.md) uses the [merged geometry](https://github.com/FastSaltSystem/fastSaltModels/tree/2b7c8f03d177515263358a493ce8c8c711c54a6a) with a 2.00 m opening, 330 and 252 mm passages and no extra holes. Both fin layouts include the passages behind the tanks and use actual lengths after cutouts. The fin projection is 50 mm and thickness is 5 mm.

| Fin layout at 330/252 mm gaps | Air (kg/s) | Exhaust (°C) | Heat (MW) |
| --- | ---: | ---: | ---: |
| No fins | 11.61 | 185 | 1.896 |
| 100 mm pitch | 11.86 | 204 | 2.170 |
| Current 50 mm pitch | 12.05 | 223 | 2.431 |

The closer spacing adds **261 kW** at the assumed fin surface coefficient. The [main report](vessel-air-check.md) also tests weaker heat transfer between the fins.

## Earlier geometry study

**The 2.00 m opening and doubled gaps increase calculated airflow by 100% and heat removal by 18%.** This is a comparison at the same prescribed vessel wall temperatures. The reference for this earlier study has the original 1.30 m opening, 220 and 168 mm gaps and no fins. The cases below use idealized fins only on exposed walls. None represents the current fin layout.

### Where the restriction moves with doubled gaps

The inward passage grows from 220 to 440 mm and the outward passage from 168 to 336 mm. The divider stays 12 mm thick. The floor would have to move down 388 mm if the vessel stayed in place. The resulting support depth would be 788 mm, up from 400 mm. Support and foundation clearances have not been checked.

At a 2.00 m opening, with both gaps doubled, the following estimates apply.

- Inlet volume flow increases from 5.54 to 11.06 m³/s. Air speed at the start of the outward passage falls from 12.4 to 6.9 m/s.
- The floor pressure loss falls from 151 to 55 Pa. The fresh and exhaust ducts with their connections now consume 55 Pa together. The cooler exhaust reduces available draft from 171 to 124 Pa.
- Heat carried away equals mass flow × specific heat × air temperature rise. The air warms by 143 K instead of 242 K. This limits the benefit of higher flow.

### Earlier variants

All cases use 25 °C air, lower and upper exterior wall proxies of 537 °C and 617 °C, emissivity 0.60, empty maintenance tanks and no other flow entering the stack. Extra digits show small differences between calculations. They do not indicate measurement accuracy.

| Geometry | Total (kg/s) | Via center (kg/s) | Exhaust (°C) | Heat (MW) |
| --- | ---: | ---: | ---: | ---: |
| Original 1.30 m opening, no fins | 6.56 | 6.56 | 267 | 1.619 |
| Original + holes | 9.14 | 5.86 | 218 | 1.804 |
| Original + fins | 6.65 | 6.65 | 283 | 1.753 |
| 1.30 m opening, double gaps | 10.49 | 10.49 | 192 | 1.787 |
| 1.60 m opening, double gaps | 11.91 | 11.91 | 178 | 1.857 |
| 2.00 m opening, original gaps | 9.17 | 9.17 | 221 | 1.834 |
| 2.00 m, 1.5 times original gaps | 11.61 | 11.61 | 185 | 1.896 |
| 2.00 m opening, double gaps | 13.10 | 13.10 | 168 | 1.906 |
| 2.60 m opening, double gaps | 14.24 | 14.24 | 159 | 1.941 |
| 2.00 m, double gaps + holes | 13.80 | 11.70 | 161 | 1.921 |
| 2.00 m, double gaps + half fin coverage | 13.12 | 13.12 | 175 | 2.004 |
| 2.00 m, double gaps + fins | 13.25 | 13.25 | 181 | 2.106 |
| 2.00 m, double gaps + both | 13.95 | 11.83 | 174 | 2.125 |
| 2.60 m, double gaps + fins | 14.38 | 14.38 | 171 | 2.148 |
| 2.00 m, 1.5 times gaps + fins | 11.76 | 11.76 | 199 | 2.084 |
| 2.60 m, original gaps + fins | 10.98 | 10.98 | 214 | 2.112 |

**Extra holes.** Twelve 200 mm holes on a 2.50 m radius add 0.377 m². With enlarged passages about 15% of the total air bypasses the center. Estimated heat pickup increases by only 14 kW while center flow drops by 11%. Local floor temperatures and jet impingement are unresolved. This small gain could disappear with different mixing or support losses.

**Vertical fins.** The trial fins project 50 mm, are 5 mm thick and repeat every 100 mm across the exposed lower and upper shells. The covered parts behind the tanks are excluded. At 20 W/(m·K) assumed metal conductivity, the estimated fin efficiency is 89%, adding 65 m² of effective convective area. The full case assumes uninterrupted contact over 77 m² of shell. Half coverage allows for penetrations and attachments. The model holds projected radiation exchange fixed and increases the two vertical loss coefficients by 25%. Actual fin interaction with radiation, mounting and local flow is unknown.

## Diminishing returns

Each entry gives **airflow in kg/s / heat in MW** with no extra holes or fins.

| Opening diameter | Original gaps | 1.5 × gaps | 2 × gaps |
| --- | ---: | ---: | ---: |
| 1.30 m | 6.6 / 1.62 | 8.9 / 1.74 | 10.5 / 1.79 |
| 1.60 m | 7.8 / 1.73 | 10.2 / 1.83 | 11.9 / 1.86 |
| 2.00 m | 9.2 / 1.83 | 11.6 / 1.90 | 13.1 / 1.91 |
| 2.60 m | 10.8 / 1.93 | 13.1 / 1.95 | 14.2 / 1.94 |

For the 2.00 m opening increasing the gaps from 1.5 to 2 times their original heights adds only 11 kW in this model. The alternative floor heat-transfer assumptions below change the result by much more. This comparison cannot resolve an optimum gap height.

## Sensitivity of heat removal in MW

The three right columns all have doubled gaps and a 2.00 m opening. The last two add holes or fins separately.

| Assumption varied | Original | Enlarged | With holes | With fins |
| --- | ---: | ---: | ---: | ---: |
| Reference assumptions | 1.62 | 1.91 | 1.92 | 2.11 |
| Floor coefficient varies with mass flow alone | 1.62 | 2.09 | 2.10 | 2.29 |
| Floor film varies with air speed to power 0.8 | 1.62 | 1.94 | 1.95 | 2.14 |
| Half floor loss coefficients | 1.80 | 1.97 | 1.97 | 2.18 |
| Double floor loss coefficients | 1.41 | 1.81 | 1.85 | 2.00 |
| Double losses elsewhere | 1.58 | 1.79 | 1.80 | 1.97 |
| Emissivity 0.20 | 0.98 | 1.07 | 1.08 | 1.30 |
| Half all air film coefficients | 1.16 | 1.32 | 1.33 | 1.44 |
| Half draft above stack junction | 1.52 | 1.83 | 1.85 | 2.02 |
| Double vertical loss coefficients with fins | 1.62 | 1.91 | 1.92 | 2.09 |

## Calculation basis

The model carries over the baseline five metal temperatures, six air segments, signed buoyancy balance, insulated stack and 10% blockage allowance. Geometry comes from [fastSaltModels 5e6ab28](https://github.com/FastSaltSystem/fastSaltModels/tree/5e6ab28639d8740bd979eb0e944abf8ccc2e8d42). The baseline uses constant heat capacity of 1.02 kJ/(kg·K). These are steady hot-wall estimates. They cannot establish transient decay heat removal, local wall temperatures or safety margins.

- **Floor heat transfer.** The original 12 W/(m²·K) floor coefficient at 6 kg/s scales with mass flow to the power 0.8. At fixed radius the flow area and hydraulic diameter both scale with gap height. Thus Reynolds number approximately cancels the height dependence at fixed flow. For the comparison we divide the coefficient by the height ratio. This follows the dimensional form of [ASHRAE's internal-flow correlations](https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch04/f25_ch04_si.aspx), extrapolated to radial passages. The central turn is not a developed straight duct.
- **Pressure and flow split.** The original inward and turn loss coefficients are 0.5 and 2.0. The latter uses the smaller of the hole area and outward rim area. For the perforated cases the parallel conductances add, with 0.61 times the open hole area as an assumed bypass conductance. The assumed shared fraction of original floor resistance is 0.25 × (opening radius / hole-ring radius)². The floor film inside the hole ring uses center flow only, weighted by area. Radiation and divider area decrease at the holes. A single mixed temperature represents each radial pass, without predicting individual jets. [Orifice contraction](https://www.usbr.gov/tsc/techreferences/mands/wmm/chap02_08.html) depends on the approach geometry.
- **Fins.** The straight-fin approximation uses η = tanh(u)/u with u = depth × √(2h/(conductivity × thickness)). The model subtracts fin footprints and solid blockage. The [Argonne RVACS study](https://www.osti.gov/biblio/5478071) examines these same types of design changes in a different reactor. Its results are not used as WISTR performance data.

## Reproduction

The [comparison solver](vessel_air_options.py) imports the [baseline calculation](vessel_air.py). Run `python3 vessel_air_options.py` with Python 3.13.15 and SciPy 1.18.1. The 16 comparison cases matched from two starting flows. Energy residuals are under 0.1 W and pressure residuals under 0.001 Pa. The two solvers agree on the unfinned case with the current opening and floor gaps. Numerical checks do not validate the estimated losses or heat-transfer coefficients.

The [Hurmet worksheet](Vessel%20air%20options%20-%20Hurmet.md) checks the air heat balance from imported flows and temperatures. Run `node check_vessel_air_options.cjs` with the project Hurmet and Temml bundles and Pandoc for the saved sheet and browser report.
