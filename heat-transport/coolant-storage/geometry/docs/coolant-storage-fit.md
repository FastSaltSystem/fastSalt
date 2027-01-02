# Coolant preparation and storage

## Standalone TK-401 model

The [D-102 tank](../../../../decisions/index.md#d-102--tk-401-storage-diameter) measures **12 m × 16 m** before insulation. The [D-096 installed inventory](../../../steam-generator/calculations/installed-hydraulics/README.md) gives 1,122.47 m³ at 890 K and a 1,234.72 m³ target with the 10% allowance. The 1,337.47 m³ working volume leaves **102.75 m³** beyond the target. See [INC-001](../../../../systems/inconsistencies.md#inc-001).

Scene 03 uses the installed hot charge. The [D-092 tee reference](../../calculations/coolant-inventory-check.md) still supplies the tank wall, end, heel and freeboard calculations. The jacket diameter is 12.702 m. The center stays at (20.35, 20.70) m and the silo inside radius stays at 7.55 m. Including retaining bands, the clearances are 0.944 m to the west wall, 1.144 m to the arc and 1.622 m to the drum. The top gas line clears the roof by 1.04 m. The receiving opening, B-401 and H-401 interfaces and J-401 elevation of 0.20 m above the slab are unchanged.

The V-402 actuator clears the lower jacket by about 56 mm in the model. [INC-023](../../../../systems/inconsistencies.md#inc-023) tracks access for servicing and removal.

Run from `geometry/` with Blender 5.2.

```sh
python3 scripts/rebuild_plant.py coolant-storage --check
python3 scripts/rebuild_plant.py coolant-storage --run
```

Open [the Compact model](../../../../geometry/outputs/coolant-storage-standalone/WISTR-coolant-storage.blend) or [the layout report](../../../../geometry/outputs/coolant-storage-standalone/layout.json). The builder reads [tank dimensions](../../parameters.toml), [tank deductions](../../calculations/coolant-inventory-results.json) and [installed charge](../../../steam-generator/calculations/installed-hydraulics/results.json) directly. No previous Blender file is needed. The full-detail installation input sits beside the viewing file. For seven optional images run `blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../heat-transport/coolant-storage/geometry/build_coolant_storage.py`.

| Scene | Contents |
| --- | --- |
| 01 and 02 | Open silo and plan of the attached preparation room |
| 03 | D-096 inventory in the D-102 tank with heel, 890 K charge, allowance, surplus and gas space |
| 04 | Transfer pump, low point, pipe routes and preparation tie |
| 05 and 06 | Preparation room and receiving opening, then the enclosed unit with roofs |
| 07 | Bare tank with supports and local services |

The model uses site coordinates. The reactor drum forms part of the enclosure when installed. Its 21 m radius and the shared west wall define the fit checks even when the building is absent. Preparation is represented by the room, receiving access and B-401 tie. Floor connections end at the local pump and preparation interface. The gas route ends at the H-401 tee. Site runs and external buildings belong to the installation. The layout and support footprint checks do not qualify routing, wall penetrations, supports or maintenance access.

[Installation](../storage_installation.py) imports seven named collections from the full file. Only the standalone model includes the bare vessel and inventory section. Compare against a rebuilt D-096 installation with the D-102 tank using

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../heat-transport/coolant-storage/geometry/check_coolant_storage.py -- outputs/sg-gallery-d096/WISTR-gallery-D096-full.blend
```

The [comparison](../check_coolant_storage.py) checks names, transforms, mesh vertices and faces, curve points and radii, bevels and material colors. Both the Compact and Full plants matched all 111 installed objects in the seven collections, including the local connections. The earlier 11.5 m checkpoint predates D-102. Use scene 11 of the [integrated plant](../../../steam-generator-gallery/geometry/docs/sg-gallery-d096.md) for the surrounding buildings.

## Earlier compact fit studies


Follow-up: the owner selected an [attached tank-bay draft](../../../../geometry/docs/tank-bay-draft.md) beside coolant preparation. The findings below document why the earlier interior location was unsuitable.

14 October 2026. Owner-selected size: **8.2 m bare diameter × 16 m bare height**, subject to future SG/inventory revisions (D-058). Current installation/site scenes retain the earlier 4 × 8 m tank. The [selected envelope](../../parameters.toml) is separate from the unresolved location.

![Proposed tank at the existing location](../../../../geometry/outputs/coolant-storage-fit/coolant-storage-fit.png)

## Finding

The tank fits inside the gross building envelope, but **does not fit the current equipment arrangement at its existing centre (14, −6.5) m**.

| Check at existing position | Result |
| --- | --- |
| Insulation/cladding outside diameter | 8.902 m |
| Clearance to nominal inside building wall | 0.463 m; excludes access and local columns/ducts |
| Tank insulation top above floor | 17.316 m, retaining 0.9 m support height |
| Ladder top allowance above floor | 17.60 m |
| Hoist body underside above floor | 22.73 m; about 5.13 m higher than ladder allowance |
| Maintenance platform overlap | 1.65 m into its south edge; both receiving trays affected |
| Fresh-air header | Tank overlaps the floor duct; about 2.05 m radial penetration into its nominal band |
| SG-3 fresh-air branch | Sampled pipe-envelope overlap about 0.60 m |
| Loop-3 insulated hot coolant pipe | Sampled pipe-envelope overlap about 0.12 m |
| Local transfer-pump motor | Enlarged tank insulation envelope overlaps its present location |

The two bottom tank connections are intentional interfaces, not clearance failures. Their routes would need coordination with any relocation. The small nominal wall clearance is not an adequate demonstration of inspection access. The height comparison is not a loaded-crane swept-path or removal-clearance assessment.

## Capacity of this draft size

Using the same provisional 25 mm radial wall, 100 mm end-height allowance, 20% freeboard and 5% heel gives **829.5 m³ internal** and **622.1 m³ working acceptance**. The D-063 inventory revision requires **526.5 m³ working acceptance**, including a 10% inventory allowance; this leaves about **95.6 m³ additional margin**. The earlier fit study used 588.9 m³ and 33.2 m³ margin; its geometric interference findings are unchanged. Tank geometry, wall, supports and thermal/pressure design remain unresolved.

## Basis and next step

Read the current saved `outputs/site-45-bends/fast-salt-site.blend` in Blender without changing or saving it. Compare the proposed cylindrical jacket envelope with existing platform boxes and sampled pipe jacket guide paths; use current Python configuration for nominal building, header and height dimensions. The [report](../../../../geometry/outputs/coolant-storage-fit/fit-report.json) identifies the source scene by hash. This is a selected fit screen, not a complete intersection audit. The plan intentionally shows selected equipment only; duct column pockets are omitted.

The next layout study should test a relocated tank and coordinated changes to the laydown platform, air duct/branch, salt pipe and transfer pump before deciding whether the building must grow. No alternative location has yet been shown to clear all equipment and access routes. Existing scene geometry and historical baselines remain unchanged.
