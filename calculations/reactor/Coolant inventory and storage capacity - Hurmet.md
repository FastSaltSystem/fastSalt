---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2027-01-01
---------------

# Coolant salt inventory and TK-401

¢` format = "h3" `

D-092 tee geometry with the D-102 tank. See the installed salt study for the
D-096 cover and elbow inventory.

Three circuits serve two 50-section, 10 m counterflow generators apiece. This
worksheet counts the full cold fill once, then compares its volume at two
temperatures with available storage. Water, steam, fuel, absorber, gas spaces
and pipe insulation are excluded.

### Reactor coolant spaces

Bottom plenum and hot plenum are gross fluid envelopes, without deductions for
supports, links and service hardware. The downcomer excludes the 40 mm
separator thickness and starts above the bottom plenum, avoiding overlap. These
are conservative geometric allowances, not exact net cavities.

Use 24,576 × 14 mm reactor channels, giving **3.78318 m²**, consistently with
the checked core pressure-loss calculation. Extend the area through the current
3.4 m core and 0.30/0.25 m reflectors. The report's tabulated 3.86 m² differs
by about 2%; the active estimate uses count and bore. Do not count the fuel
volume as coolant. The coarse Blender hole pattern is illustrative and is not
used as the engineering tube count.

¢` Legs = 3 `

¢` LowerRadius = 3.2 m `

¢` ReflectorRadius = 2.2 m `

¢` HotRadius = 3.83163966835 m `

¢` BottomHeight = 0.75 m `

¢` DownHeight = 3.91 m `

¢` HotHeight = 1.6 m `

¢` CoreHeight = 3.4 m `

¢` LowerReflector = 0.3 m `

¢` UpperReflector = 0.25 m `

¢` CoreFlowArea = 3.78318127168 m2 `

¢%%` BottomVolume = pi * LowerRadius^2 * BottomHeight = 〔24.1〕 m3 `

¢%%` DownVolume = pi * (LowerRadius^2 - ReflectorRadius^2) * DownHeight = 〔66.3〕 m3 `

¢%%` HotVolume = pi * HotRadius^2 * HotHeight = 〔73.8〕 m3 `

¢%%` ChannelVolume = CoreFlowArea * (CoreHeight + LowerReflector +
UpperReflector) = 〔14.9〕 m3 `

¢%%` ReactorVolume = BottomVolume + DownVolume + HotVolume + ChannelVolume =
〔179〕 m3 `

### Steam generators

Each module has five sections of 144 salt legs. Leg volume integrates 18
profiles with 3 m additional straight length and end penetrations. The active
chamber length excludes solid ends and assembly gaps. Two stepped headers span
23.30 m each with four 400 mm tapered sections apiece.

Use the flooded support study convention. Count crossover bores to the plug
noses and the full transverse passage. Lower drops end at the header bore and
include a 500 mm horizontal allowance. Overlap at the tees and chambers is
retained. Hydraulic lengths for friction exclude blind pockets.

¢` UnitsPerLoop = 2 `

¢` ModuleCount = 10 `

¢` LegsPerModule = 720 `

¢` LegVolume = 0.00605489725461 m3 `

¢` ActiveSpan = 2.214 m `

¢` UpperRadius = 0.181 m `

¢` LowerChamberRadius = 0.179 m `

¢` BridgesPerModule = 3 `

¢` CrossBore = 0.2 m `

¢` CrossSpan = 0.5398 m `

¢` CrossRise = 0.426 m `

¢` PlugReach = 0.104 m `

¢` HeaderPair = 22.5065661199 m3 `

¢` MeanHeaderBore = 0.76 m `

¢` DropBore = 0.325 m `

¢` DropRise = 1.863 m `

¢` DropAllowance = 0.5 m `

¢%%` SaltLegs = ModuleCount * LegsPerModule = 〔7,200〕 `

¢%%` SheetLength = ModuleCount * ActiveSpan = 〔22.1〕 m `

¢%%` CrossCount = ModuleCount * BridgesPerModule = 〔30〕 `

¢%%` CrossLength = CrossSpan + 2 * (CrossRise + PlugReach) = 〔1.6〕 m `

¢%%` DropBank = 2 * ModuleCount * pi * DropBore^2 * (DropRise - MeanHeaderBore /
2 + DropAllowance) / 4 = 〔3.29〕 m3 `

¢%%` Generators = Legs * UnitsPerLoop = 〔6〕 `

¢%%` TubeBank = SaltLegs * LegVolume = 〔43.6〕 m3 `

¢%%` Chambers = pi * SheetLength * (UpperRadius^2 + LowerChamberRadius^2) =
〔4.51〕 m3 `

¢%%` Crossovers = CrossCount * pi * CrossBore^2 * CrossLength / 4 = 〔1.51〕 m3 `

¢%%` SGVolumeEach = TubeBank + Chambers + Crossovers + HeaderPair + DropBank =
〔75.4〕 m3 `

¢%%` SGVolume = Generators * SGVolumeEach = 〔452〕 m3 `

### Piping, pumps and services

The modular pump route export counts nine routes per circuit, including both
common collectors and all four ties. Centerline lengths use fluid bores. Tee
overlaps are retained. Vessel nozzles extend from the inner walls to the
modeled line starts, retaining the earlier 1.33 m bore pending transition
details. Use the full collector bore to its cover, inlet neck and a bounding
outlet length from the shortest intersection radius to the discharge face. Omit
rotor and diffuser deductions. The service allowance covers small internal
spaces including the seal throat. Small services carry a combined allowance.

¢` MainBore = 1.425 m `

¢` BranchBore = 1 m `

¢` HotLength = 95.880455 m `

¢` ColdLength = 107.543288 m `

¢` HotTies = 34.416906 m `

¢` ColdTies = 21.654264 m `

¢` NozzleBore = 1.33 m `

¢` EndRadius = 6.24000106647 m `

¢` CollectorID = 2.15 m `

¢` CollectorHeight = 1.616 m `

¢` InletLength = 0.12 m `

¢` OutletReach = 1.18 m `

¢` ServiceVolume = 2 m3 `

¢%%` HotPipeVolume = pi * (MainBore^2 * HotLength + BranchBore^2 * HotTies) / 4
= 〔180〕 m3 `

¢%%` ColdPipeVolume = pi * (MainBore^2 * ColdLength + BranchBore^2 * ColdTies) /
4 = 〔189〕 m3 `

¢%%` HotNozzleVolume = Legs * pi * NozzleBore^2 * (EndRadius - HotRadius) / 4 =
〔10〕 m3 `

¢%%` ColdNozzleVolume = Legs * pi * NozzleBore^2 * (EndRadius - LowerRadius) / 4
= 〔12.7〕 m3 `

¢%%` PipeVolume = HotPipeVolume + ColdPipeVolume + HotNozzleVolume +
ColdNozzleVolume = 〔391〕 m3 `

¢%%` OutletLength = OutletReach - sqrt(CollectorID^2 - MainBore^2) / 2 = 〔0.375〕 m `

¢%%` PumpVolume = Legs * pi * (CollectorID^2 * CollectorHeight + MainBore^2 *
(InletLength + OutletLength)) / 4 = 〔20〕 m3 `

¢%%` LoopVolume = ReactorVolume + SGVolume + PipeVolume + PumpVolume +
ServiceVolume = 〔1,045〕 m3 `

## Fixed charge and expansion

Use 450 °C for cold fill and normal storage. Density follows the counterflow
sizing study in kelvin. Hot and cold piping, plenums and nozzles use their
respective temperatures. Pumps, services and downcomer use cold conditions.
Channels and generator internals use the mean. Metal dimensions are held fixed.
The 890 K case applies the hot density to the entire charge including any salt
already transferred.

¢` FillTemperature = 723.15 K `

¢` StoreTemperature = 723.15 K `

¢` HotTemperature = 890 K `

¢` ColdTemperature = 810 K `

¢` DensityIntercept = 2112.68 'kg/m3' `

¢` DensitySlope = 0.5635 'kg.m-3.K-1' `

¢%%` MeanTemperature = (HotTemperature + ColdTemperature) / 2 = 〔850〕 K `

¢%%` FillDensity = DensityIntercept - DensitySlope * FillTemperature = 〔1,705〕
'kg/m3' `

¢%%` StoreDensity = DensityIntercept - DensitySlope * StoreTemperature = 〔1,705〕
'kg/m3' `

¢%%` HotDensity = DensityIntercept - DensitySlope * HotTemperature = 〔1,611〕
'kg/m3' `

¢%%` ColdDensity = DensityIntercept - DensitySlope * ColdTemperature = 〔1,656〕
'kg/m3' `

¢%%` MeanDensity = DensityIntercept - DensitySlope * MeanTemperature = 〔1,634〕
'kg/m3' `

¢%%` HotGroup = HotVolume + HotPipeVolume + HotNozzleVolume = 〔264〕 m3 `

¢%%` ColdGroup = BottomVolume + DownVolume + ColdPipeVolume + ColdNozzleVolume +
PumpVolume + ServiceVolume = 〔314〕 m3 `

¢%%` MeanGroup = ChannelVolume + SGVolume = 〔467〕 m3 `

¢%%` ChargeMass = LoopVolume * FillDensity = 〔1,781,556〕 kg `

¢%%` NormalLoopMass = HotGroup * HotDensity + ColdGroup * ColdDensity +
MeanGroup * MeanDensity = 〔1,707,998〕 kg `

¢%%` NormalExpansionMass = ChargeMass - NormalLoopMass = 〔73,558〕 kg `

¢%%` NormalExpansionVolume = NormalExpansionMass / StoreDensity = 〔43.1〕 m3 `

¢%%` AllHotExpansionMass = ChargeMass - LoopVolume * HotDensity = 〔98,231〕 kg `

¢%%` AllHotExpansionVolume = AllHotExpansionMass / StoreDensity = 〔57.6〕 m3 `

¢%%` NormalDrainVolume = NormalLoopMass / StoreDensity = 〔1,002〕 m3 `

¢%%` FullDrainStore = ChargeMass / StoreDensity = 〔1,045〕 m3 `

¢%%` FullDrainHot = ChargeMass / HotDensity = 〔1,106〕 m3 `

## Tank capacity

Reserve 20% of internal cylinder volume for freeboard and 5% for a heel. Apply
10% uncertainty once to the all-hot charge. Wall and end deductions are space
allowances. No credit for head volume or salt left in the loop.

¢` TankOD = 12 m `

¢` TankHeight = 16 m `

¢` TankWall = 0.025 m `

¢` TankEndAllowance = 0.1 m `

¢` FreeboardFraction = 0.2 `

¢` HeelFraction = 0.05 `

¢` InventoryMargin = 0.1 `

¢` Jacket = 0.351 m `

¢` OldDiameter = 8.2 m `

¢` OldHeight = 16 m `

¢%%` OutsideDiameter = TankOD + 2 * Jacket = 〔12.7〕 m `

¢%%` TankID = TankOD - 2 * TankWall = 〔11.9〕 m `

¢%%` TankClearHeight = TankHeight - TankEndAllowance = 〔15.9〕 m `

¢%%` TankGrossEnvelope = pi * TankOD^2 * TankHeight / 4 = 〔1,810〕 m3 `

¢%%` TankInternal = pi * TankID^2 * TankClearHeight / 4 = 〔1,783〕 m3 `

¢%%` Freeboard = TankInternal * FreeboardFraction = 〔357〕 m3 `

¢%%` Heel = TankInternal * HeelFraction = 〔89.2〕 m3 `

¢%%` TankWorking = TankInternal * (1 - FreeboardFraction - HeelFraction) =
〔1,337〕 m3 `

¢%%` OldWorking = pi * (OldDiameter - 2 * TankWall)^2 * (OldHeight -
TankEndAllowance) * (1 - FreeboardFraction - HeelFraction) / 4 = 〔622〕 m3 `

¢%%` RequiredWorking = FullDrainHot * (1 + InventoryMargin) = 〔1,216〕 m3 `

¢%%` RequiredInternal = RequiredWorking / (1 - FreeboardFraction - HeelFraction)
= 〔1,622〕 m3 `

¢%%` EquivalentID = sqrt(4 * RequiredInternal / (pi * TankClearHeight)) = 〔11.4〕 m `

¢%%` EquivalentOD = EquivalentID + 2 * TankWall = 〔11.4〕 m `

¢%%` WorkingSurplus = TankWorking - RequiredWorking = 〔121〕 m3 `

The minimum bare diameter assumes the selected height. Confirm net wetted
volumes, actual salt charge and tank internals before fixing dimensions. The
pressure wall and support design remain open.
