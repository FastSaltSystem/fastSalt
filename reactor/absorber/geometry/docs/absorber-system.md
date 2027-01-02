# Absorber system

The six tank bodies use the [W11](../../../../publications/index.md#w11) inside width of 57.15 mm and 2 mm walls. See the [core plan](../../../../geometry/outputs/reactor-core/plan.png) and [clearance detail](../../../../geometry/outputs/reactor-core/interface.png). Each 62 mm lower inlet collar extends 0.425 mm past each flat tank face. Each hollow tank has a single full-height 1 mm steel divider. Its approximate 880 mm radius comes from [W10 Figure 81](../../../../publications/index.md#w10). See [INC-026](../../../../systems/inconsistencies.md#inc-026) for the volume comparison.

[Core scene 14](../../../../geometry/outputs/reactor-core/inner-ends.png) shows the six inner faces at 60 mm. The primary pair is centered at 470.75 mm. The secondary gas and salt connections are at 1,812.5 and 1,867.5 mm radius. The 1,840 mm long tank ends at the active core radius. Its 3,400 mm height excludes both axial reflectors. The two attached reflector pieces match the overall tank width. [Core scene 15](../../../../geometry/outputs/reactor-core/absorbers.png) shows all six assemblies. See the [volume comparison](../../calculations/README.md#chamber-volume-comparison).

[Compact model](../../../../geometry/outputs/absorber-system/WISTR-absorber-system.blend) · [Full model](../../../../geometry/outputs/absorber-system/WISTR-absorber-system-full.blend) · [Build checks](../../../../geometry/outputs/absorber-system/checks.json)

Open **02 | Internal tanks and reservoirs** to see all six radial absorber tanks and the twelve hot-plenum reservoirs. Open **05** for a section through Tank 1. Teal identifies the inner primary chamber and blue the outer secondary chamber. Colors identify spaces regardless of salt level. [Core scene 13](../../../../geometry/outputs/reactor-core/divider.png) shows the divider in gold at true thickness.

| Scene | What to look for |
| --- | --- |
| [01 · Absorber system](../../../../geometry/outputs/absorber-system/overview.png) | The twelve catwalk modules, their connections, plugs and internal equipment |
| [02 · Internal tanks and reservoirs](../../../../geometry/outputs/absorber-system/interior.png) | All six tanks, tube braces, tubes and reservoirs |
| [03 · Complete services](../../../../geometry/outputs/absorber-system/services.png) | Both shared headers, all 24 branches and the service lines to the building interface |
| [04 · One tank and two reservoirs](../../../../geometry/outputs/absorber-system/station.png) | Both bottom connections, the reservoir maintenance lines and the common plug |
| [05 · Chamber section](../../../../geometry/outputs/absorber-system/chambers.png) | One divider with a bottom salt inlet and top gas connection on each side |
| [06 · Reflectors and tube braces](../../../../geometry/outputs/absorber-system/outer-end.png) | The 250 mm top strip and 300 mm radial piece meet the tank. The three braces support the tubes. |
| [07 · Gas passages](../../../../geometry/outputs/absorber-system/top-reflector.png) | Two 25 mm tubes pass through 26 mm openings in the top strip. |

## Build

Run from `geometry/` with the shared [absorber P&ID](../../design/pid/absorber-system.toml) in place. The first command starts with empty outputs. The second also renders the previews.

```sh
python3 scripts/rebuild_plant.py absorber-system --run
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../reactor/absorber/geometry/build_absorber_system.py
```

The [builder](../build_absorber_system.py) uses the [reactor dimensions](../../../../geometry/models/wistr_reactor.py), [installation datum and module envelopes](../../../../geometry/models/absorber_layout.py) and catwalk layout. It generates temporary spider geometry for the fastener interfaces. The saved model contains only the absorber equipment in the installed pose. The [vessel and well](../../../vessel/geometry/docs/vessel-well.md) own the spider and vessel supports. The building owns the catwalk and grating.

The [site](../../../../site/reactor-building/geometry/docs/reactor-site.md) imports the ten Full equipment collections once. The close-up shares the original objects. To refresh just this assembly and its five downstream stages, use `python3 scripts/rebuild_plant.py plant --from absorber-system --run`. If interfaces with other equipment change, refresh their source stages as well.

## Verification

The earlier D-096 plant included 676 absorber meshes. Its equipment filter omitted the 174 internal meshes in the detailed maintenance study. The new model retains both sets.

| Reference | Meshes compared |
| --- | ---: |
| D-096 plugs and fasteners, catwalk modules, gas connections, maintenance equipment and distribution lines | 676 |
| Six tank envelopes, 96 reservoir parts, 54 internal tubing and strip parts, 18 tube braces | 174 |
| Top and radial reflector pieces | 12 |
| Total | 862 |

Compare the Full model to a saved v0.2 plant. Add `--installed` and the path to a regenerated plant only after a full update. Omit the -full suffix on the files to check Compact.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../reactor/absorber/geometry/check_absorber_system.py -- \
  outputs/absorber-system/WISTR-absorber-system-full.blend \
  /path/to/v0.2/WISTR-gallery-D096-full.blend
```

The [checker](../check_absorber_system.py) verifies tank limits, chamber spans, the reflectors and 24 openings. The 808 retained meshes match v0.2 in Compact and Full. Six tank bodies, twelve collars and twenty-four lines changed. The twelve reflector pieces are new. Both section copies stay out of the plant. For an older reference containing only 676 meshes, supply the seated maintenance model as a third positional argument.
