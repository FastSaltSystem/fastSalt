# Natural draft after adding the three supply fans

**The six generators remove an estimated 15.22 MW with all fans and salt pumps stopped.** The [earlier raised annex estimate](gallery-annex-flow.md) was 15.24 MW. The calculated difference is 21 kW (0.14%). That is too small to distinguish reliably given the uncertainty in flow resistance and heat transfer.

This comparison assumes the seven bypass dampers open fully when the fans stop. The Blender fan view shows the dampers closed for forced flow. The calculation gives no credit for air passing through stopped fans. The 45 m stack, 890 K inlet salt, 25 °C outdoor air, six generators, open generator air banks and inactive steam side are unchanged. The hot salt temperature is prescribed.

## Why the effect is small

The earlier model assumed 19.25 m² of free area. The new estimate is **15.56 m²**, down 19.2%. Air velocity through the openings rises from 1.18 to 1.46 m/s. The resulting inlet pressure loss rises from 1.66 to 2.54 Pa.

The rising salt leg of the middle pair has 302.89 Pa of available air draft. Passage friction accounts for 161.36 Pa, local losses and air acceleration for 79.06 Pa, and the exhaust duct and flue for 57.89 Pa. Only 4.58 Pa goes to the whole common intake path, including the louvres. The additional 0.88 Pa at the louvres takes about 0.29% of the available draft.

## How sensitive is cooling to the bypass?

All flows and net heat rates are plant totals for the gallery alone. Inlet pressure loss covers only the louvres and any additional resistance specified in the row. The first seven cases have all salt pumps stopped. The last two hold salt flow at 30% and deduct approximately 110 kW of pump work from gross heat transfer.

| Fans off | Inlet Pa | Air kg/s | Salt kg/s | Net MW |
| --- | ---: | ---: | ---: | ---: |
| Previous calculation | 1.66 | 26.99 | 429.59 | 15.242 |
| Previous intake with mullions | 1.76 | 26.99 | 429.57 | 15.239 |
| Seven bays open | 2.54 | 26.96 | 429.41 | 15.221 |
| Only full-height bays open | 3.40 | 26.92 | 429.23 | 15.200 |
| One largest bay closed | 5.01 | 26.86 | 428.89 | 15.161 |
| Half the remaining area open | 9.93 | 26.67 | 427.85 | 15.042 |
| Double the inlet loss coefficient | 5.04 | 26.86 | 428.88 | 15.161 |
| Previous intake, pumped | 1.65 | 26.88 | 5550.00 | 15.827 |
| Seven bays open, pumped | 2.52 | 26.84 | 5550.00 | 15.805 |

The extra digits show the modeled differences. With all seven bays open, the salt return is 854.6 K and mixed exhaust is 837.2 K under natural circulation. The three short bays contribute only about 21 kW relative to the four full-height bays alone.

## Geometry and assumptions

Scene 31 in the [Blender fan study](../../heat-transport/steam-generator/geometry/docs/dual-u-study.md#three-centrifugal-fans-at-the-south-intake) shows a 16.9572 m wide, 2.27 m high intake. The four full-height bays measure 2.8132, 4.1264, 4.1264 and 1.3132 m across. Three additional bays below the discharges measure 1.526 by 1.03 m each. Subtracting two 70 mm jambs per bay leaves 31.11 m² before the allowance for blades. The prior model applied a 50% free fraction to the whole face. Applying that fraction after the old mullions as well gives 18.70 m² originally and a 16.8% reduction on a consistent basis.

The calculation retains the earlier 50% free fraction and a pressure loss of two velocity heads. Doubling the loss coefficient at the same area is equivalent to dividing the hydraulic area by the square root of two. This sensitivity represents extra resistance from open dampers or inlet obstructions. [AMCA’s introduction to intake and exhaust louvres](https://www.amca.org/resources/documents/Introduction%20to%20Intake%20and%20Exhaust%20Louvers.pdf) explains the distinction between face area, free area and pressure drop. The installed assembly needs an open-damper pressure curve and confirmation of opening on loss of power. This steady model omits wind, approach interference from the adjacent wall and fan bodies, opening dynamics, air maldistribution and startup. It cannot establish emergency cooling capability.

## Reproducing the comparison

The [Python study](gallery_louvres.py) changes only the louvre term in the common pressure loss. The downcomer and plenum retain their original widths. It solves the [three natural circulation loops](gallery_annex_flow.py) or the [pumped balance](gallery_pumped.py) with zero fan pressure. Refining each leg from 128 to 512 cells changes the new natural circulation result by less than 0.1 kW. The computed salt and air energy balances agree within 1 W.

Run `python3 gallery_louvres.py` followed by `node check_gallery_louvres.cjs` with the dependencies used for the [raised annex](gallery-annex-flow.md). The [Hurmet worksheet](Gallery%20louvres%20-%20Hurmet.md) checks the geometry, pressures, thermal balances and net differences from the solved states.
