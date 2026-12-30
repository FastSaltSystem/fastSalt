---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Coolant pump coastdown

¢` format = "h3" `

P-101 through P-103 lose motor torque together at full flow. The D-091 estimate
covers the first 15 seconds with free rotation and fixed buoyancy. It does not
predict time to standstill or sustained natural circulation.

Rotating assembly per pump. The dry inertia comes from the modeled geometry. The
motor is a catalog comparison. Only half the rigidly rotating passage salt
inertia is included.

¢` DryRotor = 59.541143646155 kg.m2 `

¢` MotorRotor = 251 kg.m2 `

¢` PassageSalt = 45.079921468484 kg.m2 `

¢` SaltShare = 0.5 `

¢%%` Combined = DryRotor + MotorRotor + SaltShare * PassageSalt = 〔333〕 kg.m2 `

The solver rounds the inertia to the nearest 5 kg·m². The speed-only check
assumes torque proportional to speed squared.

¢` Rotor = 335 kg.m2 `

¢` Speed = 460 rpm `

¢` ShaftPower = 997.46572153094 kW `

¢%%` RotorEnergy = Rotor * Speed^2 / 2 = 〔389〕 kJ `

¢%%` SimpleHalf = 2 * RotorEnergy / ShaftPower = 〔0.779〕 s `

Moving salt per circuit at the initial flow, averaged over all three circuits.

¢` VolumeRate = 3.7232816803472 m3/s `

¢` LiquidInertance = 122828.25337155 kg/m4 `

¢%%` LiquidEnergy = LiquidInertance * VolumeRate^2 / 2 = 〔851〕 kJ `

Coupled model results imported from coastdown.py. Times refer to mean shaft
speed and total salt flow. Editing inputs in Hurmet does not rerun the
transient.

¢` HalfSpeedTime = 0.89892014080998 s `

¢` HalfFlowTime = 2.4979638104636 s `

¢` QuarterFlowTime = 7.2801064139935 s `

¢` FifthFlowTime = 10.059268071147 s `

¢%%` FlowDelay = HalfFlowTime - HalfSpeedTime = 〔1.6〕 s `

Total mass flow five seconds after the trip.

¢` InitialFlow = 18500 kg/s `

¢` FractionAtFive = 0.32420443704903 `

¢%%` FlowAtFive = InitialFlow * FractionAtFive = 〔5,998〕 kg/s `

The assumed motor inertia and off-design pump curves need confirmation before
safety analysis. The report compares eight changes to the reference case.

See modular-pump/README.md for sources, assumptions and checks. Run design.py to
update linked inputs and Python results.
