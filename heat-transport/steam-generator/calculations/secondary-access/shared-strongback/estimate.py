from pathlib import Path
from math import pi,sqrt,ceil
import json
p=Path('../manifold-shoulders')
prev=json.loads((p/'refs.json').read_text())
src=(p/'source.txt').read_text().split('=Gap =')[0].replace('Shoulders under the manifold studs','Shared center strongback').replace('=Count = 10','=Count = 7')
src=src[:src.index('Layout comparison')]+'One pair per service. Two outer rails remain. A single row of studs clamps both inner shoulders through a removable beam. Comparison only. See the report for the assumed load path, clearances and omissions.\n\n'+src[src.index('=Pressure'):]
src+="""
>Combined = 2 * High = %% MN

=Density = 7850 kg/m3

=ShellLength = 2214 mm

=TubeHole = 24.7 mm

=Holes = 630

The comparison uses solid rectangular sections with separate bending and shear checks. Select trial depths manually by rounding each governing depth up to 10 mm. Prior edge masses and outside widths come from the shoulder study.
"""
L=2234
q=prev['Line']
s=L/7
K=7.85e-6*L
F=2*q*s
refs=dict(Pitch=s,Line=q,Combined=F/1e6)
data=[]
for tag,R,S,d,b,pad,af,socket,T,h,trial in [('Water',196.9,120,160,60,290,230,318,214.4,140,220),('Steam',226.2,80,170,90,315,240,336,284.6,210,200)]:
 r=152.5
 w=prev[tag+'Overall']
 t=prev[tag+'After']
 sg=prev[tag+'Segment']
 hole=d+10
 c=hole/2+10
 x=R+b/2+10
 a=x+c
 e=c+b/2
 B=2*(c+b+10)
 net=B-hole
 tl=sqrt(6*2*q*s*s/(8*net*S))
 ts=1.5*sqrt(3)*q*s/(net*S)
 tt=sqrt(6*q*s*e/((s-hole)*S))
 tss=1.5*sqrt(3)*q*s/((s-hole)*S)
 up=lambda n:ceil(n/10)*10
 depth=up(max(tl,ts,tt,tss))
 low=up(max(tl,ts,sqrt(6*q*e/S),1.5*sqrt(3)*q/S))
 m=(B-pi*hole**2/4/s)*depth*K
 ml=2*K*((x-r)*h-sg)
 bridge=up(max(tss,sqrt(6*q*s*(a-162.5)/((s-hole)*S))))
 extra=2*(a-162.5)*max(0,bridge-T)*K
 shell=2*2214*7.85e-6*pi/2*(R*R-r*r)
 oldsheet=(2*w*L-630*pi*24.7**2/4)*T*7.85e-6
 newsheet=oldsheet-(w-2*a)*T*K
 area=pi/4*(d-.9382*6)**2
 stress=F/area
 seat=4*F/(pi*(pad**2-hole**2))
 old=oldsheet+shell+2*t
 new=newsheet+shell+t+ml+m
 margin=790-T-h-depth-.8*d
 gap=s-af/sqrt(3)-socket/2
 print(tag,'stress, seat, gap, base margin',stress,seat,gap,margin,'depths',tl,ts,tt,tss,depth,low,'widths',2*w,w+2*a,'mass',m,ml,2*t,t+ml+m,'sheet',oldsheet,newsheet,'shell',shell,'old/new',old,new,new-old,'bridge',bridge,extra,'low delta',new-old-m*(1-low/depth))
 data.append({k:v for k,v in locals().copy().items() if type(v) in (float,int,str) and not k.startswith('_') and k!='src'})
 src+=f'\n## {tag} pair\n\n'
 def inp(name,n,u):
  global src
  src+=f'={tag}{name} = {n} {u}\n\n'
 def calc(name,expression,u,n):
  global src
  refs[tag+name]=n
  src+='>'+tag+name+' = '+expression.replace('@',tag)+' = %% '+u+'\n\n'
 for k,n in dict(Radius=R,Diameter=d,Contact=b,Pad=pad,PriorWidth=w,Sheet=T,Lip=h,Depth=depth,Bridge=bridge).items():inp(k,n,'mm')
 inp('PriorMass',t,'kg')
 inp('Limit',S,"'MPa'")
 calc('Area','π * (@Diameter - 0.9382 * Thread)^2 / 4','mm2',area)
 calc('Stress','Combined / @Area','MPa',stress)
 calc('Hole','@Diameter + Extra','mm',hole)
 calc('Bearing','4 * Combined / (π * (@Pad^2 - @Hole^2))','MPa',seat)
 calc('Offset','@Hole / 2 + Extra','mm',c)
 calc('Reach','@Radius + @Contact / 2 + Extra','mm',x)
 calc('Arm','@Offset + @Contact / 2','mm',e)
 calc('Centers','2 * (@Reach + @Offset)','mm',2*a)
 calc('Span','@PriorWidth + @Centers','mm',w+2*a)
 calc('Saved','2 * @PriorWidth - @Span','mm',w-2*a)
 calc('Breadth','2 * (@Offset + @Contact + Extra)','mm',B)
 calc('Along','sqrt(12 * Line * Pitch^2 / (8 * (@Breadth - @Hole) * @Limit))','mm',tl)
 calc('Shear','1.5 * sqrt(3) * High / ((@Breadth - @Hole) * @Limit)','mm',ts)
 calc('Across','sqrt(6 * High * @Arm / ((Pitch - @Hole) * @Limit))','mm',tt)
 calc('CrossShear','1.5 * sqrt(3) * High / ((Pitch - @Hole) * @Limit)','mm',tss)
 calc('BridgeBend','sqrt(3 * High * (@Centers - Width) / ((Pitch - @Hole) * @Limit))','mm',sqrt(6*q*s*(a-162.5)/((s-hole)*S)))
 calc('Segment','(@Radius^2 * acos(Inside / @Radius) - Inside * sqrt(@Radius^2 - Inside^2)) / 2','mm2',sg)
 calc('Beam','(@Breadth - π * @Hole^2 / (4 * Pitch)) * @Depth * Length * Density','kg',m)
 calc('Shoulders','2 * ((@Reach - Inside) * @Lip - @Segment) * Length * Density','kg',ml)
 calc('Shells','π * (@Radius^2 - Inside^2) * ShellLength * Density','kg',shell)
 calc('OriginalSheet','(2 * @PriorWidth * Length - Holes * π * TubeHole^2 / 4) * @Sheet * Density','kg',oldsheet)
 calc('Original','@OriginalSheet + @Shells + 2 * @PriorMass','kg',old)
 calc('Shared','@OriginalSheet - @Saved * Length * @Sheet * Density + @Shells + @PriorMass + @Shoulders + @Beam','kg',new)
 calc('Change','@Shared - @Original','kg',new-old)
 calc('Thickening','(@Centers - Width) * (@Bridge - @Sheet) * Length * Density','kg',extra)
# Stud material below the sheet plus a nut. Embedded volume replaces sheet metal.
for row in data:
 tag=row['tag']
 od,grip,flat=(100,200,145) if tag=='Water' else (110,260,155)
 d=row['d']
 af=row['af']
 def setmass(d,g,flat):return 7.85e-6*(pi/4*d*d*(g+12)+sqrt(3)/2*flat**2*.8*d)
 before=40*setmass(od,grip,flat)
 after=before/2+7*setmass(d,row['depth']+row['h'],af)
 delta=after-before+row['new']-row['old']
 row.update(od=od,grip=grip,flat=flat,before=before,after=after,delta=delta)
 src+=f'\n## {tag} long-side hardware\n\nNominal shanks with two threads beyond the nut. Tapped length replaces steel in the sheet. Short ends are excluded throughout.\n\n'
 for k,n in dict(OuterStud=od,OuterGrip=grip,OuterFlat=flat,CenterFlat=af).items():inp(k,n,'mm')
 calc('OldSet','Density * (π * @OuterStud^2 * (@OuterGrip + 2 * Thread) / 4 + sqrt(3) * @OuterFlat^2 * 0.8 * @OuterStud / 2)','kg',before/40)
 calc('NewSet','Density * (π * @Diameter^2 * (@Depth + @Lip + 2 * Thread) / 4 + sqrt(3) * @CenterFlat^2 * 0.8 * @Diameter / 2)','kg',(after-before/2)/7)
 calc('HardwareChange','Count * @NewSet - 20 * @OldSet','kg',after-before)
 calc('TotalChange','@Change + @HardwareChange','kg',delta)
 inp('LightDepth',row['low'],'mm')
 light=delta-(row['depth']-row['low'])*(row['m']/row['depth']+7*pi/4*d**2*7.85e-6)
 calc('LightChange','@TotalChange - (@Depth - @LightDepth) * (@Beam / @Depth + Count * π * @Diameter^2 * Density / 4)','kg',light)
 print(tag,'mass',before,after,'totals',row['old']+before,row['new']+after,'increase',delta, 'with bridge',delta+row['extra'])
 assert row['h']>=max(1.5*sqrt(3)*q/row['S'],sqrt(6*q*(row['R']+10-162.5)/row['S']))
 assert row['B']/2<row['a']-r
 assert row['gap']>0 and row['stress']<row['trial']
src+='\n## Five-section module\n\n'
for key,expr,val in [('Difference','WaterTotalChange + SteamTotalChange',sum(o['delta'] for o in data)),('WithBridge','Difference + WaterThickening + SteamThickening',sum(o['delta']+o['extra'] for o in data))]:
 src+='>'+key+' = '+expr+' = %% kg\n\n'
 refs[key]=val
Path('source.txt').write_text(src)
Path('refs.json').write_text(json.dumps(refs,indent=2))
Path('data.json').write_text(json.dumps(data,indent=2))
