# Coolant pump calculations

## Current duty

The [installed hydraulic model](../../steam-generator/calculations/installed-hydraulics/README.md) accounts for the removable covers and curved elbows. The [D-103 pressure profile](../../coolant-circuit/calculations/coolant-pressure-check.md) provides the circuit losses used in the [Julia power calculation](modular-pump/julia-trial/README.md). The nominal **3.05 MW** is the combined electrical demand of the three drives.

Use the [Quarto report](modular-pump/julia-trial/outputs/pump-power.html) after a local render or open the [Pluto notebook](modular-pump/julia-trial/Pump%20power.jl) to vary efficiencies and losses. Both use [PumpPower.jl](modular-pump/julia-trial/PumpPower.jl).

## Supporting studies and earlier estimates

- The [seven modular studies](modular-pump/README.md) cover hydraulic duty, impellers, shaft, gas cushion, bearing cooling, pedestal and coastdown. Their original D-091 hydraulic case uses inspection tees. Use the installed study above for the later geometry.
- The [itemized estimate](coolant-pump-itemized-check.md) records the D-063 counterSG case. The [earlier check](pump-estimate-check.md) records the original estimate. These preserve the design history.

[Coolant pumps](../README.md) · [Reproduction and checks](../verification/README.md)
