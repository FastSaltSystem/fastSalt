---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Coolant pump impellers

¢` format = "h3" `

Preliminary similarity comparison at mean modular duty. The mixed-flow reference
is the one cited in the Blender model. The axial reference is a new comparison.
Each candidate scales its own reference geometry at equal dimensionless flow
and head coefficients.

¢` VolumeRate = 3.7232816803472 m3/s `

¢` Head = 13.197877163382 m `

¢` ShaftPower = 997.66616606633 kW `

## Mixed flow

Energies 10, 191 (2017), Table 1. The published 1,944 m³/h equals 540 L/s.

¢` FlowMixed = 540 L/s `

¢` HeadMixed = 17 m `

¢` SpeedMixed = 1450 rpm `

¢` DiameterMixed = 420 mm `

¢%%` TipRatioMixed = sqrt(Head / HeadMixed) = 〔0.881〕 `

¢%%` ScaleMixed = sqrt(VolumeRate / FlowMixed / TipRatioMixed) = 〔2.8〕 `

¢%%` ExitMixed = DiameterMixed * ScaleMixed = 〔1,175〕 mm `

¢%%` RunningMixed = SpeedMixed * TipRatioMixed / ScaleMixed = 〔457〕 rpm `

¢%%` TorqueMixed = ShaftPower / RunningMixed = 〔20.9〕 kN.m `

¢` EyeReference = 278 mm `

¢%%` Eye = EyeReference * ScaleMixed = 〔778〕 mm `

## Axial flow

Processes 12, 2369 (2024), design parameters.

¢` FlowAxial = 360 L/s `

¢` HeadAxial = 6 m `

¢` SpeedAxial = 1450 rpm `

¢` DiameterAxial = 300 mm `

¢%%` TipRatioAxial = sqrt(Head / HeadAxial) = 〔1.48〕 `

¢%%` ScaleAxial = sqrt(VolumeRate / FlowAxial / TipRatioAxial) = 〔2.64〕 `

¢%%` ExitAxial = DiameterAxial * ScaleAxial = 〔792〕 mm `

¢%%` RunningAxial = SpeedAxial * TipRatioAxial / ScaleAxial = 〔814〕 rpm `

¢%%` TorqueAxial = ShaftPower / RunningAxial = 〔11.7〕 kN.m `

The layout uses a 1,175 mm mixed-flow exit, 778 mm eye and 460 rpm. Hurmet
treats rpm as angular speed. Both torque estimates use the same assumed
efficiency. Actual performance, suction margin and rotor loads require pump
curves.

## Flow through a stopped pump

Illustrate the earlier circulation study coefficients at an assumed tenth of
running flow. Both use the 1.425 m line bore. Neither value belongs to a
particular rotor. A locked rotor and a freely turning rotor need separate loss data.

¢` FlowFraction = 0.1 `

¢` Bore = 1425 mm `

¢` Density = 1656.245 kg/m3 `

¢%%` Velocity = 4 * VolumeRate * FlowFraction / (pi * Bore^2) = 〔0.233〕 m/s `

¢` ReferenceK = 5 `

¢%%` ReferenceLoss = ReferenceK * Density * Velocity^2 / 2 = 〔0.226〕 kPa `

¢` HigherK = 100 `

¢%%` HigherLoss = HigherK * Density * Velocity^2 / 2 = 〔4.51〕 kPa `

See modular-pump/README.md for sources, assumptions and checks. Run design.py to
update linked inputs and Python results.
