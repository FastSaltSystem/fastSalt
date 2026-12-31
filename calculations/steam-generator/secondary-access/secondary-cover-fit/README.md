# Can the water and steam covers drop out?

Five-section module, [D-095 geometry](https://github.com/FastSaltSystem/fastSaltModels/tree/90db52498aded8e79af6af9212cc1f122d20e68b/baselines/sg-lower-covers-2026-12-31). This is a feasibility comparison. The approved model is unchanged.

![Section through the supports](section.png)

## Removal path

In Blender, translating the bare half shells down by 5.8 mm produced no intersections with the contoured gussets. At 6.0 mm every shell intersected all five corresponding gussets. The gussets support the tube sheets. Even without the gussets the fixed outrigger limits downward travel. The outer seats also meet the outer edges of the sheets. The gap shown between shells is shared and partly occupied by the sheet supports. The check excludes fittings, rigging, seals and thermal movement.

## Pressure thrust per manifold

[Worksheet basis](../../Twin%20semicircular%20manifolds%20-%20Hurmet.md) · [Load table](loads.csv) · [Calculation](check.py)

The model has a 305 mm clear bore and a 2,214 mm field between end closures. Pressure separates the shell from the sheet across the projected opening. For each of the four shells, F = differential pressure × 305 mm × 2,214 mm. At 24 MPa absolute with 0.1 MPa outside this gives 16.14 MN. At the earlier 30 MPa gauge comparison pressure it gives 20.26 MN. The latter is a study input, not a confirmed rating.

An equal split across 64 M18 coarse bolts gives a pressure-only average of 317 kN per bolt and 1,649 MPa across the combined tensile areas. This is a comparison of load scales. Actual joint sizing needs the effective seal dimensions, seating and retained compression, flange rotation, local bending, thermal cycling and service-specific material data. Dividing external force by bolt count does not predict the incremental bolt load in a preloaded joint.

Keep the current inspection tees while evaluating tool reach to the farthest tube ends through the 63 mm water and 73 mm steam access bores. Verify probe access and plugging tool access separately.

[Thread areas](https://www.clevtec.com/Upload/Links/TensileStressAreaofbolt%20Imperial%20MetricThreads.pdf) · [Pressure and gasket loading background for circular flanges](https://prd-aws-docs.bentley.com/LiveContent/web/AutoPIPE-v2026/Help/en/Topics/Analysis/anal_flange_analysis_ASME_Section_VIII_Bolt_Load_Calculations.html)
