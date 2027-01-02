# D-096 standalone steam generator

A generator has ten instances of the [preferred five-section module](sg-secondary-access.md) at 2.360 m pitch. The modules share one source, so a change to a module appears at all ten positions. The [row builder](../sg_row.py) adds interpost links, longitudinal rails, tabs and splices. The [bank builder](../build_sg_bank.py) fits the stepped salt headers, 20 drops and the upper gas line to those stations.

## Build and open

Run from `geometry/` with Python 3.11+ and Blender 5.2. No site file, checkpoint or sibling repository is needed.

```sh
python3 scripts/rebuild_plant.py bank --run
```

Open `FirstLook.blend` beside the [subsystem guide](../../README.md#first-look-in-blender). It is a portable copy of [WISTR-bank-D096.blend](../../../../geometry/outputs/sg-bank-d096/WISTR-bank-D096.blend). Scene 01 shows the entire generator. Scene 02 follows the upper salt covers and side collector. Scene 03 shows the flanged drops. Scene 04 looks up at the welded manifolds, 40 original tee plugs and 80 additional inspection plugs. Scene 05 isolates a five-section module. Scene 06 shows one section’s upper tube bends. These views reuse the generator collections.

The first eight stages produce `module`. With that output current, `python3 scripts/rebuild_plant.py bank --from bank --run` rebuilds just the assembly. The default export saves full geometry for installation and a Compact viewing file. No pipes in this bank qualified for simplification. To also render the six PNG views, run the following after building `module`.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../heat-transport/steam-generator/geometry/build_sg_bank.py
```

## Boundary with the gallery

The bank is centered on local Y = 0. Local +Y points west in the installation. The generator includes nine collector jumpers, the closed end and the tail to the inlet elbow. The [gallery](../../../steam-generator-gallery/geometry/docs/sg-gallery-d096.md) supplies the elbow and receiver, steam and feedwater mains, cross-row bracing, floor, insulation and ductwork. The [standalone gallery](../../../../geometry/docs/plant-rebuild.md#standalone-six-generator-gallery) owns the intermediate support and panel views.

The gallery places the preferred bank directly. The plant imports the full gallery and compares the installed generators with the standalone bank. Both stages stop if the placements or gas connections differ.

## Compare with the saved D-096 installation

Use the existing [gallery checkpoint](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/sg-gallery-d096-2026-12-31/README.md) only for verification.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../heat-transport/steam-generator/geometry/check_sg_bank.py -- baselines/sg-gallery-d096-2026-12-31/WISTR-gallery-D096.blend
```

The [comparison](../sg_bank_geometry.py) checks mesh coordinates, face indexing, material colors and assignments, bevel settings, transforms and multiplicity. It checks that scenes 10 and 11 place the same generator at A1 through C2. It compares the eleven separate gas pieces per generator in local coordinates within 0.01 mm to allow for the conversion from gallery coordinates. The report is [beside the model](../../../../geometry/outputs/sg-bank-d096/WISTR-bank-D096.comparison.json).

The clean build in Blender 5.2.2 matched all 33,170 mesh placements per generator exactly. The maximum gas coordinate difference was 0.00477 mm. Reusing the insulated site for the final plant step reproduced both tracked geometry fingerprints and both installation reports. The older row and gallery studies also reproduced their check reports.

These checks establish geometric agreement. The installed gallery uses an [angled approach](../../../steam-generator-gallery/geometry/docs/sg-gallery-d096.md#maintenance-access) at four inspection ports at each end to clear the braces. The standalone model excludes those gallery braces.
