# Steam generator

**D-096** · [Design](design/README.md) · [Engineering inputs](parameters.toml) · [Parameter audit](design/parameter-audit.md) · [Verification](verification/README.md) · [Subsystem register](../../systems/README.md#steam-generator)

One generator consists of ten identical five-section modules. Each module has removable salt covers and welded water and steam manifolds with two additional inspection ports per manifold. The plant uses six generators in three pairs.

## First look in Blender

Open **`FirstLook.blend`** beside this README. Start with the complete generator, then use Blender’s **Scene** selector at the top right. Each scene has its own camera.

| Scene | View |
| --- | --- |
| 01 | The complete ten-module generator |
| 02 | Upper salt covers, crossovers and gas jumpers |
| 03 | Removable lower salt covers and stepped headers |
| 04 | Water and steam manifolds with inspection plugs, seen from below |
| 05 | One five-section module without its neighbors |
| 06 | Upper tube bends in one section, with the covers and supports hidden |

If you orbit away, choose **View → Cameras → Active Camera** to return to the saved view. The default [Compact build](#build-a-generator) creates or replaces this self-contained local file. Use **Save As** to keep your own edits. A fresh checkout needs one build.

## Where to work

| Question | Start here |
| --- | --- |
| What dimensions and assumptions drive the design? | [Generator parameters](parameters.toml) and [input ownership](design/parameter-audit.md) |
| How do I inspect a module or a complete generator? | [Five-section module](geometry/docs/sg-secondary-access.md) and [ten-module bank](geometry/docs/sg-bank-d096.md) |
| What are the installed volume, flow losses and mass? | [Hydraulics and inventory](calculations/installed-hydraulics/README.md) and [mass and support loads](calculations/installed-mass/README.md) |
| How did we choose this arrangement? | [Counterflow studies](calculations/counterflow/README.md), [shipping and supports](calculations/modular-generator/README.md), [upper covers](calculations/modular-generator/upper-covers/README.md) and [inspection alternatives](calculations/secondary-access/README.md) |
| What work did MSU undertake? | [Capstone brief](design/msu-project.md) and [source workbook](calculations/sources/README.md) |
| What needs another look after a change? | [Change tracker](../../systems/tracking.md), [open findings](../../systems/README.md#steam-generator) and [verification commands](verification/README.md) |

## Build a generator

Run these commands from the repository root with Blender on the search path. The bank build includes the module. Use `module` alone to stop at the five-section assembly.

```sh
python3 geometry/scripts/rebuild_plant.py bank --run
python3 systems/register.py impact --file 'heat-transport/steam-generator/parameters.toml#tube.pitch_mm'
```

The build runner copies the Compact model to `FirstLook.blend` in this folder. Direct Blender script runs only update working outputs. The [bank builder](geometry/build_sg_bank.py) assembles the [module](geometry/build_sg_secondary_access.py) and its [headers](geometry/sg_headers.py). Earlier tube and cover studies supply some of the intermediate geometry. The [build map](../../geometry/models/plant_build.py) records the sequence.

## Interfaces

This folder owns the generator through its local headers, fittings and module supports. The [gallery](../steam-generator-gallery/README.md) places the six banks, connects the common services and supplies the building supports and air ducts. The [coolant circuit](../coolant-circuit/parameters.toml) owns duty, flow, salt temperatures and branch bore. The [insulation record](../../design/engineering/insulation.toml) owns jacket data. The [coolant P&ID](../../design/pids/coolant-system/README.md) covers all three pairs.

Use the [installed studies](calculations/installed-hydraulics/README.md) for the current design. Earlier worksheets preserve the assumptions used to compare options. Keep new source files and tests with the corresponding study. The shared build tools and project register remain at the repository level.

[All Heat transport subsystems](../README.md)
