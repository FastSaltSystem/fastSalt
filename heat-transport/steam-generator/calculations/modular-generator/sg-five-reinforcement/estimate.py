from pathlib import Path
import json,math
from math import pi,sqrt,sin,cos,radians
p=Path(__file__).resolve().parent
fit=json.loads((p/'fit.json').read_text())
src=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
saveDate: 2026-12-30
---------------

# Five-section module • reinforcement at the side openings

=format = "h3"

[View the comparison](index.html). This area estimate reserves space and weight for integral bosses. It does not qualify a nozzle, elbow or weld. The provisional pressure and stresses come from the twin semicircular manifold study. The model has two radial nozzles per service. Each axis is normal to its curved wall, 32° from downward vertical.

## Common inputs

=Pressure = 30 'MPa'

=Radius = 152.5 mm

=Metal = 7850 kg/m3

=Bend = 155 mm

=Angle = 32

>Phi = Angle * pi / 180 = %%

Use the Lamé bore hoop stress of a complete cylinder as a scale for the wall thickness. Compare the full area removed in a longitudinal plane through the nozzle with the added metal in that plane. Assume equal material strengths in shell and boss. Give no credit for welds or excess shell or branch thickness. The net pressure opening equals the fluid bore. A larger shell cutout would change the result.

Base and Top are outside diameters projected normal to the branch. Height is extra metal measured parallel to the nozzle axis. The outer profile tapers linearly from Base to Top. The inner boundary of the added metal follows the existing pipe OD. Need is the removed area, Added the trial area, and Ratio compares the two. Minimum is a geometric height for the selected widths only. Neither Ratio nor Minimum establishes an allowable load or a code margin.''']
refs={}
def calc(k,formula,u,val):
 src.append('>'+k+' = '+formula+' = %%'+(' '+u if u else ''))
 refs[k]=val
def entry(k,v,u):
 src.append('='+k+' = '+str(v)+' '+u)
for tag,st,t,d,D,bt,top,h,drop in [('Water',120,44.4,65,90,176,144,45,354.6),('Steam',80,73.7,75,116,250,206,55,324.4)]:
 label='Feedwater' if tag=='Water' else tag
 src.append('## '+label+' per connection')
 src.append('The assumed stress applies at '+('325 °C.' if tag=='Water' else '600 °C.')+' Drop is the vertical distance from the half-shell axis to the horizontal branch centerline.')
 for name,val,u in [('Stress',st,"'MPa'"),('Shell',t,'mm'),('Port',d,'mm'),('Outside',D,'mm'),('Base',bt,'mm'),('Top',top,'mm'),('Height',h,'mm'),('Drop',drop,'mm')]:
  entry(tag+name,val,u)
 def add(k,f,u,val):calc(tag+k,f.replace('@',tag),u,val)
 factor=sqrt((st+30)/(st-30))-1
 add('Wall','Radius * (sqrt((@Stress + Pressure) / (@Stress - Pressure)) - 1)','mm',152.5*factor)
 add('Neck','(@Outside - @Port) / 2','mm',(D-d)/2)
 add('NeckScale','@Port * @Wall / (2 * Radius)','mm',d/2*factor)
 # Use drawn wall rounded to the nearest tenth, without crediting its tiny excess.
 A=t*d
 add('Need','@Shell * @Port','mm2',A)
 W=(bt+top)/2-D
 add('Width','(@Base + @Top) / 2 - @Outside','mm',W)
 add('Minimum','@Need / @Width','mm',A/W)
 add('Added','@Width * @Height','mm2',W*h)
 add('Ratio','@Added / @Need','',W*h/A)
 angle=radians(32)
 straight=(drop-155*(1-sin(angle)))/cos(angle)-152.5-t
 add('Straight','(@Drop - Bend * (1 - sin(Phi))) / cos(Phi) - Radius - @Shell','mm',straight)
 add('Remaining','@Straight - @Height','mm',straight-h)
 mass=pi*h*((bt**2+bt*top+top**2)/3-D**2)/4*7.85e-6
 add('Mass','Metal * pi * @Height * ((@Base^2 + @Base * @Top + @Top^2) / 3 - @Outside^2) / 4','kg',mass)
 for pos in ['inner','outer']:
  trial=fit[label+' '+pos]
  assert abs(mass-trial['mass_kg'])<.01 and not trial['other_intersections']
src.append('## Total added mass')
calc('ModuleMass','2 * (WaterMass + SteamMass)','kg',2*(refs['WaterMass']+refs['SteamMass']))
calc('GeneratorMass','10 * ModuleMass','kg',10*refs['ModuleMass'])
src.append('''The mass formula integrates the tapered annulus along the nozzle axis. It excludes fillets and manufacturing stock. Remaining is straight length on the branch axis before the elbow starts. It is not weld access.

## Limits and sources

The archived geometry uses the earlier five-section module with side connections. The pressure basis is the [twin manifold worksheet](../../../Twin%20semicircular%20manifolds%20-%20Hurmet.md). Compare this estimate with the [area replacement discussion](https://www.pveng.com/using-nozzle-f-factor/). This is a geometric comparison only. Credit limits and stress checks for this half shell must be established separately.

Verify stress allowables, material, wall tolerances, corrosion allowance, pressure classification, weld details, creep and fatigue. Analyze the flat sheet, curved shell, transition and elbow together under pressure, thermal and piping loads. A thicker boss cannot remedy an undersized parent shell.''')
(p/'source.txt').write_text('\n\n'.join(src)+'\n')
(p/'refs.json').write_text(json.dumps(refs,indent=2))
print(refs)
