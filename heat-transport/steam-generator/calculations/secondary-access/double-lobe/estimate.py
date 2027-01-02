from pathlib import Path
from math import pi,sqrt,ceil
import json
old=json.loads(Path('../shared-strongback/data.json').read_text())
rho=7.85e-6; P=30; L=2234; W=805; b=W/2; g=175; r=152.5; field=2214
eff=(49.2-24.7)/49.2
seal=364.2638173127
up=lambda x:10*ceil(x/10)
K=L*rho
src=Path('../shared-strongback/source.txt').read_text().split('# Shared')[0]+'''# Double-lobed manifold with an internal tie

=format = "h3"

One pair of like-service covers per calculation. A solid central spine represents the space available for an internal restraint. Its joint is unresolved. See the report for assumptions, non-fitting cases and handling allowances.

=Pressure = 30 'MPa'

=Length = 2234 mm

=Field = 2214 mm

=Spacing = 480 mm

=Bore = 305 mm

=Single = 325 mm

=Density = 7850 kg/m3

=Seal = 364.2638173127 N/mm

=Row = 49.2 mm

=Tube = 24.7 mm

=Holes = 630

=OldEnd = 40 mm

=Margin = 10 mm

>Width = Single + Spacing = %% mm

>Half = Width / 2 = %% mm

>Gap = Spacing - Bore = %% mm

>Thrust = Pressure * Width * Length = %% MN

>Gasket = 2 * (Width + Length) * Seal = %% MN

>Fraction = (Row - Tube) / Row = %%

'''
refs=dict(Width=W,Half=b,Gap=g,Thrust=P*W*L/1e6,Gasket=2*(W+L)*seal/1e6,Fraction=eff)
results=[]
for o in old:
 tag=o['tag']; S=o['S']; R=o['R']; w=o['w']; H=o['grip']; stud=o['od']; flat=o['flat']
 B=w+480; A=B/2-stud; M=P*b*b/2; out=M/A; mid=2*(P*b-out)
 assert abs((mid+2*out)*L-P*W*L)<1e-5
 tie=mid*L/(field*S)
 # First-order model, hinged at center and outer bolt line. Symmetry gives zero rotation only in continuous sensitivity case.
 moment=(mid/2)**2/(2*P)
 T=up(sqrt(6*moment/(S*eff)))
 # Continuous symmetric two spans with no center rotation.
 outer2=P*b**3*(4*A-b)/(8*A**3)
 center2=2*(P*b-outer2)
 T2=up(sqrt(6*max(abs(outer2*A-M),outer2*(A-b)+outer2**2/(2*P))/(S*eff)))
 # End extension duplicates outer shoulder projection beyond seal. 4 studs per short end.
 land=(w-325)/2; length=L+2*land
 # Solid end crossbar modeled over full width. Geometric allowance, not sized for pressure.
 hole=stud+10; count=28
 # full spine between tangencies, subtract circular overlap, no credit for slot or release features
 spine=(g*H-2*o['sg'])*rho*field
 barrel=o['shell']
 longside=o['t']+2*(L-field)*(w/2-r)*H*rho*(-1)
 end=((length-field)*B-8*pi*hole**2/4)*H*rho
 cover=spine+barrel+longside+end
 plate=(B*length-630*pi*24.7**2/4)*T*rho
 sets=count*o['before']/40
 total=cover+plate+sets
 # comparable old covers. End blocks with equal projections and per-cover short end count.
 prevcover=barrel+2*longside+((length-field)*2*w-8*pi*hole**2/4)*H*rho
 prevplate=(2*w*length-630*pi*24.7**2/4)*o['T']*rho
 prevtotal=prevcover+prevplate+48*o['before']/40
 subtotal=barrel+o['t']+spine+(B*L-630*pi*24.7**2/4)*T*rho+o['before']/2
 load=(out+seal)*L/10*1.1/.9
 stress=load/(pi/4*(stud-.9382*6)**2)
 print(tag,'width length height',B,length,H,'reaction',mid,mid*L/1e6, 'web',tie,center2*L/(field*S),'T',T,T2,'stress',stress,'spine shell rails end cover sheet studs total previous subtotal',spine,barrel,longside,end,cover,plate,sets,total,prevtotal,subtotal,'overall',H+T+.8*stud)
 continuous=center2*L/(field*S)
 # Longitudinal captured key. Sliding load planes on both sides in shear.
 keyheight=continuous*sqrt(3)/2
 keygross=continuous+continuous
 lockextra=(keygross-g)*field*H*rho
 oldspan=2*A-480
 Tsep=up(sqrt(6*P*(2*oldspan*325-325**2)/(8*S*eff)))
 matched=prevtotal+prevplate*(Tsep/o['T']-1)
 print('Continuous force, width, key height, extra stock, matched separate sheet, mass',center2*L/1e6,continuous,keyheight,lockextra,Tsep,matched)
 results.append({k:v for k,v in locals().copy().items() if isinstance(v,(int,float)) and not k.startswith('_')})
 src+=f'## {tag}\n\n'
 def put(name,expr,u,value):
  global src
  src+='>'+tag+name+' = '+expr.replace('@',tag)+' = %% '+u+'\n\n'
  refs[tag+name]=value
 for key,n,u in [('Limit',S,"'MPa'"),('Prior',w,'mm'),('Stud',stud,'mm'),('Depth',H,'mm'),('Plate',T,'mm'),('Radius',R,'mm'),('Sides',o['t'],'kg'),('Fastener',o['before']/40,'kg')]:
  src+=f'={tag}{key} = {n} {u}\n\n'
 put('Breadth','@Prior + Spacing','mm',B)
 put('Overall','Length + @Prior - Single','mm',length)
 put('Span','@Breadth / 2 - @Stud','mm',A)
 put('Outside','Pressure * Half^2 / (2 * @Span)','N/mm',out)
 put('Center','2 * (Pressure * Half - @Outside)','N/mm',mid)
 put('Reaction','@Center * Length','MN',mid*L/1e6)
 put('Required','@Center * Length / (Field * @Limit)','mm',tie)
 put('Continuous','(Pressure * Width - Pressure * Half^3 * (4 * @Span - Half) / (4 * @Span^3)) * Length / (Field * @Limit)','mm',center2*L/(field*S))
 put('FullForce','@Continuous * @Limit * Field','MN',center2*L/1e6)
 put('KeyHeight','sqrt(3) * @Continuous / 2','mm',keyheight)
 put('Capture','2 * @Continuous','mm',keygross)
 put('ExtraStock','(@Capture - Gap) * Field * @Depth * Density','kg',lockextra)
 put('SheetCheck','sqrt(6 * @Center^2 / (8 * Pressure * @Limit * Fraction))','mm',sqrt(6*moment/(S*eff)))
 put('Segment','(@Radius^2 * acos(Bore / (2 * @Radius)) - Bore / 2 * sqrt(@Radius^2 - (Bore / 2)^2)) / 2','mm2',o['sg'])
 put('Spine','(Gap * @Depth - 2 * @Segment) * Field * Density','kg',spine)
 put('Lobes','π * (@Radius^2 - (Bore / 2)^2) * Field * Density','kg',barrel)
 put('Rails','@Sides - (Length - Field) * (@Prior - Bore) * @Depth * Density','kg',longside)
 put('Ends','((@Overall - Field) * @Breadth - 8 * π * (@Stud + Margin)^2 / 4) * @Depth * Density','kg',end)
 put('Cover','@Spine + @Lobes + @Rails + @Ends','kg',cover)
 put('Fixed','(@Overall * @Breadth - Holes * π * Tube^2 / 4) * @Plate * Density','kg',plate)
 put('Assembly','@Cover + @Fixed + 28 * @Fastener','kg',total)
 put('PriorPlateCheck','sqrt(6 * Pressure * (2 * (@Prior - 2 * @Stud) * Single - Single^2) / (8 * @Limit * Fraction))','mm',sqrt(6*P*(2*oldspan*325-325**2)/(8*S*eff)))
Path('source.txt').write_text(src)
Path('refs.json').write_text(json.dumps(refs,indent=2))
Path('mass.json').write_text(json.dumps(results,indent=2))
