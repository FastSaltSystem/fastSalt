---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-29
---------------

# Steam generator enclosure insulation

¢` format = "h3" `

Preliminary steady heat loss through the stepped removable jacket. Use the
current hot salt inlet temperature over every panel as a bounding hot-face
assumption for normal operation. The [companion check][1] compares this
worksheet with a temperature-dependent estimate.

## Dry panel and room

The 890 K inlet comes from the counterflow sizing study. Keep the earlier
coolant pipe study's 40 °C room, 60 °C surface target, convection and
emissivity. Treat the room as large surroundings at air temperature. This
target is a comparison criterion. Adjacent warm surfaces can reduce radiative
cooling.

¢` Hot = 890 K `

¢` Room = 313.15 K `

¢` Target = 333.15 K `

¢` Thickness = 400 mm `

¢` Alternate = 450 mm `

¢` Film = 4 W/m2/K `

¢` Emissivity = 0.20 `

¢` Sigma = 0.00000005670374419 W/m2/K4 `

Use a dry effective conductivity of 0.080 W/(m K). The [ProRox SL 980
catalogue][2] gives 0.077 W/(m K) at 350 °C and 0.086 at 400 °C. The Python
comparison integrates the tabulated values as a proxy for local conductivity.
The effective value at the target is 0.0793 W/(m K). Confirm the actual product
and installed properties.

¢` Conductivity = 0.080 W/m/K `

## Flat panel balance

Equate conduction to convection plus radiation. Use absolute temperatures in the
fourth powers. The calculation omits panel edges, latches, supports, leakage,
wetting and internal films.

¢` function Skin(t, hot, room, k, h, e, sigma)
  if t <= 0 'm' or k <= 0 'W/m/K' throw "Positive thickness and conductivity required"
  if h <= 0 'W/m2/K' or e < 0 or e > 1 throw "Check film coefficient and emissivity"
  if hot <= room throw "Hot face must be above room temperature"
  low = room
  high = hot
  for i in 1:48
    mid = (low + high) / 2
    inside = k * (hot - mid) / t
    outside = h * (mid - room) + e * sigma * (mid^4 - room^4)
    if inside > outside
      low = mid
    else
      high = mid
    end
  end
  return (low + high) / 2
end `

¢%%` AtLimit = Film * (Target - Room) + Emissivity * Sigma * (Target^4 - Room^4)
= 〔111〕 W/m2 `

¢%%` Minimum = Conductivity * (Hot - Target) / AtLimit = 〔403〕 mm `

¢%%` SurfaceC = Skin(Thickness, Hot, Room, Conductivity, Film, Emissivity,
Sigma) = 〔60.1〕 °C `

¢%%` Flux = Conductivity * (Hot - SurfaceC) / Thickness = 〔111〕 W/m2 `

## Sensitivity

Change one input at a time. The alternate panel uses the same dry conductivity.
The other two results give thickness at the surface target.

¢%%` ThickerC = Skin(Alternate, Hot, Room, Conductivity, Film, Emissivity,
Sigma) = 〔58〕 °C `

¢` HighConductivity = 0.100 W/m/K `

¢%%` HigherK = HighConductivity * (Hot - Target) / AtLimit = 〔503〕 mm `

¢` WeakFilm = 3 W/m2/K `

¢%%` LowerFilm = Conductivity * (Hot - Target) / (AtLimit - (Film - WeakFilm) *
(Target - Room)) = 〔491〕 mm `

## Installed area and gallery load

Use the fixed exterior dimensions in the [enclosure builder][3]. Count two
sides, two shoulders, both ends and the extra sides and lid around the water
and steam forks. Subtract four pipe openings and the gas slot. Exclude deck,
exhaust hood, ducts and pipe jackets. Editing thickness alone holds the
envelope area fixed.

¢` Length = 22.34 m `

¢` Wide = 5.20 m `

¢` Narrow = 2.48 m `

¢` LowHeight = 3.83 m `

¢` HighHeight = 11.37 m `

¢` ForkLength = 2.84 m `

¢` ForkHeight = 2.67 m `

¢` ForkWidth = 3.40 m `

¢` Units = 6 `

¢%%` Sides = 2 * Length * (LowHeight + HighHeight) = 〔679〕 m2 `

¢%%` Ledges = Length * (Wide - Narrow) = 〔60.8〕 m2 `

¢%%` Ends = 2 * (Wide * LowHeight + Narrow * HighHeight) = 〔96.2〕 m2 `

¢%%` Extension = ForkLength * (2 * ForkHeight + ForkWidth) = 〔24.8〕 m2 `

¢` HotRadius = 965 mm `

¢` ColdRadius = 915 mm `

¢` SteamRadius = 690 mm `

¢` WaterRadius = 450 mm `

¢` SlotWidth = 144 mm `

¢` SlotHeight = 235 mm `

¢%%` Ports = pi * (HotRadius^2 + ColdRadius^2 + SteamRadius^2 + WaterRadius^2) +
SlotWidth * SlotHeight = 〔7.72〕 m2 `

¢%%` Area = Sides + Ledges + Ends + Extension - Ports = 〔853〕 m2 `

¢%%` UnitHeat = Area * Flux = 〔95〕 kW `

¢%%` GalleryHeat = Units * UnitHeat = 〔570〕 kW `

## One removable lower panel

Use a nominal 145 kg/m³ for a handling estimate. The two metal skins, frame and
fasteners add weight.

¢` Density = 145 kg/m3 `

¢` PanelLength = 2.234 m `

¢` PanelHeight = 1.76 m `

¢%%` PanelMass = PanelLength * PanelHeight * Thickness * Density = 〔228〕 kg `

[1]: ../outputs/counterflow/enclosure-insulation/index.html

[2]: https://cdn1.npcdn.net/userfiles/19090/attachment/946935/20160511%5Faf470fec52f39d5c5320b4fe73d61e1f/product%5Fcatalogue%5Fsa.pdf#page=12

[3]: https://github.com/FastSaltSystem/fastSaltModels/blob/145d7ba/scripts/build%5Fsg%5Fwool%5Fpanels.py
