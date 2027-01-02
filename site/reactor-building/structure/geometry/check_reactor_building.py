"""Compare an empty building to the structural subset of a Full D-096 plant."""
import argparse
from pathlib import Path
import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "geometry/scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "site/reactor-building/geometry"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str((Path(__file__).resolve().parents[4] / "geometry")/'models'))
import reactor_building_layout as layout
from building_interface import ACCESS, STRUCTURE, verify_access
from check_reactor_site import SHELL_OPENINGS, SITE, compare, record


def check_parked_crane(scene, lifting):
    """Check visible installed surfaces at the displayed bridge and hook position."""
    bpy.context.window.scene = scene
    graph = bpy.context.evaluated_depsgraph_get()

    def surface(ob):
        ev = ob.evaluated_get(graph)
        mesh = ev.to_mesh()
        try:
            return BVHTree.FromPolygons([ev.matrix_world @ v.co for v in mesh.vertices],
                                        [p.vertices[:] for p in mesh.polygons])
        finally:
            ev.to_mesh_clear()

    def bounds(ob):
        return [(min(v), max(v)) for v in zip(*(ob.matrix_world @ Vector(c) for c in ob.bound_box))]

    shapes = [ob for ob in lifting.objects if ob.type in {'MESH', 'CURVE'}]
    assert len(shapes) == 16 and all(not (o.hide_viewport or o.hide_render) for o in shapes)
    crane = [(o, bounds(o), surface(o)) for o in shapes]
    hits = []
    for ob in scene.objects:
        if ob.type not in {'MESH','CURVE'} or ob.name in lifting.objects or ob.hide_render or ob.hide_viewport:
            continue
        box = bounds(ob)
        mesh = None
        for part, limit, tree in crane:
            if all(a <= d and b >= c for (a,b),(c,d) in zip(box,limit)):
                if mesh is None:
                    mesh = surface(ob)
                if tree.overlap(mesh):
                    hits.append((part.name, ob.name))
    assert not hits, hits
    print('Parked crane clear of other visible installation meshes and curves.')


def inspect(path, installed):
    bpy.ops.wm.open_mainfile(filepath=str(path.resolve()), load_ui=False)
    d = bpy.data
    assert not d.libraries, list(d.libraries)
    if installed:
        scene = d.scenes['11 | Full installation']
        assert all(name in scene.collection.children for name in SITE)
    else:
        views = [(0, 1, 2, 3, 5), (0, 1, 2, 3, 5), (0, 2, 3, 4), (0, 3), (0, 1, 3, 5)]
        assert len(d.scenes) == len(views)
        for i, (scene, indices) in enumerate(zip(sorted(d.scenes, key=lambda s: s.name), views)):
            groups = {STRUCTURE[j] for j in indices}
            assert set(scene.collection.children.keys()) == groups, scene.name
            assert all(ob.type == 'CAMERA' for ob in scene.collection.objects), scene.name
        assert set(d.collections.keys()) == set(STRUCTURE), list(d.collections.keys())
    lifting = d.collections[SITE[-2] if installed else STRUCTURE[-1]]
    assert len(lifting.objects) == 17 and 'building.circular_crane' in lifting.objects
    if installed:
        for name in ('11 | Full installation', '20 | Open reactor building'):
            assert lifting.name in d.scenes[name].collection.children, name
        check_parked_crane(scene, lifting)
    openings = set()
    parts = {}
    shell = (SITE[0], SITE[1], SITE[3], SITE[4], SITE[-1], SITE[-2])
    names = shell if installed else STRUCTURE
    print('ACCESS', verify_access(d.collections[names[0]], d.collections[names[1]],
                                  d.collections[names[4]], layout))
    for i, name in enumerate(names):
        group = d.collections[name]
        assert not group.children
        for ob in group.objects:
            if installed and i == 0 and not ob.name.startswith((*ACCESS, 'Floor')):
                continue
            if installed and i == 2 and not ob.name.startswith('Wall opening tool'):
                continue
            parts[i, ob.name] = record(ob, installed, openings)
    assert openings == (SHELL_OPENINGS if installed else set()), openings
    return parts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', type=Path)
    parser.add_argument('reference', type=Path)
    parser.add_argument('--report-mesh-names', action='store_true',
                        help='Report generated mesh name differences separately for older files.')
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    actual = inspect(args.model, False)
    expected = inspect(args.reference, True)
    compare(actual, expected, args.report_mesh_names)
    print(f'Matched {len(actual)} building objects across {len(STRUCTURE)} collections. '
          f'Confirmed {len(SHELL_OPENINGS)} additional pump service cuts in the installation.')
