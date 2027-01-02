# Power Plant calculations

For the turbine model, start with [motor-driven equipment sizing](power-cycle/Motor-BFP%20equipment%20sizing%20-%20Hurmet.md). The [machine-readable results](power-cycle/motor-equipment-sizing.json) supply dimensions to the [routing model](../geometry/turbine_piping.py). For gross output and auxiliary loads, use the [plant power balance](../../calculations/geometry-reconciliation.md#power-and-external-evidence).

| Study | What to use it for |
| --- | --- |
| [Rankine cycle](power-cycle/README.md) and [cooling water](power-cycle/Cooling-water%20cases%20-%20Hurmet.md) | Original cycle, property assumptions and condenser cases |
| [Reheat selection](power-cycle/Selected%20reheat%20and%20wetness%20-%20Hurmet.md) and [feed pump drives](power-cycle/BFP%20drive%20comparison%20-%20Hurmet.md) | How the working cycle and motor drive were selected |
| [Pipe sizing](steam-water-piping/steam-water-pipe-check.md) and [insulation](steam-water-piping/steam-water-insulation-check.md) | October three-branch estimates. See the [design boundary](../design/README.md) before using these with the six installed generators. |
| [Auxiliary Brayton comparison](power-cycle/brayton-overview.md) | Exploratory cooling alternatives. The [published study](../../research/auxiliary-brayton-cooling/README.md) retains its original pump assumptions. |

## Reproduce the equipment basis

Use a disposable checkout. The historical Python scripts write results beside the source files. From this directory, use a Python environment with the [pinned packages](power-cycle/requirements.txt) installed, then run these commands in order.

```sh
cd power-cycle
python3 rankine_cycle.py
python3 cooling_cases.py
python3 resolve_reheat.py
python3 compare_bfp_drives.py
python3 size_equipment.py
python3 check_equipment_envelope.py . .
python3 size_motor_equipment.py
```

Review changed results before rebuilding the [turbine hall](../geometry/README.md). The [verification guide](../verification/README.md) covers worksheet checks and the difference between saved results and regenerated provenance.
