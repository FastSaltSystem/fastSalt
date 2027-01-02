# Natural draft through the steam generator gallery

**All six generators together move about 18 kg/s of air and transfer 10 MW to it if the illustrated passages have uniformly hot walls.** With the same dimpled shape scaled to the area of a 20 mm round bore, the calculation gives 10 kg/s and 5.9 MW. These are two possible geometries. They do not establish a lower or upper bound on available cooling.

The gallery calculation assumes open dampers, no fans, 25 °C outdoor air, 101.325 kPa absolute pressure and no wind. The air passages see a prescribed 850 K (577 °C) wall, the midpoint of the 810–890 K salt temperatures in the [steam generator workbook](../../heat-transport/steam-generator/calculations/WISTR%20Steam%20Generator%20%20Full%20Hurmet%20Workbook.md). The air wall temperature during an actual event is unknown. The [workbook limitations](../../heat-transport/steam-generator/calculations/WISTR%20SG%20Report%20%E2%80%93%20Limitations%20Section.md) identify emergency air cooling as a separate problem.

## What changes the answer

| Assumption for six generators | Air (kg/s) | Intake (m³/s) | Exit (°C) | Heat (MW) |
| --- | ---: | ---: | ---: | ---: |
| Illustrated bore, hot wall | 18.32 | 15.48 | 562 | 10.31 |
| Half the effective heat conductance | 18.52 | 15.64 | 504 | 9.23 |
| Quarter of the effective heat conductance | 18.50 | 15.62 | 404 | 7.22 |
| 700 K wall instead of 850 K | 18.47 | 15.60 | 420 | 7.53 |
| 40 °C outdoor air | 17.65 | 15.66 | 561 | 9.65 |
| Double common supply losses | 18.22 | 15.39 | 562 | 10.25 |
| More restricted U-bends, crown K of 8 | 15.17 | 12.81 | 563 | 8.55 |
| Crown K of 8 and half conductance | 15.72 | 13.28 | 487 | 7.55 |
| 20% of passages unavailable, evenly distributed | 14.95 | 12.63 | 563 | 8.43 |
| 50% higher passage friction factor | 15.84 | 13.38 | 562 | 8.91 |
| Round 20 mm bore | 11.25 | 9.50 | 569 | 6.41 |
| Dimpled bore scaled to 314 mm² | 10.21 | 8.62 | 574 | 5.88 |

Each row changes only the stated assumptions. The effective conductance cases multiply the calculated air film coefficient to represent additional resistance between salt and air. They are sensitivity tests without measured contact data. Less heating reduces buoyancy but also reduces air expansion and friction. Mass flow can therefore change very little while heat removal falls.

## How the layout enters the calculation

The [gallery study](https://github.com/FastSaltSystem/fastSaltModels/blob/35f6d4039c3771c320f1a11a66b43f920546e604/docs/dual-u-study.md#raised-steam-generator-gallery) places the six units on a common plenum with three separate exhaust flues. The higher crane roof leaves the 35 m stack lip unchanged. No vessel air flow enters the gallery stack.

- **Passages.** Three groups × 273 rows × two legs give 1,638 parallel bores per generator, with one straight passage in each four-position salt/air group on each leg. The air travels up one 8.085 m heated leg. It does not turn back down the other one. The [96-point display profile](https://github.com/FastSaltSystem/fastSaltModels/blob/35f6d4039c3771c320f1a11a66b43f920546e604/scripts/build_repeating_tubes.py) gives 493 mm² per bore, an 85.7 mm wetted perimeter and 23.0 mm hydraulic diameter. Its 0.835 inner scale does not preserve the original round bore area. The scaled comparison gives 18.4 mm hydraulic diameter.
- **Supply.** Trial loss coefficient K = 2 at each of the louvre, downward turn and plenum sections. Respective areas are 14.16 m² (50% free face), 14.23 m² and 28.7 m². The common loss uses the sum of the six mass flows. The ambient downleg has no net buoyancy relative to outside air.
- **Bundle.** Entry K = 0.5 and exit K = 1 refer to local bore velocities. The exit assumes a sudden discharge. A separate trial K = 2 at hot bore velocity represents extra blockage and turning through the U-bend bank. It is not a measurement of the crown. Heating contributes the difference of outlet and inlet velocity heads in the total-pressure balance. No parallel bypass is included.
- **Exhaust.** Each pair has a 2.22 × 1.32 m duct envelope. A provisional 0.10 m allowance on each face gives 2.02 × 1.12 m clear. Pair flows use a combined K = 2.5 for collection, merging and turning, plus Darcy friction over 8.0, 14.4 and 20.7 m respectively. Each clear flue is 2.03 m square, starting at the 12.27 m duct centerline, with exit K = 1. The provisional Darcy factor is 0.02 in the ducts and flues. There is no heat leakage, recirculation or imposed building pressure.

## Where the pressure goes

For the center pair, rising air in the heated tubes provides 53.7 Pa. The column from 9.507 m to the 35 m lip adds 190.3 Pa. Horizontal runs do not add draft. Average passage speed rises from 3.20 to 8.96 m/s. Total hot exhaust volume is 43.4 m³/s.

| Along one center path | Pressure cost (Pa) |
| --- | ---: |
| Shared fresh air supply | 3.2 |
| Bore friction | 149.7 |
| Entry, heating and discharge | 30.9 |
| U-bend bank | 33.9 |
| Hood and overhead duct | 23.3 |
| Flue and exit | 3.2 |
| **Total before rounding** | **244.1** |

The north, center and south pairs carry 6.12, 6.11 and 6.10 kg/s respectively. This model assumes identical passages, uniform supply pressure and equal sharing within each pair. It cannot predict distribution between rows or local recirculation.

## Calculation and checks

[Python solver](gallery_air.py) · [Hurmet balance sheet](../../heat-transport/steam-generator/calculations/Steam%20generator%20air%20cooling%20-%20Hurmet.md) · [Hurmet checker](check_gallery_air.cjs)

The steady solver balances the height integral of g times the outdoor-to-local density difference against total pressure losses. It bisects each pair flow and iterates their common inlet loss. The [Argonne natural draft experiments, section 6.3](https://publications.anl.gov/anlpubs/2016/10/131187.pdf#page=167) illustrate the sensitivity to outdoor conditions. Their facility is different from this gallery.

Each of 96 axial steps uses an exponential approach to the source temperature. Dry air uses the ideal gas law, R = 287.05 J/(kg·K), Pr = 0.70 and [Sutherland viscosity](https://www.grc.nasa.gov/WWW/K-12/airplane/Images/naca1135.pdf#page=23). The assumed heat capacity in J/(kg·K) is 1005 + 0.08 d + 0.00022 d² where d is temperature in kelvins minus 300. Conductivity is viscosity times heat capacity divided by Pr. Heat duty uses the integrated heat capacity.

The baseline Reynolds number drops from about 4,730 to 2,340. The model approximates the bore with hydraulic diameter 4A/P. It interpolates between [round laminar values](https://web.pdx.edu/~yongkang/main/class/Internal%20Flow.pdf#page=7) and [Gnielinski with smooth-tube friction](https://backend.orbit.dtu.dk/ws/portalfiles/portal/110337396/Benato_et_al_2015.pdf#page=27) from Reynolds numbers 2,300 to 4,000. Moving the interpolation interval to 1,800–3,000 or 3,000–5,000 gives 9.62 or 10.66 MW. The interpolation is a heuristic. These correlations do not resolve the actual dimpled geometry, mixed convection or transition.

Pressure residuals are below 0.00001 Pa in the numerical solutions. Increasing to 384 steps changes reference mass flow and heat by less than 0.05%. An independent heat capacity integration checks the energy totals. These checks establish arithmetic consistency only.

Run `python3 gallery_air.py` in this directory. Then run `node check_gallery_air.cjs` with HURMET_ENGINE and TEMML_ENGINE set to the local Hurmet and Temml bundles. It checks 15 results twice and generates browser views under `outputs/gallery-air/` with Pandoc installed.

**Next evidence needed.** Confirm a dimensioned air-bore cross section and the pressure drop between the straight passages and the hood. The air-side estimate also requires salt circulation and heat transfer through the tube contacts to sustain the assumed wall temperatures. No transient, salt freezing margin, shutdown cooling capacity or combined vessel-plus-generator rating is inferred.
