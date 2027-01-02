# Forced air cooling in the raised steam generator annex

**Three variable-speed supply fans could raise the estimated heat removal from 15.2 MW to 22.1 MW at a combined electrical draw of 29 kW.** The calculation reaches 29.7 MW at the first predicted onset of salt freezing. This upper estimate has zero margin to the assumed freezing temperature.

All six generators share the inlet plenum. The reference case has 890 K (617 °C) incoming salt, 25 °C outside air and the 45 m stack. The coolant salt circulates naturally through the stopped pumps. The water and steam circuit removes no heat.

## Fan sizing for the layout

Allow space on the cold side of the common plenum for **three parallel, variable-speed vaneaxial fans in the 1.1 m diameter class**. The three fans share the total flow. Each fan must develop the full pressure rise.

- Specify **15 m³/s per fan at 1.35 kPa total pressure** at the reference inlet density of 1.184 kg/m³. This is about 31,800 cfm per fan. The combination provides 45 m³/s at the selection point.
- At 70% fan efficiency, each fan needs 28.9 kW shaft power at that point. Allow **37 kW (50 hp) per motor**, or 111 kW of installed shaft capacity. With 90% combined motor and drive efficiency the estimated electrical input at the selection point is 96.4 kW. All three fans contribute to this selection.
- At the 22.1 MW example point, each fan delivers 10.77 m³/s at 564 Pa. The three fans draw 28.9 kW combined. The salt returns at 846 K (573 °C). Air leaves at 849 K (576 °C).
- Preserve a separate low-resistance air path for natural draft. The fan-off comparison assumes the original free inlet. Windmilling fans, dampers and leakage can change that result.

For a size check, the [Greenheck vaneaxial catalog](https://content.greenheck.com/public/DAMProd/Original/10003/VaneAxialPerfSuppl_catalog.pdf) lists the VAB-42F21 at 32,000 cfm and 5 inches of water static pressure with 39 brake horsepower. That is about 15.1 m³/s, 1.25 kPa static and 29 kW shaft power. A 0.915 m² outlet adds roughly 0.16 kPa of velocity pressure at our selection flow. This is an indication of scale. Confirm the total-pressure curves, stable parallel operation, outlet transitions and power over the speed and density range with the supplier. The [DOE fan sourcebook](https://www.energy.gov/sites/default/files/2014/05/f16/fan_sourcebook.pdf) discusses these installation effects.

## How much heat can the fans remove?

Pressure is the rise across each fan. Air, salt, electric input and heat removal are totals for the six generators. Wall temperature is the lowest calculated temperature at a salt-contact surface.

| Case | Fan Pa | Air kg/s | Salt kg/s | Electric kW | Wall K | Heat MW |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Free inlet | 0 | 26.99 | 430 | 0.0 | 735.7 | 15.24 |
| Low assist | 324 | 33.32 | 468 | 14.5 | 716.0 | 19.16 |
| **Example** | 564 | 38.25 | 504 | 28.9 | 703.4 | 22.11 |
| Higher flow | 684 | 40.54 | 521 | 37.2 | 698.2 | 23.43 |
| Near freezing | 999 | 47.10 | 565 | 63.1 | 684.7 | 26.94 |
| Freezing boundary | 1276 | 52.50 | 597 | 89.8 | 675.0 | 29.73 |

At the boundary each fan supplies 14.78 m³/s. The coldest surface is at the bottom of the descending salt leg, beside the cold air inlet. The mixed salt return is still 840 K (567 °C) when the surface reaches the workbook's 675 K (402 °C) freezing estimate. The single-phase calculation stops being applicable there. The full fan selection point exceeds that modeled boundary. The maximum usable duty requires a specified margin and a validated local heat transfer model.

## Why a fixed fan setting is unreliable

These cases hold **400 Pa of added pressure available to the original gallery** after the new fan path losses. Fan total pressure and speed can vary. The final row extrapolates the liquid model below freezing to flag the conflict. That duty cannot be credited.

| Assumption | Air kg/s | Wall K | Heat MW |
| --- | ---: | ---: | ---: |
| Reference | 38.25 | 703.4 | 22.11 |
| Bores scaled to 314 mm² | 24.95 | 739.5 | 14.64 |
| Crown loss coefficient 8 | 33.49 | 715.5 | 19.26 |
| Stopped pump loss coefficient 100 | 38.30 | 696.3 | 21.92 |
| Outside air at 0 °C | 39.36 | 694.9 | 23.68 |
| Salt at 850 K | 38.59 | 676.3 | 20.74 |
| Salt at 850 K and air at 0 °C | 39.79 | 667.7 | 22.32 |

The most useful follow-up is to establish the formed passage area, measure pressure drop through the crown and check the cold-end salt wall temperature. With twice the assumed salt film coefficient, the example duty changes only to 22.25 MW while the calculated minimum wall temperature rises to 760 K. An accurate overall heat duty alone cannot establish the freezing boundary.

## Calculation and checks

The [natural circulation study](gallery-annex-flow.md) supplies the geometry, salt properties, thermal paths and resistance assumptions. The [MSU workbook](../../heat-transport/steam-generator/calculations/WISTR%20Steam%20Generator%20%20Full%20Hurmet%20Workbook.md) supplies the freezing estimate. The reference bore is 493 mm². This steady calculation omits inlet development, fan heating, bypass leakage, wind, phase change, local maldistribution and transient behavior. No vessel cooling is included.

The [fan calculation](gallery_fans.py) applies a common added pressure to the [three-loop solution](gallery_annex_flow.py). Each air bank balances its stack draft plus that pressure against losses. At the example point the middle pair has about 305 Pa of stack draft. Of the 564 Pa supplied by a fan, 164 Pa is allowed for the additional inlet path, leaving 400 Pa. This allowance is twice the outlet velocity pressure, including discharge to the plenum. Electrical demand equals summed inlet volume flow times fan total pressure divided by the fan and drive efficiencies.

The [heat transfer solver](gallery_coupled.py) checks the salt-contact temperature at both air entrances and within the tubes. It uses the same film correlations and contact assumptions at the boundary as in the interior. The study refines the freezing crossing with 512 cells per leg. Increasing resolution from 128 to 512 cells changes the example duty by less than 0.001 MW. The two enthalpy balances agree within 1 W. These are numerical checks of a steady, forward-flow model. No particular fan curve or guaranteed cooling capacity has been established.

Run `python3 gallery_fans.py` with NumPy and SciPy, then `node check_gallery_fans.cjs` with HURMET_ENGINE and TEMML_ENGINE set and Pandoc installed. The [Hurmet worksheet](Gallery%20forced%20air%20-%20Hurmet.md) checks the selection point, power, temperature difference and heat balances. Browser pages and the detailed solution are in `outputs/gallery-fans/`.
