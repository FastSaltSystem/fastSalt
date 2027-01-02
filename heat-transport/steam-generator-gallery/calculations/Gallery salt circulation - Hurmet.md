---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Gallery salt circulation and heat transfer

¢` format = "h3" `

These balances check two cases from gallery\_coupled.py. The return temperatures
and effective cooling heights come from the coupled solver. Rerun it to change
the flow or heat transfer assumptions.

## Trial with an imposed salt flow

Totals cover six generators. The heat capacity is the exact interval average for
the linear property fit. The flat fraction comes from the parallel heat paths.

¢` MassFlow = 120 kg/s `

¢` HotSalt = 890 K `

¢` ColdSalt = 807.1693649312 K `

¢` MeanCp = 1.013587658767 kJ/kg/K `

¢` FlatFraction = 0.3902003152575 `

¢%%` Duty = MassFlow * MeanCp * (HotSalt - ColdSalt) = 〔10.1〕 MW `

¢%%` PerUnit = Duty / 6 = 〔1.68〕 MW `

¢%%` FlatHeat = Duty * FlatFraction = 〔3.93〕 MW `

¢%%` BridgeHeat = Duty - FlatHeat = 〔6.14〕 MW `

## Can buoyancy sustain that flow?

The elevations refer to the floor. A negative head acts against the assumed
flow. RequiredHeight is the effective elevation at which buoyancy would just
offset the pressure losses for this trial.

¢` Gravity = 9.80665 m/s2 `

¢` DensityHot = 1611.165 kg/m3 `

¢` DensityCold = 1657.840062861 kg/m3 `

¢` Heating = 3.53 m `

¢` Cooling = 3.391861599261 m `

¢%%` Head = Gravity * (DensityCold - DensityHot) * (Cooling - Heating) = 〔-63.2〕 Pa `

¢` Core = 37.00039404804 Pa `

¢` Straight = 28.9560095236 Pa `

¢` Ends = 24.08314451377 Pa `

¢` Mains = 5.590884991231 Pa `

¢` Pump = 0.9485891235593 Pa `

¢%%` Loss = Core + Straight + Ends + Mains + Pump = 〔96.6〕 Pa `

¢%%` NetHead = Head - Loss = 〔-160〕 Pa `

¢%%` RequiredHeight = Heating + Loss / (Gravity * (DensityCold - DensityHot)) =
〔3.74〕 m `

## Alternate case with half the effective air film conductance

The calculated head and pressure losses agree at this flow. This is one
sensitivity case. The actual heat transfer along the tubes remains uncertain.

¢` FlowB = 156.3725995761 kg/s `

¢%%` PerLoop = FlowB / 3 = 〔52.1〕 kg/s `

¢%%` PerGenerator = FlowB / 6 = 〔26.1〕 kg/s `

¢` ReturnB = 832.2248792709 K `

¢` CapacityB = 1.007323780182 kJ/kg/K `

¢` DensityB = 1643.721280531 kg/m3 `

¢` CoolingB = 3.928594559644 m `

¢%%` HeatB = FlowB * CapacityB * (HotSalt - ReturnB) = 〔9.1〕 MW `

¢%%` HeadB = Gravity * (DensityB - DensityHot) * (CoolingB - Heating) = 〔127〕 Pa `

¢` CoreB = 47.63062626496 Pa `

¢` StraightB = 37.08961497001 Pa `

¢` EndsB = 31.45135306922 Pa `

¢` MainsB = 9.462294311968 Pa `

¢` PumpB = 1.624618571205 Pa `

¢%%` LossB = CoreB + StraightB + EndsB + MainsB + PumpB = 〔127〕 Pa `
