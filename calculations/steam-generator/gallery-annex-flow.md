# Natural circulation in the raised steam generator annex

**The six generators transfer 15.24 MW to outdoor air** in the steady calculation. With all three pumps stopped, 430 kg/s of coolant salt circulates through the core and 27.0 kg/s of air passes through the generators. Each generator averages 2.54 MW, 71.6 kg/s of salt and 4.50 kg/s of air.

This estimate holds the hot salt at 890 K (617 °C) and the outside air at 25 °C. Both air banks are open, with no fans, wind or steam-side heat removal. The salt returns at 855 K (581 °C) and the mixed exhaust reaches 837 K (564 °C). The model assumes full liquid paths through the stopped pumps.

## What changed?

| Arrangement | Salt (kg/s) | Air (kg/s) | Heat (MW) |
| --- | ---: | ---: | ---: |
| Previous generators on 1 m supports, 35 m stack | 243 | 18.1 | 10.29 |
| Longer generators on 2.10 m floor, 35 m stack | 414 | 23.8 | 13.31 |
| Longer generators on 2.10 m floor, 45 m stack | 430 | 27.0 | 15.24 |

The new layout gains 4.96 MW (48%) over the previous supports. The change in generators, floor and intake accounts for 3.02 MW with the stack held at 35 m. Raising the stack to 45 m adds another 1.94 MW (15%). All three cases use the same heat transfer assumptions.

The first 1.75 m of the new straight legs removes 9.34 MW, about 61% of the total. That makes the floor elevation especially important. The center of cooling, weighted by the local drop in salt temperature, moves from 4.42 to 5.32 m above original grade. The assumed heating center is 3.53 m. The resulting 1.79 m separation and 35.4 K salt temperature drop provide about 350 Pa of driving pressure. The larger air flow lets the system remove more heat even though the salt temperature drop falls from 42.1 to 35.4 K.

## How the flow divides

Each circuit serves two generators. The circuits share the core and fresh-air inlet. Each pair has its own exhaust duct and flue.

| Circuit | Main piping (m) | Salt (kg/s) | Air (kg/s) | Heat (MW) |
| --- | ---: | ---: | ---: | ---: |
| A, north | 50.18 | 143.37 | 9.02 | 5.094 |
| B, center | 25.66 | 143.29 | 9.00 | 5.081 |
| C, south | 49.42 | 142.93 | 8.98 | 5.067 |

At this low flow, the assumed losses in the core, generator passages, fittings and pump dominate the differences in main pipe length. The model assumes equal sharing within a pair. It does not resolve differences among individual tubes.

| Middle salt circuit | Pa | Air beside the rising salt leg | Pa |
| --- | ---: | --- | ---: |
| Core and reflector passages | 132.9 | Shared inlet and plenum | 3.7 |
| Formed straight passages | 65.2 | Air tube friction | 161.9 |
| Bends and transitions | 69.1 | Entry, heating, exit and crown | 79.3 |
| Mains, nozzles and branch | 69.4 | Hood and duct | 50.6 |
| Stopped pump | 12.4 | Flue and exit | 7.4 |
| **Total resistance** | **349.0** | **Total resistance** | **302.9** |

## What most affects the result?

**The formed bore needs a dimensioned cross section.** The drawing's inner contour gives 493 mm² per passage. Scaling both air and salt passages to retain the 314 mm² area of a 20 mm round bore reduces duty by 35%. Neither contour is a measured production dimension. The cases below change one assumption at a time. The spread does not establish a lower bound on cooling capacity.

| Assumption | Salt (kg/s) | Air (kg/s) | Heat (MW) |
| --- | ---: | ---: | ---: |
| Illustrated bores, reference case | 430 | 27.0 | 15.24 |
| Both bores scaled to 314 mm² | 314 | 17.0 | 9.95 |
| Crown loss coefficient 8 instead of 2 | 411 | 23.0 | 12.84 |
| Stopped pump loss coefficient 100 instead of 5 | 349 | 27.0 | 15.14 |
| Half the effective air film conductance | 449 | 27.2 | 13.45 |
| Hot salt at 850 K | 404 | 27.1 | 14.25 |
| Outside air at 40 °C | 421 | 26.1 | 14.30 |

The second useful measurement is the pressure drop from the air passages through the U-bend bank into the hood. A larger resistance there directly reduces air flow and heat removal. A measured stopped-pump curve is also needed to establish salt flow.

The refined mesh gives a minimum modeled salt-side wall temperature of about 736 K. The MSU workbook uses 675 K as a freezing screen. The model averages the contact paths and omits cold spots, local flow starvation and changes during cooldown. It cannot demonstrate freeze protection.

## Basis and checks

- The [Blender geometry guide](../../heat-transport/steam-generator/geometry/docs/dual-u-study.md#longer-generators-on-a-raised-annex-floor) gives 364 rows and three groups across each unit. That gives 3,276 salt U-tubes and 2,184 straight air passages per generator. The heated legs extend from 3.522 to 10.522 m. The 45 m lip is above original grade. The common intake and 2.30 m deep plenum have 16.957 m clear width. Duct centerlines are at 13.285 m. The three duct lengths are 7.98, 14.35 and 20.72 m.
- The [air study](gallery-air.md) describes the air correlations, crown losses, free inlet fraction and duct area. The [salt study](gallery-coupled.md) gives the salt fits, heat paths and loss assumptions. The straight salt path is now 14 m with the previous 4.73 m allowance for ends. The effective main lengths come from the three modeled centerlines. The assumed fitting coefficients remain unchanged.
- The [three-loop calculation](gallery_annex_flow.py) uses the [coupled solver](gallery_coupled.py). It balances the pressure in each liquid circuit and both air banks, uses total flow for shared losses and mixes the salt returns by enthalpy at the bottom of the active core. The [IAEA discussion of circulation and stability](https://www-pub.iaea.org/MTCD/Publications/PDF/TE_1474_web.pdf#page=27) explains the general pressure balance. The numerical estimates use project geometry and properties.
- Heat leaving the salt agrees with heat entering the air within 1 W before rounding. Increasing the axial resolution from 128 to 512 cells per leg changes total salt flow by less than 0.01 kg/s and duty by less than 0.001 MW. These checks test numerical consistency. The calculation assumes steady forward flow. It does not establish startup, stability, transient decay heat removal or a combined capacity with the separate vessel air system.
- Run `python3 gallery_annex_flow.py` with NumPy and SciPy, then `node check_gallery_annex.cjs` with HURMET_ENGINE and TEMML_ENGINE pointing to local bundles and Pandoc installed. The [Hurmet worksheet](Raised%20annex%20circulation%20-%20Hurmet.md) checks the solved balances. Browser pages and machine-readable results are under `outputs/gallery-annex-flow/`.
