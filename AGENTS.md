# Project guidance

[Buildings and services](site/README.md) owns the building, structure, shared gas services and service rooms. [Fuel cycle](fuel-cycle/README.md) owns the shared source review. Both fuel cycle areas use the service buildings view. Use repository-relative file paths in the subsystem register.

The [Power Plant](power-plant/README.md) owns the steam cycle, steam and feedwater piping studies, turbine hall and its two connections to the gallery. Keep the common turbine interface in `power-plant/geometry/turbine_interface.py` and the gallery branches in Heat Transport.

The [Reactor subsystems](reactor/README.md) own their studies, P&IDs and geometry. Keep sector caps and insulated covers under the vessel. Shared insulation inputs stay in `design/engineering/insulation.toml`.

The five [Heat transport subsystems](heat-transport/README.md) own their studies and geometry. Keep shared circuit, storage and generator parameters in their respective subsystem folders. The coolant P&ID stays in `design/pids/coolant-system/`. Shared geometry tools and build guides live under `geometry/`. Read `geometry/AGENTS.md` before changing models.

Start with [README.md](README.md) and [STATUS.md](STATUS.md). Consult the relevant design, interface, calculation, and decision records before changing shared assumptions.

- Follow [D-101](decisions/index.md#d-101--resolving-design-inconsistencies). Correct clear discrepancies at the source as found and verify downstream changes. Discuss changes to the adopted design with the project owner first. Preserve and label superseded studies. Update [open findings](systems/inconsistencies.toml) with sources, affected subsystems and closure evidence. Run `python3 systems/register.py --write` and `--check` after edits.
- Maintain prose in Markdown. Follow `calculations/README.md` for new engineering studies. Use Julia with Unitful for calculations, Quarto for self-contained HTML reports and Pluto when interaction helps. Share one tested calculation between views. Preserve prior worksheets and avoid duplicate implementations.
- Preserve source provenance, historical design revisions, author credits, and original publication files.
- Record cross-component decisions in `decisions/index.md`; update `STATUS.md` when work changes status.
- Distinguish reported research, design targets, provisional assumptions, and visual geometry. Do not infer new research results from graphics.
- Keep generated working outputs out of Git. Preserve named deliverable snapshots deliberately.
- Review related calculations and geometry together in a single pull request. Do not discard unrelated changes.
