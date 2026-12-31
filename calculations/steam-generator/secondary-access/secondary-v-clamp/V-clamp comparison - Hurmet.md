---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# V-clamp comparison for one full manifold

¢` format = "h3" `

This is a cold layout estimate. The candidate does not fit D-095. Use the report
for the limits of the calculation. The 305 × 2,214 mm clear opening has a trial
seal centerline 10 mm outside it. Angle is measured from the joint plane on
each face.

¢` Pressure = 30 'MPa' `

¢` Width = 325 mm `

¢` Length = 2234 mm `

¢` Angle = 5 `

¢` Friction = 0.10 `

¢` Scatter = 0.10 `

¢` Seat = 364.2638173127 N/mm `

¢` Coverage = 0.95 `

¢` Clearance = 10 mm `

¢` Hole = 40 mm `

¢` Area = 817 mm2 `

## Long edge loads

Angle is in degrees. Ratio is the inward force per row divided by the joint
closing force during sliding. Two equal bolt rows act on a symmetrical wedge.

¢%%` Taper = tan(Angle * π / 180) = 〔0.0875〕 `

¢%%` Ratio = (Taper + Friction) / (1 - Friction * Taper) = 〔0.189〕 `

¢%%` Opening = Pressure * Width * Length = 〔21.8〕 MN `

¢%%` Edge = Pressure * Width / 2 + Seat = 〔5,239〕 N/mm `

¢%%` Upper = Edge * (1 + Scatter) / (1 - Scatter) = 〔6,404〕 N/mm `

¢%%` Pull = Edge * Ratio / (1 - Scatter) = 〔1,101〕 N/mm `

¢%%` JawLine = Upper / Coverage = 〔6,741〕 N/mm `

## Trial sections

The web expression combines axial stress and bending at a rectangular net
section. Jaw bending and peak transverse shear are screened separately. The
short ends use the same trial loading per length to reserve space for end
clamps. This is not an end plate calculation.

### Water

¢` WaterLimit = 120 'MPa' `

¢` WaterLand = 60 mm `

¢` WaterPairs = 16 `

¢%%` WaterPitch = Length / WaterPairs = 〔140〕 mm `

¢%%` WaterTotal = 4 * (WaterPairs + 3) = 〔76〕 `

¢%%` WaterBolt = Pull * WaterPitch = 〔154〕 kN `

¢%%` WaterPeak = (1 + Scatter) * Pull * WaterPitch / Area = 〔207〕 MPa `

¢%%` WaterArm = Clearance + WaterLand / 2 = 〔40〕 mm `

¢%%` WaterBearing = JawLine / WaterLand = 〔112〕 MPa `

¢%%` WaterBend = sqrt(6 * JawLine * WaterArm / WaterLimit) = 〔116〕 mm `

¢%%` WaterShear = 1.5 * sqrt(3) * JawLine / WaterLimit = 〔146〕 mm `

¢%%` WaterWebScale = Upper / ((Coverage - Hole / WaterPitch) * WaterLimit) =
〔80.4〕 mm `

¢%%` WaterWeb = 2 * WaterWebScale + sqrt(4 * WaterWebScale^2 + 6 *
WaterWebScale * WaterArm) = 〔373〕 mm `

¢%%` WaterEndWebScale = Upper / ((Coverage - Hole / (Width / 3)) * WaterLimit) =
〔91.9〕 mm `

¢%%` WaterEndWeb = 2 * WaterEndWebScale + sqrt(4 * WaterEndWebScale^2 + 6 *
WaterEndWebScale * WaterArm) = 〔420〕 mm `

### Steam

¢` SteamLimit = 80 'MPa' `

¢` SteamLand = 90 mm `

¢` SteamPairs = 18 `

¢%%` SteamPitch = Length / SteamPairs = 〔124〕 mm `

¢%%` SteamTotal = 4 * (SteamPairs + 3) = 〔84〕 `

¢%%` SteamBolt = Pull * SteamPitch = 〔137〕 kN `

¢%%` SteamPeak = (1 + Scatter) * Pull * SteamPitch / Area = 〔184〕 MPa `

¢%%` SteamArm = Clearance + SteamLand / 2 = 〔55〕 mm `

¢%%` SteamBearing = JawLine / SteamLand = 〔74.9〕 MPa `

¢%%` SteamBend = sqrt(6 * JawLine * SteamArm / SteamLimit) = 〔167〕 mm `

¢%%` SteamShear = 1.5 * sqrt(3) * JawLine / SteamLimit = 〔219〕 mm `

¢%%` SteamWebScale = Upper / ((Coverage - Hole / SteamPitch) * SteamLimit) =
〔128〕 mm `

¢%%` SteamWeb = 2 * SteamWebScale + sqrt(4 * SteamWebScale^2 + 6 *
SteamWebScale * SteamArm) = 〔582〕 mm `

¢%%` SteamEndWebScale = Upper / ((Coverage - Hole / (Width / 3)) * SteamLimit) =
〔138〕 mm `

¢%%` SteamEndWeb = 2 * SteamEndWebScale + sqrt(4 * SteamEndWebScale^2 + 6 *
SteamEndWebScale * SteamArm) = 〔624〕 mm `
