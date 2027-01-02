# Gallery layout and interfaces

The [standalone gallery](../geometry/build_sg_gallery_standalone.py) places six copies of the preferred bank. It reads the full bank and the gas receiver geometry from the generator build. Its five overview scenes show the assembly before installation. The [installed views](../geometry/docs/sg-gallery-d096.md) show how the equipment fits into the surrounding plant.

| Change | Owner and interface |
| --- | --- |
| Tubes, manifold covers, module frame or bank dimensions | The [generator](../../steam-generator/README.md) owns the [parameters](../../steam-generator/parameters.toml) used to place the banks. |
| Building, underfloor frame, insulation panels and ductwork | The gallery owns the [frame](../geometry/sg_gallery_frame.py) and [air paths](../geometry/sg_gallery_air.py). Panel thickness comes from the [insulation record](../../../design/engineering/insulation.toml). |
| Salt branches and plant piping | [Gallery services](../geometry/sg_gallery_services.py) and [coolant routing](../../coolant-circuit/geometry/docs/coolant-circulation.md) share the [collector geometry](../../coolant-circuit/geometry/coolant_headers.py) and [circuit inputs](../../coolant-circuit/parameters.toml). |
| Steam and feedwater | The gallery owns the cross headers. The [turbine interface](../../../power-plant/geometry/turbine_interface.py) defines where the plant piping meets them. |
| Installation | [Install the gallery](../geometry/install_sg_gallery.py) with the site, storage, turbine and circulation models. The [plant builder](../../../geometry/scripts/build_sg_gallery_d096.py) checks the installed equipment after the pumps and insulation are in place. |

## Design history

The [detailed layout](../geometry/docs/sg-gallery-detail.md) and [square exhaust study](../geometry/docs/sg-square-exhaust.md) predate the [modular gallery](../geometry/docs/sg-modular-gallery.md). The support studies progress from the [open plenum](../geometry/docs/sg-open-plenum.md) through [post bracing](../geometry/docs/sg-braced-plenum.md), [center bracing](../geometry/docs/sg-cross-braced-plenum.md) and [transverse ties](../geometry/docs/sg-transverse-plenum.md). Use the [current assembly and inspection views](../geometry/docs/sg-gallery-d096.md) for D-096.
