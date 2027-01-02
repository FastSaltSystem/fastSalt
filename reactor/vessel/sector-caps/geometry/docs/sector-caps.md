# D-096 sector caps and plugs

[Compact model](../../../../../geometry/outputs/sector-caps/WISTR-sector-caps.blend) · [Full model](../../../../../geometry/outputs/sector-caps/WISTR-sector-caps-full.blend) · [Counts and hook positions](../../../../../geometry/outputs/sector-caps/checks.json)

Each sector has 55 cap and plug meshes. The fuel tank sector owns six additional parts, the attachment and five frame members. The frame supports the plug and clears the service tubes. It stays with the fuel tank as the cap lifts, then travels with that tank during extraction.

Select a scene in Blender to change the view. The local links work after generation.

| Scene | What to look for |
| --- | --- |
| [01 · Six seated caps](../../../../../geometry/outputs/sector-caps/overview.png) | Cap plates, lifting hooks and plug positions |
| [02 · Caps and plugs from below](../../../../../geometry/outputs/sector-caps/underside.png) | Underside of the six caps with the frames hidden |
| [03 · Cap and plug 1](../../../../../geometry/outputs/sector-caps/sector.png) | One plate, its four hooks and its plug assembly |
| [04 · Sector 1 plug detail](../../../../../geometry/outputs/sector-caps/plug.png) | Stepped body, face seal, welds and captive fasteners with the plate and frame hidden |
| [05 · Fuel tank sector 1 support](../../../../../geometry/outputs/sector-caps/support.png) | One frame and its mating plug body for context |
| [06 · Six fuel tank sector supports](../../../../../geometry/outputs/sector-caps/frames.png) | The six frames without caps or plugs |

## Build

Run in `geometry/` with Blender available. The one-stage build needs only this repository's Python sources. The last command also renders the six PNGs.

```sh
python3 scripts/rebuild_plant.py sector-caps --check
python3 scripts/rebuild_plant.py sector-caps --run
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../reactor/vessel/sector-caps/geometry/build_sector_caps.py
```

The [builder](../build_sector_caps.py) uses [reactor dimensions](../../../../../geometry/models/wistr_reactor.py), the [installation datum](../../../../../geometry/models/absorber_layout.py), and the same [cap](../../../../../geometry/src/textual_graphics/reactor_geometry.py), [hook](../../../../../geometry/src/textual_graphics/reactor_lifting.py) and [plug](../../../../../geometry/src/textual_graphics/reactor_plugs.py) routines as the reactor study. The standalone model freezes the seated pose. The [reactor study](../../../../../geometry/outputs/reactor-study/wistr-reactor-study.blend) parents the plug and the [support frame](../../../../../geometry/src/textual_graphics/reactor_tubing.py) separately to the corresponding fuel tank (`reactor.sector_N.core`). The captive fasteners stay on the cap. The frame has its own assembly, `reactor.sector_support_N`. Its mesh identifiers retain the historical `reactor.sector_plug_N` prefix for compatibility with D-096.

The [interface](../sector_interface.py) assigns a cap and plug collection and a separate fuel tank support collection to each sector. The [site](../../../../../site/reactor-building/geometry/docs/reactor-site.md) imports the six cap collections from this Full output and the six frame collections from the [independent reactor core](../../../../core/geometry/docs/reactor-core.md) and compares the 24 hook envelopes with the insulation recess data. The spider, absorber plugs, transfer lines and removable insulation remain with their respective assemblies. The detail scenes reuse the installed objects.

## Verification

Compare with a preserved Full D-096 installation before rebuilding the plant. The second command reuses other current component builds.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P ../reactor/vessel/sector-caps/geometry/check_sector_caps.py -- \
  outputs/sector-caps/WISTR-sector-caps-full.blend \
  /path/to/reference/WISTR-gallery-D096-full.blend
python3 scripts/rebuild_plant.py plant --from sector-caps --run
```

With Blender 5.2.2, the isolated build reproduced all 366 installed meshes at revision `0b7ef33`. The [comparison](../check_sector_caps.py) checks object and mesh names, vertex coordinates, face topology, transforms, materials, visibility and modifiers. Compact retains the same geometry because this assembly has no swept service pipes. These checks establish model equivalence only.

The six affected stages reproduced the existing Compact and Full D-096 fingerprints and all 3,370 site objects. The pump, insulation, gallery and frame reports matched byte for byte, including the eight straight approaches that intersected the end braces. See the later [angled approach](../../../../../heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md#maintenance-access). The rest of the plant was reused. The current installation uses the [Gas Services](../../../../../site/gas-services/geometry/docs/gas-services.md) input for nitrogen equipment.
