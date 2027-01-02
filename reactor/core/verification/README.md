# Reactor core verification

The checks cover 228 sector and support parts including 18 perforated layers, plus six absorber tanks and twelve matching reflector pieces in scenes 02 and 15. The installed plant imports 36 support parts from the core. The independent coolant worksheet check covered 35 numerical results.

From the repository root, check the required sources and rebuild the viewing model.

```sh
python3 geometry/scripts/rebuild_plant.py reactor-core --check
python3 geometry/scripts/rebuild_plant.py reactor-core --run
```

Follow the [geometry comparison](../geometry/docs/reactor-core.md) for reference files and Blender commands. See the [study inputs](../calculations/README.md) for separate numerical checks. The D-096 comparison checks geometry only.
