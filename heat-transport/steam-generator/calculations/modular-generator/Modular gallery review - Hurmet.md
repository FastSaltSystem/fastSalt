---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Modular gallery review

¢` format = "h3" `

Source fastSaltModels 5bd4b5b with the D-093 insulation revision and
gallery\_check.py. These balances check selected results imported from the
coupled flow, beam and panel solvers. Rerun Python to change the geometry or
boundary conditions.

## Open deck slots per generator

Gross opening before posts and ties. The circulation study lumps entrance losses
into a coefficient of 2.

¢` Length = 23.4 m `

¢` SteamWidth = 0.7702 m `

¢` FeedWidth = 0.7409 m `

¢%%` Opening = Length * (SteamWidth + FeedWidth) = 〔35.4〕 m2 `

## Six generators with pumps and fans off

Air enters at 25 °C. The salt heat capacity below is evaluated at the mean
temperature of the mixed stream.

¢` AirFlow = 35.0987874312 kg/s `

¢` SaltFlow = 677.1267549831 kg/s `

¢` Supply = 890 K `

¢` ReturnTemp = 859.63091168615 K `

¢` Intercept = 1437.88 J/kg/K `

¢` Slope = 0.5 J/kg/K2 `

¢%%` SpecificHeat = Intercept - Slope * (Supply + ReturnTemp) / 2 = 〔1,000〕
J/kg/K `

¢%%` Heat = SaltFlow * SpecificHeat * (Supply - ReturnTemp) = 〔20.6〕 MW `

## Gravity case per generator

Cold flooded mass before girders. The point-load sensitivity assigns 60% to the
center girder and adds 10%. The web is 20 mm thick.

¢` EarlierMass = 1029064.2441733 kg `

¢` Removed = 6112.9794183602 kg `

Retain the previous 400 mm jacket allowance and add the extra end wool with the
same 5% parts allowance.

¢` Ends = 93.7355 m2 `

¢` SideWool = 400 mm `

¢` EndWool = 450 mm `

¢` Density = 145 kg/m3 `

¢%%` Increment = Ends * (EndWool - SideWool) * Density * 1.05 = 〔714〕 kg `

¢%%` Flooded = EarlierMass - Removed + Increment = 〔1,023,665〕 kg `

¢` Shear = 752.14000192111 kN `

¢` Limit = 898.20359281437 kN `

¢%%` Utilization = Shear / Limit = 〔0.837〕 `

## Tube bundle stability

The Python beam model uses seven bands with 1.5 m pitch. It assigns the full wet
upper assembly to the salt tubes in the reference case. Lowest linear gravity
multipliers below one flag instability in the assumed restraint state. Actual
contact and clearance remain unknown.

¢` UpperMass = 1578.2928542865 kg `

¢` Sections = 5 `

¢%%` UpperPerSection = UpperMass / Sections = 〔316〕 kg `

¢` FreeInPlane = 0.899155410542 `

¢` FreeTransverse = 0.248520294677 `

¢` EngagedInPlane = 5.55892465436 `

¢` EngagedTransverse = 7.10086141414 `

¢` SoftInPlane = 1.3758653158 `

¢` SoftTransverse = 0.811336299805 `

Soft contact assumes 1 N/mm per band. The engaged case couples each band to the
central post without a gap.

## Enclosure heat loss per generator

Flat fields only. The Python solver balances conduction, convection and
radiation. Skin temperatures below are solver results. Facings receive no
thermal credit.

¢` HotFace = 890 K `

¢` Room = 313.15 K `

¢` Target = 333.15 K `

¢` Film = 4 W/m2/K `

¢` Emissivity = 0.2 `

¢` RadiationConstant = 5.670374419e-08 W/m2/K4 `

¢%%` TargetFlux = Film * (Target - Room) + Emissivity * RadiationConstant *
(Target^4 - Room^4) = 〔111〕 W/m2 `

¢` Facings = 6 mm `

¢%%` EndPanel = EndWool + Facings = 〔456〕 mm `

¢` Sides = 788.24 m2 `

¢` WoolK = 0.08 W/m/K `

¢%%` MinWool = WoolK * (HotFace - Target) / TargetFlux = 〔403〕 mm `

At a 40 °C room temperature the side skin is 60.12 °C and the end skin is 58.01
°C. A negative margin exceeds the target.

¢` SideSkin = 333.27333240971 K `

¢` EndSkin = 331.15526771028 K `

¢%%` SideMargin = Target - SideSkin = 〔-0.123〕 K `

¢%%` EndMargin = Target - EndSkin = 〔1.99〕 K `

¢%%` FullFlux = WoolK * (HotFace - SideSkin) / SideWool = 〔111〕 W/m2 `

¢%%` EndFlux = WoolK * (HotFace - EndSkin) / EndWool = 〔99.4〕 W/m2 `

¢%%` Installed = Sides * FullFlux + Ends * EndFlux = 〔97.1〕 kW `

## Six removable reactor covers

Minimum vertical depth above the service recesses. Only the specified calcium
silicate counts toward the thermal calculation. The projected disk excludes the
separate exhaust piece. Joints, metal bridges and penetrations require local
checks.

¢` RecessDepth = 514 mm `

¢` Silicate = 500 mm `

¢%%` Remaining = RecessDepth - Silicate = 〔14〕 mm `

¢` DiskArea = 60.545087779248 m2 `

¢` SilicateK = 0.085 W/m/K `

¢%%` MinSilicate = SilicateK * (HotFace - Target) / TargetFlux = 〔428〕 mm `

The cover skin is 57.26 °C. The envelope includes uncredited depth for skins,
clearances and structure.

¢` CoverSkin = 330.40738304968 K `

¢%%` CoverMargin = Target - CoverSkin = 〔2.74〕 K `

¢%%` CoverFlux = SilicateK * (HotFace - CoverSkin) / Silicate = 〔95.1〕 W/m2 `

¢%%` DiskLoss = DiskArea * CoverFlux = 〔5.76〕 kW `

## Five-section shipping comparison

Envelope in the upright attitude, excluding shared headers and site framing.
Retain the previous 5% parts allowance and 8% framing allowance for comparison.

¢` SteelMass = 58737.101640844 kg `

¢` Width = 2.9 m `

¢` Depth = 2.294 m `

¢` Height = 15.19 m `

¢%%` DryMass = SteelMass * 1.05 = 〔61,674〕 kg `

¢%%` FramedMass = DryMass * 1.08 = 〔66,608〕 kg `
