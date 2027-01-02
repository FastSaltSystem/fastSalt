# Natural draft around the WISTR vessel

**12.05 kg/s of air carries away 2.43 MW** in the steady two-baffle case. Air enters at 25 °C and leaves at 223 °C. The corresponding volume flows are 10.17 m³/s at the inlet and 16.9 m³/s at the vessel exhaust.

The estimate assumes the vessel stays hot, the maintenance tanks are empty and the other air branches are isolated. It gives the heat drawn from the vessel under those conditions. It does not establish how much decay heat reaches the wall after shutdown or whether material temperatures stay within limits.

## What changed

The [current model](https://github.com/FastSaltSystem/fastSaltModels/blob/2b7c8f03d177515263358a493ce8c8c711c54a6a/docs/tank-air.md#double-fins) has a 2.00 m center opening, a 330 mm inward passage below the divider and a 252 mm outward passage above it. All three cases below use these passages.

| Fin layout | Air (kg/s) | Outlet (°C) | Heat (MW) |
| --- | ---: | ---: | ---: |
| Same passages without fins | 11.61 | 185 | 1.90 |
| 100 mm pitch behind and between tanks | 11.86 | 204 | 2.17 |
| Current model, 50 mm pitch | 12.05 | 223 | 2.43 |

Doubling the fin count adds **261 kW (12.0%)** relative to the 100 mm pitch layout. The air mass flow rises by 1.6%. Most of the gain comes from the 18.5 °C rise in exhaust temperature. If the air film coefficient on the closer fin faces drops by 20%, the estimate falls to 2.33 MW.

![Spacing behind a maintenance tank](../../../geometry/outputs/double-fins/passage.png)

The 5 mm thick fins project 50 mm from the wall, including behind the six maintenance tanks. Nominal pitch is 50 mm. The lower and upper banks have 408 and 474 occupied positions. After bracket and nozzle cutouts their combined length is 2,345.9 m. Their broad faces add 234.6 m². At 89.6% fin efficiency, subtracting the root footprints leaves **198.4 m² of additional effective convective area**.

## Where the air picks up heat

![Air path before installation of fins, showing the enlarged floor passages](../../../geometry/outputs/wide-turn/path.png)

| Air leaving each section | Air (°C) | Heat pickup (kW) |
| --- | ---: | ---: |
| Over the outer baffle | 40 | 187 |
| Bottom of the downflow passage | 77 | 454 |
| Center opening | 88 | 134 |
| After the outward floor passage | 114 | 325 |
| Base of the hot plenum | 198 | 1021 |
| Exhaust to the stack | 223 | 310 |

The air has already reached 88 °C at the center opening. Radiation from the vessel heats the surrounding metal, which then warms the incoming air. Of the total vessel loss, 1.14 MW goes directly to air by convection and 1.29 MW first goes to other surfaces by radiation. The model counts this heat once. It assigns no internal heat generation to the maintenance tanks.

## What limits circulation

The stack provides 137 Pa and the well contributes a net 16 Pa. The two floor passages and turn consume 84 Pa of the 153 Pa available. This **55% share** depends strongly on the assumed local losses. It makes the center turn the first place to check with better pressure-drop data.

The 2.00 m opening has 3.14 m² of area. At its rim the air passes through 2πrh. There is 2.073 m² on the way in and just 1.583 m² on the way out, before allowing 10% blockage for supports. The 25 cm side passage at the hot plenum has 6.33 m² before fin blockage and 6.21 m² after it.

| Air path | Area (m²) | Trial K | Speed (m/s) | Loss (Pa) |
| --- | ---: | ---: | ---: | ---: |
| Fresh header and duct | 3.123 | 3 | 3.26 | 18.9 |
| Outer rise and reversal | 11.069 | 2 | 0.94 | 1.0 |
| Downflow to floor | 15.658 | 2 | 0.72 | 0.6 |
| Inward radial approach | 1.866 | 0.5 | 6.61 | 10.7 |
| Center turn and outward passage | 1.425 | 2 | 8.65 | 73.1 |
| Lower riser, mixed paths | 6.898 | 4.5 | 2.12 | 8.3 |
| Upper vessel annulus | 6.207 | 3 | 2.66 | 7.7 |
| Collector, exhaust duct and junction | 3.123 | 3 | 5.42 | 31.4 |
| Stack and exit | 10.145 | 1.3 | 1.67 | 1.3 |

The collector has a direct side outlet in addition to the rim connection. This calculation assumes access to that direct outlet. The loss factors combine friction and local fittings at the listed areas. They are estimates, particularly for radial flow, support blockage, distribution around the vessel and convergence into the exhaust. The model groups the parallel passages around the tanks into one riser and takes no extra heat transfer credit for the tank air tubes.

## Sensitivity to individual assumptions

| Change from reference | Flow (kg/s) | Outlet (°C) | Heat (MW) |
| --- | ---: | ---: | ---: |
| Current model, 50 mm pitch | 12.05 | 223 | 2.43 |
| Same passages without fins | 11.61 | 185 | 1.90 |
| 100 mm pitch behind and between tanks | 11.86 | 204 | 2.17 |
| Fin film coefficient 20% lower | 11.94 | 216 | 2.33 |
| Fin film coefficient 40% lower | 11.83 | 209 | 2.22 |
| Vertical loss factors 2.5 times bare | 11.68 | 227 | 2.40 |
| 40 °C ambient | 11.36 | 240 | 2.32 |
| Both wall temperatures 100 K lower | 11.43 | 176 | 1.76 |
| Uniform 400 °C wall | 10.96 | 151 | 1.41 |
| Surface emissivity 0.2 | 11.54 | 170 | 1.71 |
| Surface emissivity 0.85 | 12.13 | 254 | 2.83 |
| Half the air film coefficients | 11.12 | 169 | 1.64 |
| 1.5 times the air film coefficients | 12.51 | 260 | 2.99 |
| Half the floor loss coefficients | 13.92 | 205 | 2.56 |
| Double the floor loss coefficients | 9.85 | 249 | 2.25 |
| 70% free floor area | 10.47 | 241 | 2.31 |
| Double the other losses | 10.15 | 245 | 2.28 |
| Half the upper stack draft | 10.52 | 240 | 2.31 |
| No heat link across empty tanks | 12.01 | 217 | 2.35 |
| Nearly isothermal empty tanks | 12.06 | 226 | 2.47 |
| One baffle, high inlet, same duct K | 12.23 | 214 | 2.36 |

The first three rows compare fin layouts at fixed passage dimensions. The remaining rows vary one assumption about the current model. The one-baffle comparison uses a high inlet at the exhaust elevation and the same inlet duct loss coefficient. In that comparison the inner baffle faces an insulated boundary with no net radiant sink. The second baffle adds an air-cooled surface but preheats the descending air. The difference of 70 kW is small compared with the effects of the assumed surface properties. The individual cases are not upper or lower performance limits.

## Model and boundaries

- **Wall temperatures.** The [project coolant worksheet](../../core/calculations/core-coolant-loss-check.md) supplies 810 K and 890 K. These are proxies for exterior metal temperatures of 537 °C at the lower shell and bottom and 617 °C at the upper shell. No heat is assigned to the insulated top, shoulder, pipe penetrations, concrete or tank contents.
- **Geometry.** The lower and upper barrels are 6.54 m and 7.804 m in diameter with heights of 4.71 m and 1.67 m. The six tanks screen 61.0 m² of the 96.8 m² lower barrel. The upper wall and bottom contribute 40.9 m² and 33.6 m² respectively. The stack lip is at +26.90 m and the vessel branch at −2.77 m, giving 29.67 m of hot column. The shared header joins at +10 m. The sensitivity case halves only the draft above that junction.
- **Circulation.** Dry air at 101.325 kPa absolute uses ρ = p/(RT), R = 287.05 J/(kg·K) and constant specific heat 1.02 kJ/(kg·K). The solver balances g Σ[(ρambient − ρair) Δz] against Σ[K ṁ²/(2ρA²)] using signed vertical heights and local densities. The descending column subtracts 7.9 Pa. There is no wind, leakage, duct cooling or imposed header pressure.
- **Heat transfer.** Each air section gains ṁ cp ΔT from adjacent metal by hA(Tmetal − Tmean air). Radiation between facing surfaces uses σA(T₁⁴ − T₂⁴)/(2/ε − 1) with equal-area approximations, view factor one and ε = 0.60 on both sides. Five metal balances represent the two tank faces, two upright baffles and horizontal divider. The model treats each of these surfaces as isothermal. It uses a radiative link between the empty tank faces.
- **Air films.** At 6 kg/s, provisional side and floor coefficients are 6 and 12 W/(m²·K). They vary with mass flow divided by 6 kg/s to the powers 0.25 and 0.8, respectively. The 50% larger floor gaps divide the original floor coefficient by 1.5. A Churchill–Chu free vertical plate check gives about 5.7 W/(m²·K) at the lower wall with air properties at 620 K and Pr = 0.70. The vertical plate gives an order of magnitude only. Neither it nor the trial floor coefficient resolves opposed buoyancy, turns or separated flow.
- **Fin model.** For [straight rectangular fins](https://courses.washington.edu/mengr503/Fins_Incropera.pdf#page=15) with insulated tips, η = tanh(u)/u and u = projection × √(2h/(k × thickness)). The reference uses k = 20 W/(m·K) and h = 7.14 W/(m²·K). The fin sensitivity changes h on fin faces alone. The projected radiation area stays fixed. The two riser areas each lose one fin cross section per occupied position. Assumed riser loss factors are 1.25 times bare at 100 mm pitch and 1.50 times bare at 50 mm pitch. The model does not resolve local flow between fins.
- **Model inputs.** Fin lengths and counts come from the two banks in the Blender builder’s `double-fins/fit.json` and `tank-gap-fins/fit.json`. The floor dimensions come from `wide-turn/fit.json`. The Python file stores the inputs so the worksheet can be rebuilt without Blender.

The most useful further checks are actual vessel skin temperatures and emissivity, pressure loss through the supported floor turn, and simultaneous flows in the common stack. Flow reversal, startup and changes in metal temperature over time are outside this steady balance.

## Reproduction and checks

[Blender geometry source](https://github.com/FastSaltSystem/fastSaltModels/tree/2b7c8f03d177515263358a493ce8c8c711c54a6a/scripts) · [Stack geometry](https://github.com/FastSaltSystem/fastSaltModels/blob/2b7c8f03d177515263358a493ce8c8c711c54a6a/models/wistr_installation.py) · [Python calculation](vessel_air.py) · [Hurmet balance check](Vessel%20air%20cooling%20-%20Hurmet.md)

Run `python3 vessel_air.py` with Python 3.13.15 and SciPy 1.18.1. The 21 cases converged to matching flow and heat results from starting flows of 6 and 16 kg/s. Energy and draft residuals were below 0.1 W and 0.001 Pa respectively. These checks test the equations and numerical solution. They do not validate the geometry assumptions.

Run `node check_vessel_air.cjs` with HURMET_ENGINE and TEMML_ENGINE pointing to the project Hurmet and Temml bundles. The worksheet checks 25 quantities from the Python solution, including the air energy balance, fin efficiency, net area and pressure losses. With Pandoc installed, the checker also builds the browser report from this Markdown file.

The signed pressure calculation follows the [ASHRAE discussion of stack pressure](https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch16/F25_Ch16_si.aspx). The [ASHRAE chapter on heat transfer](https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch04/f25_ch04_si.aspx) describes free and mixed convection. [Argonne's RVACS experiment](https://www.osti.gov/servlets/purl/6260134#page=2) illustrates the roles of radiation and convection in a different vessel cooling geometry.
