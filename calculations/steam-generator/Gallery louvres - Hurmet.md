---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Natural draft through the fan bypass

¢` format = "h3" `

This preliminary check uses the seven bypass bays in the Blender fan study. All
bypass dampers are assumed open. The stopped fans pass no air. The Python
solver supplies the coupled flow and temperatures for each case.

## Louvre geometry

¢` Width = 16.9572 m `

¢` Height = 2.27 m `

¢` FanBay = 1.526 m `

¢` LowHeight = 1.03 m `

¢` Jamb = 70 mm `

¢` FreeFraction = 0.5 `

¢%%` PriorFree = Width * Height * FreeFraction = 〔19.2〕 m2 `

¢%%` TallFace = (Width - 3 * FanBay - 8 * Jamb) * Height = 〔26.8〕 m2 `

¢%%` LowFace = 3 * (FanBay - 2 * Jamb) * LowHeight = 〔4.28〕 m2 `

¢%%` OpenFree = (TallFace + LowFace) * FreeFraction = 〔15.6〕 m2 `

¢%%` AreaReduction = 100 * (1 - OpenFree / PriorFree) = 〔19.2〕 `

Area reduction is in percent relative to the earlier calculation. It included no
separate allowance for the original mullions.

## Air and heat balances with all pumps and fans stopped

¢` Density = 1.1839251532625 kg/m3 `

¢` LossFactor = 2 `

¢` Outside = 298.15 K `

¢` HotSalt = 890 K `

### Original intake

¢` PriorAir = 26.990323797339 kg/s `

¢` PriorSalt = 429.59122288058 kg/s `

¢` PriorReturn = 854.58177630662 K `

¢` PriorExhaust = 837.24903859582 K `

¢` PriorSaltCp = 1.0017345559233 kJ/kg/K `

¢` PriorAirCp = 1.0475100045689 kJ/kg/K `

¢%%` PriorVelocity = PriorAir / (Density * PriorFree) = 〔1.18〕 m/s `

¢%%` PriorLoss = LossFactor * Density * PriorVelocity^2 / 2 = 〔1.66〕 Pa `

¢%%` PriorSaltDuty = PriorSalt * PriorSaltCp * (HotSalt - PriorReturn) = 〔15.2〕 MW `

¢%%` PriorAirDuty = PriorAir * PriorAirCp * (PriorExhaust - Outside) = 〔15.2〕 MW `

### Seven open bypass bays

¢` OpenAir = 26.95657952127 kg/s `

¢` OpenSalt = 429.40740311796 kg/s `

¢` OpenReturn = 854.6150141799 K `

¢` OpenExhaust = 837.18596812768 K `

¢` OpenSaltCp = 1.001726246455 kJ/kg/K `

¢` OpenAirCp = 1.0475025208647 kJ/kg/K `

¢%%` OpenVelocity = OpenAir / (Density * OpenFree) = 〔1.46〕 m/s `

¢%%` OpenLoss = LossFactor * Density * OpenVelocity^2 / 2 = 〔2.54〕 Pa `

¢%%` OpenSaltDuty = OpenSalt * OpenSaltCp * (HotSalt - OpenReturn) = 〔15.2〕 MW `

¢%%` OpenAirDuty = OpenAir * OpenAirCp * (OpenExhaust - Outside) = 〔15.2〕 MW `

## Change across all six generators

¢%%` ExtraLoss = OpenLoss - PriorLoss = 〔0.875〕 Pa `

¢%%` LostHeat = PriorAirDuty - OpenAirDuty = 〔20.9〕 kW `

## Draft balance for the middle pair, rising salt leg

¢` SharedPassages = 2.0459297366703 Pa `

¢` Friction = 161.35548315213 Pa `

¢` LocalLoss = 79.057929181266 Pa `

¢` Duct = 50.49062868358 Pa `

¢` Flue = 7.3998536010102 Pa `

¢%%` RequiredDraft = OpenLoss + SharedPassages + Friction + LocalLoss + Duct +
Flue = 〔303〕 Pa `

## Fans stopped with salt pumped at 30% of nominal flow

¢` PriorGross = 15.937464984293 MW `

¢` PriorShaft = 110.20696837065 kW `

¢%%` PriorNet = PriorGross - PriorShaft = 〔15.8〕 MW `

¢` OpenGross = 15.91559286753 MW `

¢` OpenShaft = 110.20722915065 kW `

¢%%` OpenNet = OpenGross - OpenShaft = 〔15.8〕 MW `

¢%%` PumpedReduction = PriorNet - OpenNet = 〔21.9〕 kW `
