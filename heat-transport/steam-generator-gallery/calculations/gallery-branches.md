# Salt pipes for six steam generators

**Use a 1,000 mm clear bore on each hot and cold branch for the layout study.** Keep the 1,425 mm bore through the common supply, return and pump suction. A 1,000 mm branch has nearly half the flow area of a 1,425 mm main. The smaller branch therefore carries half the flow at nearly the same velocity as the main.

## Full-load comparison

The [gallery flow basis](gallery-pumped.md) gives 18,500 kg/s across three circuits. Each circuit serves two generators. The hot inlet is 890 K and the return is 810 K, using the [project temperature basis](../../coolant-pump/calculations/coolant-pump-itemized-check.md) and [gallery density relation](gallery_coupled.py). The [project criterion](../../../design/design-basis.md) is 3 m/s average pipe velocity. This is a screening target for the design.

| Connection | kg/s | Minimum ID mm | Trial ID mm | m/s | Insulated OD mm |
| --- | ---: | ---: | ---: | ---: | ---: |
| Hot branch, equal split | 3083 | 901.2 | 1000 | 2.44 | 1850 |
| Cold branch, equal split | 3083 | 888.9 | 1000 | 2.37 | 1750 |
| Hot branch, 60% share | 3700 | 987.2 | 1000 | 2.92 | 1850 |
| Cold branch, 60% share | 3700 | 973.7 | 1000 | 2.84 | 1750 |
| Hot common main | 6167 | 1274.5 | 1425 | 2.40 | 2275 |
| Cold common return | 6167 | 1257.1 | 1425 | 2.33 | 2175 |

The previous hydraulic estimate used a 620 mm bore, giving 6.34 m/s hot and 6.17 m/s cold. The earlier Blender branch envelopes of 970 and 900 mm included no defined bore. A 900 mm hot bore would give 3.008 m/s. A 925 mm bore would meet the target at equal flow. I used a 60/40 split as a sensitivity to uneven flow through the pair. Rounding the larger minimum up to the next 25 mm gives 1,000 mm. Actual flow sharing needs a branch resistance calculation. One generator taking the entire circuit flow would reach 4.87 m/s hot.

## Layout and limits

The [wall study](../../coolant-circuit/calculations/molten-salt-wall-check.md) supplies a provisional 25 mm radial wall. The [insulation study](../../coolant-circuit/calculations/molten-salt-insulation-check.md) supplies 400 mm hot and 350 mm cold radial allowances. These are space reservations. Wall adequacy, temperature at the jacket, actual branch fittings, equipment nozzles, pump suction requirements and support loads remain open. The [DOE pumping sourcebook](https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/pump.pdf#page=9) discusses the trade between flow resistance and space for larger piping.

The [Blender study](../../steam-generator/geometry/docs/dual-u-study.md#full-flow-salt-connections) retains the gallery envelope and repositions all three pump assemblies. Earlier heat-removal and pump-power studies retain their original branch sizes and routes for comparison. This study does not replace those hydraulic results. Use the new bore explicitly when recalculating the gallery.

The [Hurmet worksheet](Gallery%20branches%20-%20Hurmet.md) calculates volumetric flow from mass flow and density. Minimum bore follows from dividing volumetric flow by the target velocity to obtain the flow area. Rebuild with `python3 gallery_branches.py` and `node check_gallery_branches.cjs` using the same environment as the [louvre study](gallery-louvres.md).
