# Reactor

Start with the [core](core/README.md) for the six sectors or the [vessel cutaway](vessel/README.md) for their surroundings. Each of the five subsystems has its own working files. The vessel has two additional viewing models for removable assemblies.

| Model | What to look for | Blender target |
| --- | --- | --- |
| [Reactor core](core/README.md) | Six fuel sectors, reflectors and tube supports | `reactor-core` |
| [Reactor vessel and well](vessel/README.md) | Vessel shell, spider, nozzles and well | `vessel-well` |
| [Sector caps and plugs](vessel/sector-caps/README.md) | Six removable caps, plugs and lifting points | `sector-caps` |
| [Insulated covers](vessel/insulated-covers/README.md) | Lift hardware, removable covers and fixed exhaust insulation | `insulated-covers` |
| [Vessel cooling](vessel-cooling/README.md) | Fins, baffles, bottom passages and exhaust collector | `vessel-cooling` |
| [Absorber system](absorber/README.md) | Tanks, reservoirs, modules and gas connections | `absorber-system` |
| [Fuel maintenance](fuel-maintenance/README.md) | Tanks, transfer lines and pressure modules | `fuel-maintenance` |

## Open a model

Open the local `FirstLook.blend` beside the selected guide. Use Blender’s Scene selector to change views. To generate a missing file, run the command below from the repository root, replacing `reactor-core` with the target in the table.

```sh
python3 geometry/scripts/rebuild_plant.py reactor-core --run
```

The [plant build](../geometry/docs/plant-rebuild.md#first-look) generates all seven views. The installed plant shows the core support frames. Use the standalone core to inspect the sectors and coolant passages.

## Drawings and interfaces

[Absorber P&ID](absorber/design/pid/README.md) · [Fuel maintenance P&ID](fuel-maintenance/design/pid/README.md) · [Shared coolant P&ID](../design/pids/coolant-system/README.md)

See the [subsystem register](../systems/README.md) for shared responsibilities. To trace a change, run `python3 systems/register.py impact --file reactor/vessel-cooling/geometry/fin_geometry.py` or substitute another project path.
