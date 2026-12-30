---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Coolant pump pedestal

¢` format = "h3" `

Provisional thermal break and static load cases per pump. Sixteen zirconia
spacers carry the raised foot. Studs and hollow guides conduct in parallel. No
credit is taken for contact resistance. Insulating fill carries no load.

¢` Count = 16 `

¢` Height = 110 mm `

¢` PadOD = 80 mm `

¢` PadID = 42 mm `

¢` Stud = 24 mm `

¢` Width = 60 mm `

¢` Depth = 120 mm `

¢` Wall = 12 mm `

¢` OuterRadius = 570 mm `

¢` InnerRadius = 266 mm `

¢` Ceramic = 2.7 W/m/K `

¢` Alloy = 17 W/m/K `

¢` Fill = 0.04 W/m/K `

¢` Bypass = 1 W/K `

¢%%` PadArea = pi * (PadOD^2 - PadID^2) / 4 = 〔3,641〕 mm2 `

¢%%` StudArea = pi * Stud^2 / 4 = 〔452〕 mm2 `

¢%%` KeyArea = Width * Depth - (Width - 2 * Wall) * (Depth - 2 * Wall) = 〔3,744〕 mm2 `

¢%%` RingArea = pi * (OuterRadius^2 - InnerRadius^2) = 〔0.798〕 m2 `

¢%%` FreeArea = RingArea - Count * (PadArea + StudArea) - 4 * KeyArea = 〔0.718〕 m2 `

¢%%` Pads = Ceramic * Count * PadArea / Height = 〔1.43〕 W/K `

¢%%` Studs = Alloy * Count * StudArea / Height = 〔1.12〕 W/K `

¢%%` Guides = Alloy * 4 * KeyArea / Height = 〔2.31〕 W/K `

¢%%` Packing = Fill * FreeArea / Height = 〔0.261〕 W/K `

¢%%` Resistance = 1 / (Pads + Studs + Guides + Packing + Bypass) = 〔0.163〕 K/W `

## Extreme reactions around a rigid foot

Independent load envelopes for either thrust direction. Retained clamp is an
assumption after thermal cycling. The support load and horizontal acceleration
are illustrative.

¢` Mass = 25000 kg `

¢` Gravity = 9.81 m/s2 `

¢` LateralRatio = 0.3 `

¢` Lever = 2.3 m `

¢` SideForce = 50 kN `

¢` SideArm = 1.02 m `

¢` Thrust = 100 kN `

¢` Radius = 512 mm `

¢` Clamp = 75 kN `

¢` ThreadArea = 353 mm2 `

¢` PadModulus = 180 GPa `

¢%%` Weight = Mass * Gravity = 〔245〕 kN `

¢%%` Moment = LateralRatio * Weight * Lever + SideForce * SideArm = 〔220〕 kN.m `

¢%%` Swing = 2 * Moment / (Count * Radius) = 〔53.8〕 kN `

¢%%` Least = Clamp + (Weight - Thrust) / Count - Swing = 〔30.3〕 kN `

¢%%` Most = Clamp + (Weight + Thrust) / Count + Swing = 〔150〕 kN `

¢%%` Compression = Most / PadArea = 〔41.3〕 MPa `

¢%%` Shortening = Compression * Height / PadModulus = 〔0.0252〕 mm `

An alternative stud load envelope assigns the entire separating increment to the
stud. This calculation does not predict the actual split of load between pad
and stud.

¢%%` StudStress = (Clamp + max(Clamp - Least, 0 'kN')) / ThreadArea = 〔339〕 MPa `

## Guide reactions

Two guides share translation. Four share a trial torque of 42 kN·m. The 120 mm
dimension is the depth in bending.

¢` Torque = 42 kN.m `

¢` KeyRadius = 414 mm `

¢` Arm = 130 mm `

¢%%` Load = (Weight * LateralRatio + SideForce) / 2 + Torque / (4 * KeyRadius) =
〔87.1〕 kN `

¢%%` Inside = Depth - 2 * Wall = 〔96〕 mm `

¢%%` Inertia = (Width * Depth^3 - (Width - 2 * Wall) * Inside^3) / 12 = 〔599〕 cm4 `

¢%%` Bending = Load * Arm * Depth / (2 * Inertia) = 〔114〕 MPa `

¢%%` Shear = Load / (2 * Wall * Inside) = 〔37.8〕 MPa `

## Free movement and clamp sensitivity

The 96-fin Python result sets the temperature of the foot. Assume uniform mean
temperature for the ceramic and metal pair. The stud alone and the trial spring
stack give two magnitudes of preload change.

¢` Hot = 537 °C `

¢` Foot = 120.02716600585 °C `

¢` Ambient = 20 °C `

¢` HotExpansion = 1.8e-05 K-1 `

¢` ColdExpansion = 1.7e-05 K-1 `

¢` Difference = 4.1e-06 K-1 `

¢` StudLength = 178 mm `

¢` StudModulus = 180 GPa `

¢` Spring = 50 kN/mm `

¢%%` HotGrowth = Radius * HotExpansion * (Hot - Ambient) = 〔4.76〕 mm `

¢%%` Slip = HotGrowth - Radius * ColdExpansion * (Foot - Ambient) = 〔3.89〕 mm `

¢%%` Mismatch = Height * Difference * ((Hot + Foot) / 2 - Ambient) = 〔0.139〕 mm `

¢%%` Stiffness = StudModulus * ThreadArea / StudLength = 〔357〕 kN/mm `

¢%%` RigidChange = Mismatch * Stiffness = 〔49.7〕 kN `

¢%%` SpringChange = Mismatch / (1 / Stiffness + 1 / Spring) = 〔6.1〕 kN `

Cover bending, higher loads and alternative guide sharing are tabulated by
support.py. Local contact, creep, spring life, slip and the actual support
stiffness remain unresolved.

See modular-pump/README.md for sources, assumptions and checks. Run design.py to
update linked inputs and Python results.
