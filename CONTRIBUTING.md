# Contributing

The public project uses the `FastSaltSystem/fastSalt` repository. [Model contribution and checkpoint policy](geometry/CONTRIBUTING.md). Licensing choices remain pending; preserve the existing terms and credits of referenced material.

## Propose a change

1. Identify the document, component, or interface affected.
2. Explain the reason and cite the supporting source or calculation.
3. Label assumptions and distinguish reported results from proposed changes.
4. Update the related interface or decision record when the change affects another workstream.

Use branches and pull requests for changes to protected `main`. Contributors with Write access can push a branch in this repository; other contributors can fork it and propose a pull request. Readers need no invitation.

Start from updated `main`, create a descriptive branch, make a focused change, run the relevant checks, and push the branch. In the pull request, explain the change, its source basis and verification. Resolve review comments before merging. An approval count is not currently required by the initial protection setup; maintainers can strengthen review requirements as the team grows.

Include related calculations, geometry, tests and documentation in one pull request. Run `python3 systems/register.py impact changes --base origin/main` to plan verification. Keep unrelated local work out of the commits.

## Resolving discrepancies

Follow [D-101](decisions/index.md#d-101--resolving-design-inconsistencies). Correct clear errors where they originate and check affected drawings, models, calculations and summaries together. Discuss a change to the adopted design with the project owner before implementing it. Keep superseded studies labeled and link their replacements.

Use the [inconsistency register](systems/inconsistencies.md) to track unresolved differences and missing evidence. Refer to the same ID in related reviews and pull requests. Record the source, next action, affected systems and evidence for closure. See [maintenance instructions](systems/inconsistencies.md#maintenance).

## Research and publication records

Preserve author names, document dates, design revisions, and original publication terms. Link to authoritative documents. Do not infer publication or acceptance from a filename such as “final” or “R2.” Keep editorial correspondence separate from public reading lists.

The [publication index](publications/index.md) is the editable source for the curated bibliography. The [curation notes](publications/curation-notes.md) record uncertain versions and duplicate files.

## Calculations and models

Give each independently modeled subsystem a [FirstLook.blend overview](geometry/docs/plant-rebuild.md#first-look) beside its README. Commit the guide and generation code. Keep generated files local.

For the [steam generator](heat-transport/steam-generator/README.md), edit the working files in the subsystem folder. Put new generator studies there and register their inputs and downstream checks in [the tracker](systems/tracking.md). Use the existing shared tools and refer to inputs owned by other subsystems at their source.

Follow the [calculation conventions](calculations/README.md). For new engineering work, write and test the calculation in Julia with Unitful. Generate a self-contained Quarto HTML report. When readers benefit from exploring inputs, add a Pluto notebook that calls the same functions. See the [pump power example](calculations/steam-generator/modular-pump/julia-trial/README.md).

Record units, input sources, software versions, scope, run instructions, checks and review status. Keep component identities and reference frames explicit when exchanging data. Check engineering assumptions separately from visual fit. For an existing Hurmet study, recalculate any edited worksheet before saving. If migrating a study, compare results with the original and explain differences.

Keep routine generated renders and caches in ignored `outputs/`. Selected review documents can be deliberately preserved in a dated `results/` directory with a source commit, SHA-256 manifest and visual inspection; update the [public results index](results/README.md). Retain original files in their owning repository or source collection and reference a named revision.
