# Fuel pressure modules on the existing catwalk

This [Blender alternative](../../../../geometry/outputs/catwalk-pressure/WISTR-catwalk-pressure.blend) uses the [enlarged well](../../../vessel-cooling/geometry/docs/storage-well.md) and preserves all twelve absorber module positions. The orange pressure units face the inner aisle. The [plan](../../../../geometry/outputs/catwalk-pressure/plan.png) labels the existing pair assignments. Scene 01 shows the [catwalk](../../../../geometry/outputs/catwalk-pressure/catwalk.png), scene 02 the plan, scene 03 the whole building and scene 04 the [aisle view](../../../../geometry/outputs/catwalk-pressure/detail.png).

The three units sit at radius 6.72 m, 120° apart. P1 serves tanks 2 and 3, P2 serves 4 and 5, and P3 serves 1 and 6. Both sets of equipment leave approximately 1.22 m between their innermost surfaces and the inner rail in radial projection. The placement check compares the moved meshes with the retained building and equipment and verifies that the feet reach deck elevation.

For each tank the [comparison](../../../../geometry/outputs/catwalk-pressure/comparison.json) uses the same curved tank in both cases. It measures the straight distance from the midpoint between the pressure and surge vessel centers to the mid-angle and mid-radius on the tank lid. The mean falls from 9.54 m to 6.30 m. The old floor branches and tees are omitted. Gas routes, actual tubing lengths, service clearances and structural loads remain open.

Rebuild from `geometry/` after generating the well and fuel maintenance models.

```sh
/Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --python-exit-code 1 --python ../reactor/fuel-maintenance/geometry/build_catwalk_pressure.py
```
