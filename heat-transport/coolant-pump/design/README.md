# Coolant pump design and interfaces

[P-101, P-102 and P-103](../../../design/pids/coolant-system/README.md#coolant-pump-seal-gas) use the same [pump assembly](../geometry/docs/salt-pump.md). The [installation views](../geometry/docs/gallery-pumps.md) show where the three assemblies connect to the plant.

| Change | Start here | Also check |
| --- | --- | --- |
| Pump internals, drive, pedestal or seal | [Standalone builder](../geometry/build_salt_pump.py) | [Mechanical studies](../calculations/modular-pump/README.md) |
| Pump locations and nozzle alignment | [Row layout](../geometry/pump_row.py) and [connection geometry](../geometry/coolant_pump_fit.py) | [Coolant circuit](../../coolant-circuit/README.md) and [gallery](../../steam-generator-gallery/README.md) |
| Seal supply, return or local regulators | [Installed pumps](../geometry/build_gallery_pumps.py) | [Shared gas services](../../../systems/README.md#gas-services) |
| Flow, losses or drive efficiency | [Parameter register](../../../systems/coolant-parameters.md) and [shared inputs](../../coolant-circuit/parameters.toml) | [Installed hydraulics](../../steam-generator/calculations/installed-hydraulics/README.md) and [pump power](../calculations/modular-pump/julia-trial/README.md) |

The circulation assembly places the three pumps. Gas services owns the common headers. Keep shared values at their registered source and review the [downstream dependencies](../../../systems/pump-impact.md) before changing a parameter.

[Coolant pumps](../README.md) · [Verification](../verification/README.md)
