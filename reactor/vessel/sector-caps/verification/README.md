# Sector caps and plugs verification

Compared 330 cap and plug parts and 36 sector support parts with D-096.

From the repository root, check the required sources and rebuild the viewing model.

```sh
python3 geometry/scripts/rebuild_plant.py sector-caps --check
python3 geometry/scripts/rebuild_plant.py sector-caps --run
```

Follow the [geometry comparison](../geometry/docs/sector-caps.md) for reference files and Blender commands. See the [study inputs](../calculations/README.md) for separate numerical checks. The D-096 comparison checks geometry only.
