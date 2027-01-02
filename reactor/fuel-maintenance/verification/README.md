# Fuel maintenance verification

Compared 1,093 meshes in seven collections with D-096. The capacity worksheet passed 23 checks. Rebuilt the four P&ID sheets and ran 17 drawing tests.

From the repository root, check the required sources and rebuild the viewing model.

```sh
python3 geometry/scripts/rebuild_plant.py fuel-maintenance --check
python3 geometry/scripts/rebuild_plant.py fuel-maintenance --run
```

Follow the [geometry comparison](../geometry/docs/fuel-maintenance.md) for reference files and Blender commands. See the [study inputs](../calculations/README.md) for separate numerical checks. The D-096 comparison checks geometry only.
