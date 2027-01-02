# WISTR geometry and calculation review

## D-096 salt passages

The [installed salt calculation](../heat-transport/steam-generator/calculations/installed-hydraulics/README.md) replaces the tee assumptions for current comparisons. Each generator holds 78.039 m³. The full circuit holds 1,060.58 m³. The [D-102 tank](../decisions/index.md#d-102--tk-401-storage-diameter) provides **102.75 m³ above the target with the 10% allowance**. The earlier 11.6 m³ surplus below applies only to the December geometry. The 1 bar gauge reference moves up 120 mm to 17.016 m above grade. D-103 adopts the full-area case with 209.47 kPa mean pump rise and 3.05 MW nominal electrical demand. Updated hardware loads and the actual pressure reference remain open.

## D-092 comparison with inspection tees

30 December 2026 · [Base model 5bd4b5b](https://github.com/FastSaltSystem/fastSaltModels/tree/5bd4b5b92e5f39a9117207b0d898a23ed434f711) · [Calculation baseline 13f804d](https://github.com/FastSaltSystem/fastSalt/tree/13f804d) · [Decision D-092](../decisions/index.md#d-092--installed-geometry-and-calculation-basis)

The D-092 estimate left 11.6 m³ of working volume. [D-093](../decisions/index.md#d-093--generator-ends-and-reactor-covers) revises the insulation over this geometry. The tube restraints, local heat paths and lifting loads still need review. The [December review package](../results/2026-12-30/README.md) summarizes this revision.

| Quantity | Previous calculation | D-092 basis |
|---|---:|---:|
| Upper crossovers per generator | 25 | 30 |
| Salt per generator | 72.11 m³ | 75.41 m³ |
| Total primary coolant space | 1,021.5 m³ | 1,044.8 m³ |
| TK-401 required working volume | 1,189.2 m³ | 1,216.3 m³ |
| TK-401 surplus after allowance | 38.7 m³ | 11.6 m³ |
| Vessel nozzle length per loop | 4.53 m | 5.448 m |
| Mean running pump rise | 214.32 kPa | 214.36 kPa |
| Three drives | 3.117 MW | 3.118 MW |
| Time to half total flow after trip | 2.498 s | 2.514 s |
| Natural circulation, salt / air across six units | 664.0 / 35.17 kg/s | 677.1 / 35.10 kg/s |
| Heat transferred to that air | 20.60 MW | 20.57 MW |
| Flooded generator before girders | 1,029.1 t | 1,023.7 t |

## Coolant circuit and storage

The [inventory](../heat-transport/coolant-storage/calculations/coolant-inventory-check.md), [pump duty and coastdown](../heat-transport/coolant-pump/calculations/modular-pump/README.md) and [station pressures](../heat-transport/coolant-circuit/calculations/coolant-pressure-check.md) use the same 27 physical pipe runs. The installed Blender model matches every saved length and endpoint within 0.1 mm. This tolerance checks data transfer. The nozzle bore, pump displacement and local losses are estimates. The [coolant P&ID](../design/pids/coolant-system/README.md#normal-pump-duty) uses the revised pressure data.

The six generator inventories account for 19.78 m³ of the 23.30 m³ increase. Each generator has ten five-section modules. The 22.14 m active chamber length, 23.30 m stepped headers and 23.60 m enclosure sides measure different parts. Inspection pockets add inventory outside the flowing path. The independent gravity calculation agrees on salt volume using the same geometric assumptions.

The 11.5 m × 16 m storage tank provides 1,227.9 m³ after wall, heel and freeboard deductions. At 890 K the charge occupies 1,105.8 m³ before the 10% provision. **About 9.9 m³ more cold-fill inventory would exhaust the remaining allowance.** Verify actual pump, tank and plenum displacements, small lines and branch overlaps before fixing the tank dimensions.

## Steam generator gallery

[Hurmet review](../heat-transport/steam-generator-gallery/calculations/modular-generator/Modular%20gallery%20review%20-%20Hurmet.md) · [Installed dimensions](../heat-transport/steam-generator-gallery/calculations/modular-generator/installed-geometry.json) · [Solver results](../heat-transport/steam-generator-gallery/calculations/modular-generator/gallery-check.json) · [Recalculation](../heat-transport/steam-generator-gallery/calculations/modular-generator/gallery_check.py)

### Air and salt circulation

The [earlier comparison](../heat-transport/steam-generator/calculations/counterflow/README.md) retains the original 2.13 m square duct case. The modular run uses a 5.262 m active base above grade, 12.3, 25.1 and 37.9 m approximate trunk runs from pair midpoints, 2.03 m clear flues and a 45 m stack. The two open slots per unit provide 35.36 m² gross. The under-manifold louvers are gone. External louvers remain. The calculation retains the original intake losses, uses the deeper lower web openings and assumes equal flow through the two units on each circuit.

With 890 K entering salt, 25 °C intake air, no steam duty, pumps stopped and fans off, the calculated mixed salt return is 859.6 K. Changing the open-slot loss coefficient from 0.5 to 10 changes heat removal by less than 0.005 MW. Raising the crown coefficient from 2 to 8 reduces it to 17.50 MW. Raising the stopped-pump coefficient from 5 to 100 gives 20.44 MW. These are separate sensitivities. The 128- and 512-cell solutions agree within 0.01% on both flows and heat. Local obstruction and contact conductance still matter.

The [vessel air study](../reactor/vessel-cooling/calculations/vessel-air-check.md) gives 2.43 MW for hot walls and empty maintenance tanks. Keep it separate from the generator calculation. A common transient heat balance is needed to combine them.

### Tube supports and gravity loads

**[Updated D-096 takeoff and gravity checks](../heat-transport/steam-generator/calculations/installed-mass/README.md)** give 67.91 t per framed module and 1,034.43 t per flooded generator. The following comparison retains the earlier tees and 1.578 t upper load.

The [updated bundle calculation](../heat-transport/steam-generator-gallery/calculations/modular-generator/bundle_check.py) extends only the straight portions of the historical 7 m paths by 3 m, following the Blender transform. Each full section contains 126 water U-tubes, 144 salt legs and 64 air tubes. Seven bands at 1.5 m spacing react against a 193 × 414.6 × 8 mm box post. The calculation applies the 1.578 t wet upper assembly per five-section module to the salt legs and includes air-tube and band weight. The two columns give the first linear buckling load divided by the applied gravity load.

| Assumed contact with post | In plane | Transverse |
|---|---:|---:|
| Bands tied around bundle, free of post | 0.90 | 0.25 |
| Flexible contact, 1 N/mm per band | 1.38 | 0.81 |
| All seven engaged without gaps | 5.56 | 7.10 |
| All engaged, upper weight separately supported | 5.99 | 7.62 |

**The result depends on actual contact.** Values below one flag instability in the assumed configuration. The 150 and 75 mm mesh steps agree within 1% on the multipliers. The assumed support conditions span very different results. Check band gaps, bearing stiffness, hot movement and the upper load path. The [7 m bend stresses and contact study](../heat-transport/steam-generator/calculations/counterflow/README.md#structural-studies-on-the-earlier-7-m-geometry) remain historical. Local 10 m bend stresses, restraint forces and nonlinear contact remain open.

The frame calculation removes 6.11 t of old damper allowance per bank and retains earlier casing and jacket allowances. An extra 50 mm of wool over 93.7355 m² at 145 kg/m³ adds 0.714 t per bank including 5% for parts. The gravity model distributes that increase with the other loads. With concentrated loads, 10% additional mass and 60% center share, the 20 mm center web reaches 83.7% of the study shear allowance and the girder reaches 74.2% in bending. The 210 mm square posts with 16 mm walls reach 80.3% at effective length factor 1 and 90.7% at factor 2. A separate outer-heavy case gives 79.8% bending on the steam-side girder. The [later braces](https://github.com/FastSaltSystem/fastSaltModels/blob/5bd4b5b/docs/sg-transverse-plenum.md) have envelope sections only. Brace weight and stiffness, connections, anchorage, foundations, thermal loads and seismic response remain outside this gravity check.

### Transport, inspection and insulation

- **Five-section module.** The existing mesh takeoff gives 58.74 t before allowances, 61.67 t with 5% for parts and 66.61 t with a further 8% for shipping support. The earlier framed estimate was 68.9 t. The upright module envelope is 2.90 × 2.294 × 15.19 m before packaging. Shared distribution headers, lower connection tees and site framing ship separately in this comparison. Confirm material assignments and lifting fixtures.
- **Inspection.** Solid ends and vertical tees replace the earlier bosses and elbows. The [former reinforcement comparison](../heat-transport/steam-generator/calculations/modular-generator/README.md) does not establish tee adequacy. The outer steam plug has 8 mm nominal deck clearance. The upper salt plug has 14 mm remaining to the hood-rail reference after withdrawal. Verify tooling, pressure boundaries and hot clearances.
### Generator end insulation

[D-104](../decisions/index.md#d-104--steam-generator-insulation-thickness) retains the existing thicknesses. The owner accepted the 0.12 °C difference on the sides and shoulders for this sizing decision. The comparison below keeps the 60 °C target.

The [insulation dimensions](../design/engineering/insulation.toml) and [gallery worksheet](../heat-transport/steam-generator-gallery/calculations/modular-generator/Modular%20gallery%20review%20-%20Hurmet.md) now use **450 mm mineral wool at both ends** plus 6 mm total facing allowance. With the inner faces 23.60 m apart, each enclosure is 24.512 m long. The new [Blender assembly](https://github.com/FastSaltSystem/fastSaltModels/blob/main/docs/insulation-fit.md) retains the original pipe centerlines, header locations and gas openings. The salt jacket transitions start 9 mm beyond the panel. The guardrail moved 65 mm on the same deck, leaving 34 mm nominal clearance.

With an 890 K hot face, a 40 °C room and surroundings, external convection of 4 W/(m² K) and emissivity 0.20, dry wool at 0.080 W/(m K) needs 402.6 mm for a 60 °C surface. The new ends give **58.0 °C**. The unchanged 400 mm sides and shoulders give **60.12 °C**, slightly above target. Their 788.24 m² plus 93.74 m² of ends give **97.1 kW per generator**. Treating the old 130 mm end envelope as solid wool would have given 95.3 °C there and 117.9 kW total. Both comparisons exclude penetrations, deck, joints, metal bridges and radiation between neighboring generators.

## Fuel maintenance

[Curved tank Hurmet worksheet](../reactor/fuel-maintenance/calculations/Curved%20maintenance%20tank%20capacity%20-%20Hurmet.md) · [Tank dimensions](../reactor/fuel-maintenance/calculations/curved-tanks.json) · [Compartment calculation](../reactor/fuel-maintenance/calculations/curved_tanks.py)

Each of six tanks is 4.05 m tall and 0.498 m thick radially. The 3.958 m clear height excludes the floor and lid. Each bay loses 0.280 m³ to four air tubes and 0.0161 m³ per adjoining divider plate. The 2025 Michigan Table 47 inventories are taken from the model transcription and split equally among six sectors.

| Compartment per sector | Assigned (m³) | After tubes and plates (m³) | Extra (m³) |
|---|---:|---:|---:|
| R1/R2 | 0.604 | 0.755 | 0.151 |
| R3/R4 | 1.073 | 1.341 | 0.268 |
| R5/R6 | 1.411 | 1.763 | 0.353 |
| **Total from unrounded values** | **3.087** | **3.859** | **0.772** |

The layout was sized for 25% above inventory, equivalent to 20% of net space. The recalculation confirms the geometry and arithmetic. **The stored surface is 2.08 m above the active core base.** [D-105](../decisions/index.md#d-105--fuel-storage-elevation-and-sector-removal) accepts this elevation for Maintain Storage and retires the below-core objective. Small fittings, connecting lines, thermal expansion, retention and criticality still require separate review. Retire the October rectangular tank comparison for this layout.

## Removable vessel covers

The [six moving bodies](../reactor/vessel/insulated-covers/calculations/cover-envelopes.json) retain their underside channels, 4.390 m radius, 6 mm outlet joint and separate fixed exhaust piece. Raising the top 260 mm to −0.776 m leaves **514 mm** over the highest channel at −1.290 m. Reserve 500 mm for calcium silicate and 14 mm for skins and fit at the narrowest section. All 24 sliding pickups sit above the skin. The fixed piece stays at −1.036 m.

At the same conditions as the generator comparison, calcium silicate at 0.085 W/(m K) needs 427.8 mm for 60 °C. Crediting only 500 mm gives **57.3 °C** and **5.76 kW** through the 60.55 m² projected disk. The [original flat calculation](../reactor/vessel/insulated-covers/calculations/reactor-top-insulation-check.md) used 875 K and a different area. Neither result accounts for heat paths around channel edges, pickup attachments, joints or the separate exhaust piece.

The six moving envelopes now occupy 49.059 m³, up from 33.307 m³. The fixed piece occupies 0.453 m³. Envelope volume includes space for structure and cannot be used as solid insulation mass. No external intersections appeared at 29 sampled lift heights per sector. The common head fits at both stroke limits. Confirm internal frames, pickup load paths, actual lift mass, tolerances, hot movement and access before relying on the nominal clearances.

## Power and external evidence

The current salt property fit at 18,500 kg/s and 810–890 K gives 1,499.1 MWth against 1,500 MWth nominal. The [motor-driven cycle](../power-plant/calculations/power-cycle/BFP%20drive%20comparison%20-%20Hurmet.md) gives 697.09 MWe gross and 671.59 MWe after feedwater and condensate pumps. Deducting the three coolant drives gives **668.47 MWe before remaining station loads**. A net export estimate still needs a common heat balance, cooling-water load and station service schedule. Keep 600 MWe as the project target.

The [university register](../research/studies.md) and [MSU project brief](../heat-transport/steam-generator/design/msu-project.md) identify external work. Obtain the actual analysis revisions and applicable model inputs before comparing Michigan peak-wall transients or adopting MSU thermal results. The 10 m thermal design still depends on the modeled contact conductance.

## Reproduce

Install the [P&ID dependencies](../design/pids/coolant-system/requirements.txt) for drawing checks. Use the [pump study environment](../heat-transport/coolant-pump/calculations/modular-pump/README.md#reproduction-and-checks) with HURMET_RUNTIME set, NumPy and SciPy installed. From the fastSalt root run the following commands. The gallery and tank checks compare the published worksheets by default. Use their `--refresh` option for intentional updates.

```sh
python3 -B heat-transport/coolant-storage/calculations/coolant_inventory.py
node heat-transport/coolant-storage/calculations/check_coolant_inventory.cjs
python3 -B heat-transport/coolant-pump/calculations/modular-pump/design.py
python3 -B heat-transport/coolant-circuit/calculations/coolant_pressure_profile.py
node heat-transport/coolant-circuit/calculations/check_coolant_pressure.cjs
python3 -B reactor/fuel-maintenance/calculations/curved_tanks.py
python3 -B heat-transport/steam-generator-gallery/calculations/modular-generator/gallery_check.py
python3 -B -m unittest discover -s design/pids/coolant-system -p test_build.py
```

Run `python3 -B calculations/preview_geometry.py` with Pandoc installed to generate the local browser review under `calculations/outputs/geometry-review/index.html`.

After [building the D-093 models](https://github.com/FastSaltSystem/fastSaltModels/blob/main/docs/insulation-fit.md), also verify the input snapshots, pipe lengths and cover solids. Use Blender 5.2.2 on the command line.

```sh
python3 -B calculations/check_geometry.py
blender --background --factory-startup --disable-autoexec geometry/outputs/insulation-fit/WISTR-insulation-fit.blend --python-exit-code 1 -P heat-transport/coolant-pump/calculations/modular-pump/extract.py -- --verify
blender --background --factory-startup --disable-autoexec geometry/outputs/insulated-covers/WISTR-removable-covers.blend --python-exit-code 1 -P reactor/vessel/insulated-covers/calculations/cover_geometry.py
```
