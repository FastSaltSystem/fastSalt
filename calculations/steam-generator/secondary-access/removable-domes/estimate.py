"""Independent dome comparison, dimensions in mm, N, MPa, kg. Run from this directory."""
from math import pi,ceil,sqrt,gamma,dist
from scipy.integrate import quad
import json, csv
from pathlib import Path
W,L=508,428.8
seal=364.2638173127
rho=7.85e-6
P=30; offset=10
X,Y=W+2*offset,L+2*offset
F=P*X*Y
per=2*(X+Y)
force=(F+seal*per)*1.1/.9
q=force/per
old=23594
bays=50
def cross(z,t):
    # Same family of superellipse profiles as the trial. Independent full walls on four sides.
    if z<22:return (W+2*t)*(L+2*t)*gamma(1+1/24)**2/gamma(1+2/24)
    r=max(0,1-((z-22)/(167+t))**2)
    n=2+22*r**1.5
    return (W+2*t)*(L+2*t)*r*gamma(1+1/n)**2/gamma(1+2/n)
def volume(t,h):
    return quad(lambda z:cross(z,t),0,h,points=[22],epsabs=1e-4)[0]
def trial(tag,d,p,tool,extra=0):
    S,B,t,plate,slot=(120,220,44.4,214.4,740.9) if tag=='Water' else (80,200,73.7,284.6,770.2)
    area=pi/4*(d-.9382*p)**2
    cap=B*area
    hole=d+10
    pad=5*ceil(max(tool,sqrt(hole**2+4*cap/S/pi))/5)
    axis=t+pad/2+8+extra
    rim=axis+pad/2+10
    arm=axis-offset
    width=W+2*rim;length=L+2*rim
    nx=ceil(q*X/cap);ny=ceil(q*Y/cap)
    count=2*(nx+ny)
    ax,ay=W/2+axis,L/2+axis
    points=[]
    for i in (-1,1):
        points.extend([(-ax+j*2*ax/nx,i*ay) for j in range(nx+1)])
        points.extend([(i*ax,-ay+j*2*ay/ny) for j in range(1,ny)])
    assert len(points)==count
    gap=min(dist(u,v) for i,u in enumerate(points) for v in points[i+1:])-pad
    peak=q*max(X/nx,Y/ny)
    bearing=peak*4/(pi*(pad**2-hole**2))
    assert peak<=cap and bearing<=S
    pitch=max(2*ax/nx,2*ay/ny)
    net=rim-hole
    bend=sqrt(6*q*arm/S)
    shear=1.5*sqrt(3)*peak/(2*S*net)
    along=sqrt(6*q*pitch**2/(8*S*net))
    h=10*ceil(max(bend,shear,along)/10)
    assert h<189+t
    # Net shell, plus the rectangular flange outside its envelope to avoid overlap.
    inner=volume(0,189)
    outer=volume(t,189+t)
    overlap=volume(t,h)
    shell=rho*(outer-inner)
    face=rho*((width*length-count*pi*hole**2/4)*h-overlap)
    mass=face+shell
    # Check the physical union independently by slicing.
    check=quad(lambda z:rho*((width*length-count*pi*hole**2/4)* (z<h)+(cross(z,t) if z>=h else 0)-(cross(z,0) if z<189 else 0)),0,189+t,points=[22,h,189])[0]
    assert abs(check-mass)<.001
    return {k:v for k,v in locals().items() if isinstance(v,(float,int,str)) or k=='points'}
def bank(length,spacing=20):
    module=5*length+4*spacing
    return (10*(module+66)-6)/1000
cases=[]
for d,p,tool in [(52,5,100),(56,5.5,105),(60,5.5,111),(64,6,117),(68,6,123),(72,6,129)]:
    w,s=[trial(tag,d,p,tool) for tag in ('Water','Steam')]
    cases.append([d,w['count'],s['count'],round(min(w['gap'],s['gap']),1),round(w['mass']),round(s['mass']),round(bank(s['length']),2)])
    print(cases[-1])
    if d==64:chosen=[w,s]
for obj in chosen:
    print({k:round(v,3) for k,v in obj.items() if k not in ('points','tag')})
print('P',F,force,q,'extra',bank(chosen[1]['length'])-23.594,'sensitivity',[(g,bank(chosen[1]['length'],g))for g in (0,20,48,68)])
Path('layout.json').write_text(json.dumps(chosen,indent=2))
with open('options.csv','w') as f:
 writer=csv.writer(f);writer.writerow(['Nominal diameter mm','Water count','Steam count','Min pad gap mm','Water kg','Steam kg','Bank m']);writer.writerows(cases)

src=Path('../manifold-shoulders/source.txt').read_text().split('# Shoulders')[0]+'''# Individual water and steam domes

=format = "h3"

Geometry and static load comparison for one section of a five-section module. Use the report for assumptions and interference checks. Recompute the selected pattern, depths and integrated volumes in estimate.py after a geometry change.

## Seal and opening force

=Pressure = 30 'MPa'

=Width = 508 mm

=Length = 428.8 mm

=Offset = 10 mm

=Seal = 364.2638173127 N/mm

=Scatter = 0.1

=Density = 7850 kg/m3

=Diameter = 64 mm

=Thread = 6 mm

=Hole = 74 mm

=Pad = 120 mm

=Gap = 8 mm

=Edge = 10 mm

'''
refs={}
def put(key,expr,unit,num):
 global src
 src+='>'+key+' = '+expr+' = %% '+unit+'\n\n'
 refs[key]=num
put('Across','Width + 2 * Offset','mm',X)
put('Along','Length + 2 * Offset','mm',Y)
put('Perimeter','2 * (Across + Along)','mm',per)
put('Opening','Pressure * Across * Along','MN',F/1e6)
put('Seating','Seal * Perimeter','MN',seal*per/1e6)
put('Upper','(Opening + Seating) * (1 + Scatter) / (1 - Scatter)','MN',force/1e6)
put('Line','Upper / Perimeter','N/mm',q)
put('Tensile','π * (Diameter - 0.9382 * Thread)^2 / 4','mm2',chosen[0]['area'])
for r in chosen:
 a=r['tag']
 src+='## '+a+' cover\n\nIntervals along the two sides count each corner bolt once. The shell volumes and intersection with the flange come from integration of the curved profiles.\n\n'
 for k,v,u in [('Limit','S',"'MPa'"),('BoltLimit','B',"'MPa'"),('Wall','t','mm'),('Horizontal','nx',''),('Vertical','ny',''),('Depth','h','mm'),('Slot','slot','mm'),('Inside','inner','mm3'),('Outside','outer','mm3'),('Overlap','overlap','mm3')]:
  src+=('='+a+k+' = '+str(r[v])+' '+u).rstrip()+'\n\n'
 def calc(k,expr,u,num):put(a+k,expr.replace('@',a),u,num)
 calc('Count','2 * (@Horizontal + @Vertical)','',r['count'])
 calc('Load','Line * max(Across / @Horizontal, Along / @Vertical)','kN',r['peak']/1e3)
 calc('Stress','@Load / Tensile','MPa',r['peak']/r['area'])
 calc('Bearing','4 * @Load / (π * (Pad^2 - Hole^2))','MPa',r['bearing'])
 calc('Axis','@Wall + Pad / 2 + Gap','mm',r['axis'])
 calc('Rim','@Axis + Pad / 2 + Edge','mm',r['rim'])
 calc('Width','Width + 2 * @Rim','mm',r['width'])
 calc('Length','Length + 2 * @Rim','mm',r['length'])
 calc('Excess','@Width - @Slot','mm',r['width']-r['slot'])
 calc('Pitch','max((Width + 2 * @Axis) / @Horizontal, (Length + 2 * @Axis) / @Vertical)','mm',r['pitch'])
 calc('Net','@Rim - Hole','mm',r['net'])
 calc('Root','sqrt(6 * Line * (@Axis - Offset) / @Limit)','mm',r['bend'])
 calc('Shear','1.5 * sqrt(3) * @Load / (2 * @Limit * @Net)','mm',r['shear'])
 calc('Bridge','sqrt(6 * Line * @Pitch^2 / (8 * @Limit * @Net))','mm',r['along'])
 calc('Shell','Density * (@Outside - @Inside)','kg',r['shell'])
 calc('Flange','Density * ((@Width * @Length - @Count * π * Hole^2 / 4) * @Depth - @Overlap)','kg',r['face'])
 calc('Mass','@Shell + @Flange','kg',r['mass'])
src+='## Ten modules on one rail set\n\n=Clearance = 20 mm\n\n=Seam = 66 mm\n\n=Trim = 6 mm\n\n=Original = 23.594 m\n\n'
put('ModuleLength','5 * max(WaterLength, SteamLength) + 4 * Clearance','m',4.341)
put('Overall','10 * (ModuleLength + Seam) - Trim','m',44.064)
put('Change','Overall - Original','m',20.47)
put('Bolts','50 * (WaterCount + SteamCount)','',1900)
put('CoverMass','50 * (WaterMass + SteamMass)','kg',50*sum(o['mass'] for o in chosen))
Path("source.txt").write_text(src)
Path("refs.json").write_text(json.dumps(refs,indent=2))
