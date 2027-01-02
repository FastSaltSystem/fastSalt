# Tracking changes to steam generators, coolant circulation and storage

[Steam generator](steam-generator-impact.md) · [Pump](pump-impact.md) · [Circulation](circulation-impact.md) · [Coolant parameters](coolant-parameters.md) · [Subsystem register](README.md) · [Rules](dependencies.toml)

Run these commands from fastSalt with Python 3.11 or later. The tracker reads files and Git history. It needs neither Blender nor a calculation environment.

## Start with the local report

```sh
python3 systems/register.py --local
```

Open `systems/outputs/impact.html`. Choose a worked example or **Working changes**. Expand the build order for each stage and its trigger. Follow the engineering records in order. Rerun the command to refresh the snapshot after editing the repository.

| Example | Input | First Blender stage | Engineering question |
| --- | --- | --- | --- |
| `steam-generator` | Tube dimensions | `tube-layout` | Which saved profiles, sizing, inventory and pressure results need another look? |
| `access` | Secondary inspection ports | `module` | Can the tools still reach the ports past the support frame? |
| `inventory` | Revised inventory results | `coolant-storage` | Does the storage allowance still hold, and do the studies using that inventory agree? |
| `pump` | Standalone pump geometry | `pump` | Do the cavity, rotor, shaft, pedestal and seal records still describe the installed pump? |
| `circulation` | Coolant pipe route | `circulation` | Which saved lengths, losses, pressures and interfaces need checking? |
| [`shaft`](shaft-impact.md) | Pump shaft OD | `pump` | Which mechanical and coastdown checks apply? |
| [`bore`](bore-impact.md) | Main pipe bore | `gallery-d096` and `pump` | What changes the inventory, head and pressure results? |
| [`storage`](storage-impact.md) | TK-401 bare diameter | `coolant-storage` | Does the tank hold the charge and fit the silo? |
| `allowance` | TK-401 freeboard fraction | None until new results are adopted | How much working capacity remains? |
| `seals` | Installed pump seal connections | `pumps` | Do the seal headers, regulator connections and P&ID agree? |

The [model build map](README.md#maintaining-the-register) gives the actual order. For a change confined to tube dimensions, 14 of 29 stages need rebuilding. The pump **installation** stage reruns to reconnect the gallery. The standalone pump model stays unchanged. Check the effect on pump duty separately.

The inventory is a useful example of the engineering handoff. Changing Blender geometry does not rewrite the stored profiles or routes. Check them first, then rerun the inventory study. If you adopt new inventory results, run the tracker again. The new results trigger the storage build. Shared pressure inputs also carry source hashes that require review before adopting new values.

## Unresolved findings

[The inconsistency register](inconsistencies.md) tracks differences found while reviewing the design. Use `python3 systems/register.py affected coolant-storage` to see associated open IDs, or open `systems/outputs/inconsistencies.html` after a local refresh. Parameter checks only establish agreement with the indicated reference. [D-101](../decisions/index.md#d-101--resolving-design-inconsistencies) governs corrections and design changes.

## Steam generator inputs

The `passages` action reruns the [installed salt study](../heat-transport/steam-generator/calculations/installed-hydraulics/README.md) for cover, elbow, hydraulic or storage changes. Reconcile its source hashes and input studies first. Check the storage margin before adopting a new tank or pressure schedule. An edit to a water-side inspection opening alone does not change this calculation.

The [generator record](../heat-transport/steam-generator/parameters.toml) drives the [tube example](steam-generator-impact.md). Try these individual changes from the repository root.

```sh
python3 systems/register.py impact --file 'hub:heat-transport/steam-generator/parameters.toml#tube.pitch_mm'
python3 systems/register.py impact --file 'hub:heat-transport/steam-generator/parameters.toml#secondary.water.inspection_id_mm'
python3 systems/register.py impact --file 'hub:heat-transport/steam-generator/parameters.toml#thermal.contact_W_m2K'
```

Tube pitch starts at the tube layout and reaches the inventory and pressure studies. Inspection bore starts at the module and calls for tool access and mass checks. Thermal contact conductance requires calculation review only. For an array such as the reduced header bores, request the whole file. See the [parameter audit](../heat-transport/steam-generator/design/parameter-audit.md) for the separate tee and installed cases.

## Coolant checks

The [parameter register](coolant-parameters.md) identifies the shared inputs, derived quantities and retained snapshots. The **Parameter checks** tab compares working files, independently of the selected Git comparison. The optional local Blender export adds a separate check. Use `--check` to flag differences in the tracked sources. Use `--local` to inspect them. Neither command updates the engineering values.

A pump-row spacing change affects both `circulation` and `gas-services`. A shared header change affects both `gallery-d096` and `circulation`. A change to a saved duty worksheet requires checking its source hash and adopted values. The geometry changes only when you change the model inputs. A change to a study or its published result can trigger downstream checks without a Blender rebuild.

## Check actual edits or a proposed change

```sh
python3 systems/register.py impact changes
python3 systems/register.py impact steam-generator
python3 systems/register.py impact pump
python3 systems/register.py impact circulation
python3 systems/register.py impact seals
python3 systems/register.py impact --file heat-transport/steam-generator/geometry/build_sg_secondary_access.py
python3 systems/register.py impact --file heat-transport/steam-generator/geometry/sg_dimensions.py --file heat-transport/coolant-storage/calculations/coolant-inventory-results.json --json
```

The tracker compares the working tree with `HEAD`, including staged, unstaged and untracked nonignored files. To include branch commits use `--base origin/main`. The build graph comes from the working copy of [plant_build.py](../geometry/models/plant_build.py).

Pass repository-relative paths to `--file`. Use repeated arguments to combine edits. The rules and reports retain `models:` for paths under `geometry/` and `hub:` for project-root paths. Both forms work as inputs. Use `--json` for the ordered plan.

## Check a single parameter

Choose a field by appending its TOML path after `#`. The first command isolates the shaft. The second combines two tank changes.

```sh
python3 systems/register.py impact --file 'hub:heat-transport/coolant-circuit/parameters.toml#pump_geometry.shaft_od_mm'
python3 systems/register.py impact \
  --file 'hub:heat-transport/coolant-storage/parameters.toml#equipment.TK-401.bare_diameter_m' \
  --file 'hub:heat-transport/coolant-storage/parameters.toml#capacity_screen.freeboard_fraction'
```

**Working changes** compares parsed TOML values with the selected Git revision. When all changed values in a file are recognized numeric fields, their build and review lists are combined. A shaft edit reaches bearings and coastdown. A main bore edit also reaches the charge, pump duty and pressure calculations. Both require reviewing the saved pressure fingerprint because it covers the full circulation input set.

An added, removed or unrecognized key, a unit edit, or a comment-only edit retains the whole-file plan. A plain `--file` always requests that broader review. An unrecognized explicit field appears under **No rule**. Missing or malformed required sources can block validation until corrected.

## Interpret the results

* **Rebuild** follows the current plant's stage dependencies. The report excludes historical targets. For one starting stage, preview the runner's `--from` command and check that the reused inputs are current. Multiple independent branches require checking the full build or coordinating the branches.
* **Check inputs** identifies saved dimensions and measurements that need comparison with the new model.
* **Recalculate** identifies studies to rerun if the edit changes their assumptions. **Review** identifies decisions, drawings, reports and interfaces that need judgment. Review source revisions before publishing. In particular, the earlier counterflow studies and installed gallery use different crossover counts.
* **No rule** or **only build dependencies** means the tracker cannot establish the full effect. Check those files manually. If a registered input is removed, validation can stop with a missing-source error. Update the reference and its rules together.

Other sources use file-level tracking. A port edit that also changes fluid volume requires checking the inventory even if the access example omits it. The plan records potential effects by path. The separate parameter comparison checks selected values. Neither step certifies results, rewrites drawings or runs the proposed work. The existing `affected SUBSYSTEM` command still lists direct neighboring systems without a model checkout.

## Extend the rules

1. Assign stages to subsystems in [subsystems.toml](subsystems.toml). Every current stage builder is identified from the local Python build map. Add shared helpers and shared project files under `[build]` in [dependencies.toml](dependencies.toml) at their first affected stages.
2. Add a work record with an owner, action, title, linked record and reason. Use `stages` for direct geometry edits, `inputs` for individual source files and `after` for upstream engineering actions. The linked script of each recalculation is itself a trigger. The shared coolant record supplies the adoption review with its current list of pinned sources. Review links between subsystems can be reciprocal. Work dependencies must be acyclic.
3. For a numeric input, add a `[[parameters]]` entry giving its hub TOML file, dotted keys, direct tasks and optional starting stages. Include every direct engineering check for these keys. The tracker follows downstream dependencies and skips general builder triggers for an isolated field.
4. Add examples and tests for both expected and unexpected effects. Refresh the generated guide and example, then run the checks.

```sh
python3 systems/register.py --write
python3 systems/register.py --check
python3 -B -m unittest discover -s systems
```

The planner comparison test runs the local geometry planner for all current stages without Blender. The register itself parses the build map without executing it.
