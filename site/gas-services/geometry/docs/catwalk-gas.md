# Catwalk fuel gas connections

The [elevated channel](../../../../geometry/outputs/catwalk-gas-channel/WISTR-catwalk-gas-channel.blend) and [floor alternative](../../../../geometry/outputs/catwalk-gas-floor/WISTR-catwalk-gas-floor.blend) preserve the [first draft](../../../../geometry/outputs/catwalk-gas/WISTR-catwalk-gas.blend). Each version builds on the [elevated pressure units](../../../../reactor/fuel-maintenance/geometry/docs/catwalk-pressure.md). Open the scene selector to see the following views.

| Scene | Review |
| --- | --- |
| [01 All six tanks](../../../../geometry/outputs/catwalk-gas-channel/gas.png) | Three modules with the vessel and deck hidden |
| [02 P3](../../../../geometry/outputs/catwalk-gas-channel/pair.png) | Tanks 6 and 1 and their shared pressure unit |
| [03 Common services](../../../../geometry/outputs/catwalk-gas-channel/headers.png) | Supply and return connections from the service building to the three units |
| 04 Building | All routes in the assembled building, including the enlarged well and catwalk grating |
| [05 Under the deck](../../../../geometry/outputs/catwalk-gas-channel/deck.png) | Branches beside the absorber services, with floor runs, grating and enclosure hidden |
| [06 Channel](../../../../geometry/outputs/catwalk-gas-channel/route.png) and [floor](../../../../geometry/outputs/catwalk-gas-floor/route.png) | Matching views of the two routes |
| [07 Wall section](../../../../geometry/outputs/catwalk-gas-channel/opening.png) | The gas lines pass through the existing opening above the air duct and water header |

## Service routes

The source model places the bottom of the shared opening 3.50 m above the slab and the top of the fresh-air duct 2.62 m above the slab. The supply and off-gas centerlines pass through the opening at 4.40 and 4.65 m. The elevated version rises inside the wall to a roughly 13 m long channel just below the catwalk. The floor version descends inside the perimeter duct, crosses at 0.40 m above the floor and rises under the catwalk.

| Model | Supply | Off-gas | Combined |
| --- | ---: | ---: | ---: |
| Original | 40.12 m | 38.24 m | 78.36 m |
| [Floor](../../../../geometry/outputs/catwalk-gas-floor/routes.json) | 37.07 m | 34.90 m | 71.97 m |
| [Elevated](../../../../geometry/outputs/catwalk-gas-channel/routes.json) | 28.53 m | 25.80 m | 54.33 m |

Lengths follow each centerline from its original gas treatment building terminal to its junction with the header. The junction locations vary slightly along the same header arcs. The header arcs, module branches and tank connections are excluded. The channel is a space reservation. Its supports, installation and crane access still need review. Scene 07 uses a cropped wall reference derived from the original opening dimensions.

## Tank assignments

P1 serves tanks 2 and 3, P2 serves 4 and 5, and P3 serves 6 and 1. Each tank has a blue pressure line, a green surge line and a purple off-gas line. The gold supply joins the surge vessel at each module. The off-gas branches join a separate collector that bypasses the vessels. Both common headers follow the underside of the catwalk and tie into the existing gas treatment building lines. The building end of each original line is unchanged.

Each block on a curved tank lid represents the interface to the tank's selector rack. The individual selectors, internal branches, supports and penetration details remain outside the study. The deck grating and annular lid have visual openings for the routes. Tube widths and fittings are illustrative.

The [route file](../../../../geometry/outputs/catwalk-gas-channel/routes.json) records centerline lengths and coordinates. The [builder](../build_catwalk_gas.py) checks tank pairing, end contacts, common header continuity and selected mesh intersections in the building scene. These checks address placement only. They do not establish fluid continuity inside components, structural adequacy, access, drainage or gas system performance.

Rebuild from the models repository root after generating the catwalk placement study.

```sh
/Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --python-exit-code 1 --python ../site/gas-services/geometry/build_catwalk_gas.py
```

The default build opens on scene 06 of the elevated version. Append `-- --floor` to rebuild the separate floor draft.
