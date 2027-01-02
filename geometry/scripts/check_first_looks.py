"""Reopen each local overview and check its opening view and scene cameras in Blender."""
import filecmp
from pathlib import Path
import sys

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rebuild_plant import first_looks, products


# Most assemblies start at 01. These preserve the existing scene numbering.
OPENING = {"plant": "11 | Full installation", "pump": "02 | Complete drive and casing",
           "gallery-d096": "10 | Installed gallery"}


def verify(stage, path):
    source = next(products(stage, "compact"))
    if not filecmp.cmp(source, path, shallow=False):
        raise ValueError(f"{path} differs from {source}. Refresh the Compact build.")
    bpy.ops.wm.open_mainfile(filepath=str(path), load_ui=True)
    window = bpy.context.window
    scene = window.scene
    views = [a.spaces.active for a in window.screen.areas if a.type == 'VIEW_3D']
    if (bpy.data.libraries or len(bpy.data.scenes) < 2 or
            not scene.name.startswith(OPENING.get(stage, '01 '))):
        raise ValueError(f"Check opening scene or linked data for {path}")
    if not views or not any(not view.use_local_camera and view.camera == scene.camera
                            and view.region_3d.view_perspective == 'CAMERA' for view in views):
        raise ValueError(f"Missing overview camera view in {path}")
    for detail in bpy.data.scenes:
        window.scene = detail
        bpy.context.view_layer.update()
        if (not detail.camera or len(detail.objects) < 2 or
                not any(view.camera == detail.camera for view in views)):
            raise ValueError(f"Check {path}, scene {detail.name}")
    window.scene = scene
    print(f"{stage}: {scene.name}, {len(bpy.data.scenes)} scenes")
    return len(bpy.data.scenes)


paths = first_looks()
total = sum(verify(stage, path) for stage, path in paths.items())
print(f"Verified {len(paths)} FirstLook files and {total} scenes.")
