---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Normal coolant pressure profile

¢` format = "h3" `

D-091 · Six modular generators, three pumps and 18,500 kg/s. Each pump serves
two equally loaded generators. Station pressures are gauge. The pump rise is a
differential including the head needed to lift the salt between the ports.

The crossover centerline represents the gas reference until the liquid level is
defined. All elevations are above the reactor building floor. Python supplies
the losses and thermal profile from the modular pump study. Rebuild for changes
in flow or geometry.

## Reference and thermal head

¢` TopPressure = 1 bar `

¢` TopZ = 16.896 m `

¢` BottomZ = 1.155 m `

¢` HeatingZ = 3.53 m `

¢` CoolingZ = 10.3411025630471 m `

¢` SGInZ = 5 m `

¢` SGOutZ = 5 m `

¢` SuctionZ = 4.97 m `

¢` DischargeZ = 5.87 m `

¢` ReactorInZ = 4.51 m `

¢` ReactorOutZ = 6.28 m `

¢` ColdDensity = 1656.245 kg/m3 `

¢` HotDensity = 1611.165 kg/m3 `

¢` Gravity = 9.80665 m/s2 `

¢` VolumeRate = 3.72328168034721 m3/s `

¢` PumpEfficiency = 0.8 `

¢` MotorEfficiency = 0.96 `

¢` ColdCorrection = 4.79703853324122 m `

ColdCorrection is the temperature-weighted height correction for the descending
generator leg. Both lower salt ports have the same elevation. Buoyancy is
already included in each imported pump rise.

¢%%` ColdGradient = ColdDensity * Gravity = 〔16.2〕 kPa/m `

¢%%` HotGradient = HotDensity * Gravity = 〔15.8〕 kPa/m `

¢%%` Descent = ColdGradient * (TopZ - SGOutZ) - (ColdGradient - HotGradient) *
ColdCorrection = 〔191〕 kPa `

¢%%` Climb = Descent - (ColdGradient - HotGradient) * (CoolingZ - SGInZ) = 〔189〕 kPa `

¢%%` Buoyancy = (ColdGradient - HotGradient) * (CoolingZ - HeatingZ) = 〔3.01〕 kPa `

¢%%` PortLift = ColdGradient * (DischargeZ - SuctionZ) = 〔14.6〕 kPa `

¢` ColdSG = 57.0461883088254 kPa `

¢` HotSG = 57.4957692113306 kPa `

¢` CoreLoss = 62.816926969712 kPa `

¢` Nozzles = 9.30037960682216 kPa `

¢%%` SGOut = TopPressure + Descent - ColdSG = 〔2.34〕 bar `

The paths start at the shared pressure datum, pass through the cold leg, pump
and reactor, then return through the hot leg. Half the combined vessel nozzle
loss is assigned to each side. The cold descent to the bottom includes no extra
downcomer allowance.

## P-101 · Circuit A

¢` SuctionLossA = 11.0847121341087 kPa `

¢` ReturnLossA = 4.39694895183581 kPa `

¢` HotLossA = 15.5335612848841 kPa `

¢` RiseA = 214.663408486857 kPa `

¢%%` SuctionA = SGOut + ColdGradient * (SGOutZ - SuctionZ) - SuctionLossA =
〔2.23〕 bar `

¢%%` DischargeA = SuctionA + RiseA - PortLift = 〔4.23〕 bar `

¢%%` ReactorInA = DischargeA + ColdGradient * (DischargeZ - ReactorInZ) -
ReturnLossA = 〔4.41〕 bar `

¢%%` BottomA = ReactorInA + ColdGradient * (ReactorInZ - BottomZ) - Nozzles / 2
= 〔4.91〕 bar `

¢%%` ReactorOutA = BottomA - ColdGradient * (HeatingZ - BottomZ) - HotGradient *
(ReactorOutZ - HeatingZ) - CoreLoss - Nozzles / 2 = 〔3.42〕 bar `

¢%%` SGInA = ReactorOutA + HotGradient * (ReactorOutZ - SGInZ) - HotLossA =
〔3.46〕 bar `

¢%%` ReturnTopA = SGInA - Climb - HotSG = 〔1〕 bar `

¢%%` HeadA = RiseA / ColdGradient = 〔13.2〕 m `

¢%%` ShaftA = RiseA * VolumeRate / PumpEfficiency = 〔999〕 kW `

¢%%` InputA = ShaftA / MotorEfficiency = 〔1,041〕 kW `

## P-102 · Circuit B

¢` SuctionLossB = 11.0301032955762 kPa `

¢` ReturnLossB = 3.89074177187228 kPa `

¢` HotLossB = 15.1815978712419 kPa `

¢` RiseB = 213.750629054719 kPa `

¢%%` SuctionB = SGOut + ColdGradient * (SGOutZ - SuctionZ) - SuctionLossB =
〔2.24〕 bar `

¢%%` DischargeB = SuctionB + RiseB - PortLift = 〔4.23〕 bar `

¢%%` ReactorInB = DischargeB + ColdGradient * (DischargeZ - ReactorInZ) -
ReturnLossB = 〔4.41〕 bar `

¢%%` BottomB = ReactorInB + ColdGradient * (ReactorInZ - BottomZ) - Nozzles / 2
= 〔4.91〕 bar `

¢%%` ReactorOutB = BottomB - ColdGradient * (HeatingZ - BottomZ) - HotGradient *
(ReactorOutZ - HeatingZ) - CoreLoss - Nozzles / 2 = 〔3.41〕 bar `

¢%%` SGInB = ReactorOutB + HotGradient * (ReactorOutZ - SGInZ) - HotLossB =
〔3.46〕 bar `

¢%%` ReturnTopB = SGInB - Climb - HotSG = 〔1〕 bar `

¢%%` HeadB = RiseB / ColdGradient = 〔13.2〕 m `

¢%%` ShaftB = RiseB * VolumeRate / PumpEfficiency = 〔995〕 kW `

¢%%` InputB = ShaftB / MotorEfficiency = 〔1,036〕 kW `

## P-103 · Circuit C

¢` SuctionLossC = 11.1919328257912 kPa `

¢` ReturnLossC = 4.20356309881292 kPa `

¢` HotLossC = 15.6305568696287 kPa `

¢` RiseC = 214.674238910261 kPa `

¢%%` SuctionC = SGOut + ColdGradient * (SGOutZ - SuctionZ) - SuctionLossC =
〔2.23〕 bar `

¢%%` DischargeC = SuctionC + RiseC - PortLift = 〔4.23〕 bar `

¢%%` ReactorInC = DischargeC + ColdGradient * (DischargeZ - ReactorInZ) -
ReturnLossC = 〔4.41〕 bar `

¢%%` BottomC = ReactorInC + ColdGradient * (ReactorInZ - BottomZ) - Nozzles / 2
= 〔4.91〕 bar `

¢%%` ReactorOutC = BottomC - ColdGradient * (HeatingZ - BottomZ) - HotGradient *
(ReactorOutZ - HeatingZ) - CoreLoss - Nozzles / 2 = 〔3.42〕 bar `

¢%%` SGInC = ReactorOutC + HotGradient * (ReactorOutZ - SGInZ) - HotLossC =
〔3.46〕 bar `

¢%%` ReturnTopC = SGInC - Climb - HotSG = 〔1〕 bar `

¢%%` HeadC = RiseC / ColdGradient = 〔13.2〕 m `

¢%%` ShaftC = RiseC * VolumeRate / PumpEfficiency = 〔999〕 kW `

¢%%` InputC = ShaftC / MotorEfficiency = 〔1,041〕 kW `

## Three pumps in service

¢%%` MeanRise = (RiseA + RiseB + RiseC) / 3 = 〔214〕 kPa `

¢%%` MeanBottom = (BottomA + BottomB + BottomC) / 3 = 〔4.91〕 bar `

¢%%` TotalShaft = ShaftA + ShaftB + ShaftC = 〔2.99〕 MW `

¢%%` TotalInput = InputA + InputB + InputC = 〔3.12〕 MW `

## Fitting sensitivity

The half and double cases scale the local generator and 1 m branch coefficients
only. The imported loss allocations change together. These comparisons use the
mean circuit at fixed flow.

¢` ColdSGHalf = 43.5637190740687 kPa `

¢` SuctionLossHalf = 7.6127118297909 kPa `

¢` RiseHalf = 180.017189051668 kPa `

¢%%` SuctionHalf = TopPressure + Descent - ColdSGHalf + ColdGradient * (SGOutZ -
SuctionZ) - SuctionLossHalf = 〔2.4〕 bar `

¢%%` DischargeHalf = SuctionHalf + RiseHalf - PortLift = 〔4.06〕 bar `

¢%%` InputHalf = 3 * RiseHalf * VolumeRate / (PumpEfficiency * MotorEfficiency)
= 〔2.62〕 MW `

¢` ColdSGDouble = 84.011126778339 kPa `

¢` SuctionLossDouble = 18.0813245958944 kPa `

¢` RiseDouble = 283.053898348501 kPa `

¢%%` SuctionDouble = TopPressure + Descent - ColdSGDouble + ColdGradient *
(SGOutZ - SuctionZ) - SuctionLossDouble = 〔1.89〕 bar `

¢%%` DischargeDouble = SuctionDouble + RiseDouble - PortLift = 〔4.58〕 bar `

¢%%` InputDouble = 3 * RiseDouble * VolumeRate / (PumpEfficiency *
MotorEfficiency) = 〔4.12〕 MW `

## Interpretation

Each return to the crossover should reproduce the pressure reference. The small
spread at the common bottom plenum measures the inconsistency of imposed equal
flows. Use its mean for the drawing. Changing the gas reference shifts gauge
pressures equally without changing pump power.

Velocity-head changes, gas space levels, detailed flow sharing, suction margin
and transients remain open. TK-401 is isolated in this calculation. Pressure
ratings, protection settings and motor selection are separate decisions. See
coolant-pressure-check.md for allocations, sources and verification.
