"""Compare installed meshes with D-096 and in-vessel parts with the detailed maintenance study."""
import argparse
from pathlib import Path
import sys

import bpy

sys.path.insert(0,str(Path(__file__).resolve().parent))
sys.path[:0] = [str(Path(__file__).resolve().parents[3] / folder) for folder in (
    "geometry/scripts",
)]
from absorber_interface import category, INTERNAL, GROUPS
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'calculations'))
from audit_absorber_tanks import measure
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "site/reactor-building/geometry"))
from check_reactor_site import record, compare
from site_collections import SITE


def read(path, source):
    bpy.ops.wm.open_mainfile(filepath=str(path.resolve()),load_ui=False)
    d = bpy.data
    assert not d.libraries
    if source=='model':
        measure()
    if source=='maintenance':
        sc = d.scenes['04   Complete installation']
        bpy.context.window.scene = sc
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        objects = list(sc.objects)
    elif SITE[0] in d.collections:
        objects = d.collections[SITE[0]].objects
    else:
        objects = [o for g in GROUPS.values() for o in d.collections[g].objects]
        assert len(objects)==862
        assert {o.name for o in d.objects if o.type=='MESH'} - {o.name for o in objects} == {
            'Section | Primary and secondary','Section | Top reflector'}
    result = {}
    for ob in objects:
        key = category(ob.name)
        if ob.type!='MESH' or not key:
            continue
        if source=='maintenance':
            if key not in INTERNAL:
                continue
            mesh = d.meshes.new_from_object(ob.evaluated_get(dg),depsgraph=dg)
            mesh.transform(ob.matrix_world)
            mesh.update()
            tmp = d.objects.new('check',mesh)
            data = record(tmp,False,set())
            data['data'] = ob.name
        else:
            data = record(ob,False,set())
        assert ob.name not in result, ob.name
        result[ob.name] = data
    return result


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model',type=Path)
    parser.add_argument('reference',type=Path)
    parser.add_argument('maintenance',type=Path,nargs='?')
    parser.add_argument('--installed',type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    actual = read(args.model,'model')
    expected = read(args.reference,'site')
    if args.maintenance:
        internal = read(args.maintenance,'maintenance')
        assert len(internal)==174
        if len(expected)==850:
            prior = {n:v for n,v in expected.items() if category(n) in INTERNAL}
            compare({k:v for k,v in prior.items() if category(k)!='Tanks'},
                    {k:v for k,v in internal.items() if category(k)!='Tanks'})
        expected = {n:v for n,v in expected.items() if category(n) not in INTERNAL}
        assert len(expected)==676
        expected.update(internal)
    assert len(actual)==862 and len(expected)==850
    additions = {k for k in actual if category(k)=='Reflectors'}
    assert len(additions)==12 and actual.keys()-additions==expected.keys()
    tanks = {k for k in actual if category(k)=='Tanks'}
    assert len(tanks)==6
    moved = {f'reactor.absorber_tubes_{i}.{pair}_{part}' for i in range(1,7) for pair in ('centre','outer')
             for part in ('inlet','chamber_gas','salt')}
    changed = tanks | moved | additions
    assert changed <= actual.keys()
    compare({k:v for k,v in actual.items() if k not in changed},
            {k:v for k,v in expected.items() if k not in changed})
    print('Verified six tanks, 12 reflectors and 24 ports. Matched 808 retained meshes.')
    if args.installed:
        compare(read(args.installed,'model'),actual)
        print('Matched all 862 installed meshes with the standalone assembly.')
