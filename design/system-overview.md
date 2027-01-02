# System overview

The [subsystem register](../systems/README.md) links each physical system to the working design, studies, model sources and related systems to review after a change.

## Purpose and scope

The Fast Salt System investigates using constituents recovered from spent nuclear fuel as salt fuel for WISTR. Its scope includes SNF conversion, fuel refining and reuse, the reactor, heat transport, steam generation, electricity generation, and associated material handling.

These are system functions. Their description here does not establish that the full integrated process has been demonstrated.

## Major components

| Component | Role | Current project evidence or work |
| --- | --- | --- |
| SNF conversion | Prepare crude salt feed from spent fuel received from other reactors | Separate building in the latest owner direction; slides 20–23 of revision 5 |
| Fuel refining and reuse | Refine crude converter salt and recycle returned WISTR fuel | Building currently under study; slides 18–19 of revision 5; footprint unresolved |
| Off-gas treatment | Receive reactor gas, treat and monitor before release through a separate stack | D-043 attached-building and interface draft; treatment performance remains to establish |
| Coolant salt preparation | Prepare coolant for the reactor coolant system | Separate function; D-043 combined preparation envelope is an earlier visual draft |
| WISTR | Produce heat using salt fuel held in modular tanks and a separate coolant | UM analyses and current mechanical graphics |
| Coolant heat transport | Connect the reactor to steam generation | Three coolant legs in the current visual concept |
| Steam generation | Transfer heat to the steam power system | Six modular generators in the [D-096 gallery](../heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md) |
| Steam power plant | Convert heat into electrical output | [Motor-driven feed-pump cycle and model previews](../results/README.md); preliminary equipment and piping layout |
| Air cooling and maintenance equipment | Support the cooling and remote maintenance concepts | Current reactor graphics and work to be connected to relevant analysis |

The membrane-based recycling publication and later refiner concepts retain their own identities in the [publication index](../publications/index.md). A historical publication is not automatically a description of the latest system.

## Representations of the design

The project uses several representations: neutronics material regions, system thermal-hydraulic models, local CFD domains, mechanical assemblies, and presentation geometry. They should share traceable dimensions and component identities, while documenting the simplifications appropriate to each analysis.

The present graphics code generates Blender geometry. It does not yet provide a shared engineering-solid definition, mass properties, or automatic export to the university solvers. A [shared coolant model](engineering/README.md) now supplies selected identities, topology and inputs to P&ID and graphics views. This limited shared definition does not establish a general analysis-model export.

## Near-term organization

1. Confirm the preferred publication and manuscript versions.
2. Record the locations and ownership of the university analysis models.
3. Agree the steam-generator input basis and component interface.
4. Relate the current mechanical geometry to the analyzed design revisions.
5. Refine the existing provisional installation layout and preserve the version used for the workshop.

See the [conversion/refining presentation review](../fuel-cycle/design/conversion-refining-review.md) for the corrected building scope and limits of the available dimensional evidence.

The owner-supplied current converter and liquid-metal refiner concept reports
are now indexed as [W15](../publications/index.md#w15) and
[W16](../publications/index.md#w16). Their text supports the separate conversion
and refining functions; it does not establish building dimensions. See the
[current report review](../fuel-cycle/design/conversion-refining-review.md#current-converter-and-refiner-reports).
