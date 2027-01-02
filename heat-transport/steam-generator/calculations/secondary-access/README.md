# D-096 · Inspection access for welded water and steam manifolds

31 December 2026 · [Decision](../../../../decisions/index.md#d-096--welded-water-and-steam-manifolds) · [Blender checkpoint](https://github.com/FastSaltSystem/fastSaltModels/tree/c29088c6657b6c03cd63c235c77a313741c5eabc/baselines/sg-secondary-access-2026-12-31) · [Mass worksheet](skirtless-mass/Manifold%20dry%20mass%20-%20Hurmet.md) · [Component masses](skirtless-mass/parts.csv)

**Keep the four welded manifolds.** Each of the two feedwater and two steam manifolds spans five sections and serves 315 tube ends. Keep the original plugged tee and add two downward inspection ports at ±615 mm from the module midplane. The eight new plugs bring the total to twelve. The two sets of removable salt covers remain as selected in D-094 and D-095.

![Eight gold plugs supplement the turquoise tee plugs. Blue identifies feedwater and orange identifies steam.](ports.png)

The [geometry checks](access-checks.json) put the farthest tube center 484.1 mm horizontally from its nearest entry, down from 1,309.9 mm. Each new plug has a modeled 180 mm withdrawal. With the earlier frame, a 160 mm approach envelope cleared all 80 positions by at least 35 mm in the region checked. The [installed frame check](../../../steam-generator-gallery/geometry/docs/sg-gallery-d096.md#maintenance-access) found eight vertical approaches obstructed in each bank. A 2.5° tilt at those ports cleared the braces and floor shoes. [D-108](../../../../decisions/index.md#d-108--inspection-access-at-the-end-modules) retains the supports. Verify tool insertion, turning inside the manifold, plugging reach and reaction support, especially through the 63 mm feedwater bore. The steam bore is 73 mm. Closure sealing and pressure reinforcement remain open.

## Dry mass comparison

The comparison covers the water and steam manifolds and drilled tube sheets for the same 630 U-tubes per module. The original and preferred layouts both use four long welded shells. The circular alternative needs ten separate assemblies.

| Arrangement | Five sections | 50 sections | Six generators |
|---|---:|---:|---:|
| Original welded, tee access only | 9.006 t | 90.06 t | 540.4 t |
| **Preferred welded, three openings each** | **9.128 t** | **91.28 t** | **547.7 t** |
| Removable skirtless hemispheres | 56.841 t | 568.41 t | 3,410.4 t |

Eight added ports cost **122 kg per module** including the metal removed for the openings. The selected layout saves **47.71 t per module** compared with removable hemispheres. The circular sheets alone weigh 31.50 t versus 6.24 t for the welded set. Full removal exposes every tube end directly, but the circular covers are too wide for a straight drop through the original girder slots.

[Blender volume inputs](skirtless-mass/parts.json) use a uniform metal density of 7,850 kg/m³ and a common connection boundary 1.45 m from the support center plane. The [mass calculation](skirtless-mass/compare.py) checks drilled volumes against nominal holes. The maximum difference is under 0.14%. Include shells, ends, plugs, connections and fasteners. Exclude tube bundles, salt hardware, insulation, common piping, supports, fluids, weld buildup and detailed threads and seals. Whole-bank figures scale the manifold hardware only. The installed gallery, shipping estimate and v0.1 package retain their prior geometry.

## Alternatives considered

The links preserve the calculation sequence. Each study uses its own trial assumptions. Earlier dimensions describe the alternative under review.

| Study | What affected the choice |
|---|---|
| [Full cover and frame](secondary-cover-fit/README.md) · [Extraction path](secondary-cover-fit/full-cover.md) | At the 30 MPa comparison pressure, each clear shell opening carries 20.26 MN. The existing gussets interfere after about 6 mm of downward travel. |
| [Segmented clamps](secondary-cover-fit/clamps/README.md) · [5° V-clamp](secondary-v-clamp/V-clamp%20comparison%20-%20Hurmet.md) | The taper reduces the draw force. The jaws and backs still need more lateral space than the gap permits. |
| [Strongbacks](manifold-strongbacks/Manifold%20strongbacks%20-%20Hurmet.md) · [Shoulders](manifold-shoulders/Shouldered%20strongbacks%20-%20Hurmet.md) · [Shared beam](shared-strongback/Shared%20strongback%20-%20Hurmet.md) | Bringing studs inward shortened the lever arm. The [fit check](manifold-shoulders/fit.json) still found interference. Sharing the center beam added mass for little width reduction. |
| [Double-lobed cover](double-lobe/Double-lobed%20cover%20-%20Hurmet.md) · [Sealed center bolts](sealed-center-bolts/Sealed%20center%20bolts%20-%20Hurmet.md) | One perimeter seal still needs a center restraint. The individually sealed fasteners exceeded the space between lobes. |
| [Individual domes](removable-domes/Removable%20domes%20-%20Hurmet.md) | Perimeter fasteners around each section increased the trial ten-module rail span from 23.59 to 44.06 m. |
| [Circular bundles and hemispherical flanges](round-cover-flanges/Hemispherical%20cover%20flanges%20-%20Hurmet.md) | The integral elbows move with the covers. The initial separate-ring estimate assumed skirts and did not account for stiffness of the complete joint. |
| [Skirtless coupled joint](skirtless/Skirtless%20dome%20joint%20-%20Hurmet.md) · [Elastic cases](skirtless/result.json) · [Grid summary](skirtless/gridcheck.txt) | The 420/570 mm sheets and 230/330 mm rims reduced flange thickness, but the high gasket stiffness case took the steam rim above its comparison stress. |
| [Dry mass](skirtless-mass/Manifold%20dry%20mass%20-%20Hurmet.md) | The weldments with added access preserve the existing module length with a 1.35% increase in manifold mass. |

![Skirtless trial with thicker tube sheets in blue-gray and removable covers in gold.](skirtless/section.png)

## Reproducing the studies

The [builder](rebuild.py) runs the studies in dependency order under `heat-transport/steam-generator/calculations/outputs/secondary-access/`. Open the resulting `index.html` to read the reports and Hurmet previews. The tracked worksheets, diagrams, data and summaries remain available without the build. Use Python 3 with NumPy and SciPy, Node.js and the project's Hurmet runtime. Set `HURMET_RUNTIME` to an absolute directory containing `hurmet.cjs` and `temml.mjs`. Run from the fastSalt root.

```sh
python3 heat-transport/steam-generator/calculations/secondary-access/rebuild.py
```

- Add `--solve` to rerun the 222 elastic cases, contact refinement and wall, sheet and rim grid. The normal build uses stored numerical results. Hurmet independently checks force balance and ratios. The [axisymmetric solver](skirtless/coupled.py) idealizes a closed crown, a perforated field and annular bolt bearings. It omits nozzle stresses, thermal cycling and creep. The comparisons do not establish pressure ratings.
- Add `--blender /path/to/blender` to repeat the mesh extraction and strongback fit checks. For this historical trial, restore the two saved cover checkpoints under `geometry/baselines/` from [fastSaltModels c29088c](https://github.com/FastSaltSystem/fastSaltModels/tree/c29088c6657b6c03cd63c235c77a313741c5eabc) and build [the skirtless trial](https://github.com/FastSaltSystem/fastSaltModels/blob/c29088c6657b6c03cd63c235c77a313741c5eabc/docs/sg-skirtless.md) first. The welded cases use the saved D-095 and D-096 files. The [access guide](https://github.com/FastSaltSystem/fastSaltModels/blob/c29088c6657b6c03cd63c235c77a313741c5eabc/docs/sg-secondary-access.md) lists the other geometry builders and the optional frame check.
- The saved calculations were checked with Python 3.13.15, NumPy 2.5.4, SciPy 1.18.1 and Blender 5.2.2. The early clamp sketches are included with their original Pillow drawing scripts.
