# Fast Salt System models

Open `FirstLook.blend` beside each subsystem README after a [local build](docs/plant-rebuild.md#first-look). The [register](../systems/README.md) links to the guides.

[Reactor](../reactor/README.md), [Heat transport](../heat-transport/README.md), [Power Plant](../power-plant/README.md) and [Buildings and services](../site/README.md) own their model builders and checks. Run shared build commands from this directory. The site collection helper, plant assembly and generated models stay here.

[Six installed steam generators with D-096 manifolds](../heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md) · [D-093 insulation and lifting views](../reactor/vessel/insulated-covers/geometry/docs/insulation-fit.md)

Build and review the plant from the [fastSalt project](../README.md). Start with the [clean build and D-096 comparison](docs/consolidation.md) or use the [subsystem register](../systems/README.md) to select a smaller build. Run the commands on this page from `geometry/`.

**[Browse the model gallery](results/README.md)** · **[Open a saved Blender model](#open-a-model)** · **[Contribute](CONTRIBUTING.md)**

![Provisional plant layout with the reactor building, turbine hall and control annex](results/2026-10-15/control-annex/site.png)

*Control-annex site draft, 14 October 2026; published in the 15 October review snapshot. Roofs and walls are selectively hidden to show equipment. Building envelopes and equipment details are provisional.*

## Start here

| I want to… | Go to |
| --- | --- |
| See the plant, reactor, insulation and turbine equipment | [Model gallery with dated captions](results/README.md) |
| Understand the system and its P&IDs | [Project hub](https://github.com/FastSaltSystem/fastSalt) |
| Rotate and inspect a saved model | [Opening a Blender checkpoint](#open-a-model) |
| Modify a component or rebuild a scene | [Model source guides](#edit-and-build) |
| Suggest or contribute a change | [Contribution workflow](CONTRIBUTING.md) |

## Open a model

The gallery can be read without installing software. To rotate or inspect the geometry, install Blender and download a saved `.blend` file using **Download raw file** on its GitHub file page, then open it in Blender. These scenes were developed with Blender 5.2; other versions have not been verified here.

| Saved checkpoint | What it contains |
| --- | --- |
| [Six installed steam generators — 31 December](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/sg-gallery-d096-2026-12-31/README.md) | [D-096 gallery](../heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md) with all 60 modules, removable salt covers and inspection ports. Scene 11 includes the full plant. |
| [Preferred five-section steam generator — 31 December](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/sg-secondary-access-2026-12-31/README.md) | D-096 retains welded water and steam manifolds and adds [two inspection ports per manifold](../heat-transport/steam-generator/geometry/docs/sg-secondary-access.md). Both sets of removable salt covers remain. |
| [Lower cover checkpoint — 31 December](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/sg-lower-covers-2026-12-31/README.md) | D-095 combines the [lower covers with integral elbows and removable bolts](../heat-transport/steam-generator/geometry/docs/sg-lower-covers.md) with the D-094 upper covers. [Assembly movie](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/sg-lower-covers-2026-12-31/assembly.mp4). |
| [Upper cover checkpoint — 31 December](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/sg-tapped-2026-12-31/WISTR-tapped.blend) | D-094 introduced [removable upper covers and retained studs](../heat-transport/steam-generator/geometry/docs/sg-removable.md). This earlier file retains the lower inspection tees. |
| [Complete site with turbine equipment — 12 October](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/turbine-equipment-2026-10-12/fast-salt-site.blend) | Reactor installation, turbine machinery and piping; approximately 65 MB. Predates the later tank bay and control annex. |
| [Reactor and insulation — 11 October](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/wistr-insulated-installation-2026-10-11/reactor/wistr-reactor-study.blend) | Isolated reactor with fitted insulation and side air connections. |
| [Maintenance installation — 12 October](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/wistr-maintenance-2026-10-12/wistr-installation.blend) | Maintenance and utility layout at that checkpoint. |
| [All preserved baselines](https://github.com/FastSaltSystem/fastSaltModels/tree/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/) | Earlier revisions, reports and hash manifests. |

Use the middle mouse button to orbit, the wheel to zoom, and Shift + middle mouse to pan. The Outliner controls which collections are visible. Cutaway views deliberately hide parts of the model.

The more recent control-annex **images** are published in the gallery. Its complete scene is generated locally at `outputs/site-control-annex/fast-salt-control-annex.blend`; it is not included in this review snapshot. The earlier downloadable model is labeled by its own date.

## Edit and build

Start with the [subsystem map and rebuild guide](docs/plant-rebuild.md). Run `python3 scripts/rebuild_plant.py --list` for the subsystem targets or `python3 scripts/rebuild_plant.py --check` to check the declared source inputs. The [checkpoint policy](CONTRIBUTING.md#blender-checkpoint-policy) reserves saved scenes for formal reviews, releases and explicit requests.

Build the [standalone five-section steam generator module](../heat-transport/steam-generator/geometry/docs/sg-secondary-access.md#rebuild) with `python3 scripts/rebuild_plant.py module --run`. The eight stages use only this repository, Python and Blender. Open `outputs/sg-secondary-access/WISTR-secondary-access.blend`.

Build the [standalone D-096 ten-module steam generator](../heat-transport/steam-generator/geometry/docs/sg-bank-d096.md) with `python3 scripts/rebuild_plant.py bank --run`. This adds one stage to the preferred module and produces a four-scene model without the gallery.

Build the [independent steam generator gallery](docs/plant-rebuild.md#standalone-six-generator-gallery) with `python3 scripts/rebuild_plant.py gallery-d096 --run`. It includes all six preferred generators, frames, air systems, enclosure and gallery piping. Open scene 10 for the interior or scene 16 for the exposed banks.

Build the [empty reactor building](../site/reactor-building/structure/geometry/docs/reactor-building.md) with `python3 scripts/rebuild_plant.py reactor-building --run`. It takes one stage and needs no other models. Open scene 03 for the shell and dome or scene 04 for the catwalk and stair.

Build the [site and service buildings](../site/service-buildings/geometry/docs/site-buildings.md) with `python3 scripts/rebuild_plant.py site-buildings --run`. Open scene 02 for the two rooms and receiving apron or scene 03 for the curved edge shared with the reactor drum.

Build the [reactor vessel and well](../reactor/vessel/geometry/docs/vessel-well.md) with `python3 scripts/rebuild_plant.py vessel-well --run`. This one-stage model omits attached equipment and services. Open scene 02 for the vessel alone or scene 06 for a cutaway.

Build [vessel cooling](../reactor/vessel-cooling/geometry/docs/vessel-cooling.md) with `python3 scripts/rebuild_plant.py vessel-cooling --run`. Scene 02 shows the fins, scene 03 separates the baffles in section and scene 06 shows the cooling passages around the vessel.

Build the [independent reactor core](../reactor/core/geometry/docs/reactor-core.md) with `python3 scripts/rebuild_plant.py reactor-core --run`. Scene 01 exposes the six sectors, scene 05 shows the coolant passages and scene 07 shows the tubing supports installed in D-096.

Build the [six sector caps and plugs](../reactor/vessel/sector-caps/geometry/docs/sector-caps.md) with `python3 scripts/rebuild_plant.py sector-caps --run`. Scene 04 isolates the plug and fasteners. Scenes 05 and 06 show the fuel tank sector supports separately.

Build the [six insulation covers, lifting hardware and fixed exhaust jacket](../reactor/vessel/insulated-covers/geometry/docs/insulation-fit.md#standalone-covers) with `python3 scripts/rebuild_plant.py insulated-covers --run`. Open scene 02 to see one cover lifted or scene 05 to inspect the underside.

Build the [absorber system](../reactor/absorber/geometry/docs/absorber-system.md) with `python3 scripts/rebuild_plant.py absorber-system --run`. Scene 02 shows the six internal tanks and twelve reservoirs. Scene 04 isolates one tank with its paired connections.

Build the [fuel maintenance system](../reactor/fuel-maintenance/geometry/docs/fuel-maintenance.md) with `python3 scripts/rebuild_plant.py fuel-maintenance --run`. Scene 02 shows the services and scene 04 cuts away a tank to show its compartments and tubing.

Build the [reactor building and site](../site/reactor-building/geometry/docs/reactor-site.md) with `python3 scripts/rebuild_plant.py reactor-site --run`. Open scene 01 for the building interior or scene 04 for the vessel and catwalk.

Build the [three coolant loops and pump row](../heat-transport/coolant-circuit/geometry/docs/coolant-circulation.md) with `python3 scripts/rebuild_plant.py circulation --run`. This builds the pump and the six-view circulation model from source without the reactor building or gallery.

Build [Gas Services](../site/gas-services/geometry/docs/gas-services.md) with `python3 scripts/rebuild_plant.py gas-services --run`. Scene 03 labels the shared nitrogen supply, separate return lines and six pump connections. Scene 04 shows all three installed room feeds from H-601.

Build the [standalone turbine plant](../power-plant/geometry/docs/turbine-equipment.md#standalone-d-096-turbine-plant) with `python3 scripts/rebuild_plant.py turbine-d096 --run`. This one-stage build uses the shared equipment sizing data and needs no existing Blender files.

[Compact](docs/blender-detail.md) is the standard Blender viewing model. The gallery, installation and site builders simplify supported pipe meshes at export. Use `-- --detail full` to save full geometry with a separate filename.

The current plant starts from source. Historical workflows may require earlier outputs or [preserved checkpoints](#open-a-model).

| Work | Guide | Editable definition / builder |
| --- | --- | --- |
| WISTR reactor, sectors, handling and services | [Reactor study](../reactor/core/geometry/docs/reactor-study.md) | [Parameters](models/wistr_reactor.py) / [builder](../reactor/core/geometry/build_reactor.py) |
| Current five-level insulation cassette | [T-grid insulation](../reactor/vessel/insulated-covers/geometry/docs/tgrid-insulation-cover.md) | [Parameters](models/wistr_tgrid_cover.py) / [builder](../reactor/vessel/insulated-covers/geometry/build_tgrid_cover.py) |
| Reactor-building installation | [Installation](../site/reactor-building/geometry/docs/installation.md) | [Parameters](models/wistr_installation.py) / [builder](../site/reactor-building/geometry/build_wistr.py) |
| Site and turbine equipment | [Site study](../site/service-buildings/geometry/docs/site-study.md), [turbine detail](../power-plant/geometry/docs/turbine-equipment.md) | [Site definition](models/wistr_site.py) / [builder](../power-plant/geometry/build_site.py) |
| Coolant P&ID tags and nitrogen routing | [Coolant coverage](docs/coolant-pid-3d.md) | [Parameters](models/wistr_coolant_pid_draft.py) / [builder](../heat-transport/coolant-circuit/geometry/build_coolant_pid_draft.py) |
| Attached control annex | [Annex guide](../site/service-buildings/geometry/docs/control-annex.md) | [Parameters](../site/service-buildings/geometry/wistr_control_annex.py) / [builder](../site/service-buildings/geometry/build_control_annex.py) |
| Python assemblies and TOML exchange | [Assembly models](docs/assembly-models.md) | [Coolant authoring](models/coolant_assembly.py) / [resolver](scripts/resolve_coolant.py) |
| PMS examples and motion | [PMS adapter](docs/pms-adapter.md) | [Python package](src/textual_graphics/) |

Other design variants remain in [docs](docs/) and the Git history. The former repository name was `TextualGraphics`; the Python package is still `textual_graphics`.

## Files and review status

- `models/`, `src/`, `scripts/`: editable geometry, builders and checks.
- `docs/`, `references/`: model explanations and preserved source drawings.
- [Historical checkpoints](https://github.com/FastSaltSystem/fastSaltModels/tree/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/) remain in fastSaltModels. Use `baselines/` only for local comparisons.
- `results/`: selected dated previews with provenance, viewable on GitHub.
- `outputs/`: local generated scenes and renders, ignored by Git.

The models describe visual geometry. Geometry checks do not establish structural, thermal, neutronics or equipment performance. Captions retain the date and scope of each view; the gallery is not one synchronized engineering release. Code and document licensing choices remain pending in the project hub.
