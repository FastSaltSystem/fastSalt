# Reactor core verification

Compared 228 seated meshes with the detailed reactor study. The installed plant uses 36 support parts. The independent worksheet check covered 35 numerical results.

From the repository root, check the required sources and rebuild the viewing model.

```sh
python3 geometry/scripts/rebuild_plant.py reactor-core --check
python3 geometry/scripts/rebuild_plant.py reactor-core --run
```

Follow the [geometry comparison](../geometry/docs/reactor-core.md) for reference files and Blender commands. See the [study inputs](../calculations/README.md) for separate numerical checks. The D-096 comparison checks geometry only.
