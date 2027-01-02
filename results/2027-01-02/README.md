# WISTR design review v0.2

2 January 2027 · D-096 · [One-page overview](WISTR-review.pdf) · [Offline review](https://github.com/FastSaltSystem/fastSalt/releases/download/v0.2/WISTR-review-v0.2.zip) · [Blender files](https://github.com/FastSaltSystem/fastSalt/releases/download/v0.2/FirstLook.zip)

![Turbine hall, gallery and reactor building](views/plant.jpg)

The Wielenga Innovation Salt Tank Reactor (WISTR) holds molten fuel in six sectors. Three coolant circuits each serve two steam generators. The design targets 1,500 MW of thermal power and 600 MW of net electrical output.

Extract the offline ZIP and open **index.html**. To explore the models, extract **FirstLook.zip** separately and open the top-level **FirstLook.blend** in Blender 5.2.2 LTS. Scene 11 shows the plant, scene 20 the open building and scene 30 the gallery. See [all 150 scenes](Scenes.txt).

## Changes since v0.1

The revised steam generators hold more salt, while the curved passages reduce the estimated pump duty. TK-401 grew to 12 m in diameter at the same 16 m height. Its working capacity now exceeds the hot charge plus the 10% allowance by 102.75 m³.

| Quantity | v0.1 | v0.2 |
|---|---:|---:|
| Salt in six generators | 452.44 m³ | 468.24 m³ |
| Mean pump rise | 214.36 kPa | 209.47 kPa |
| Three drives, electrical | 3.118 MW | 3.05 MW nominal |
| TK-401 bare diameter | 11.5 m | 12 m |
| Working storage capacity | 1,227.89 m³ | 1,337.47 m³ |
| Hot charge at 890 K | 1,105.76 m³ | 1,122.47 m³ |
| Margin after 10% allowance | 11.56 m³ | 102.75 m³ |

The upper and lower salt covers are removable. Welded water and steam manifolds have two additional inspection ports each. One flooded generator now weighs an estimated 1,034.43 t, up 10.77 t. [Hydraulic study](https://github.com/FastSaltSystem/fastSalt/blob/v0.2/heat-transport/steam-generator/calculations/installed-hydraulics/README.md) · [Mass study](https://github.com/FastSaltSystem/fastSalt/blob/v0.2/heat-transport/steam-generator/calculations/installed-mass/README.md) · [Worksheet register](worksheets.md)

The [16 subsystems](https://github.com/FastSaltSystem/fastSalt/blob/v0.2/systems/README.md) now share one repository. Shared engineering inputs and [dependency tracking](https://github.com/FastSaltSystem/fastSalt/blob/v0.2/systems/tracking.md) connect the calculations and Blender sources. The [D-096 checks](https://github.com/FastSaltSystem/fastSalt/blob/v0.2/site/verification/README.md) cover both Compact and Full geometry.

## Drawings in this review

- [Coolant P&ID](drawings/WISTR-coolant-PID.pdf) (7 sheets). Start with Sheet 1 for pump duty and Sheet 2 for TK-401.
- [Absorber P&ID](drawings/WISTR-absorber-PID.pdf) (5 sheets). Compare the chamber connections with the protection functions on Sheet 5.
- [Fuel maintenance P&ID](drawings/WISTR-fuel-maintenance-PID.pdf) (4 sheets). See Sheets 3 and 4 for operating modes and controls.

## Views of the installed model

- [Plant layout](views/plant.jpg) · The gallery links the turbine hall on the left to the reactor building on the right. Open `FirstLook.blend`, scene 11.
- [Reactor building](views/building.jpg) · The circular crane spans the vessel and the three coolant circuits. Open `FirstLook.blend`, scene 20.
- [Steam generator gallery](views/gallery.jpg) · Three pairs of generators share the gallery. Each generator contains ten modules. Open `FirstLook.blend`, scene 30.
- [One steam generator](views/generator.jpg) · Ten five-section modules form a bank. The salt connections run along the upper and lower edges. Open `heat-transport/steam-generator/FirstLook.blend`, scene 01.
- [Upper salt covers](views/covers.jpg) · The covers lift together. The gas line sits to one side of the crossovers. Open `heat-transport/steam-generator/FirstLook.blend`, scene 02.
- [Inspection access](views/ports.jpg) · The welded water and steam manifolds retain the plugged tees and add two inspection ports each. Open `heat-transport/steam-generator/FirstLook.blend`, scene 04.
- [Coolant circuits](views/loops.jpg) · The model shows all three pump locations and the connections to the gallery. Open `heat-transport/coolant-circuit/FirstLook.blend`, scene 01.
- [Coolant storage](views/storage.jpg) · The cutaway shows TK-401 inside its enclosure beside coolant preparation. Open `heat-transport/coolant-storage/FirstLook.blend`, scene 01.
- [Reactor core](views/core.jpg) · The six sectors sit together in the installed orientation. Open `reactor/core/FirstLook.blend`, scene 01.
- [Gas services](views/gasplan.jpg) · The distribution view enlarges the small lines for visibility. Use scene 01 for dimensions. Open `site/gas-services/FirstLook.blend`, scene 03.

## Questions for independent review

- How do the manifold brackets and support structure carry the revised generator loads? See INC-003 and INC-015.
- What measured losses and operating levels would confirm the pump duty? See INC-002.
- Which Michigan transient cases and MSU heat transfer results apply to D-096? See INC-018 and INC-019.

The [open findings](https://github.com/FastSaltSystem/fastSalt/blob/v0.2/systems/inconsistencies.md) comprise 14 verification items and one owner decision about the control room. Submit comments using [the form](review-comments.csv) and follow the [v0.2 review log](https://github.com/FastSaltSystem/fastSalt/blob/main/collaboration/review-log-v0.2.md).

## Sources and scope

[Engineering baseline f33748a](https://github.com/FastSaltSystem/fastSalt/tree/f33748aec6243348502a38a0b1cbc04aa165d8b7) · [Release](https://github.com/FastSaltSystem/fastSalt/releases/tag/v0.2) · [File manifest](manifest.json) · [Previous review](https://github.com/FastSaltSystem/fastSalt/releases/tag/v0.1)

The drawing PDFs come from the three current P&ID builders. The views use saved Compact scene cameras. The worksheet previews retain earlier alternatives and historical revisions. References to unavailable working files point to the original worksheet on GitHub. The installed hydraulic and mass reports take precedence for D-096. Geometry comparisons establish model consistency. They do not validate the engineering assumptions or close the open findings.
