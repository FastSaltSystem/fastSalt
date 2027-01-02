"""Identify the D-096 building parts independently of Blender creation order."""
import re

# Wall interfaces shared by the structure and site ducts (azimuth, elevation, clear radius).
INLET = (255, -7.60, 1.08)
EXHAUST = (135, 1.35, 1.19)

STRUCTURE = ('Structure | Access and floor', 'Structure | Cut wall',
             'Structure | Wall openings',
             'Structure | Stair', 'Structure | Shell', 'Structure | Circular crane')
ACCESS = ('equipment.catwalk_stair.', 'equipment.maintenance_laydown.',
          'equipment.reactor_catwalk.', 'building.equipment_access.')


def assign_access_ids(parts):
    """Reproduce the D-096 datablock IDs after separating the legacy scene."""
    stairs = iter(range(1165,1266))
    posts = iter(range(1664,1700))
    knees = (5,7,8,*range(13,22))
    outer = [i for i in range(24) if i not in (1,13)]
    for i,o in enumerate(parts):
        o.name = f'Access object {i}'
        o['beam'] = o.data.name.startswith('Cylinder')
        o.data.name = f'Access mesh {i}'
    for o in parts:
        n = o['source_id']
        base = re.sub(r'\.\d{1,9}$','',n)
        stair = n.startswith('equipment.catwalk_stair.')
        lay = n.startswith('equipment.maintenance_laydown.')
        suffix = 2
        if n.endswith(('rail1.1','inner_rail_1.1','cross_beam_17.2')):
            suffix = 3
        if stair and '.brace_' in n and n.endswith('-9.1'):
            suffix = 3
        if '.laydown_entry_jamb_' in n:
            suffix = 4
        if stair and n.endswith(('0.55','1.1','0.9')):
            suffix = 4 if n.endswith('0.9') else 3
        o.name = f'{base}.{suffix:03}'
        mesh = base+'.001'
        if o['beam']:
            if stair:
                idx = next(stairs)
            elif lay:
                idx = next(posts)
            elif '.knee_' in n:
                idx = knees[int(n.split('_')[-1])-1]
            elif '.inner_post_' in n:
                idx = 1119 + int(n.split('_')[-1])
            elif '.outer_post_' in n:
                idx = 1143 + outer.index(int(n.split('_')[-1]))
            elif '.stair_entry_jamb_' in n:
                idx = 1266 if '_200.' in n else 1267
            else:
                idx = 1268 + int('_20.' in n)
            mesh = f'Cylinder.{idx:03}'
        elif '.expanded_panel_' in n:
            mesh = o.name
        elif n.endswith('-0.12') or '.inner_rail_' in n or (stair and n.endswith(('0.55','1.1','0.9'))):
            mesh = n
        elif lay:
            if n.endswith('rail1.1'):
                mesh = base+'.002'
            if any(k in n for k in ('.grating','.column_8.', '.foot_8.', '.main_girder_',
                                    '.cross_beam_', '_receiving_tray', '.cover_bearing_', '.entry_bridge')):
                mesh = base+'.002'
            if 'cross_beam_17.2' in n:
                mesh = base+'.001'
        del o['beam']
        o.data.name = mesh


def verify_access(access, cut, shell, layout):
    """Sample the baked doorway in both wall representations and check laydown posts."""
    from math import radians, cos, sin
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree

    posts = [ob for ob in access.objects if '.laydown_entry_jamb_' in ob.name]
    assert len(posts) == 2, [ob.name for ob in posts]
    centres = [sum((ob.matrix_world @ Vector(c) for c in ob.bound_box), Vector()) / 8 for ob in posts]
    spacing = (centres[0] - centres[1]).length
    assert abs(spacing - 1.30) < 1e-4, spacing

    def surface(ob):
        return BVHTree.FromPolygons([ob.matrix_world @ v.co for v in ob.data.vertices],
                                    [p.vertices[:] for p in ob.data.polygons])

    spec = layout.ACCESS
    angle = radians(spec['angle'])
    radial = Vector((cos(angle), sin(angle), 0))
    tangent = Vector((-sin(angle), cos(angle), 0))
    start = radial * (layout.BUILDING['diameter']/2 - 2)
    half, height = spec['width']/2, spec['height']

    def hit(tree, offset, z):
        origin = start + tangent*offset + Vector((0, 0, layout.FLOOR_Z+z))
        return tree.ray_cast(origin, radial, 3.5)[0] is not None

    walls = [ob for ob in shell.objects if ob.name.startswith('Lower drum')]
    drums = {ob.name: surface(ob) for ob in walls}
    for side in (-1, 1):
        assert any(hit(tree, side*(half+.3), .60) for tree in drums.values()), 'Missing side wall'
    assert any(hit(tree, 0, height+.1) for tree in drums.values()), 'Missing wall above entrance'
    frame = [ob for ob in access.objects if ob.name.startswith('building.equipment_access.')]
    trees = {ob.name: surface(ob) for ob in [*frame, *cut.objects]}
    trees.update(drums)
    for name, tree in trees.items():
        for y in (-half+.01, 0, half-.01):
            for z in (.01, .60, 1.15, height/2, height-.01):
                assert not hit(tree, y, z), ('Blocked equipment entrance', name, y, z)
    return dict(width_m=spec['width'], height_m=height, angle_deg=spec['angle'],
                laydown_jambs=len(posts), jamb_spacing_m=round(spacing, 4))
