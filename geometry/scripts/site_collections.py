"""Shared site collections and Blender assembly helper."""
import bpy


LEGACY_SITE = ('Current vessel, well, catwalk and fixed services', 'Reactor | cut wall',
        'North services and control annex', 'Air | south intake and northwest stack',
        'Access | southeast stair and bridge', 'Exterior | reactor shell and dome')
CRANE = 'Reactor | circular crane'
# Keep the exterior shell last so cutaway views can omit it.
SITE = (*LEGACY_SITE[:-1], CRANE, LEGACY_SITE[-1])


def append_groups(path, names):
    with bpy.data.libraries.load(str(path), link=False) as (lib, add):
        missing = set(names) - set(lib.collections)
        if missing:
            raise ValueError(f'{path} missing collections {sorted(missing)}')
        add.collections = list(names)
    return add.collections
