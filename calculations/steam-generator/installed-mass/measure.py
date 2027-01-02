"""Group placements in an export of the full standalone D-096 bank."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text())
def group(name):
    g,=[v for k,v in d.items() if k.startswith(name)]
    return g
def volume(name):
    g=group(name)
    return sum(volume(child) for child in g["children"])+sum(item(r) for r in g["items"])
def item(r):
    if len(r)==2:
        return volume(r[1])
    if r[3]:
        return r[2]
    assert r[0].startswith(('Upper half shell','L-101AG | fixed side header'))
    return 0
def count(name):
    g=group(name)
    return sum(count(k) for k in g['children'])+sum(1 if len(r)==4 else count(r[1]) for r in g['items'])
def items(key):
    return group(key)['items']
assert count('X2 |')==33170 and len(items('A |'))==10
assert len(items('Access | Eight removable'))==8
assert len(items('D | Two'))==128
assert len(items('Hot | Bolts'))==len(items('Cold | Bolts'))==64
assert sum(not r[3] for g in d.values() for r in g['items'] if len(r)==4)==3
assert sum(not r[3] for r in items('C | Covers'))==2
assert sum(not r[3] for r in items('J | Fixed'))==1
def total(*keys):
    return sum(volume(k) for k in keys)
def sheets(top):
    return sum(item(r) for r in items('01 |') if (r[1][2][0]>13)==top)
lower=volume('D096 | Welded')
access=total('02 |','Access | Eight hollow','Access | Eight removable')
fixed=sum(item(r) for r in items('D096 | Welded'))
through=total('Hot | Elbow through','Cold | Elbow through')
a=dict(placements=count('X2 |'),module_placements=count('Source |'), module_m3=volume('Source |'),
       bank_m3=volume('X2 |'), ties_m3=volume('G |'), headers_m3=volume('V3 |'),
       fixed_m3=fixed, through_m3=through, upper_m3=volume('D096 | Upper')+sheets(True),
       lower_m3=lower-access, secondary_shells_and_access_m3=access,
       common_m3=total('03 |','04 |','07 |','08 |','09 |','10 |','12 |')+sheets(False),
       gas_links_m3=sum(item(r) for r in items('D096 | Inter') if 'gas end' not in r[0]),
       gas_cap_m3=sum(item(r) for r in items('D096 | Inter') if 'gas end' in r[0]))
print(json.dumps(a,indent=2))
