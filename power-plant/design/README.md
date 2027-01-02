# Steam power plant design

The [motor-driven boiler feed pump study](../calculations/power-cycle/Motor-BFP%20equipment%20sizing%20-%20Hurmet.md) sets the equipment allowances for the turbine hall. [D-029](../../decisions/index.md#d-029--carry-motor-bfps-into-equipment-sizing-and-the-first-hall-layout) records that choice. Follow the [cycle studies](../calculations/README.md) for the preceding reheat, condenser and drive comparisons. Use the [plant balance](../../calculations/geometry-reconciliation.md#power-and-external-evidence) for electrical output after the listed auxiliary loads.

The [current layout](../geometry/turbine-layout.json) has 30 equipment boxes and 18 service reservations. The October worksheet describes the earlier 29 and 16. Use the layout file for placement and clearance checks.

## Where the systems meet

| Owner | Scope |
| --- | --- |
| Power Plant | Turbine hall and machinery, internal piping, main steam and feedwater runs to the gallery, and the [connection coordinates and checks](../geometry/turbine_interface.py) |
| [Steam generator gallery](../../heat-transport/steam-generator-gallery/README.md) | Cross headers, generator branches and their connections to the six installed generators |
| [Site](../../site/README.md) | Shared placement and building interfaces, including the [control annex study](../../site/service-buildings/geometry/docs/control-annex.md) |

The October piping study assumed three generator branches. The present gallery has three pairs of generators. Check the [installed routing](../../heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md) before applying a study dimension to an individual branch.

[Power Plant](../README.md) · [Model and checks](../verification/README.md)
