# Absorber gas connections on the elevated channel

The [Blender model](../../../../geometry/outputs/absorber-gas/WISTR-absorber-gas.blend) builds on the [catwalk gas channel](../../../../site/gas-services/geometry/docs/catwalk-gas.md). It preserves the fuel gas routes. Sheet 4 of the shared absorber P&ID supplies the circuit and line tags.

| View | What to look for |
| --- | --- |
| [03 Combined services](../../../../geometry/outputs/absorber-gas/combined.png) | Both pairs of lines between the gas treatment area and the catwalk |
| 04 Building | All equipment, including the grating around the new drops |
| [06 Side view](../../../../geometry/outputs/absorber-gas/route.png) and [07 Wall opening](../../../../geometry/outputs/absorber-gas/opening.png) | The channel and wall crossing |
| [08 Absorber modules](../../../../geometry/outputs/absorber-gas/network.png) | All twelve modules, with the deck hidden |
| [09 Module pair](../../../../geometry/outputs/absorber-gas/detail.png) | Branches for 701A and 701B |
| [10 Channel](../../../../geometry/outputs/absorber-gas/channel.png) | Blue and red absorber tubes between gold and purple fuel services |

The blue nitrogen line N-700 connects B-700N to H-700N. The red discharge line G-700 connects H-700R back to B-700T. Each module has one branch from the nitrogen header and one to the discharge header. The model uses 25 mm outside diameter for all new tubes. The A/B assignments around the catwalk are provisional. The service room endpoints and the ports on the existing module envelopes represent interfaces. Valve hardware, internal plumbing and tube supports are omitted.

The [builder](../build_absorber_gas.py) checks both branches at each module, tee and header contacts, the tray envelope, and intersections with existing building meshes and the wall section. These visual checks do not establish installation clearances or performance. The [route record](../../../../geometry/outputs/absorber-gas/routes.json) lists the endpoints, lengths in metres, and mesh contacts.

Rebuild from `geometry/` with the elevated channel model generated.

```sh
/Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --python-exit-code 1 --python ../reactor/absorber/geometry/build_absorber_gas.py
```
