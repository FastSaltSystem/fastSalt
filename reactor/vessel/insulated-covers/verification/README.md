# Insulated covers verification

Compared 372 moving objects and three fixed exhaust pieces with D-096. The earlier thermal worksheet passed 32 independent numerical checks.

From the repository root, check the required sources and rebuild the viewing model.

```sh
python3 geometry/scripts/rebuild_plant.py insulated-covers --check
python3 geometry/scripts/rebuild_plant.py insulated-covers --run
```

Follow the [geometry comparison](../geometry/docs/insulation-fit.md) for reference files and Blender commands. See the [study inputs](../calculations/README.md) for separate numerical checks. The D-096 comparison checks geometry only.
