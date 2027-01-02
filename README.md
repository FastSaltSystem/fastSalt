# Fast Salt System

An open research and design project investigating conversion of spent nuclear fuel into salt fuel, its use in the **Wielenga Innovation Salt Tank Reactor (WISTR)**, and the associated fuel processing and steam power plant.

**[WISTR design review v0.1](results/2026-12-30/README.md)** · [One-page overview](results/2026-12-30/WISTR-review.pdf) · [Offline review ZIP](results/WISTR-review-v0.1.zip) · [All results](results/README.md) · [Contribute](CONTRIBUTING.md)

![Turbine hall, six-generator gallery and reactor building](results/2026-12-30/views/plant.jpg)

*30 December 2026. The gallery between the turbine hall and reactor building houses three pairs of steam generators. [See inside the plant](results/2026-12-30/README.md#views-of-the-installed-model).*

For an offline copy, download **WISTR-review-v0.1.zip** from the [v0.1 release](https://github.com/FastSaltSystem/fastSalt/releases/tag/v0.1), extract the folder and open **index.html**. The package includes the model views, drawings, searchable worksheet register and a comment form.

## Start here

| I want to… | Start with |
| --- | --- |
| Find a subsystem and what a change affects | [Subsystem register](systems/README.md) · [Change tracker](systems/tracking.md) · [Steam generator example](systems/steam-generator-impact.md) · [Pump and circulation parameters](systems/coolant-parameters.md) |
| Understand the system | [System overview](design/system-overview.md) and [design basis](design/design-basis.md) |
| Read the coolant, absorber or fuel-maintenance P&IDs | [December PDFs and revision notes](results/2026-12-30/README.md#drawings-in-this-review) |
| See the power cycle | [Motor-driven feed-pump cycle diagram](results/README.md#steam-power-cycle--11-october-2026) |
| See or rotate the mechanical models | [Six current views](results/2026-12-30/README.md#views-of-the-installed-model), [installed model guide](https://github.com/FastSaltSystem/fastSaltModels/blob/1560906bcaea5153a8f9470f7dd45b8f07b7514b/docs/insulation-fit.md) and [Blender downloads](https://github.com/FastSaltSystem/fastSaltModels/blob/1560906bcaea5153a8f9470f7dd45b8f07b7514b/README.md#open-a-model) |
| Inspect calculation assumptions | [Calculation conventions](calculations/README.md) and [worksheet register](results/2026-12-30/worksheets.md) |
| Find research and project history | [Research studies](research/studies.md), [publication index](publications/index.md), [decision record](decisions/index.md) |
| Follow review comments and resolutions | [WISTR v0.1 review log](collaboration/review-log-v0.1.md) |
| Join the work | [Contributing](CONTRIBUTING.md), [responsibilities](collaboration/contributors.md), [MSU steam-generator project](collaboration/steam-generator-project.md) |

The publication index identifies research and source documents; many original-file links refer to the project owner's local collection. It is a bibliography, not a public document-download library. The selected PDFs and images under **Viewable results** are included in these repositories.

## December review and earlier snapshots

The [30 December review](results/2026-12-30/README.md) follows the six modular steam generators, three pumps and updated vessel layout. It includes 16 P&ID sheets, a [worksheet register](results/2026-12-30/worksheets.md) and open questions about which studies apply to this configuration. The cover image and all six views use fastSaltModels revision `1560906`.

The 15 October collection preserves six coolant P&ID sheets, four absorber sheets, and the three-sheet B3 fuel-maintenance P&ID. The model gallery includes the 14 October control-annex site views and dated reactor, turbine and insulation checkpoints. Each item retains its own revision and limitations; this is not a synchronized engineering release.

The University of Michigan team provides neutronics and related reactor analyses; accident-scenario work is ongoing as reported by the project owner. Michigan State University students are developing the steam-generator concept. See [project status](STATUS.md) for the detailed work record and [shared interfaces](design/interfaces.md) for component relationships.

## Two repositories, one project

| Repository | Owns |
| --- | --- |
| **[fastSalt](https://github.com/FastSaltSystem/fastSalt)** — this repository | Project documentation, calculation sources, P&IDs, research references, shared interfaces and decisions |
| **[fastSaltModels](https://github.com/FastSaltSystem/fastSaltModels)** | Python geometry, Blender generation, model guides and preserved visual checkpoints |

University solver repositories and the student team's repository remain separate workstreams whose sharing arrangements are to be recorded. PMS remains a separate mechanical-simulation tool.

For local development, clone both repositories into the same parent directory:

```sh
git clone https://github.com/FastSaltSystem/fastSalt.git
git clone https://github.com/FastSaltSystem/fastSaltModels.git
```

## Formats and contributions

Project prose lives in Markdown. For [new engineering studies](calculations/README.md), use **Julia with Unitful** for calculations and **Quarto** for reports that open offline in a browser. Add **Pluto** for interactive studies like the [coolant pump power example](calculations/steam-generator/modular-pump/julia-trial/README.md). Existing Hurmet worksheets remain available.

P&IDs use TOML definitions and Python builders. The [shared coolant model](design/engineering/README.md) supplies selected identities and inputs to the P&ID and 3D views. Export to university solvers remains separate.

`results/` contains selected, dated documents with provenance. Ordinary generated `outputs/` remain local and ignored. Public readers can browse without an invitation; contributors propose changes on branches through pull requests to protected `main`.

Code and document licensing choices remain pending. Referenced publications and university contributions retain their original terms and credits. See [contribution guidance](CONTRIBUTING.md) and [publication curation notes](publications/curation-notes.md).
