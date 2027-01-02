# Coolant pumps

Each of the three mixed-flow pumps serves two steam generators. The current estimate is **3.05 MW of electrical power for all three drives combined**.

[Design and interfaces](design/README.md) · [Calculations](calculations/README.md) · [Installed pumps](geometry/docs/gallery-pumps.md) · [Verification](verification/README.md)

## First look

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 02 | Complete drive and casing |
| 01 | Pump section and bearings |
| 03 | Impeller and diffuser |
| 07 | Graphite seal and gas connections |
| 10 | Pedestal and thermal break |
| 14 | Spring-loaded stud section |

[Model details](geometry/docs/salt-pump.md) · [Subsystem register](../../systems/README.md#coolant-pump) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py pump --run
```

## Power and pressure

For the current duty, start with the [Julia study](calculations/modular-pump/julia-trial/README.md). After rendering, open the [offline report](calculations/modular-pump/julia-trial/outputs/pump-power.html) in a browser. The [coolant pressure profile](../coolant-circuit/calculations/coolant-pressure-check.md) shows how the pressure changes around each loop.

[All Heat transport subsystems](../README.md)
