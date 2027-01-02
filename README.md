# Fast Salt System

An open research and design project investigating conversion of spent nuclear fuel into salt fuel, its use in the **Wielenga Innovation Salt Tank Reactor (WISTR)**, and the associated fuel processing and steam power plant.

**[WISTR design review v0.2](results/2027-01-02/README.md)** · [One-page overview](results/2027-01-02/WISTR-review.pdf) · [Offline review ZIP](https://github.com/FastSaltSystem/fastSalt/releases/download/v0.2/WISTR-review-v0.2.zip) · [FirstLook.zip](https://github.com/FastSaltSystem/fastSalt/releases/download/v0.2/FirstLook.zip) · [All results](results/README.md) · [Contribute](CONTRIBUTING.md)

![Turbine hall, six-generator gallery and reactor building](results/2027-01-02/views/plant.jpg)

*2 January 2027. The gallery between the turbine hall and reactor building houses three pairs of steam generators. [See inside the plant](results/2027-01-02/README.md#views-of-the-installed-model).*

## For outside reviewers

**Review in a browser.** Download [WISTR-review-v0.2.zip](https://github.com/FastSaltSystem/fastSalt/releases/download/v0.2/WISTR-review-v0.2.zip), extract it and open **index.html**. The package includes 10 model views, 16 drawing sheets, two D-096 reports, 83 worksheet previews, the subsystem register and 15 open findings. The [v0.1 review](results/2026-12-30/README.md) preserves the earlier D-093 baseline.

**Explore the 3D models.** Extract [FirstLook.zip](https://github.com/FastSaltSystem/fastSalt/releases/download/v0.2/FirstLook.zip) and open the top-level **FirstLook.blend**. Start with scene 11 for the plant, 20 for the open reactor building and 30 for the steam generator gallery. The [scene index](results/2027-01-02/Scenes.txt) lists all 150 scenes across 18 files. The source ZIP includes the builders. Follow the steps below to generate the models yourself.

### Generate the Blender files

1. Install **Python 3.11 or later** and **Blender 5.2**. We tested Blender 5.2.2 LTS.
2. On the [fastSalt repository page](https://github.com/FastSaltSystem/fastSalt), select the branch or tag containing these instructions, choose **Code → Download ZIP** and extract it. You can also [clone the repository](#working-from-one-checkout).
3. Open a terminal in the extracted folder containing this README and the `geometry` directory. Run one of the following commands. On Windows, use `py -3` in place of `python3`.

**Whole plant and all subsystem views** (18 files)

```sh
python3 geometry/scripts/rebuild_plant.py plant --run
```

Open **`FirstLook.blend`** beside this README. In Blender’s **Scene** selector, choose **11** for the whole plant, **20** for the open reactor building, **16** for the pumps or **30** for the open steam generator gallery.

**Steam generator only** (a smaller first build)

```sh
python3 geometry/scripts/rebuild_plant.py bank --run
```

Open **`heat-transport/steam-generator/FirstLook.blend`**. The [steam generator guide](heat-transport/steam-generator/README.md#first-look-in-blender) describes its six scenes.

If the build cannot find Blender, append `--blender "/full/path/to/blender"` to the command, using the path to your Blender executable. Rebuilding replaces the generated files. Use **Save As** to keep your own edits. See the [build and verification guide](geometry/docs/plant-rebuild.md#first-look) for details.

## Start here

[Reactor](reactor/README.md) · [Heat transport](heat-transport/README.md) · [Steam power plant](power-plant/README.md) · [Buildings and services](site/README.md) · [Fuel cycle](fuel-cycle/README.md) · [Build the local Blender files](geometry/docs/plant-rebuild.md#first-look)

Start with [Heat transport](heat-transport/README.md) for the five subsystem guides and the commands that build their Blender overviews. The [coolant circuit](heat-transport/coolant-circuit/README.md) shows how the equipment connects. The [storage guide](heat-transport/coolant-storage/README.md) shows the tank, transfer connections and capacity.

| I want to… | Start with |
| --- | --- |
| Find a subsystem and what a change affects | [Subsystem register](systems/README.md) · [Change tracker](systems/tracking.md) · [Steam generator example](systems/steam-generator-impact.md) · [Pump and circulation parameters](systems/coolant-parameters.md) |
| Understand the system | [System overview](design/system-overview.md) and [design basis](design/design-basis.md) |
| Read the coolant, absorber or fuel-maintenance P&IDs | [v0.2 drawing sets](results/2027-01-02/README.md#drawings-in-this-review) |
| See the power cycle | [Power Plant studies and six Blender views](power-plant/README.md) · [Motor-driven feed-pump cycle diagram](results/README.md#steam-power-cycle--11-october-2026) |
| See or rotate the mechanical models | [Model gallery](geometry/results/README.md) · [Build the plant](geometry/docs/plant-rebuild.md) · [Earlier checkpoints](geometry/README.md#open-a-model) |
| Inspect calculation assumptions | [Calculation conventions](calculations/README.md) and [worksheet register](results/2027-01-02/worksheets.md) |
| Find research and project history | [Research studies](research/studies.md), [publication index](publications/index.md), [decision record](decisions/index.md) |
| See discrepancies, decisions needed and closure evidence | [Inconsistency register](systems/inconsistencies.md) · [Correction policy](decisions/index.md#d-101--resolving-design-inconsistencies) |
| Follow review comments and resolutions | [v0.2 review log](collaboration/review-log-v0.2.md) · [v0.1 review log](collaboration/review-log-v0.1.md) |
| Join the work | [Contributing](CONTRIBUTING.md), [responsibilities](collaboration/contributors.md), [MSU steam-generator project](heat-transport/steam-generator/design/msu-project.md) |

The publication index identifies research and source documents; many original-file links refer to the project owner's local collection. It is a bibliography, not a public document-download library. The selected PDFs and images under **Viewable results** are included in these repositories.

## December review and earlier snapshots

The [30 December review](results/2026-12-30/README.md) follows the six modular steam generators, three pumps and updated vessel layout. It includes 16 P&ID sheets, a [worksheet register](results/2026-12-30/worksheets.md) and open questions about which studies apply to this configuration. The cover image and all six views use fastSaltModels revision `1560906`.

The 15 October collection preserves six coolant P&ID sheets, four absorber sheets, and the three-sheet B3 fuel-maintenance P&ID. The model gallery includes the 14 October control-annex site views and dated reactor, turbine and insulation checkpoints. Each item retains its own revision and limitations; this is not a synchronized engineering release.

The University of Michigan team provides neutronics and related reactor analyses; accident-scenario work is ongoing as reported by the project owner. Michigan State University students are developing the steam-generator concept. See [project status](STATUS.md) for the detailed work record and [shared interfaces](design/interfaces.md) for component relationships.

## Working from one checkout

This repository includes [geometry](geometry/README.md), [engineering inputs](design/engineering/README.md), [calculations](calculations/README.md) and [P&IDs](design/pids/coolant-system/README.md). A design change can be reviewed in one pull request.

```sh
git clone https://github.com/FastSaltSystem/fastSalt.git
cd fastSalt
python3 systems/register.py --check
python3 geometry/scripts/rebuild_plant.py plant --check
```

The two `--check` commands verify the inputs without generating models. To [generate the Blender files](#generate-the-blender-files), replace `--check` with `--run` on the `rebuild_plant.py` command. See the [D-096 verification guide](geometry/docs/consolidation.md) for the geometry comparison. The [original models repository](https://github.com/FastSaltSystem/fastSaltModels) preserves earlier history, releases and Blender checkpoints. The current build needs only this checkout.

University solver and student projects remain separate. PMS remains a separate mechanical simulation tool.

## Formats and contributions

Project prose lives in Markdown. For [new engineering studies](calculations/README.md), use **Julia with Unitful** for calculations and **Quarto** for reports that open offline in a browser. Add **Pluto** for interactive studies like the [coolant pump power example](heat-transport/coolant-pump/calculations/modular-pump/julia-trial/README.md). Existing Hurmet worksheets remain available.

P&IDs use TOML definitions and Python builders. The [shared coolant model](design/engineering/README.md) supplies selected identities and inputs to the P&ID and 3D views. Export to university solvers remains separate.

`results/` contains selected, dated documents with provenance. Ordinary generated `outputs/` remain local and ignored. Public readers can browse without an invitation; contributors propose changes on branches through pull requests to protected `main`.

Code and document licensing choices remain pending. Referenced publications and university contributions retain their original terms and credits. See [contribution guidance](CONTRIBUTING.md) and [publication curation notes](publications/curation-notes.md).
