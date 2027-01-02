# Gallery calculations

## Current installation

Use the [installed hydraulic and inventory study](../../steam-generator/calculations/installed-hydraulics/README.md) and [installed mass and support loads](../../steam-generator/calculations/installed-mass/README.md) for the D-096 manifolds. The [coolant pressure calculation](../../coolant-circuit/calculations/coolant-pressure-check.md) covers all three circuits. The [geometry reconciliation](../../../calculations/geometry-reconciliation.md#steam-generator-gallery) identifies the revisions behind each result.

The current studies reuse the [gallery solver](modular-generator/gallery_check.py), [tube support model](modular-generator/bundle_check.py) and [frame model](modular-generator/sg-open-plenum/study.py). The [installed geometry snapshot](modular-generator/installed-geometry.json), [saved comparison](modular-generator/gallery-check.json), [gallery worksheet](modular-generator/Modular%20gallery%20review%20-%20Hurmet.md) and [open plenum worksheet](modular-generator/Open%20plenum%20supports%20-%20Hurmet.md) preserve the earlier geometry for comparison. The [three-study rebuild](../../steam-generator/calculations/modular-generator/README.md) produces the original shipping, reinforcement and frame reports together.

## Earlier gallery studies

These studies explain the design choices. Their pump powers and cooling estimates refer to the configurations described in each study.

| Question | Studies in sequence |
| --- | --- |
| How did the duct and building geometry affect natural draft? | [Air cooling](gallery-air.md), [coupled salt circulation](gallery-coupled.md), [raised annex](gallery-annex-flow.md) |
| How did the fans and salt pumps affect heat removal? | [Forced air](gallery-fans.md), [pumped salt](gallery-pumped.md), [50 MW comparison](gallery-50mw.md), [louvre area](gallery-louvres.md) |
| Why did the branches change? | [Branch sizing](gallery-branches.md) and [revised circulation](gallery-reflow.md) |

Each study links to its solver, worksheet and checker. See [verification](../verification/README.md) to repeat the comparisons.
