---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Steam generator supports over the air plenum

¢` format = "h3" `

Historical study, 30 December 2026. The gravity study compares 16 and 20 mm
center webs. The later model adds bracing and uses a 20 mm center web.

[Gravity study and cases][1]. One generator, ten modules. The post wall, steel
strength and reaction split are assumptions. Python calculates the frame
response. This sheet checks selected results algebraically. Re-run the analysis
after changing the geometry, support stiffness or load pattern.

## Mass carried by the girders

The Blender takeoff includes the salt headers, joints and lifting plugs. The
enclosure and casing use the earlier shipping study scaled by length. The two
fluids use conservative simultaneous fill assumptions. The secondary collecting
pipes bear on the retained side decks.

¢` Bank = 643910.0874245 kg `

¢` Links = 9864.936981778 kg `

¢` Casing = 48104.93166354 kg `

¢` Jacket = 95587.7529411 kg `

¢` Dampers = 5821.885160343 kg `

¢` Water = 57027.29014859 kg `

¢` Allowance = 0.05 `

¢` Volume = 75.40699808526 m3 `

¢` Density = 1705.184975 kg/m3 `

¢` Gravity = 9.80665 m/s2 `

¢%%` Dry = (Bank + Links + Casing + Jacket + Dampers) * (1 + Allowance) =
〔843,454〕 kg `

¢%%` Salt = Density * Volume = 〔128,583〕 kg `

¢%%` Filled = Dry + Salt + Water = 〔1,029,064〕 kg `

¢%%` Weight = Filled * Gravity = 〔10,092〕 kN `

## Center beam section and shear

Assume cool structural steel. Use the built-up web shear expression with the
overall depth. The elastic stress is a separate indicator. See the report for
lateral stability and post restraint.

¢` Depth = 500 mm `

¢` Width = 382 mm `

¢` Flange = 26 mm `

¢` Web = 16 mm `

¢` Strength = 250 MPa `

¢` Factor = 1.67 `

¢%%` Inertia = (Width * Depth^3 - (Width - Web) * (Depth - 2 * Flange)^3) / 12 =
〔1,236,747,211〕 mm4 `

¢%%` Section = 2 * Inertia / Depth = 〔4,946,989〕 mm3 `

¢%%` ShearLimit = 0.6 * Strength * Depth * Web / Factor = 〔719〕 kN `

## Responses imported from the continuous beam model

The reference case distributes 40% of the generator weight over the ten center
seats. The adverse case applies 60% at the ten module centers. These forces
include girder self-weight.

¢` BaseShear = 450.1476623962 kN `

¢` HighShear = 686.745147472 kN `

¢` HighMoment = 573.492742823 kN·m `

¢%%` Stress = HighMoment / Section = 〔116〕 MPa `

¢%%` BaseRatio = BaseShear / ShearLimit = 〔0.626〕 `

¢%%` HighRatio = HighShear / ShearLimit = 〔0.956〕 `

## Square post and shoe

Use the assumed effective wall, sharp corners and concentric compression. This
example uses an effective length factor of 2 for sensitivity. The E3 inelastic
expression applies only while Strength / EulerStress is at most 2.25. Ratios
above 1 exceed the comparison value.

¢` Size = 210 mm `

¢` Wall = 16 mm `

¢` Length = 2.2 m `

¢` Elastic = 200 GPa `

¢` Effective = 2 `

¢` BaseForce = 1308.147117021 kN `

¢` ShoeWidth = 384 mm `

¢` ShoeLength = 410 mm `

¢%%` Inside = Size - 2 * Wall = 〔178〕 mm `

¢%%` Area = Size^2 - Inside^2 = 〔12,416〕 mm2 `

¢%%` Radius = sqrt((Size^4 - Inside^4) / (12 * Area)) = 〔79.5〕 mm `

¢%%` EulerStress = pi^2 * Elastic * (Radius / (Effective * Length))^2 = 〔644〕 MPa `

¢%%` Exponent = Strength / EulerStress = 〔0.388〕 `

¢%%` PostLimit = 0.658^Exponent * Strength * Area / Factor = 〔1,580〕 kN `

¢%%` PostRatio = BaseForce / PostLimit = 〔0.828〕 `

¢%%` FootPressure = BaseForce / (ShoeWidth * ShoeLength) = 〔8.31〕 MPa `

Mean contact pressure assumes the entire plate bears uniformly. Plate bending,
anchors, concrete, thermal gradients, seismic loads and piping reactions need
separate checks.

[1]: ../../../steam-generator/calculations/outputs/modular-generator/sg-open-plenum/index.html
