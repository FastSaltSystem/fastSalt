"""Full-cover comparisons. Dimensions in mm, stress in MPa. Run in this directory."""
from pathlib import Path
import json
from math import pi
here=Path(__file__).resolve().parent
geometry=next(a for a in here.parents if (a/'heat-transport').is_dir())/'heat-transport/steam-generator-gallery/calculations/modular-generator/installed-geometry.json'
clear=json.loads(geometry.read_text())['frame']['slot_widths_m']
assert [round(w*1000,1) for w in clear]==[740.9,770.2]
p=30
width,length=305,2214
force=p*width*length
pitch=480
edge=p*width/2
A=1473
assert abs(pi*(48-.9382*5)**2/4-A)<1
lines=['# Full-size water and steam covers','',
'One removable semicircular shell per manifold would expose the 315 tube ends in that manifold. This comparison considers four independent shells per module, with both existing pairs of horizontal tube sheets. It excludes shared covers and redesigned pressure vessels.','',
'## Pressure load','',
f'At the [earlier comparison pressure](../../Twin%20semicircular%20manifolds%20-%20Hurmet.md) of {p} MPa gauge, the opening load over a {width} × {length:,} mm clear projection is {force/1e6:.2f} MN per shell. In a long uniform section, assigning half the pressure thrust to each long edge gives {edge:,.0f} N/mm along that edge. This is a lower-bound load scale based on clear width. The effective seal width across the manifold would be larger.','',
'For scale, the [coarse M48 tensile area](https://www.krea.tr/marketing/insights/technical/metric-thread-dimensions/) is 1,473 mm². The table divides pressure thrust by total tensile area per pitch. The pitch and row counts are hypothetical.','',
'| Pitch | Rows per long edge | Average pressure-only stress |','|---:|---:|---:|']
for space in (100,120,150):
 for n in (1,2):
  lines.append(f'| {space} mm | {n} | {edge*space/(A*n):.0f} MPa |')
lines+=['','No allowable stress is assumed. These are neither incremental bolt stresses under preload nor qualified bolt sizes. The calculation excludes end loads and sealing compression, unequal load sharing, flange bending, prying, thermal transients, fatigue, creep and relaxation. Feedwater and steam require separate hot-service checks.','',
'## Extraction from the plenum','',
'The [section](section.png) shows the module above the [installed three-girder frame](https://github.com/FastSaltSystem/fastSaltModels/blob/c29088c6657b6c03cd63c235c77a313741c5eabc/docs/sg-open-plenum.md). The clear slots span from the edge of the center girder at 191 mm to each outer girder. For a straight drop, compare each bare half-shell footprint at the sheet with that slot. Values in mm.','',
'| Service | Shell width | Slot width | Inner shell overlaps center girder | Outer shell overlaps side girder | Gap between shells |','|---|---:|---:|---:|---:|---:|']
for label,r,w in zip(('Feedwater','Steam'),(196.9,226.2),clear):
 lines.append(f'| {label} | {2*r:.1f} | {w*1000:.1f} | {191-(335-r):.1f} | {815+r-(191+w*1000):.1f} | {pitch-2*r:.1f} |')
lines+=['','These are projected overlaps, not operating collisions. A single unflanged shell is narrower than the slot. It would need a sideways shift before it reaches the beam, or different supports. The current transverse supports obstruct the initial drop at about 6 mm. A fixed dipped crossbeam would still span the removal path. The table omits attached branches, cover flanges, lifting equipment and the additional constraints at the post stations.','',
'## What would change','',
'A full cover would need independent support for the tube sheets during removal, a clear route past the crossmembers, detachable branches, and a closure capable of reacting pressure while preserving the seal. The 480 mm center spacing also limits the width of each of two equal, centered, separate flanges to 480 mm even with zero working gap. No replacement frame or pressure joint has been verified.','',
'See the [two additional ports option](../README.md) if this redesign proves unattractive.']
(here/'full-cover.md').write_text('\n'.join(lines)+'\n')
print('\n'.join(x for x in lines if x.startswith('|')))
