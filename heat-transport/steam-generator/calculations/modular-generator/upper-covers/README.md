# Removable upper salt covers

**D-094 · Preferred five-section module · 31 December 2026**

[Hurmet worksheet](Upper%20cover%20studs%20-%20Hurmet.md) · [Model guide](https://github.com/FastSaltSystem/fastSaltModels/blob/ed8ed3d5b41a1b80fe2ddf4e38979708a0aeace8/docs/sg-removable.md) · [Saved model and checks](https://github.com/FastSaltSystem/fastSaltModels/tree/ed8ed3d5b41a1b80fe2ddf4e38979708a0aeace8/baselines/sg-tapped-2026-12-31)

The two covers lift together with three curved crossovers. Disconnect the three gas branches at the fixed side header. This exposes all 720 upper tube mouths and keeps the existing lower inspection access. Retained studs guide the covers and eliminate loose nuts below the rims. The crossovers obstruct top-entry bolts at 16 positions and gas branches obstruct two more.

| Feature | Preferred layout |
| --- | --- |
| Each cover flange | 478 × 2,334 × 60 mm |
| Seal | 3/16-inch spring-energized C-ring in a 6.35 × 3.91 mm groove |
| Fasteners | 64 retained M18 studs per cover, 128 per module |
| Fixed rim | 55 mm thick with 43 mm blind holes and 12 mm nominal floor |
| Stud insertion | 36 mm nominal with 7 mm tip space |

The [geometry snapshot](geometry.json) reproduces the checks from fastSaltModels ed8ed3d. The [D-096 gallery](../../../../steam-generator-gallery/geometry/docs/sg-gallery-d096.md) now includes these covers. The [installed inventory](../../installed-hydraulics/README.md) accounts for the added cavities. [Mass and loads](../../../../../systems/inconsistencies.md#inc-003) remain open. The v0.1 review retains the earlier configuration.

## What the thread check establishes

The [load estimate](screen.py) carries forward a trial seating load of 1,600 lbf/in from the [Parker metal seal guide](https://sealingdevices.com/wp-content/uploads/Parker-Metal-Seal-Design-Guide.pdf#page=76), increased 30% for shape. The layout uses 27 long-side intervals and five end intervals, a 24.5 mm offset, a controlling pitch of 85.4 mm and an assumed outer-edge reaction. The earlier through-stud plate estimates do not establish the strength of the tapped rim.

The nominal preload is 56.9 kN per stud. At the high end of ±10% scatter, adding the full tributary pressure force at 1 bar gauge gives 64.3 kN. The [counterflow worksheet](../../counterflow/Counterflow%20sizing%20-%20Hurmet.md) implies about 592 °C crossover salt. The comparison assumes a 316H rim at 600 °C.

**Long-term retention remains open.** If all 36 mm engage fully and the entire high load persists, average rim shear is 43.8 MPa. That exceeds the 37.2 MPa comparison value at 100,000 hours. The same sensitivity gives 42.4 mm of full threads, leaving just 0.6 mm in the blind envelope for incomplete threads and tip space. Losing two pitches from 36 mm would raise the average to 50.9 MPa. This comparison alone cannot predict service life or establish an acceptable tapped depth.

The [calculation source](engagement.py) records the NASA thread method, trial ISO limits and ASME III.5 comparison tables. Confirm actual engagement, local stresses, hot load redistribution, creep and remaining seal force. Stud alloy, galling, stud retention during nut removal and thermal cycling still need review.

## Reproduce the comparison

From the fastSalt root, set HURMET_RUNTIME to the directory containing hurmet.cjs and temml.mjs. The Python step alone generates the interactive report. The Node step verifies the worksheet twice and saves a preview.

```sh
python3 -B heat-transport/steam-generator/calculations/modular-generator/upper-covers/engagement.py
cd heat-transport/steam-generator/calculations/outputs/upper-threads
node ../../modular-generator/worksheet.cjs 'Upper cover studs - Hurmet.md' 2026-12-31
cmp 'Upper cover studs - Hurmet.md' '../../modular-generator/upper-covers/Upper cover studs - Hurmet.md'
```

Open index.html in that output directory to vary retained load, full thread length and exposure time.
