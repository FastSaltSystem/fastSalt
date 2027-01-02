# Absorber system verification

Compared 676 installed meshes with D-096 and 174 internal parts with the maintenance study. The capacity worksheet passed 60 numerical comparisons. Rebuilt all five P&ID sheets.

From the repository root, check the required sources and rebuild the viewing model.

```sh
python3 geometry/scripts/rebuild_plant.py absorber-system --check
python3 geometry/scripts/rebuild_plant.py absorber-system --run
```

Follow the [geometry comparison](../geometry/docs/absorber-system.md) for reference files and Blender commands. See the [study inputs](../calculations/README.md) for separate numerical checks. The D-096 comparison checks geometry only.
