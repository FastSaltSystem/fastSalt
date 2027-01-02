# Six steam generators with the D-096 manifolds

[Saved checkpoint](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/sg-gallery-d096-2026-12-31/README.md) · [Blender model](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/sg-gallery-d096-2026-12-31/WISTR-gallery-D096.blend) · [Geometry checks](https://github.com/FastSaltSystem/fastSaltModels/blob/44548ceb2e3e746eb6014bde1f9eafc1625df706/baselines/sg-gallery-d096-2026-12-31/checks.json) · [Eight local views after rebuilding](../../../../geometry/outputs/sg-gallery-d096/index.html)

The installed gallery applies the [D-096 module](../../../steam-generator/geometry/docs/sg-secondary-access.md) to the [D-093 installation](../../../../reactor/vessel/insulated-covers/geometry/docs/insulation-fit.md). The six banks keep their 6.4 m spacing and ten modules per bank at 2.36 m pitch. The gallery, pump locations, tube fields, support frames and exhaust ducts retain their earlier dimensions.

## Viewing the installation

For the standalone gallery, open [the local overview](../../README.md) and start with scene 10. The plant opens on scene 11. Select scene 30 to examine the six generators inside the gallery.

| Blender scene | What to look for |
| --- | --- |
| 10 and 11 | Installed gallery and full plant with detailed tube bundles |
| 30 | Six banks with the exhaust hoods and lower side panels hidden |
| 31 | Two gold inspection plugs and one turquoise tee plug on each welded manifold |
| 32 and 37 | Straight and oblique views from the air plenum with the support frame |
| 33 | Bolted lower salt covers with integral elbows and fixed header drops |
| 34 and 35 | Upper crossover joints, gas line and receiver connection to H-401 |
| 36 | Insulation, hoods and exhaust ducts in place |

Scenes 30–37 isolate selected parts, omitting the dense tube bundles. The complete installation uses the same shared manifold geometry. Scene 20 retains its original reactor building cutaway, which excludes the gallery.

## Interfaces

Each five-section module has two welded steam manifolds and two welded feedwater manifolds. The 240 manifolds retain their vertical tee plugs and gain 480 downward inspection plugs. The [lower covers](../../../steam-generator/geometry/docs/sg-lower-covers.md) replace the old salt tees. The stepped headers meet the integral elbows at flanges. The [upper covers](../../../steam-generator/geometry/docs/sg-removable.md) retain their studs and three curved crossovers per module.

To match the side collector, the common gas line and jacket opening move 665 mm toward negative gallery Y. The line rises 120 mm. Each receiver and its branch move sideways with the line, keeping their elevations. The inlet riser shortens by 120 mm. The six branches still terminate on the existing H-401 header. Each bank has nine jumpers and one closed far end.

## Scope of checks

The builder checks continuity of all six gas lines between the blind end and the inlet elbow, the jacket slot, and the 120 salt drop positions. It screens the shared ten-module arrangement against the frame, secondary branches, ties and insulation. The upper check includes the collector hood. The six gas runs are checked against the jackets and surrounding direct gallery meshes except the common gas header.

The eight additional plugs at each of ten positions were checked against the installed frame and branches at 30 mm increments through 180 mm of downward travel. No intersections were found in these checks. This covers cold geometry only. Tool reach, working space, cover lifting paths, pressure integrity and hot clearances remain separate questions.

## Maintenance access

[D-108](../../../../decisions/index.md#d-108--inspection-access-at-the-end-modules) retains the existing end supports, X-braces and floor shoes. The [tool report](../../../../geometry/outputs/sg-gallery-d096/frame-checks.json) keeps the straight approach as a reference. A vertical 160 mm cylinder starting 300 mm above the floor overlaps a diagonal by 5 mm at four ports on module 01 and four on module 10.

The [gallery check](../sg_gallery_checks.py) centers the external tool at each saddle face. At the eight outer end ports the lower end tilts 2.5° toward the middle of the bank. The other 72 positions stay vertical. The tilt is an example for checking space. The tool body need not enter the bore.

Both the standalone gallery and installed model cleared all 80 positions in the repeated bank from the saddle faces down to the floor. The closest part was the outer feedwater floor shoe at module 01, with about 25 mm to spare. The check bounds each frame part by its coordinate limits and the inclined tool section by a circle around its ellipse. No support moved, so the girder spans are unchanged.

This checks static placement. Actual tool handling, alignment at the port, the turn inside the manifold and reach to the tubes still depend on the selected equipment.

## Rebuild

The [Compact export](../../../../geometry/docs/blender-detail.md) is the default. Append `-- --detail full` to generate `WISTR-gallery-D096-full.blend` separately. Both builds use full-detail inputs for the same fit checks.

For just the [standalone gallery](../../../../geometry/docs/plant-rebuild.md#standalone-six-generator-gallery), run `python3 scripts/rebuild_plant.py gallery-d096 --run`. For the complete installation, use `python3 scripts/rebuild_plant.py plant --run`. Rebuild the installation inputs after switching from the earlier gallery chain. The command below reruns just the final views using the current full bank and fitted installation.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/build_sg_gallery_d096.py
```

The builder saves the model and review files in `outputs/sg-gallery-d096/`. Append `-- --quick` for smaller preview renders without rewriting the Blender file.
