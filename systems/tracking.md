# Tracking changes to steam generators, coolant circulation and storage

[Steam generator](steam-generator-impact.md) · [Pump](pump-impact.md) · [Circulation](circulation-impact.md) · [Coolant parameters](coolant-parameters.md) · [Subsystem register](README.md) · [Rules](dependencies.toml)

Run these commands from fastSalt with Python 3.11 or later and fastSaltModels alongside it. The tracker reads files and Git history. It needs neither Blender nor a calculation environment.

## Start with the local report

```sh
python3 systems/register.py --local
```

Open `systems/outputs/impact.html`. Choose a worked example or **Working changes**. Expand the build order for each stage and its trigger. Follow the engineering records in order. Rerun the command to refresh the snapshot after editing either checkout.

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
python3 systems/register.py impact --file models:scripts/build_sg_secondary_access.py
python3 systems/register.py impact --file models:scripts/sg_dimensions.py --file hub:calculations/reactor/coolant-inventory-results.json --json
```

`changes` compares fastSalt against its HEAD and fastSaltModels against the register pin. This includes staged, unstaged and untracked, nonignored files. To check a branch including its commits, supply `--hub-base origin/main` and/or `--models-base origin/main` as appropriate. These options change the comparison only. The dependency graph always comes from the model pin. Use `--models /path/to/fastSaltModels` for a different checkout.

For a proposal, prefix each repository-relative path with `models:` for fastSaltModels or `hub:` for fastSalt. Use repeated `--file` arguments for a combined plan. Include all applicable inputs when editing several aspects together. `--json` returns the ordered build and engineering tasks for other tools.

## Check a single parameter

Choose a field by appending its TOML path after `#`. The first command isolates the shaft. The second combines two tank changes.

```sh
python3 systems/register.py impact --file 'hub:design/engineering/coolant-system.toml#pump_geometry.shaft_od_mm'
python3 systems/register.py impact \
  --file 'hub:design/engineering/coolant-storage.toml#equipment.TK-401.bare_diameter_m' \
  --file 'hub:design/engineering/coolant-storage.toml#capacity_screen.freeboard_fraction'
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

1. Assign stages to subsystems in [subsystems.toml](subsystems.toml). Every current stage builder is identified from the pinned Python build map. Add shared helpers and cross-repository files under `[build]` in [dependencies.toml](dependencies.toml) at their first affected stages.
2. Add a work record with an owner, action, title, linked record and reason. Use `stages` for direct geometry edits, `inputs` for individual source files and `after` for upstream engineering actions. The linked script of each recalculation is itself a trigger. The shared coolant record supplies the adoption review with its current list of pinned sources. Review links between subsystems can be reciprocal. Work dependencies must be acyclic.
3. For a numeric input, add a `[[parameters]]` entry giving its hub TOML file, dotted keys, direct tasks and optional starting stages. Include every direct engineering check for these keys. The tracker follows downstream dependencies and skips general builder triggers for an isolated field.
4. Add examples and tests for both expected and unexpected effects. Refresh the generated guide and example, then run the checks.

```sh
python3 systems/register.py --write
python3 systems/register.py --check
python3 -B -m unittest discover -s systems
```

The planner comparison test runs the model checkout's Python build planner without Blender when the checkout is at the pinned commit. The normal register commands parse the pinned build map without importing or executing it.
