# Project guidance

This directory owns Python geometry, Blender generation, and model-specific checks. The parent directory is the fastSalt project root.

Start with [README.md](README.md), the relevant guide in `docs/`, and the project’s `../STATUS.md` and `../design/design-basis.md`.

- Keep the Python package name `textual_graphics`. Keep Reactor, Heat Transport, Power Plant and Site builders and checks in each subsystem’s `geometry/` folder. The vessel has separate geometry folders for the caps and covers. Keep common site collections and shared build tools in `geometry/`.
- Run Blender scripts from `geometry/`. Use file-relative paths so builds remain portable.
- Preserve `references/`. Historical checkpoints remain in fastSaltModels. Save a new Blender checkpoint only for a formal design review, version release or explicit user request. Use Compact by default and publish review scenes as release assets. Routine commits and preferred design selections do not authorize a checkpoint.
- Keep the current plant rebuildable from tracked Python and declared source data. Use local, regenerable full-detail intermediates only. Document subsystem inputs and dependencies in [the rebuild guide](docs/plant-rebuild.md).
- Keep generated working models and renders in ignored `outputs/`. Each independent subsystem also gets a local `FirstLook.blend` beside its README through the Compact runner. Follow [D-110](../decisions/index.md#d-110--firstlook-overviews) and [the build guide](docs/plant-rebuild.md#first-look).
- Default new Blender viewing models to Compact through `textual_graphics.blender_detail.save_model`. Preserve full Python geometry, run checks before export and use full inputs for downstream builds. See [Blender detail](docs/blender-detail.md).
- Record geometry changes and their checks in the relevant model guide; update shared design/interface records when affected.
- Distinguish visual checks from structural, thermal, neutronics, or mass-property validation.
- Review and commit related engineering and geometry changes together. Do not discard unrelated changes.
