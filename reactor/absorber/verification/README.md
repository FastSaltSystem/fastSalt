# Absorber system verification

The standalone Compact and Full checks covered six tanks, twelve reflector pieces, twelve gas passages and 24 tank openings. The 808 unchanged parts match the v0.2 reference. All twelve measured volumes match the calculation. Hurmet passed 45 equation checks. All five P&ID sheets were rebuilt. The plant still needs regeneration and an installed comparison.

From the repository root, check the required sources and rebuild the viewing model.

```sh
python3 geometry/scripts/rebuild_plant.py absorber-system --check
python3 geometry/scripts/rebuild_plant.py absorber-system --run
```

Follow the [geometry comparison](../geometry/docs/absorber-system.md) for reference files and Blender commands. See the [study inputs](../calculations/README.md) for separate numerical checks. The D-096 comparison checks geometry only.
