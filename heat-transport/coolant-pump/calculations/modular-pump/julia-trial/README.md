# Coolant pump power with Julia and Unitful

This [worked example](../../../../../calculations/README.md#new-engineering-studies) uses one [Julia calculation](PumpPower.jl) for a Quarto report and a live [Pluto notebook](Pump%20power.jl). The default case is [D-103](../../../../coolant-circuit/calculations/coolant-pressure-check.md), 3.05 MW for three drives. The installed study reads the [D-091 tee comparison](../../../../coolant-circuit/calculations/coolant-pressure-tee-reference.json) separately.

## View the results

After rendering, open the [local report](outputs/pump-power.html) in a browser. The single HTML file contains the charts and equations and works offline. On a fresh checkout, follow the reproduction steps below first.

On a Mac, double-click **Open Pluto.command** in Finder to start the notebook. Keep its Terminal window open while using the sliders. Press Control-C in that window to stop it. For other platforms, use the notebook command below after installing the project dependencies.

The initial case uses 80% pump efficiency and 96% motor efficiency. Raise pump efficiency to 85% to see how much shaft and electrical demand change at constant hydraulic duty. Change the local loss case to compare the three stored sets of losses at fixed flow. Reset by selecting Nominal, 80% and 96%.

## Reproduce

Tested with Julia 1.12.6 and Quarto 1.11.10. Use the pinned project and manifest in this directory. Put Quarto on PATH or set the QUARTO environment variable to the CLI path. The report builder also recognizes the local copy in fastSalt/local/quarto-1.11.10.

```sh
julia --startup-file=no --project=. -e 'using Pkg; Pkg.instantiate()'
julia --startup-file=no --project=. test.jl
julia --startup-file=no --project=. report.jl
```

Julia fills the [Quarto template](report.qmd) and runs Quarto on the evaluated document in the ignored outputs directory. The report can be rebuilt without Python, Blender or Hurmet.

To explore the same calculation interactively, run this optional command from the study directory.

```sh
julia --startup-file=no --project=. -e 'using Pluto; Pluto.run(host="127.0.0.1", notebook=abspath("Pump power.jl"))'
```

## Inputs and comparison

The [shared coolant model](../../../../coolant-circuit/parameters.toml) provides the three circuits, total flow, cold density, gravity and efficiencies. The [pressure study](../../../../coolant-circuit/calculations/coolant-pressure-results.json) supplies the losses, effective elevations and hot density. Its file hash must match the shared record. Each circuit's piping terms include the branches. The generator loss represents one of two parallel paths.

The code independently assembles the head and power balance from those inputs. It compares flow, buoyancy, total electrical input and each circuit's rise, head and drive powers with the pressure study in all three cases. The nominal rises are also checked against the shared TOML. The tests include an ideal drive and dimensional consistency. Reusing pressure losses limits this comparison to the balance and power conversion. Flow and geometry changes require a separate upstream calculation.
