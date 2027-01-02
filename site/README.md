# Buildings and services

Choose the view that matches the change you want to review. Each guide lists the scenes in its local `FirstLook.blend`.

| Guide | Build target | What to inspect |
| --- | --- | --- |
| [Reactor building](reactor-building/README.md) | `reactor-site` | Vessel and well inside the building, services and access |
| [Building structure](reactor-building/structure/README.md) | `reactor-building` | Empty shell, stair, catwalk and crane |
| [Service buildings](service-buildings/README.md) | `site-buildings` | Shared rooms, partition, apron and stacks |
| [Gas services](gas-services/README.md) | `gas-services` | Bulk nitrogen, room connections and returns |

From the repository root, run the following commands for the assembled building. Substitute another target above for a smaller view. The [complete plant](../geometry/docs/plant-rebuild.md#first-look) also includes the gallery, turbine plant and installed pump connections.

```sh
python3 geometry/scripts/rebuild_plant.py reactor-site --check
python3 geometry/scripts/rebuild_plant.py reactor-site --run
```

[Fuel cycle](../fuel-cycle/README.md) · [D-096 checks](verification/README.md) · [Subsystem register](../systems/README.md)
