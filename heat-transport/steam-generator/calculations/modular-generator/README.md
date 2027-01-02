# Modular steam generator studies

Use the [D-096 salt inventory and hydraulic study](../installed-hydraulics/README.md) for the installed covers and elbows. It includes natural circulation and TK-401. See the [installed weight and gravity comparison](../installed-mass/README.md) for D-096. The support and weight estimates below retain the earlier hardware.

**Preferred five-section module.** D-096 retains [welded water and steam manifolds with two extra inspection ports each](../secondary-access/README.md). D-095 adds [removable lower covers with integral elbows and bolts](../../../../decisions/index.md#d-095--removable-lower-salt-manifold-covers). D-094 retains [upper covers with studs](upper-covers/README.md). The installed bank calculations below still describe the earlier connections and access provisions.

D-093 uses the [shared insulation inputs](../../../../design/engineering/insulation.toml) for both end panels, their additional gravity load and the six removable reactor covers.

**Earlier gallery calculation.** The [installed geometry review](../../../../calculations/geometry-reconciliation.md) and [Hurmet worksheet](Modular%20gallery%20review%20-%20Hurmet.md) cover the ten-module bank, seven-band tube supports, open slots, stepped headers, shipping estimate and insulation. Run `python3 -B heat-transport/steam-generator/calculations/modular-generator/gallery_check.py` from fastSalt to verify this revision. The rebuild below reproduces the three earlier studies.

30 December 2026 · [Local reports and worksheet previews](../outputs/modular-generator/index.html) · [Earlier counterflow studies](../counterflow/README.md) · [Gallery layout](https://github.com/FastSaltSystem/fastSaltModels/blob/46fccf9/docs/sg-modular-gallery.md)

These three studies record the transition from a continuous 50-section steam generator to ten five-section modules. The team changed the manifolds, inspection access and frame between studies. Each result belongs to the hardware described in its worksheet.

| Saved Hurmet worksheet | Original result | Subsequent change |
|---|---|---|
| [Shipping modules](Steam%20generator%20shipping%20modules%20-%20Hurmet.md) | Five sections weighed an estimated 63.8 t dry and 68.9 t with the shipping frame. Ten sections weighed 123.2 t dry and 133.0 t framed. | The [ten-module assembly](https://github.com/FastSaltSystem/fastSaltModels/blob/173d749/docs/sg-ten.md) uses shorter modules. Revisit transport dimensions and lifting mass for that geometry. |
| [Side opening reinforcement](Side%20opening%20reinforcement%20-%20Hurmet.md) | Four tapered bosses added an estimated 36.0 kg per module. The steam connection left 15.4 mm of straight length before the bend. | The [vertical inspection tees](https://github.com/FastSaltSystem/fastSaltModels/blob/173d749/docs/sg-five.md) changed the opening geometry. The earlier area comparison does not qualify those tees. |
| [Open plenum supports](Open%20plenum%20supports%20-%20Hurmet.md) | The cold, flooded gravity case used 1,029 t per generator before the girders. With 60% on the center line, concentrated loads and 10% extra mass, estimated center web shear utilization was 105.1% at 16 mm and 84.2% at 20 mm. | The [braced frame](https://github.com/FastSaltSystem/fastSaltModels/blob/46fccf9/docs/sg-braced-plenum.md) uses a 20 mm center web. [Transverse ties and bracing](https://github.com/FastSaltSystem/fastSaltModels/blob/46fccf9/docs/sg-transverse-plenum.md) came later. The gravity study leaves connection, foundation and seismic checks open. |

## What each calculation uses

- **Shipping.** [Python mass estimate](counterflow-shipping/estimate.py) uses [part measurements](counterflow-shipping/parts.json) from the [insulated gallery](https://github.com/FastSaltSystem/fastSaltModels/blob/1738234/docs/sg-wool-panels.md). The original estimate includes extended sheets, removable covers, 5% for unmodeled details and a separate 8% frame allowance. The [interactive comparison](../outputs/modular-generator/counterflow-shipping/index.html) keeps common enclosure and header shipments separate.
- **Reinforcement.** [Python estimate](sg-five-reinforcement/estimate.py) uses the [twin manifold basis](../Twin%20semicircular%20manifolds%20-%20Hurmet.md) and checks four boss masses against the [saved mesh measurements](sg-five-reinforcement/fit.json). The [original views](sg-five-reinforcement/01.png) and [braced view](sg-five-reinforcement/03.png) show the angled connections before the vertical tees. The [illustrated report](../outputs/modular-generator/sg-five-reinforcement/index.html) preserves the original comparison table.
- **Supports.** [Python beam model](sg-open-plenum/study.py) uses the [open-plenum takeoff](sg-open-plenum/geometry.json) and scales the earlier casing and jacket allowances. The [support report](../outputs/modular-generator/sg-open-plenum/index.html) compares bearing patterns and post stiffness. [Hurmet inputs](sg-open-plenum/worksheet.py) import the beam actions. The 16 mm web is the worksheet reference. The 20 mm case is a Python sensitivity. The support calculation counts 30 crossovers and uses 75.41 m³ of salt per unit for gravity loading. The [updated inventory](../../../../calculations/reactor/coolant-inventory-check.md) now reproduces this volume including inspection pockets.

## Reproduction and checks

Run from the fastSalt root with HURMET_RUNTIME set to the absolute directory containing hurmet.cjs and temml.mjs. The checked environment used Python 3.13.15, NumPy 2.5.4, SciPy 1.18.1 and Node 24.21.0. Blender is unnecessary for the saved calculations.

```sh
python3 -B heat-transport/steam-generator/calculations/modular-generator/rebuild.py
```

[The builder](rebuild.py) works in the ignored ../heat-transport/steam-generator/calculations/outputs/modular-generator directory. Each expected.json preserves the original numerical reference values. The builder checks the recalculated values against these references, exercises the shipping controls and verifies local report links. [The Hurmet checker](worksheet.cjs) compares 26 shipping, 24 opening and 18 support results against Python twice at high precision, then checks the compact h3 save and reopen cycle. The default run compares all three saved worksheets without editing them. Use `--refresh` only after reviewing intended publication changes.

The original sources came from the counterflow-shipping, sg-five-reinforcement and sg-open-plenum working directories. At consolidation, all three numerical reference files, the shipping mass table and the complete support results matched the originals byte for byte. The three saved studies retain their original equations and result cells. The export scripts are preserved for provenance. [Shipping](counterflow-shipping/export.py), [opening geometry](sg-five-reinforcement/geometry.py) and [supports](sg-open-plenum/export.py) require their respective historical Blender scenes. They write new measurements under outputs/modular-generator/new-exports to protect the archived inputs. A later scene with the same filename may contain different geometry.
