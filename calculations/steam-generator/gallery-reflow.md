# What the larger steam-generator pipes change

**The three salt pumps draw an estimated 2.32 MW during normal steam production, down from 3.55 MW.** The 1,000 mm branches save about 1.23 MW at the same salt flow. With pumps and fans stopped, salt flow increases 7.2% but heat removal stays near 15.2 MW. The extra salt flow carries about the same heat through a smaller temperature drop.

## Pump duty across all six generators

Each pump serves two generators. The table shows the mean pressure rise per pump and combined shaft and electrical loads for all three. The comparison uses the same 80% pump and 96% motor efficiencies throughout. At 30% flow, actual power will depend on the drive and pump curves.

| Operating point | Rise (kPa) | Shaft (MW) | Electrical (kW) |
| --- | ---: | ---: | ---: |
| Steam, 620 mm | 244.33 | 3.411 | 3553.5 |
| Steam, 1,000 mm on old routes | 159.87 | 2.232 | 2325.1 |
| Steam, 1,000 mm on new routes | 159.82 | 2.231 | 2324.5 |
| Air only, full salt flow, 620 mm | 247.73 | 3.555 | 3702.6 |
| Air only, full salt flow, 1,000 mm | 162.08 | 2.326 | 2422.5 |
| Air only, 30% salt flow, 620 mm | 25.62 | 0.110 | 114.8 |
| Air only, 30% salt flow, 1,000 mm | 17.86 | 0.077 | 80.0 |
| Forced air, 30% salt flow, 1,000 mm | 17.79 | 0.076 | 79.5 |

Normal operation assumes 18,500 kg/s of salt entering the generators at 890 K and leaving at 810 K, equivalent to 1,499 MW of heat transfer. The new pumps each supply about 9.84 m of salt head and draw 772–776 kW electrically. The mean shaft duty is 744 kW per pump. These values describe the operating point. Motor selection also requires a pump curve and operating margin.

The earlier 3.70 MW figure corresponds to full salt flow with the steam side inactive and the fans off. The salt then returns at 889.1 K. The resulting lower density increases the required volumetric flow. Comparing the same air-cooled cases gives a reduction to 2.42 MW.

## Where the pressure goes

At normal load the combined loss through one generator’s hot and return branches falls from **98.93 to 14.29 kPa**. The remaining major losses are the core (62.82 kPa), generator straight sections (19.15 kPa), ends and transitions (40.14 kPa), vessel nozzles (9.26 kPa) and common piping (15.15–15.97 kPa). The split header adds 0.025 kPa. Buoyancy contributes 1.54 kPa assuming uniform heat rejection along the formed legs.

Changing the bore alone accounts for nearly all the savings. Updating the route lengths then changes the total by less than 1 kW with the same fitting coefficients. The combined branch loss coefficient is assumed to be 3. Varying it from 1.5 to 6 moves the new electrical estimate from **2.22 to 2.53 MW**. Resolving losses at the actual tees, transitions and generator entries matters more than refining the straight lengths.

## Natural circulation with pumps and fans stopped

The 45 m stack draws 25 °C air through seven open bypass louvres with 15.56 m² of assumed free area. The generator air passages are open, the steam side is inactive and hot salt enters at a prescribed 890 K. Flows and heat are totals for the six generators alone.

| Branch and routing | Salt (kg/s) | Air (kg/s) | Return (K) | Heat (MW) |
| --- | ---: | ---: | ---: | ---: |
| 620 mm, previous | 429.41 | 26.957 | 854.62 | 15.221 |
| 1,000 mm, previous | 460.12 | 26.954 | 856.90 | 15.250 |
| 1,000 mm, revised | 460.16 | 26.954 | 856.90 | 15.250 |
| Revised, high stopped-pump resistance | 360.58 | 26.964 | 848.16 | 15.139 |

Salt flow reaches 2.49% of nominal. The three circuits carry 153.58, 153.51 and 153.07 kg/s. The salt temperature drop falls from 35.38 to 33.10 K while the mixed exhaust rises from 837.2 to 838.2 K. Air flow barely changes. The calculated **29 kW gain in cooling (0.19%)** is smaller than the uncertainty in the flow and heat-transfer assumptions.

The middle circuit develops 326 Pa of buoyancy head. The core takes 143 Pa, the generator takes 145 Pa, piping takes 25 Pa and the stopped pump takes 14 Pa. Increasing the stopped-pump coefficient from 5 to 100 gives the last row. The actual stopped-pump pressure loss remains an important input for predicting salt flow. These steady balances at fixed inlet temperature do not establish transient cooling capability.

## Forced circulation

At 30% salt flow with the fans off, net air cooling rises from 15.805 to 15.839 MW after deducting pump shaft work. At **50 MW net** with fans running, the salt pumps draw 79.5 kW and the three fans together draw 343.4 kW. Combined electrical demand falls from 458.3 to **422.9 kW**. Each fan supplies 23.49 m³/s at 3.07 kPa total pressure using the [earlier forced-air assumptions](gallery-50mw.md). The required fan duty changes very little.

## Geometry and checks

The [branch sizing study](gallery-branches.md) sets a 1.000 m internal diameter on each generator branch and 1.425 m on the mains. The previous model used 6 m for both branches combined. The revised model reads Blender centerlines for the three common runs (52.983, 28.684 and 52.329 m), one parallel path through the paired branches (2.758 m hot plus cold) and an equivalent 2.685 m of split header at half circuit flow. It assumes equal division within a pair. The branch comparison holds the [reduced louvre area](gallery-louvres.md) fixed.

The [solver](gallery_reflow.py) balances buoyancy against hydraulic losses and computes pump input from pressure rise and volumetric flow divided by both efficiencies. See the [IAEA natural circulation reference](https://www-pub.iaea.org/MTCD/Publications/PDF/TE_1474_web.pdf) and the [DOE pumping sourcebook](https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/pump.pdf) for these principles. Geometry and loss assumptions come from the project.

Increasing the axial mesh from 128 to 512 cells per leg changes total natural salt flow by 0.01 kg/s and cooling by less than 0.1 kW. The [Hurmet worksheet](Gallery%20reflow%20-%20Hurmet.md) checks the pressure, power and heat balances. Run `python3 gallery_reflow.py` followed by `node check_gallery_reflow.cjs` with the gallery Hurmet and Temml environment. If the adjacent Blender route export is absent, the solver uses the recorded dimensions above.
