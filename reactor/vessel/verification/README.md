# Reactor vessel and well verification

Compared 61 vessel and well objects across five groups and the recorded service crossings with D-096.

From the repository root, check the required sources and rebuild the viewing model.

```sh
python3 geometry/scripts/rebuild_plant.py vessel-well --check
python3 geometry/scripts/rebuild_plant.py vessel-well --run
```

Follow the [geometry comparison](../geometry/docs/vessel-well.md) for reference files and Blender commands. See the [study inputs](../calculations/README.md) for separate numerical checks. The D-096 comparison checks geometry only.
