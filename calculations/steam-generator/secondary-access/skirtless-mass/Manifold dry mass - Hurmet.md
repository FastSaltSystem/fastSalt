---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-31
---------------

# Dry mass of water and steam manifolds

¢` format = "h3" `

[Decision and comparison][1]. Each case serves 630 U-tubes. All volumes below
are for five sections. The section average allocates shared welded hardware
evenly. Metal extends to a common plane 1.45 m on each side of the central
support. The assemblies exclude tube bundles, supports, salt hardware,
insulation, fluids and common headers.

¢` Density = 7850 kg/m3 `

¢` Sections = 5 `

¢` Modules = 10 `

¢` Generators = 6 `

## Welded

The chamber includes solid ends and inspection plugs. The connection is the
integral vertical tee and horizontal stub.

### Water

¢` WeldedWaterSheetVolume = 0.3095527338809 m3 `

¢%%` WeldedWaterSheet = Density * WeldedWaterSheetVolume = 〔2,430〕 kg `

¢` WeldedWaterChamberVolume = 0.1178847106767 m3 `

¢%%` WeldedWaterChamber = Density * WeldedWaterChamberVolume = 〔925〕 kg `

¢` WeldedWaterConnectionVolume = 0.0099162928303 m3 `

¢%%` WeldedWaterConnection = Density * WeldedWaterConnectionVolume = 〔77.8〕 kg `

¢%%` WeldedWater = WeldedWaterSheet + WeldedWaterChamber + WeldedWaterConnection
= 〔3,433〕 kg `

### Steam

¢` WeldedSteamSheetVolume = 0.4847563754160 m3 `

¢%%` WeldedSteamSheet = Density * WeldedSteamSheetVolume = 〔3,805〕 kg `

¢` WeldedSteamChamberVolume = 0.2071377455510 m3 `

¢%%` WeldedSteamChamber = Density * WeldedSteamChamberVolume = 〔1,626〕 kg `

¢` WeldedSteamConnectionVolume = 0.0180697471414 m3 `

¢%%` WeldedSteamConnection = Density * WeldedSteamConnectionVolume = 〔142〕 kg `

¢%%` WeldedSteam = WeldedSteamSheet + WeldedSteamChamber + WeldedSteamConnection
= 〔5,573〕 kg `

¢%%` WeldedModule = WeldedWater + WeldedSteam = 〔9,006〕 kg `

¢%%` WeldedSection = WeldedModule / Sections = 〔1,801〕 kg `

¢%%` WeldedGenerator = WeldedModule * Modules = 〔90,064〕 kg `

¢%%` WeldedPlant = WeldedGenerator * Generators = 〔540,387〕 kg `

## Skirtless

The chamber includes the flange, hemisphere, elbow and integral pipe flange. The
connection includes the mating flange, small joint bolts and trimmed stub.
Fasteners are the peripheral M80 sets.

### Water

¢` RoundWaterSheetVolume = 1.5686097671479 m3 `

¢%%` RoundWaterSheet = Density * RoundWaterSheetVolume = 〔12,314〕 kg `

¢` RoundWaterChamberVolume = 0.7846858519392 m3 `

¢%%` RoundWaterChamber = Density * RoundWaterChamberVolume = 〔6,160〕 kg `

¢` RoundWaterFastenersVolume = 0.4487188095614 m3 `

¢%%` RoundWaterFasteners = Density * RoundWaterFastenersVolume = 〔3,522〕 kg `

¢` RoundWaterConnectionVolume = 0.0152177585263 m3 `

¢%%` RoundWaterConnection = Density * RoundWaterConnectionVolume = 〔119〕 kg `

¢%%` RoundWater = RoundWaterSheet + RoundWaterChamber + RoundWaterFasteners +
RoundWaterConnection = 〔22,115〕 kg `

### Steam

¢` RoundSteamSheetVolume = 2.4436532569501 m3 `

¢%%` RoundSteamSheet = Density * RoundSteamSheetVolume = 〔19,183〕 kg `

¢` RoundSteamChamberVolume = 1.3421057457957 m3 `

¢%%` RoundSteamChamber = Density * RoundSteamChamberVolume = 〔10,536〕 kg `

¢` RoundSteamFastenersVolume = 0.6228095999324 m3 `

¢%%` RoundSteamFasteners = Density * RoundSteamFastenersVolume = 〔4,889〕 kg `

¢` RoundSteamConnectionVolume = 0.0150495896564 m3 `

¢%%` RoundSteamConnection = Density * RoundSteamConnectionVolume = 〔118〕 kg `

¢%%` RoundSteam = RoundSteamSheet + RoundSteamChamber + RoundSteamFasteners +
RoundSteamConnection = 〔34,725〕 kg `

¢%%` RoundModule = RoundWater + RoundSteam = 〔56,841〕 kg `

¢%%` RoundSection = RoundModule / Sections = 〔11,368〕 kg `

¢%%` RoundGenerator = RoundModule * Modules = 〔568,407〕 kg `

¢%%` RoundPlant = RoundGenerator * Generators = 〔3,410,441〕 kg `

## Welded with extra ports

The chamber includes solid ends and inspection plugs. The connection is the
integral vertical tee and horizontal stub.

### Water

¢` AccessWaterSheetVolume = 0.3095527338809 m3 `

¢%%` AccessWaterSheet = Density * AccessWaterSheetVolume = 〔2,430〕 kg `

¢` AccessWaterChamberVolume = 0.1225954466506 m3 `

¢%%` AccessWaterChamber = Density * AccessWaterChamberVolume = 〔962〕 kg `

¢` AccessWaterConnectionVolume = 0.0099162928303 m3 `

¢%%` AccessWaterConnection = Density * AccessWaterConnectionVolume = 〔77.8〕 kg `

¢%%` AccessWater = AccessWaterSheet + AccessWaterChamber + AccessWaterConnection
= 〔3,470〕 kg `

### Steam

¢` AccessSteamSheetVolume = 0.4847563754160 m3 `

¢%%` AccessSteamSheet = Density * AccessSteamSheetVolume = 〔3,805〕 kg `

¢` AccessSteamChamberVolume = 0.2179442574740 m3 `

¢%%` AccessSteamChamber = Density * AccessSteamChamberVolume = 〔1,711〕 kg `

¢` AccessSteamConnectionVolume = 0.0180697471414 m3 `

¢%%` AccessSteamConnection = Density * AccessSteamConnectionVolume = 〔142〕 kg `

¢%%` AccessSteam = AccessSteamSheet + AccessSteamChamber + AccessSteamConnection
= 〔5,658〕 kg `

¢%%` AccessModule = AccessWater + AccessSteam = 〔9,128〕 kg `

¢%%` AccessSection = AccessModule / Sections = 〔1,826〕 kg `

¢%%` AccessGenerator = AccessModule * Modules = 〔91,283〕 kg `

¢%%` AccessPlant = AccessGenerator * Generators = 〔547,695〕 kg `

## Differences

¢%%` AddedMass = RoundModule - WeldedModule = 〔47,834〕 kg `

¢%%` MassRatio = RoundModule / WeldedModule = 〔6.31〕 `

¢%%` ExtraSheets = RoundWaterSheet + RoundSteamSheet - WeldedWaterSheet -
WeldedSteamSheet = 〔25,261〕 kg `

¢%%` AddedPorts = AccessModule - WeldedModule = 〔122〕 kg `

¢%%` AddedPerGenerator = AddedMass * Modules = 〔478,342〕 kg `

¢%%` AddedPerPlant = AddedPerGenerator * Generators = 〔2,870,054〕 kg `

## Preferred welded arrangement with eight extra ports

Compare the skirtless trial with the selected D-096 assembly.

¢%%` SavedPerModule = RoundModule - AccessModule = 〔47,712〕 kg `

¢%%` SavedPerGenerator = SavedPerModule * Modules = 〔477,124〕 kg `

¢%%` SavedPerPlant = SavedPerGenerator * Generators = 〔2,862,745〕 kg `

[1]: ../README.md
