# Steam generator gallery

Six [ten-module steam generators](../steam-generator/README.md) form three pairs. This folder covers the equipment they share, the frame beneath them and their connections to the plant.

Open **`FirstLook.blend`** in this folder. Use the **Scene** selector at the top right of Blender to switch views.

| Scene | View |
| --- | --- |
| 10 | Installed gallery |
| 08 | Plenum cutaway |
| 16 | Six generators |
| 17 | Gallery piping |
| 18 | Air path |

[Model details](geometry/docs/sg-gallery-d096.md) · [Subsystem register](../../systems/README.md#steam-generator-gallery) · [Blender guide](../../geometry/docs/plant-rebuild.md#first-look)

To create or refresh the local file, run this command from the repository root. Use **Save As** for any edits you want to keep.

```sh
python3 geometry/scripts/rebuild_plant.py gallery-d096 --run
```

## Where to work

| Question | Start here |
| --- | --- |
| How do the banks fit together? | [Layout and interfaces](design/README.md) and [standalone builder](geometry/build_sg_gallery_standalone.py) |
| What supports the generators and where can tools reach? | [Frame and panels](geometry/sg_gallery_frame.py) and [inspection access](geometry/docs/sg-gallery-d096.md#maintenance-access) |
| How do the air and piping systems connect? | [Air paths](geometry/sg_gallery_air.py), [piping](geometry/sg_gallery_services.py) and [installation](geometry/install_sg_gallery.py) |
| Which calculations apply to this layout? | [Current results and earlier studies](calculations/README.md) |
| How do I check a change? | [Verification](verification/README.md) and [dependency tracker](../../systems/tracking.md) |

For a gallery-only change, use `python3 geometry/scripts/rebuild_plant.py gallery-d096 --from gallery-d096 --run` after the first build. Rebuild from the earliest changed input if the generator also changed. Use the [plant build](../../geometry/docs/plant-rebuild.md) to see the site connections.

[All Heat transport subsystems](../README.md)
