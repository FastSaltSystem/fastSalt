---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# Studs and integral strongbacks

¢` format = "h3" `

Layout comparison only. One cover per manifold. Use the accompanying report for
the load path and geometry limits. The pressure projection follows the V-clamp
trial. The end rows have a separate layout allowance.

¢` Pressure = 30 'MPa' `

¢` Width = 325 mm `

¢` Length = 2234 mm `

¢` Inside = 152.5 mm `

¢` Seal = 364.2638173127 N/mm `

¢` Scatter = 0.1 `

¢` Count = 10 `

¢` Thread = 6 mm `

¢` Extra = 10 mm `

¢%%` Opening = Pressure * Width * Length = 〔21.8〕 MN `

¢%%` Pitch = Length / Count = 〔223〕 mm `

¢%%` Line = (Pressure * Width / 2 + Seal) * (1 + Scatter) / (1 - Scatter) =
〔6,404〕 N/mm `

¢%%` High = Line * Pitch = 〔1.43〕 MN `

¢%%` EndLoad = Line * Width / 2 = 〔1.04〕 MN `

All dimensions below are trial inputs. The clearance hole interrupts the full
depth at the stud section. The transverse estimate uses a continuous root strip
on the shell side of the holes. Each long edge gets one quarter of the annulus
in the fully composite case.

## Water

¢` WaterOuter = 196.9 mm `

¢` WaterModulus = 178 'GPa' `

¢` WaterLimit = 120 'MPa' `

¢` WaterDiameter = 100 mm `

¢` WaterBreadth = 240 mm `

¢` WaterDepth = 230 mm `

¢%%` WaterArea = π * (WaterDiameter - 0.9382 * Thread)^2 / 4 = 〔6,995〕 mm2 `

¢%%` WaterStress = High / WaterArea = 〔205〕 MPa `

¢%%` WaterNet = WaterBreadth - WaterDiameter - Extra = 〔130〕 mm `

¢%%` WaterArm = WaterOuter + WaterBreadth / 2 - Width / 2 = 〔154〕 mm `

¢%%` WaterRoot = sqrt(6 * Line * WaterArm / WaterLimit) = 〔222〕 mm `

¢%%` WaterAlong = sqrt(6 * Line * Pitch^2 / (8 * WaterNet * WaterLimit)) = 〔124〕 mm `

¢%%` WaterShear = 1.5 * sqrt(3) * Line * Pitch / (2 * WaterNet * WaterLimit) =
〔119〕 mm `

### Composite bending and shear

¢%%` WaterMetal = π * (WaterOuter^2 - Inside^2) / 4 = 〔12,184〕 mm2 `

¢%%` WaterCenter = (WaterOuter^3 - Inside^3) / (3 * WaterMetal) = 〔112〕 mm `

¢%%` WaterRect = WaterNet * WaterDepth^3 / 12 = 〔131,809,167〕 mm4 `

¢%%` WaterShell = π * (WaterOuter^4 - Inside^4) / 16 - WaterMetal *
WaterCenter^2 = 〔36,596,596〕 mm4 `

¢%%` WaterComposite = WaterRect + WaterShell + (WaterDepth / 2 - WaterCenter)^2
/ (1 / WaterMetal + 1 / (WaterNet * WaterDepth)) = 〔168,493,516〕 mm4 `

¢%%` WaterSlide = Line * Pitch^2 * 2.6 / (8 * (5 / 6) * WaterModulus *
WaterNet * WaterDepth) = 〔0.0234〕 mm `

¢%%` WaterLoose = WaterSlide + 5 * Line * Pitch^4 / (384 * WaterModulus *
WaterRect) = 〔0.0323〕 mm `

¢%%` WaterBuilt = WaterSlide + 5 * Line * Pitch^4 / (384 * WaterModulus *
WaterComposite) = 〔0.0303〕 mm `

## Steam

¢` SteamOuter = 226.2 mm `

¢` SteamModulus = 155 'GPa' `

¢` SteamLimit = 80 'MPa' `

¢` SteamDiameter = 110 mm `

¢` SteamBreadth = 260 mm `

¢` SteamDepth = 310 mm `

¢%%` SteamArea = π * (SteamDiameter - 0.9382 * Thread)^2 / 4 = 〔8,556〕 mm2 `

¢%%` SteamStress = High / SteamArea = 〔167〕 MPa `

¢%%` SteamNet = SteamBreadth - SteamDiameter - Extra = 〔140〕 mm `

¢%%` SteamArm = SteamOuter + SteamBreadth / 2 - Width / 2 = 〔194〕 mm `

¢%%` SteamRoot = sqrt(6 * Line * SteamArm / SteamLimit) = 〔305〕 mm `

¢%%` SteamAlong = sqrt(6 * Line * Pitch^2 / (8 * SteamNet * SteamLimit)) = 〔146〕 mm `

¢%%` SteamShear = 1.5 * sqrt(3) * Line * Pitch / (2 * SteamNet * SteamLimit) =
〔166〕 mm `

### Composite bending and shear

¢%%` SteamMetal = π * (SteamOuter^2 - Inside^2) / 4 = 〔21,921〕 mm2 `

¢%%` SteamCenter = (SteamOuter^3 - Inside^3) / (3 * SteamMetal) = 〔122〕 mm `

¢%%` SteamRect = SteamNet * SteamDepth^3 / 12 = 〔347,561,667〕 mm4 `

¢%%` SteamShell = π * (SteamOuter^4 - Inside^4) / 16 - SteamMetal *
SteamCenter^2 = 〔81,229,345〕 mm4 `

¢%%` SteamComposite = SteamRect + SteamShell + (SteamDepth / 2 - SteamCenter)^2
/ (1 / SteamMetal + 1 / (SteamNet * SteamDepth)) = 〔444,588,448〕 mm4 `

¢%%` SteamSlide = Line * Pitch^2 * 2.6 / (8 * (5 / 6) * SteamModulus *
SteamNet * SteamDepth) = 〔0.0185〕 mm `

¢%%` SteamLoose = SteamSlide + 5 * Line * Pitch^4 / (384 * SteamModulus *
SteamRect) = 〔0.0224〕 mm `

¢%%` SteamBuilt = SteamSlide + 5 * Line * Pitch^4 / (384 * SteamModulus *
SteamComposite) = 〔0.0215〕 mm `
