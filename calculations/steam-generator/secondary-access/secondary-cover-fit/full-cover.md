# Full-size water and steam covers

One removable semicircular shell per manifold would expose the 315 tube ends in that manifold. This comparison considers four independent shells per module, with both existing pairs of horizontal tube sheets. It excludes shared covers and redesigned pressure vessels.

## Pressure load

At the [earlier comparison pressure](../../Twin%20semicircular%20manifolds%20-%20Hurmet.md) of 30 MPa gauge, the opening load over a 305 × 2,214 mm clear projection is 20.26 MN per shell. In a long uniform section, assigning half the pressure thrust to each long edge gives 4,575 N/mm along that edge. This is a lower-bound load scale based on clear width. The effective seal width across the manifold would be larger.

For scale, the [coarse M48 tensile area](https://www.krea.tr/marketing/insights/technical/metric-thread-dimensions/) is 1,473 mm². The table divides pressure thrust by total tensile area per pitch. The pitch and row counts are hypothetical.

| Pitch | Rows per long edge | Average pressure-only stress |
|---:|---:|---:|
| 100 mm | 1 | 311 MPa |
| 100 mm | 2 | 155 MPa |
| 120 mm | 1 | 373 MPa |
| 120 mm | 2 | 186 MPa |
| 150 mm | 1 | 466 MPa |
| 150 mm | 2 | 233 MPa |

No allowable stress is assumed. These are neither incremental bolt stresses under preload nor qualified bolt sizes. The calculation excludes end loads and sealing compression, unequal load sharing, flange bending, prying, thermal transients, fatigue, creep and relaxation. Feedwater and steam require separate hot-service checks.

## Extraction from the plenum

The [section](section.png) shows the module above the [installed three-girder frame](https://github.com/FastSaltSystem/fastSaltModels/blob/c29088c6657b6c03cd63c235c77a313741c5eabc/docs/sg-open-plenum.md). The clear slots span from the edge of the center girder at 191 mm to each outer girder. For a straight drop, compare each bare half-shell footprint at the sheet with that slot. Values in mm.

| Service | Shell width | Slot width | Inner shell overlaps center girder | Outer shell overlaps side girder | Gap between shells |
|---|---:|---:|---:|---:|---:|
| Feedwater | 393.8 | 740.9 | 52.9 | 80.0 | 86.2 |
| Steam | 452.4 | 770.2 | 82.2 | 80.0 | 27.6 |

These are projected overlaps, not operating collisions. A single unflanged shell is narrower than the slot. It would need a sideways shift before it reaches the beam, or different supports. The current transverse supports obstruct the initial drop at about 6 mm. A fixed dipped crossbeam would still span the removal path. The table omits attached branches, cover flanges, lifting equipment and the additional constraints at the post stations.

## What would change

A full cover would need independent support for the tube sheets during removal, a clear route past the crossmembers, detachable branches, and a closure capable of reacting pressure while preserving the seal. The 480 mm center spacing also limits the width of each of two equal, centered, separate flanges to 480 mm even with zero working gap. No replacement frame or pressure joint has been verified.

See the [two additional ports option](../README.md) if this redesign proves unattractive.
