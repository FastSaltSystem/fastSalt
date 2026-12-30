---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Coolant pump shaft

¢` format = "h3" `

Reconstructed static comparison of the original solid section and the hollow
Blender shaft. The trial 50 kN transverse force at the discharge datum uses the
scale of the support study. It is independent of the bearing friction inputs.
Actual impeller force and its center are unknown.

¢` ShaftPower = 997.66616606633 kW `

¢` Speed = 460 rpm `

¢` Outside = 250 mm `

¢` Bore = 150 mm `

¢` Overhang = 1.2 m `

¢` Span = 0.6 m `

¢` SideForce = 50 kN `

¢` Modulus = 175 GPa `

¢%%` Torque = ShaftPower / Speed = 〔20.7〕 kN.m `

¢%%` Moment = SideForce * Overhang = 〔60〕 kN.m `

¢%%` SolidInertia = pi * Outside^4 / 64 = 〔19,175〕 cm4 `

¢%%` Inertia = pi * (Outside^4 - Bore^4) / 64 = 〔16,690〕 cm4 `

¢%%` StiffnessRatio = Inertia / SolidInertia = 〔0.87〕 `

¢%%` MassRatio = 1 - (Bore / Outside)^2 = 〔0.64〕 `

## Static bending at the lower bearing

The fixed cantilever ignores rotation at the lower bearing. The two-support
model allows rotation and holds both bearing centers laterally fixed. The upper
reaction opposes the lower reaction. Values below give magnitudes.

¢%%` UpperForce = Moment / Span = 〔100〕 kN `

¢%%` LowerForce = SideForce + UpperForce = 〔150〕 kN `

¢%%` FixedTip = SideForce * Overhang^3 / (3 * Modulus * Inertia) = 〔0.986〕 mm `

¢%%` HollowTip = FixedTip * (1 + Span / Overhang) = 〔1.48〕 mm `

¢%%` SolidTip = HollowTip * StiffnessRatio = 〔1.29〕 mm `

¢%%` Bending = Moment * Outside / (2 * Inertia) = 〔44.9〕 MPa `

¢%%` Torsion = Torque * Outside / (4 * Inertia) = 〔7.76〕 MPa `

¢%%` Equivalent = sqrt(Bending^2 + 3 * Torsion^2) = 〔46.9〕 MPa `

Uniform beam with an assumed elastic modulus. No axial load, bearing compliance,
stress concentrations, thermal bow, fatigue or critical-speed assessment. The
calculated tip motion is at the load point, not the seal.

See modular-pump/README.md for sources, assumptions and checks. Run design.py to
update linked inputs and Python results.
