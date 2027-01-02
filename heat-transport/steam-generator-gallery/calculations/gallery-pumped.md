# Pumped salt with forced air in the raised annex

**The six generators transfer about 32 MW to air at the proposed fan limits.** At the nominal coolant flow of 18,500 kg/s the pumps add about 3.55 MW to the salt, leaving **28.4 MW** for heat from the reactor. At 30% flow the same model gives **31.8 MW net** with a much smaller pumping load.

The comparison holds hot salt at 890 K (617 °C) and outdoor air at 25 °C. All three coolant circuits carry equal prescribed flows. Both air banks in all six generators are open. The 45 m stack contributes draft. No water or steam removes heat. Gross duty is heat transferred from salt to air. Net duty subtracts the pump shaft work assumed to enter the salt. Fan electricity and motor losses stay outside the liquid circuit.

## What sets the maximum?

At full salt flow the three fans each supply 14.64 m³/s at 1.35 kPa total pressure. The air flow is 52.01 kg/s. Heating that air all the way to the 890 K salt inlet temperature would absorb 32.44 MW. The predicted exhaust reaches 882 K (609 °C), leaving little room for higher duty at this airflow. The salt cools by only 1.74 K through the generators. The modeled minimum salt-side surface temperature is 879 K, well above the 675 K freezing assumption used in the [pump-off fan study](gallery-fans.md).

At the same full salt flow, opening the natural draft bypass with the fans off gives 15.98 MW gross and 12.43 MW net. At 400 Pa of additional plenum pressure the fans give 23.19 MW gross and 19.64 MW net.

## Salt flow comparison with maximum fan assistance

The percentages are fractions of the total normal salt mass flow. They do not specify pump speed. Each case uses the lesser of the proposed fan flow and pressure limits. The results estimate what the equipment would have to deliver.

| Flow fraction | Salt kg/s | Air kg/s | Gross MW | Pump heat MW | Net MW |
| --- | ---: | ---: | ---: | ---: | ---: |
| 100% | 18500 | 52.01 | 31.99 | 3.553 | 28.43 |
| 75% | 13875 | 52.03 | 31.97 | 1.543 | 30.43 |
| 50% | 9250 | 52.07 | 31.95 | 0.478 | 31.47 |
| 40% | 7400 | 52.10 | 31.93 | 0.251 | 31.68 |
| 30% | 5550 | 52.15 | 31.89 | 0.110 | 31.78 |
| 25% | 4625 | 52.19 | 31.87 | 0.065 | 31.80 |
| 20% | 3700 | 52.40 | 31.80 | 0.033 | 31.76 |
| 10% | 1850 | 53.28 | 31.05 | 0.004 | 31.05 |

The 20–30% cases differ by only 0.04 MW net. This difference is too small to establish a preferred setting. At 30% flow the estimated pump and fan electrical loads are 115 kW and 94 kW, respectively. At full flow they are 3.70 MW and 94 kW. The model assumes 80% pump efficiency and 96% motor efficiency throughout. Actual reduced-flow power depends on how the flow is achieved. Throttling a full-speed pump could dissipate substantially more energy.

## What needs checking

**Branch size and pump head.** At full flow the provisional 0.62 m branch bore gives 6.34 m/s, exceeding the project's 3 m/s screening target. At 30% it gives 1.90 m/s. The required full-flow pressure rise is about 248 kPa per circuit. The [older pump worksheet](../../coolant-pump/calculations/coolant-pump-itemized-check.md) estimated 172 kPa for a different generator and piping arrangement. The earlier estimate does not establish that the pumps can supply the new duty. The pump curves, allowed operating range and branch bores need confirmation.

**Passage shape.** The reference formed area is 493 mm². Retaining the original 20 mm round tube's area reduces gross duty to 20.7 MW. The following cases each vary one assumption at full salt flow. All are conditional on achieving that flow.

| Full-flow assumption | Air kg/s | Gross MW | Pump heat MW | Net MW |
| --- | ---: | ---: | ---: | ---: |
| Reference | 52.01 | 31.99 | 3.553 | 28.43 |
| Both bores scaled to 314 mm² | 33.39 | 20.74 | 4.076 | 16.67 |
| Crown loss coefficient 8 | 45.29 | 27.92 | 3.553 | 24.36 |
| Branch bore 0.80 m | 52.01 | 31.99 | 2.631 | 29.36 |
| Outside air at 40 °C | 50.72 | 30.46 | 3.553 | 26.90 |
| Inlet salt at 850 K | 53.02 | 30.25 | 3.478 | 26.77 |

## Basis and verification

The [solver](gallery_pumped.py) uses the [raised annex layout](gallery-annex-flow.md), the [fan study](gallery-fans.md) and the normal mass flow in the [design basis](../../../design/design-basis.md). The airflow solution balances each bank against common inlet losses and stack draft. Fan limits are 15 m³/s and 1.35 kPa per fan with three fans in parallel. These limits approximate the available envelope. Real fan curves and system effects could reduce the flow. Fan heating of the air is neglected.

The full-flow salt Reynolds number in the formed leg is about 16,000. The [heat transfer calculation](gallery_coupled.py) uses the MSU [E33–E34 Gnielinski equations](../../steam-generator/calculations/WISTR%20Steam%20Generator%20%20Best-Estimate%20Equations.md) with hydraulic diameter. It interpolates from laminar to turbulent correlations over Reynolds numbers 2,300 to 4,000. The 20% and 25% cases are particularly sensitive to that approximation. A smooth round-tube correlation cannot capture all local behavior of the formed tubes.

Each pressure rise includes the core, generator legs, ends, nozzles, mains and branches less assisting buoyancy. The operating pump replaces the previous stopped-pump loss. Hydraulic power is pressure rise times volume flow at suction. Shaft power is hydraulic power divided by pump efficiency, consistent with the [DOE pumping sourcebook](https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf). The net balance charges all shaft power to the salt and approximates the source as concentrated in the core for the small buoyancy correction. Pump head and efficiency are estimates. No measured system curve, startup, transient, operating limit, or qualification of emergency cooling follows from these results.

Refining the mesh from 128 to 512 cells per leg changes the full-flow heat duty by less than 0.001 MW. Salt and air energy balances agree within 1 W before rounding. Rebuild with `python3 gallery_pumped.py` and `node check_gallery_pumped.cjs` with the same dependencies as the fan study. The [Hurmet worksheet](Gallery%20pumped%20salt%20-%20Hurmet.md) checks both energy balances, the three hydraulic powers, net cooling and electric demand at full and 30% flows.
