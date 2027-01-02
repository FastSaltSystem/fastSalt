# Circuit pressure and piping

The [D-103 pressure profile](coolant-pressure-check.md) gives the station pressures and the pump rise for each loop. All three drives together draw an estimated **3.05 MW** at nominal flow. See the [published balances](coolant-pressure-results.json) and [pump power study](../../coolant-pump/calculations/modular-pump/julia-trial/README.md).

The [pressure calculation](coolant_pressure_profile.py) combines the [core loss](../../../reactor/core/calculations/core-coolant-loss-check.md), [pump study](../../coolant-pump/calculations/modular-pump/README.md) and [installed generator losses](../../steam-generator/calculations/installed-hydraulics/README.md). The [earlier tee case](coolant-pressure-tee-reference.json) provides a comparison with the preceding design.

## Pipe studies

The [wall calculation](molten-salt-wall-check.md) and [insulation calculation](molten-salt-insulation-check.md) preserve the original sizing assumptions. Check the [circuit record](../parameters.toml) for the dimensions adopted in the model.

[Verification](../verification/README.md) · [Coolant circuit](../README.md)
