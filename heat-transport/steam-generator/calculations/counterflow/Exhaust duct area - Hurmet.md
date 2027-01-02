---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-29
---------------

# Natural circulation with larger exhaust ducts

¢` format = "h3" `

[Study, sensitivity cases and model assumptions][1]

The external Python solver balances three salt circuits and six representative
air streams. These equations check the resulting total heat transfer and
pressure drop for the middle exhaust duct. Recalculate the coupled solution
after changing geometry or boundary conditions.

## Common conditions

¢` Hot = 890 K `

¢` Outside = 298.15 K `

¢` Length = 22.85 m `

¢` Local = 2.5 `

¢` Darcy = 0.02 `

¢` Pressure = 101.325 kPa `

¢` GasConstant = 287.05 J/kg/K `

¢` BaseWidth = 2.02 m `

¢` BaseHeight = 1.12 m `

## Original area

¢` OldRatio = 1 `

¢%%` OldWidth = BaseWidth * sqrt(OldRatio) = 〔2.02〕 m `

¢%%` OldHeight = BaseHeight * sqrt(OldRatio) = 〔1.12〕 m `

¢%%` OldArea = OldWidth * OldHeight = 〔2.26〕 m2 `

¢%%` OldHydraulic = 2 * OldArea / (OldWidth + OldHeight) = 〔1.44〕 m `

¢` OldMiddle = 10.3883342806612 kg/s `

¢` OldMix = 859.440827719993 K `

¢%%` OldDensity = Pressure / (GasConstant * OldMix) = 〔0.411〕 kg/m3 `

¢%%` OldVelocity = OldMiddle / (OldDensity * OldArea) = 〔11.2〕 m/s `

¢%%` OldLoss = (Local + Darcy * Length / OldHydraulic) * OldDensity *
OldVelocity^2 / 2 = 〔72.3〕 Pa `

Plant totals for six generators with the fans, pumps and steam duty off

¢` OldSalt = 641.534495774559 kg/s `

¢` OldReturn = 861.364948678241 K `

¢` OldSpecific = 1000.03876283044 J/kg/K `

¢%%` OldDuty = OldSalt * OldSpecific * (Hot - OldReturn) = 〔18.4〕 MW `

¢` OldAir = 31.1669554910235 kg/s `

¢` OldOutlet = 859.427463737653 K `

¢` OldAirCp = 1050.17778693375 J/kg/K `

¢%%` OldAirDuty = OldAir * OldAirCp * (OldOutlet - Outside) = 〔18.4〕 MW `

## Double area at the same aspect ratio

¢` NewRatio = 2 `

¢%%` NewWidth = BaseWidth * sqrt(NewRatio) = 〔2.86〕 m `

¢%%` NewHeight = BaseHeight * sqrt(NewRatio) = 〔1.58〕 m `

¢%%` NewArea = NewWidth * NewHeight = 〔4.52〕 m2 `

¢%%` NewHydraulic = 2 * NewArea / (NewWidth + NewHeight) = 〔2.04〕 m `

¢` NewMiddle = 11.7180515555949 kg/s `

¢` NewMix = 856.211370366918 K `

¢%%` NewDensity = Pressure / (GasConstant * NewMix) = 〔0.412〕 kg/m3 `

¢%%` NewVelocity = NewMiddle / (NewDensity * NewArea) = 〔6.28〕 m/s `

¢%%` NewLoss = (Local + Darcy * Length / NewHydraulic) * NewDensity *
NewVelocity^2 / 2 = 〔22.2〕 Pa `

Plant totals for six generators with the fans, pumps and steam duty off

¢` NewSalt = 663.953518022739 kg/s `

¢` NewReturn = 859.001623175901 K `

¢` NewSpecific = 1000.62959420602 J/kg/K `

¢%%` NewDuty = NewSalt * NewSpecific * (Hot - NewReturn) = 〔20.6〕 MW `

¢` NewAir = 35.1541937222877 kg/s `

¢` NewOutlet = 856.199183202061 K `

¢` NewAirCp = 1049.78497959117 J/kg/K `

¢%%` NewAirDuty = NewAir * NewAirCp * (NewOutlet - Outside) = 〔20.6〕 MW `

## Square section at the original route lengths

¢` SquareWidth = 2.13 m `

¢%%` SquareHeight = SquareWidth = 〔2.13〕 m `

¢%%` SquareArea = SquareWidth * SquareHeight = 〔4.54〕 m2 `

¢%%` SquareHydraulic = 2 * SquareArea / (SquareWidth + SquareHeight) = 〔2.13〕 m `

¢` SquareMiddle = 11.7219590976644 kg/s `

¢` SquareMix = 856.21017353569 K `

¢%%` SquareDensity = Pressure / (GasConstant * SquareMix) = 〔0.412〕 kg/m3 `

¢%%` SquareVelocity = SquareMiddle / (SquareDensity * SquareArea) = 〔6.27〕 m/s `

¢%%` SquareLoss = (Local + Darcy * Length / SquareHydraulic) * SquareDensity *
SquareVelocity^2 / 2 = 〔22〕 Pa `

Plant totals for six generators with the fans, pumps and steam duty off

¢` SquareSalt = 664.019234732549 kg/s `

¢` SquareReturn = 858.994483886582 K `

¢` SquareSpecific = 1000.63137902835 J/kg/K `

¢%%` SquareDuty = SquareSalt * SquareSpecific * (Hot - SquareReturn) = 〔20.6〕 MW `

¢` SquareAir = 35.1659160580214 kg/s `

¢` SquareOutlet = 856.197947448019 K `

¢` SquareAirCp = 1049.78482952105 J/kg/K `

¢%%` SquareAirDuty = SquareAir * SquareAirCp * (SquareOutlet - Outside) = 〔20.6〕 MW `

## Doubled rectangle compared with original across six generators

¢%%` Gain = NewDuty - OldDuty = 〔2.22〕 MW `

¢%%` Fraction = Gain / OldDuty = 〔0.121〕 `

¢%%` FlowGain = NewAir - OldAir = 〔3.99〕 kg/s `

¢%%` SaltGain = NewSalt - OldSalt = 〔22.4〕 kg/s `

¢%%` PressureSaved = OldLoss - NewLoss = 〔50.1〕 Pa `

[1]: ../outputs/counterflow/counterflow-duct-area/index.html
