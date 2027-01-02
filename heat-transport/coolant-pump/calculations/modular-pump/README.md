# Coolant pump studies for the modular gallery

The [D-096 calculation](../../../steam-generator/calculations/installed-hydraulics/README.md) updates normal pump duty, station pressures and coastdown for the removable covers and elbows. The drive estimate ranges from 3.047 to 3.114 MW across the two chamber area assumptions.

[Pump power in Julia, Quarto and Pluto](julia-trial/README.md) reproduces the D-103 power balance using the published pressure losses. The seven original studies remain below.

[Local review page with all seven worksheets](../outputs/modular-pump/index.html) · [Installed pump model](../../geometry/docs/gallery-pumps.md) · [Coolant P&ID](../../../../design/pids/coolant-system/README.md#coolant-pump-seal-gas)

These preliminary studies cover P-101, P-102 and P-103. Each pump serves two steam generators. The nominal estimate is **3.05 MW electrical for all three drives**. D-103 applies this duty to the [gallery pressure profile](../../../coolant-circuit/calculations/coolant-pressure-check.md) and P&ID. No new motor rating, pressure setting or operating limit is selected here.

## Original D-091 studies with inspection tees

| Hurmet worksheet | What to check | Results at the stated assumptions |
|---|---|---|
| [Hydraulic duty](../Modular%20coolant%20pumps%20-%20Hurmet.md) | Circuit losses, head, shaft and electrical power | Mean 3.72 m³/s at 214 kPa, or 13.2 m of salt |
| [Impellers](Coolant%20pump%20impellers%20-%20Hurmet.md) | Mixed and axial similarity, stopped-flow sensitivity | Mixed-flow exit 1,175 mm at 457 rpm, rounded to 460 rpm in Blender |
| [Shaft](Coolant%20pump%20shaft%20-%20Hurmet.md) | Solid and hollow sections under a trial lateral force | 87% of solid bending stiffness at 64% of shaft mass per metre |
| [Gas cushion](Coolant%20pump%20gas%20cushion%20-%20Hurmet.md) | Hydrostatic sensitivity below the bushing | ±6.20 kPa from mid-travel to either end of the straight annulus |
| [Bearing cooling](Coolant%20pump%20bearing%20cooling%20-%20Hurmet.md) | Heat balance, airflow and blower power per pump | Lower seat 66.1 °C nominal and 98.0 °C with combined adverse assumptions |
| [Pedestal](Coolant%20pump%20pedestal%20-%20Hurmet.md) | Heat paths, joint loads, guide stress and thermal movement | 0.163 K/W across the foot, with 30–150 kN per pad in the nominal envelope |
| [Coastdown](Coolant%20pump%20coastdown%20-%20Hurmet.md) | Simultaneous loss of torque on all three pumps | Mean shaft speed halves in 0.90 s and total flow halves in 2.51 s |

## Hydraulic duty

For comparison, the earlier tee calculation gave **3.72 m³/s at 13.2 m of return salt**, or 214 kPa differential. Each pump takes about 998 kW at its shaft and 1.04 MW electrical. All three together draw 3.12 MW at the assumed efficiencies. The earlier [gallery study](../../../steam-generator-gallery/calculations/gallery-reflow.md) gave 2.324 MW.

### Model and assumptions

[Blender revision 64fcd9f](https://github.com/FastSaltSystem/fastSaltModels/tree/64fcd9f) supplies the 27 swept pipe paths in [routes.json](routes.json), the modular connections and the header schedule. The external paths come from ring centroids. The [inventory](../../../coolant-storage/calculations/coolant-inventory-check.md) supplies 5.448 m of radial nozzle length per circuit, replacing 4.53 m. The installed pump model retains all 27 paths. A common segment carries its pump flow, and the pressure contribution of each parallel branch is weighted by its share. Each generator receives one sixth of 18,500 kg/s. Equal splits between and within generators are imposed. Actual individual flows and balancing losses are unresolved.

- The [old normal case](../../../steam-generator-gallery/calculations/gallery_reflow.py) provides the 890/810 K endpoints, 80% pump and 96% motor efficiency, core, nozzle fitting losses, common and branch fitting allowances. The motor input excludes any separate variable-speed drive loss. The cold salt density is 1,656.245 kg/m³. Pump head uses that density.
- [Counterflow sizing](../../../steam-generator/calculations/counterflow/counterflow-sizing/study.py) supplies the 3,600 parallel paths per leg, two 10 m formed legs, 18 representative tube-end profiles and tube fitting terms. The reference temperature profile gives 809.95 K at the outlet. It is stretched axially to 10 m per leg to estimate the elevation of cooling. The active zone begins 2.10 + 0.79 + 2.372 m above grade. The temperature-weighted mean is 10.34 m, compared with 3.53 m for core heating. The resulting buoyancy credit is 3.01 kPa. The filled loop has no net full-height lift term.
- The [distribution model](../../../steam-generator/calculations/counterflow/counterflow-natural/circulation.py) supplies the starting local loss coefficients. The calculation uses turbulent Darcy friction at full flow. It preserves the combined K of 3 for the upper crossover and K of 2 per lower branch assembly as provisional allowances for the new inspection tees. No separate elbow loss is added. The 30 upper crossings use 200 mm bores and a nominal 1.030 m path. Each 325 mm lower connection has a 2.204 m nominal path. The 20 lower connections per generator comprise ten in parallel on each side.
- Two stepped headers per generator use bores of 1,000, 900, 800, 650 and 450 mm at two takeoffs per size, with 400 mm transitions centered between pairs. The first takeoff is 1.03 m from the open end. The pitch is 2.36 m. K is 0.10 per station and 0.15 per transition at mean bore. The 358 and 362 mm semicircular chambers use the half-bay approximation with K of 1 per chamber passage. The main lines retain combined K of 3.1. The 1 m tie pipes use 1.5 each.
- [Hydraulic Institute fitting losses](https://datatool.pumps.org/fluid-flow-iii/fr-loss-water) and the [DOE pumping sourcebook](https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf) describe the general methods. The component coefficients are project assumptions. Pump curves, suction margin, roughness, temperature-dependent efficiency and nonuniform module flow remain open.

### Sensitivities

Changing only the upper and lower connection coefficients to half or twice their baseline values gives 2.92 to 3.51 MW total. Scaling all generator and 1 m branch coefficients instead gives 2.62 to 4.12 MW, with straight friction and common piping fixed. These cases do not establish design bounds. Holding the other assumptions constant and reverting to 25 upper paths gives 3.19 MW. The comparison with 2.324 MW includes newly itemized distribution losses.

## Rotor and shaft

The [pump model at 034019b](https://github.com/FastSaltSystem/fastSaltModels/blob/034019b/docs/salt-pump.md) records the mixed-flow geometry and earlier solid-shaft assumption. The original comparison scripts were unavailable. The impeller, shaft and seal worksheets reconstruct the reasoning and label new comparisons. The later [regulator model](https://github.com/FastSaltSystem/fastSaltModels/blob/c2833be/docs/gallery-pumps.md) retains the same gallery connections.

The [mixed-flow reference, Table 1](https://www.mdpi.com/1996-1073/10/2/191) gives a 420 mm exit and 278 mm eye. For comparison the new [axial reference](https://www.mdpi.com/2227-9717/12/11/2369) has a 300 mm rotor. The [similarity relations](https://www.ksb.com/en-global/centrifugal-pump-lexicon/article/pump-affinity-laws-1117584) give flow proportional to speed times diameter cubed and head proportional to squared tip speed. Each reference scales independently. At the same duty the axial reference scales to 792 mm and 814 rpm. Neither extrapolation establishes performance in salt. The [circulation study](../../../steam-generator/calculations/counterflow/counterflow-natural/circulation.py) supplies the stopped-pump loss coefficients 5 and 100. Applying both at an illustrative 10% flow tests sensitivity only.

For the 250/150 mm hollow shaft, the overhung load is 1.20 m beyond the lower support. The bearing span is 0.60 m. With an assumed 50 kN transverse point load and 175 GPa modulus, integrating the squared bending moment over both spans gives compliance L²(L + span)/(3EI). Tip movement is 1.48 mm versus 0.99 mm with a perfectly fixed root. The [shaft stress equations](https://engineeringlibrary.org/reference/shaft-analysis-air-force-stress-manual) apply to a uniform section. The assumed load illustrates sensitivity. It does not establish bearing loads for the thermal study, seal clearance, critical speed or fatigue life.

## Seal and gas cushion

The [model cross section](https://github.com/FastSaltSystem/fastSaltModels/blob/c2833be/scripts/build_salt_pump.py) gives a 280 mm passage around the shaft from 146 to 909 mm above the discharge datum. The [Michigan bushing study](https://doi.org/10.1016/j.pnucene.2026.106447) inspired the geometry. No leakage or lifetime value is transferred to chloride service.

The fixed-pressure comparison uses the full mean pump rise and a rounded 70 kPa suction loss. The latter roughly combines half the generator loss, half the branch losses and a third of the mains. This allocation is provisional. The assumed fraction of head appearing at the cavity is varied independently because the [local pressure distribution depends on rotation](https://www.ksb.com/en-global/centrifugal-pump-lexicon/article/axial-thrust-1117296). The balance is static. The worksheet does not predict regulator performance or demonstrate cushion retention. In [D-090](../../../../decisions/index.md#d-090--mechanical-pump-seal-regulation), each regulator controls makeup only. Pressure references, setpoints and start/stop dynamics remain open.

## Bearing cooling and support

The two original working studies are consolidated into [cooling.py](cooling.py) and [support.py](support.py). The former solves axial conduction, radial heat flow through each seat and warming air in a shroud. The latter varies cooling and support assumptions, solves the cover plate and records load cases. The earlier 1,072 mm shell and raised 962 mm shell share the same solver with fixed bearing elevations. With 12 ribs and both seat air paths, the resistance needed to reach the provisional 80 °C lower-seat target rises from 0.0285 to 0.103 K/W as the foot rises.

The nominal raised case includes 96 additional fins. It assumes 1.50 m³/s in the shroud and 0.483 m³/s at each seat. The pedestal rejects 5.05 kW with a calculated 5.59 kW blower input at ideal flow balance. The separate motor loss is about 41.6 kW per drive. The [Blender pedestal](https://github.com/FastSaltSystem/fastSaltModels/blob/c2833be/docs/salt-pump.md#thermal-break) omits the shroud, blower and seat passages. The combined adverse case **exceeds the 80 °C comparison by 18 K**. Confirm air distribution, bearing selection, lubricant limits, hot-end temperatures, seal heat, radiation and heat soak before relying on this result.

- Bearing losses use assumed equivalent loads and [JTEKT friction coefficients](https://www.jtekt.co.jp/products/bearing/en/support/bearing-knowledge/8-4000.html). The air model uses [Gnielinski convection](https://ht.readthedocs.io/en/release/_modules/ht/conv_internal.html#turbulent_Gnielinski) with hydraulic diameter and straight-fin efficiencies. Air properties are fixed near 50 °C. Local air losses are provisional.
- The original break study used rounded values informed by [Morgan Nilcra TS](https://www.morgantechnicalceramics.com/media/4cra0tmb/nilcra-zirconia-ts-grade.pdf), [Alloy 718](https://www.specialmetals.com/documents/technical-bulletins/inconel/inconel-alloy-718.pdf), [Microtherm](https://media.promat.com/doc_367155_global/original/-1267788662/microtherm-panel_tds_en.pdf?brand=promatindustry&market=global) and [Alleima 316/316L](https://www.alleima.com/contentassets/d9a24351616945c79d55bbe3ffd2ddb9/datasheet-sanmac-316316l-en-v2025-05-09-0637-version-1.pdf/download). These are screening properties. The higher conduction case raises ceramic, metal and fill conductivities from 2.7, 17 and 0.040 to 3.1, 21 and 0.060 W/(m·K), and the extra bypass from 1 to 2 W/K.
- The support uses 25 tonnes, 0.3 g lateral acceleration, ±100 kN thrust and 75 kN retained clamp per stud. These are independent trial loads. It retains the original 9.81 m/s² gravity and 42 kN·m torque envelope. With 35 tonnes and 250 kN thrust, the least loaded pad carries 10.5 kN. The 64 mm annular plate gives 0.67 or 1.39 mm pad-circle motion at assumed clamp radii of 1.075 or 1.291 m. The plate omits pressure, the diffuser crown, overturning and thermal distortion. Check alignment, creep, contact, sliding and spring relaxation separately.

## Pump coastdown after loss of power

[Calculation](coastdown.py) · [Local curves](../outputs/pump-coastdown/index.html) · [Hurmet preview](../outputs/modular-pump/coastdown/worksheet.html) · [Time series](../outputs/pump-coastdown/coastdown.csv) · [Case results](../outputs/pump-coastdown/sensitivity.csv)

The D-091 estimate starts with 18,500 kg/s total flow and 460 rpm on each shaft. All three drives lose torque together. The model assumes free rotation, open paths, fixed initial buoyancy and estimated pump curves. The salt moving in each circuit stores about 859 kJ on average, compared with 389 kJ per rotor. This difference helps explain why flow persists as the shafts slow.

The table gives elapsed seconds from the trip. Speed is the mean of the three shafts. Flow is the sum of all three circuits. Each percentage refers to its own initial value.

| Case | 50% speed (s) | 50% flow (s) | 25% flow (s) | 20% flow (s) |
|---|---:|---:|---:|---:|
| Reference, 1250 kW analog | 0.900 | 2.514 | 7.329 | 10.128 |
| 1000 kW analog, no entrainment | 0.707 | 2.350 | 6.966 | 9.652 |
| 2000 kW analog, full entrainment scale | 1.450 | 3.016 | 8.581 | 11.802 |
| Shallower head curve | 0.664 | 2.516 | 7.045 | 9.677 |
| Steeper head curve | 1.180 | 2.514 | 7.495 | 10.378 |
| Resistance exponent 1.8 | 0.897 | 2.357 | 6.257 | 8.269 |
| 80% liquid inertance | 0.877 | 2.151 | 6.196 | 8.542 |
| 120% liquid inertance | 0.920 | 2.880 | 8.488 | 11.751 |
| Zero buoyancy, renormalized loss | 0.899 | 2.475 | 6.785 | 8.917 |

The reference inertia of 335 kg·m² per pump combines the [modeled rotor](https://github.com/FastSaltSystem/fastSaltModels/blob/c2833be/scripts/build_salt_pump.py), half the rigid rotation estimate for salt in the runner, and a 251 kg·m² motor from the [KONČAR comparison table](https://d3pcsg2wjq9izr.cloudfront.net/files/53589/download/792899/0-1-2.pdf#page=18). The [geometry review](../../../../calculations/geometry-reconciliation.md) updates the earlier fastSalt 8a769fc baseline against fastSaltModels 5bd4b5b.

Python couples three shaft and three liquid momentum balances. Hurmet checks inertia, energy and the simplified speed estimate, then imports the coupled results. The 15 s trace estimates early coastdown only. It gives neither a stopping time nor a sustained natural circulation rate. Confirm motor inertia, drive trip behavior and pump curves before using it in a safety assessment. Prescribing flow as well as pump speed in a model that solves liquid momentum would double count fluid inertia.

Run `python3 -B modular-pump/coastdown.py` from the coolant pump calculation directory to regenerate the chart and both CSVs with NumPy and SciPy alone. The full rebuild below also updates the worksheet preview. On first consolidation, all 301 samples at 0.05 s spacing and all nine cases matched the original CSVs byte for byte. Reducing the maximum solver step from 0.05 s to 0.01 s changed normalized speed and flow by less than 0.000001 at the comparison points.

## Reproduction and checks

Run from the coolant pump calculation directory. Set HURMET_RUNTIME to the absolute directory containing hurmet.cjs and temml.mjs. The checked environment used Python 3.13.15, NumPy 2.5.4, SciPy 1.18.1, Node 24.21.0 and Hurmet reporting 0.1.1.

```sh
python3 -B modular-pump/design.py
```

[design.py](design.py) runs [study.py](study.py) for hydraulic duty first, then regenerates the other six sheets. Use `--refresh` only to replace the published worksheets after reviewing the generated copies. Edit the generators for lasting changes. Each worksheet is usable separately in Hurmet. Rebuild the set to propagate changes across sheets or refresh imported solver results. Updating the route snapshot requires [extract.py](extract.py) in Blender 5.2 with the transverse plenum study open. Check bores, station spacing and loss assumptions separately.

[check.cjs](check.cjs) checks 131 Hurmet results against Python twice at high precision (relative tolerance 0.000001), verifies compact h3 round trips and renders each worksheet. The default run also compares all seven saved sheets byte for byte. The thermal solver checks energy closure within 0.001 W and seat-temperature changes under 0.1 °C on doubling 268 axial cells. On consolidation the hydraulic results and all 45 rows across five original CSV tables matched the working calculations. The checks establish numerical agreement only.

The [local review page](../outputs/modular-pump/index.html) links the seven worksheets, hydraulic JSON, five design tables and the coastdown report. The original cooling CSV uses m³/s, m/s, Pa, W/(m²·K), W/K, kW and °C. The other tables identify their units in the headers. Outputs stay outside Git.
