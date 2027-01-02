# Vessel cooling verification

Compared 49 cooling parts and 61 structural context parts with D-096. The vessel air and options checks covered 25 and 14 quantities respectively.

From the repository root, check the required sources and rebuild the viewing model.

```sh
python3 geometry/scripts/rebuild_plant.py vessel-cooling --check
python3 geometry/scripts/rebuild_plant.py vessel-cooling --run
```

Follow the [geometry comparison](../geometry/docs/vessel-cooling.md) for reference files and Blender commands. See the [study inputs](../calculations/README.md) for separate numerical checks. The D-096 comparison checks geometry only.
