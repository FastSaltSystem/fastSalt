---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-28
---------------

# Transverse ribs on the tube side

¢` format = "h3" `

This estimate uses the [three-manifold study][1] with four, five and four
columns. Each flat plate spans one chamber. The default 40 mm chamber wall is a
comparison case. The layout still requires re-spacing. No Blender dimensions
have been changed.

## Loads and trial geometry

Use the earlier 30 MPa differential and the same provisional bending stress
limits. The shell-wall centerlines are the support lines. Use one rib across
the full width of each sheet between adjacent rows. Assume full composite
action with the same elastic modulus in the rib and plate.

¢` Pressure = 30 'MPa' `

¢` WaterStress = 120 'MPa' `

¢` SteamStress = 80 'MPa' `

¢` Density = 7850 kg/m3 `

¢` Rows = 365 `

¢` Pitch = 49.2 mm `

¢` Hole = 24.7 mm `

¢` RibWidth = 12 mm `

¢` RibHeight = 50 mm `

¢` Wall = 40 mm `

¢` OuterOpening = 156 mm `

¢` CenterOpening = 198 mm `

¢%%` OuterSpan = OuterOpening + Wall = 〔196〕 mm `

¢%%` CenterSpan = CenterOpening + Wall = 〔238〕 mm `

¢%%` OuterWidth = OuterSpan + Wall = 〔236〕 mm `

¢%%` CenterWidth = CenterSpan + Wall = 〔278〕 mm `

¢%%` Net = Pitch - Hole = 〔24.5〕 mm `

The salt row passes between the water rows in the [original geometry][2].
Measure the distance from the tube-side face. The oval crossing is 31 mm high.
These static gaps exclude welds, tube attachment details, fabrication
tolerances and movement. The split layout has yet to be routed.

¢` SaltAxis = 85 mm `

¢` SaltHeight = 31 mm `

¢%%` EdgeSpace = (Net - RibWidth) / 2 = 〔6.25〕 mm `

¢%%` Overhead = SaltAxis - SaltHeight / 2 - RibHeight = 〔19.5〕 mm `

## Bending of a single repeat

Use the same simply supported strip approximation as the plain sheets. For a
solid rib welded to the 24.5 mm net plate section, calculate the centroid from
the pressure face and [add the two second moments of area][3]. Check both
extreme fibers. A taller rib increases stiffness but also moves the rib tip
farther from the neutral axis.

¢` function Modulus(t, b, w, h)
    a = b * t
    r = w * h
    c = (a * t / 2 + r * (t + h / 2)) / (a + r)
    J = a * (t^2 / 12 + (c - t / 2)^2) + r * (h^2 / 12 + (t + h / 2 - c)^2)
    d = t + h - c
    if c > d
        d = c
    end
    return J / d
end `

Find the base thickness that supplies the same elastic section modulus as the
original perforated strip. Keep the trial rib dimensions fixed. Use positive
inputs with a rib narrower than the metal between holes. A rib alone cannot
retain pressure.

¢` function Ribbed(modulus, plain, b, w, h)
    target = b * plain^2 / 6
    lo = plain / 1000
    hi = 2 * plain
    if modulus(lo, b, w, h) >= target throw "Rib outside comparison range"
    if modulus(hi, b, w, h) < target throw "Increase search range"
    for i in 1:40
        mid = (lo + hi) / 2
        if modulus(mid, b, w, h) < target
            lo = mid
        else
            hi = mid
        end
    end
    return hi
end `

## Base plate thickness

¢%%` PlainOuterWater = OuterSpan * sqrt(3 * Pressure * Pitch / (4 *
WaterStress * Net)) = 〔120〕 mm `

¢%%` RibOuterWater = Ribbed(Modulus, PlainOuterWater, Net, RibWidth, RibHeight)
= 〔102〕 mm `

¢%%` PlainCenterWater = CenterSpan * sqrt(3 * Pressure * Pitch / (4 *
WaterStress * Net)) = 〔146〕 mm `

¢%%` RibCenterWater = Ribbed(Modulus, PlainCenterWater, Net, RibWidth,
RibHeight) = 〔131〕 mm `

¢%%` PlainOuterSteam = OuterSpan * sqrt(3 * Pressure * Pitch / (4 *
SteamStress * Net)) = 〔147〕 mm `

¢%%` RibOuterSteam = Ribbed(Modulus, PlainOuterSteam, Net, RibWidth, RibHeight)
= 〔132〕 mm `

¢%%` PlainCenterSteam = CenterSpan * sqrt(3 * Pressure * Pitch / (4 *
SteamStress * Net)) = 〔179〕 mm `

¢%%` RibCenterSteam = Ribbed(Modulus, PlainCenterSteam, Net, RibWidth,
RibHeight) = 〔166〕 mm `

## Drilled plate and rib mass for one generator

The calculation subtracts the drilled holes and counts two outer sheets and one
center sheet per service. The periodic bending estimate ignores end effects.
Rib mass counts the actual gaps between rows. The seam length assumes a
continuous weld along each side of each rib. Weld metal, end details, shells
and collectors are excluded.

¢%%` Length = Rows * Pitch = 〔18〕 m `

¢%%` HoleArea = Rows * pi * Hole^2 / 4 = 〔0.175〕 m2 `

¢%%` OuterMetal = OuterWidth * Length - 4 * HoleArea = 〔3.54〕 m2 `

¢%%` CenterMetal = CenterWidth * Length - 5 * HoleArea = 〔4.12〕 m2 `

¢%%` PlainMass = Density * (2 * OuterMetal * (PlainOuterWater +
PlainOuterSteam) + CenterMetal * (PlainCenterWater + PlainCenterSteam)) =
〔25,367〕 kg `

¢%%` BaseMass = Density * (2 * OuterMetal * (RibOuterWater + RibOuterSteam) +
CenterMetal * (RibCenterWater + RibCenterSteam)) = 〔22,598〕 kg `

¢%%` RibCount = 6 * (Rows - 1) = 〔2,184〕 `

¢%%` RibLength = 2 * (Rows - 1) * (2 * OuterWidth + CenterWidth) = 〔546〕 m `

¢%%` SeamLength = 2 * RibLength = 〔1,092〕 m `

¢%%` RibMass = Density * RibWidth * RibHeight * RibLength = 〔2,572〕 kg `

¢%%` CombinedMass = BaseMass + RibMass = 〔25,170〕 kg `

¢%%` NetSaving = PlainMass - CombinedMass = 〔197〕 kg `

¢%%` SavedFraction = NetSaving / PlainMass = 〔0.00778〕 `

¢%%` AddedDepth = RibCenterSteam + RibHeight - PlainCenterSteam = 〔37.1〕 mm `

The rib adds to the total section depth. Only the base plate reduction shortens
the drilled hole. This bending comparison omits transverse shear, plate action
between ribs, weld shear transfer, restraint, residual stress, thermal cycling,
fatigue and local hole stresses. The thick sections require a coupled
structural assessment before any reduction in pressure-boundary thickness can
be justified. The calculation assigns no pressure rating.

[1]: Three%20manifolds%20-%20Hurmet.md

[2]: ../../../fastSaltModels/docs/sg-detail.md

[3]: https://engineeringstatics.org/composite-MOI%5Finteractive.html
