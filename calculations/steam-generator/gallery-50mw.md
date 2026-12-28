# Fans for 50 MW of net cooling at 30% salt flow

**Each of three parallel fans must supply 23.5 m³/s at 3.07 kPa total pressure** with 25 °C air and 890 K inlet salt. That takes about 103 kW at each shaft. The three fans draw 344 kW electrically and the salt pumps draw 114 kW, for a combined **458 kW**. The [previous fan set](gallery-pumped.md) could remove 31.8 MW net at this salt flow.

## Fan size for the layout

For the base case, allow three variable-speed, backward-curved centrifugal fans on the cold side of the common plenum. A selection point of **26 m³/s at 3.5 kPa total per fan** requires 130 kW of shaft power at 70% fan efficiency. A **150 kW motor per fan** leaves room for either warmer air or cooler salt taken separately. All three fans run for this duty. There is no allowance for one unit out of service.

If 50 MW is also required with both 40 °C air and 850 K salt, use **28 m³/s at 3.8 kPa total per fan** for preliminary inquiries. That takes 152 kW per shaft. Allow **185 kW motors** for that case. Verify the fan curves at the specified air density and the motor load across the operating range.

The [Twin City Fan 542 BCS performance and dimension tables](https://eu.tcf.com/wp-content/uploads/sites/4/2021/09/BCS-Backward-Curved-High-Pressure-Volume-Fans-Catalog-400.pdf) give a useful scale. The wheel diameter is **1.38 m**, with a 1.57 m² outlet. At 50,000 cfm and 12 inches of water static pressure the catalog lists 1,071 rpm and 125.25 bhp (93.4 kW). The model requires 49,817 cfm and 11.8 inches static at the base point. Its assumed efficiency gives a higher shaft load. Reserve roughly 3 m in each dimension for the housing alone, with additional space for the motor, inlet, transition and access. The catalog comparison establishes scale only. Fit and performance in parallel remain open.

## What changes the estimate?

Each row solves for 50 MW net across the six generators. Flow, total pressure and shaft power are **per fan**. The last column covers all three fans.

| Conditions | m³/s | Pa | Shaft kW | Fans kW electric |
| --- | ---: | ---: | ---: | ---: |
| 25 °C air, 890 K salt | 23.51 | 3074 | 103.2 | 344 |
| 40 °C air, 890 K salt | 25.34 | 3284 | 118.9 | 396 |
| 25 °C air, 850 K salt | 25.45 | 3431 | 124.7 | 416 |
| 40 °C air, 850 K salt | 27.49 | 3679 | 144.5 | 482 |
| Higher U-bend exit loss | 23.51 | 4309 | 144.7 | 482 |
| Smaller formed passages | 23.20 | 7467 | 247.5 | 825 |

**Confirm the formed tube area first.** The drawing gives 493 mm² of clear area per passage. Scaling both air and salt profiles to 314 mm², the area of a 20 mm circular bore, more than doubles the required pressure. Neither selection above covers that case. Separately, raising the air loss coefficient at the U-bends from 2 to 8 increases the pressure requirement to 4.31 kPa. Both geometry tests use the base inlet temperatures.

## Where the heat and pressure go

The three pumps deliver 5,550 kg/s total, split equally between the circuits. Each generator takes 925 kg/s. At 890 K inlet the salt cools about 9.1 K. The generators pass 50.11 MW to 83.5 kg/s of air, including 0.110 MW of pump shaft work. The mixed exhaust reaches approximately 596 °C. The steam side is inactive.

In a representative middle branch, air passage friction takes 1.72 kPa, local losses and acceleration take 0.79 kPa and the common inlet, duct and flue take 0.61 kPa. Buoyancy with the 45 m stack supplies about 0.31 kPa. The fan must contribute 2.81 kPa at the plenum. Two additional outlet velocity heads for the fan path bring this to 3.07 kPa total. Subtracting one outlet velocity head gives 2.94 kPa fan static pressure for the catalog comparison.

The calculation assumes 70% fan total efficiency, 90% combined drive and motor efficiency, 80% salt pump efficiency and 96% pump motor efficiency. It treats 30% as measured mass flow relative to nominal. Actual pump power depends on the pump curve and flow control. It neglects fan heating of the incoming air, wind, air leakage and heat exchange with the building. Actual inlet and outlet fittings can change the delivered flow, as discussed in the [DOE fan systems sourcebook](https://www.energy.gov/sites/default/files/2014/05/f16/fan_sourcebook.pdf). These steady calculations do not establish transient cooling performance.

## Calculation files

The [Python calculation](gallery_50mw.py) varies the common supply pressure until salt-to-air heat transfer less pump work equals 50 MW. It uses the [raised gallery model](gallery-annex-flow.md) with both air banks open. Increasing from 128 to 512 cells per leg changes the base pressure by 0.03 Pa. The air and salt energy balances agree within 1 W. These checks address numerical consistency. The formed geometry, heat transfer and flow losses still need confirmation.

Run `python3 gallery_50mw.py` and `node check_gallery_50mw.cjs` with the same dependencies as the [forced air study](gallery-fans.md). The [Hurmet worksheet](Gallery%2050%20MW%20fans%20-%20Hurmet.md) checks the base balances and both rounded selection points.
