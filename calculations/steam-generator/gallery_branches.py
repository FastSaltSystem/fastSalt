"""Check the paired steam-generator coolant connections. SI inputs."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
CIRC = load_circulation()

import json
from math import pi, sqrt, ceil
from gallery_pumped import FLOW
from gallery_coupled import density

OUT=Path(__file__).resolve().parent/'outputs/gallery-branches'
BRANCH, MAIN, WALL = CIRC.branch, CIRC.main, CIRC.wall
LIMIT, SHARE = 3., .60
specs={'Hot':(CIRC.hot,CIRC.hot_cover),'Cold':(CIRC.cold,CIRC.cold_cover)}
def velocity(q,d):
    return 4*q/(pi*d*d)

def study():
    OUT.mkdir(parents=True,exist_ok=True)
    rows={}
    for name,(temp,ins) in specs.items():
        flow=CIRC.flow/density(temp)
        for kind,d,fraction in [('Old',.62,.5),('Branch',BRANCH,.5),('High',BRANCH,SHARE),('Main',MAIN,1.)]:
            q=flow*fraction
            v=velocity(q,d)
            rows[name+kind]=dict(mass=CIRC.flow*fraction,d=d*1000,minimum=sqrt(4*q/(pi*LIMIT))*1000,
                                 speed=v,od=1000*(d+2*(WALL+ins)))
            if kind!='Old':assert v<LIMIT
    assert ceil(max(r['minimum'] for n,r in rows.items() if n.endswith('High'))/25)*25==1000
    (OUT/'results.json').write_text(json.dumps(rows,indent=2)+'\n')
    return rows

def worksheet(rows):
    cells=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Coolant connections for six steam generators''','¢` format = "h3" `']
    refs={}
    add=cells.append
    def val(name,v,u=''):
        add(f'¢` {name} = {v:.14g} {u} `')
    def calc(name,expr,u,ref):
        add(f'¢%%` {name} = {expr} = %% {u} `')
        refs[name]=ref
    add('Preliminary dimensions for the raised annex. Nominal full load is divided between three circuits and two generators per circuit. The high branch case assigns 60% of one circuit to a single generator as a sensitivity.')
    val('Plant',FLOW,'kg/s')
    val('Circuits',CIRC.loops)
    val('UnitsPerLoop',2)
    val('Limit',LIMIT,'m/s')
    val('HighShare',SHARE)
    val('StepSize',25,'mm')
    val('Previous',620,'mm')
    val('Main',MAIN*1000,'mm')
    val('Wall',WALL*1000,'mm')
    calc('LoopMass','Plant / Circuits','kg/s',CIRC.flow)
    calc('UnitMass','LoopMass / UnitsPerLoop','kg/s',(CIRC.flow/2))
    val('Intercept',CIRC.density_intercept,'kg/m3')
    val('Slope',CIRC.density_slope,'kg/m3/K')
    for tag,(t,ins) in specs.items():
        add('## '+tag+' salt')
        def eq(name,expr,u,ref):calc(tag+name,expr.replace('@',tag),u,ref)
        val(tag+'Temp',t,'K')
        val(tag+'Cover',ins*1000,'mm')
        eq('Density','Intercept - Slope * @Temp','kg/m3',density(t))
        eq('Flow','UnitMass / @Density','m3/s',(CIRC.flow/2)/density(t))
        eq('Minimum','sqrt(4 * @Flow / (pi * Limit))','mm',rows[tag+'Branch']['minimum'])
        eq('HighMinimum','sqrt(4 * HighShare * LoopMass / (pi * @Density * Limit))','mm',rows[tag+'High']['minimum'])
        eq('MainMinimum','sqrt(4 * LoopMass / (pi * @Density * Limit))','mm',rows[tag+'Main']['minimum'])
    add('## Common branch bore and insulation envelopes')
    calc('Bore','ceil(max(HotHighMinimum, ColdHighMinimum) / StepSize) * StepSize','mm',BRANCH*1000)
    calc('Bare','Bore + 2 * Wall','mm',(BRANCH+2*WALL)*1000)
    for tag in specs:
        def eq(name,expr,u,ref):calc(tag+name,expr.replace('@',tag),u,ref)
        eq('OldSpeed','4 * @Flow / (pi * Previous^2)','m/s',rows[tag+'Old']['speed'])
        eq('Speed','4 * @Flow / (pi * Bore^2)','m/s',rows[tag+'Branch']['speed'])
        eq('HighSpeed','4 * HighShare * LoopMass / (pi * @Density * Bore^2)','m/s',rows[tag+'High']['speed'])
        eq('MainSpeed','4 * LoopMass / (pi * @Density * Main^2)','m/s',rows[tag+'Main']['speed'])
        eq('Jacket','Bare + 2 * @Cover','mm',rows[tag+'Branch']['od'])
        eq('MainJacket','Main + 2 * (Wall + @Cover)','mm',rows[tag+'Main']['od'])
    add('Wall and insulation are inherited layout allowances. This checks average bore velocities only. It does not rate the pipe, tees, supports or pump suction conditions.')
    (OUT/'audit-input.md').write_text('\n\n'.join(cells)+'\n')
    (OUT/'checks.json').write_text(json.dumps(refs,indent=2)+'\n')

if __name__=='__main__':
    worksheet(study())
