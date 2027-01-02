---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Forced air in the steam generator gallery

¢` format = "h3" `

This worksheet checks the fan power and salt duty from gallery\_fans.py. The
solver couples natural salt circulation and stack draft to forced air. Rerun
the solver to change flow, temperature or geometry.

## Fan selection point

Three parallel fans share the inlet flow. Each supplies the entire pressure
rise. The motor rating denotes shaft output. Drive efficiency includes motor
and variable speed drive losses.

¢` Fans = 3 `

¢` RatedFlow = 15 m3/s `

¢` RatedPressure = 1.35 kPa `

¢` Efficiency = 0.7 `

¢` Drive = 0.9 `

¢` Motor = 37 kW `

¢%%` CombinedFlow = Fans * RatedFlow = 〔45〕 m3/s `

¢%%` ShaftPower = RatedFlow * RatedPressure / Efficiency = 〔28.9〕 kW `

¢%%` ElectricInput = Fans * ShaftPower / Drive = 〔96.4〕 kW `

¢%%` Installed = Fans * Motor = 〔111〕 kW `

## Shared assumptions

¢` Density = 1.1839251532625 kg/m3 `

¢` Area = 0.915 m2 `

¢` ExtraLoss = 2 `

¢` Liquidus = 675 K `

¢` HotSalt = 890 K `

## Illustrative part load

Flow rates are totals for six generators. Net pressure is the pressure added to
the original gallery after new inlet losses. The solver accounts separately for
stack draft.

¢` MassAirA = 38.252150104139 kg/s `

¢` NetPressureA = 400 Pa `

¢%%` FanFlowA = MassAirA / (Fans * Density) = 〔10.8〕 m3/s `

¢%%` SpeedA = FanFlowA / Area = 〔11.8〕 m/s `

¢%%` LossA = ExtraLoss * Density * SpeedA^2 / 2 = 〔164〕 Pa `

¢%%` FanPressureA = NetPressureA + LossA = 〔564〕 Pa `

¢%%` ElectricA = Fans * FanFlowA * FanPressureA / (Efficiency * Drive) = 〔28.9〕 kW `

¢` MassSaltA = 503.56958355878 kg/s `

¢` ReturnSaltA = 846.26963818627 K `

¢` CapacityA = 1.0038125904534 kJ/kg/K `

¢%%` HeatA = MassSaltA * CapacityA * (HotSalt - ReturnSaltA) = 〔22.1〕 MW `

¢` MinimumWallA = 703.39241178566 K `

¢%%` DifferenceA = MinimumWallA - Liquidus = 〔28.4〕 K `

## First predicted contact with the freezing temperature

Flow rates are totals for six generators. Net pressure is the pressure added to
the original gallery after new inlet losses. The solver accounts separately for
stack draft.

¢` MassAirB = 52.497871143831 kg/s `

¢` NetPressureB = 966.67340031443 Pa `

¢%%` FanFlowB = MassAirB / (Fans * Density) = 〔14.8〕 m3/s `

¢%%` SpeedB = FanFlowB / Area = 〔16.2〕 m/s `

¢%%` LossB = ExtraLoss * Density * SpeedB^2 / 2 = 〔309〕 Pa `

¢%%` FanPressureB = NetPressureB + LossB = 〔1,276〕 Pa `

¢%%` ElectricB = Fans * FanFlowB * FanPressureB / (Efficiency * Drive) = 〔89.8〕 kW `

¢` MassSaltB = 597.39770116825 kg/s `

¢` ReturnSaltB = 840.49502437074 K `

¢` CapacityB = 1.0052562439073 kJ/kg/K `

¢%%` HeatB = MassSaltB * CapacityB * (HotSalt - ReturnSaltB) = 〔29.7〕 MW `

¢` MinimumWallB = 675 K `

The limiting case is defined by a zero temperature difference at the coldest
modeled salt surface. This is a boundary of the liquid model. Local conditions,
startup and cooldown require separate assessment.
