"""Recompute the tall curved tank compartment volumes from the saved Blender fit."""
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
model = json.loads((HERE/'curved-tanks.json').read_text())
layout = model['layout']
output = HERE/'outputs/curved-tanks'
output.mkdir(parents=True, exist_ok=True)
name = 'Curved maintenance tank capacity - Hurmet.md'
sheet = ['''---------------
decimalFormat: 1,000,000.
dateFormat: yyyy-mm-dd
fontSize: 12
pageSize: letter
saveDate: 2026-12-30
---------------

# Curved maintenance tank capacity

=format = "h3"

One vessel-mounted tank serves one of six equal sectors. Compare each compartment separately. The October rectangular tank used a gross sector envelope and a 50% deduction. This check uses the modeled dimensions and individual displacements.

## Shared geometry

Source fastSaltModels 5bd4b5b, tall-tanks fit report and compact_tanks.py. Use ideal arcs between the end walls and dividers. Deduct four 150 mm OD air tubes in each bay and a full plate envelope on each adjoining divider face. The common air chamber lies below the floor.''']
refs = {}
def inp(n,v,u=''):
    sheet.append(f'={n} = {v:.14g} {u}'.rstrip())
def eq(n,e,v,u='m3'):
    refs[n]=v
    sheet.append(f'>{n} = {e} = %% {u}'.rstrip())
outer = layout['tank_outer_m']
inner = outer-layout['radial_width_m']
h = layout['net_height_m']
lo, hi = inner+.030, outer-.028
tubes = math.pi*.15**2*h
plate = .010*(hi-lo-.030)*(h-.030)
assert model['tank_count']==6 and model['bores_per_tank']==12
assert math.isclose(h,layout['outer_height_m']-.040-.052)
inp('Tanks',model['tank_count'])
inp('Height',layout['outer_height_m'],'m')
inp('InnerShell',inner,'m')
inp('OuterShell',outer,'m')
inp('AirOD',.15,'m')
inp('AirCount',4)
inp('PlateThickness',layout['plate_thickness_m'],'m')
for key,mm in [('Floor',40),('Lid',52),('InnerWall',30),('OuterWall',28),('EdgeDeduction',30)]:
    inp(key,mm,'mm')
eq('ClearHeight','Height - Floor - Lid',h,'m')
eq('Inner','InnerShell + InnerWall',lo,'m')
eq('Outer','OuterShell - OuterWall',hi,'m')
eq('Cooling','AirCount * pi * AirOD^2 * ClearHeight / 4',tubes)
eq('Plate','PlateThickness * (Outer - Inner - EdgeDeduction) * (ClearHeight - EdgeDeduction)',plate)
sheet.append('''## Paired inventories

U-M, Core Design Evolution of Wielenga Innovation Salt Tank Reactor, 15 November 2025, Table 47, p. 121, as transcribed by the model. Whole-core region quantities are in litres. Bay spans are in degrees after wall deductions. The model sized these spans for 25% extra space above inventory.''')
litres = [1435,2187,3184,3254,3191,5273]
for i,v in enumerate(litres,1):
    inp('Region'+str(i),v,'L')
for j,b in enumerate(layout['bays']):
    i=2*j+1
    tag='Bay'+str(j+1)
    sheet.append('### '+b['pair'])
    span=b['end_deg']-b['start_deg']
    faces=(1,2,1)[j]
    gross=math.pi*(hi**2-lo**2)*span*h/360
    net=gross-tubes-faces*plate
    charge=sum(litres[i-1:i+1])/6000
    for v,key in [(net,'after_tubes_m3'),(charge,'inventory_m3'),(tubes,'cooling_tube_displacement_m3'),(faces*plate,'plate_displacement_m3')]:
        assert math.isclose(v,b[key],abs_tol=1e-10)
    inp(tag+'Degrees',span)
    eq(tag+'Gross',f'pi * (Outer^2 - Inner^2) * ClearHeight * {tag}Degrees / 360',gross)
    eq(tag+'Net',f'{tag}Gross - Cooling - {faces} * Plate',net)
    eq(tag+'Charge',f'(Region{i} + Region{i+1}) / Tanks',charge)
    eq(tag+'Space',f'{tag}Net - {tag}Charge',net-charge)
    eq(tag+'Extra',f'{tag}Space / {tag}Charge',net/charge-1,'')
sheet.append('## Total per tank')
for key in ('Net','Charge','Space'):
    terms=['Bay'+str(j)+key for j in (1,2,3)]
    eq('Tank'+key,' + '.join(terms),sum(refs[t] for t in terms))
sheet.append('The agreement checks the model arithmetic. The inventory source and target allowance are shared with the layout. Small fittings, internal pickups, connected lines, changes of density and operating reserves remain outside the calculation. The modeled stored level is above the core base. Capacity alone does not establish retention, cooling or criticality margins.')
(output/'refs.json').write_text(json.dumps(refs,indent=2)+'\n')
(output/'source.txt').write_text('\n\n'.join(sheet)+'\n')
subprocess.run(['node',str(HERE.parents[2]/'heat-transport/coolant-pump/calculations/modular-pump/check.cjs'),name,
                '../../../../../heat-transport/steam-generator-gallery/calculations/outputs/geometry-review/worksheet.html'],cwd=output,check=True)
if '--refresh' in sys.argv:
    shutil.copyfile(output/name,HERE/name)
assert (HERE/name).read_bytes()==(output/name).read_bytes()
print(refs)
