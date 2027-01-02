"""Stationary pump pedestal screening, SI unless marked. Run with design.py and cooling.py."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
CIRC = load_circulation()

from math import pi,log
import csv
import numpy as np
from cooling import solve
from scipy.optimize import brentq
root=Path(__file__).resolve().parent.parent/'outputs'/'modular-pump'
root.mkdir(exist_ok=True,parents=True)
# Preserve the original 15 comparisons at the original shell height.
def original_cooling():
    design=dict(flow=1.5,base=.1,speed=30.)
    cases=[
        ('12 ribs, external air only',dict(flow=2.)),
        ('96 extra fins, external air only',dict(extra=96)),
        ('96 extra fins, higher flow',dict(extra=96,flow=3.)),
        ('12 ribs, isolated foot, no seat cooling',dict(flow=1.5,base=.1)),
        ('Seat passages, unisolated foot',dict(design,base=0.)),
        ('Seat passages, partial isolation',dict(design,base=.05)),
        ('Seat passages, isolated foot',design),
        ('Less air through seats (20 m/s)',dict(design,speed=20.)),
        ('50 °C inlet air',dict(design,Tin=50.)),
        ('Double both friction loads',dict(design,load=2.)),
        ('Add 0.5 kW at lower bearing',dict(design,bypass=500.)),
        ('30% lower convection coefficients',dict(design,hfactor=.7)),
        ('Four preceding changes together',dict(design,Tin=50.,load=2.,bypass=500.,hfactor=.7)),
        ('Cooler casing cover (300 °C)',dict(design,Tfoot=300.)),
        ('Longer effective shaft path (1 m)',dict(design,shaft=1.))]
    rows=[]
    for label,args in cases:
        a=solve(**args)
        refined=solve(N=536,**args)
        assert max(abs(refined[k]-a[k]) for k in ('low','high'))<.1
        rows.append(dict(case=label,flow_total=args.get('flow',2.)+2*a['aux'],**a))
    with (root/'original-cooling.csv').open('w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    threshold=brentq(lambda base:solve(**dict(design,base=base))['low']-80,0,.20)
    return threshold

original_threshold=original_cooling()
n=CIRC.spacer_count
r=CIRC.spacer_pitch_radius_mm/1000
length=CIRC.spacer_height_mm/1000
pad=pi/4*((CIRC.spacer_od_mm/1000)**2-(CIRC.spacer_id_mm/1000)**2)
stud=pi/4*(CIRC.stud_mm/1000)**2
b,h,t=.060,.120,.012
key=b*h-(b-2*t)*(h-2*t)
I=(b*h**3-(b-2*t)*(h-2*t)**3)/12
ann=pi*(.57**2-.266**2)
def conduct(L=length,kz=2.7,km=17,ki=.04,other=1.,full=False):
    # Parallel paths, complete steel cross sections, no contact resistance credit.
    area=ann-n*stud-4*key if full else pad*n
    return np.array([kz*area/L,km*n*stud/L,km*4*key/L,ki*(ann-area-n*stud-4*key)/L,other])
def assess(g,**kw):
    opts=dict(flow=1.5,base=1/sum(g),speed=30.,lift=length)
    opts.update(kw)
    a=solve(**opts)
    refined=solve(N=536,**opts)
    assert max(abs(a[k]-refined[k]) for k in ('low','high'))<.1
    return [sum(g),1/sum(g),a['foot_kW'],537-1000*a['foot_kW']/sum(g),a['heat_kW'],a['low'],a['high']]
nom=conduct()
hi=conduct(kz=3.1,km=21,ki=.06,other=2.)
cases=[
('Full zirconia annulus',conduct(full=True),{}),
('Solid guides',nom+np.array([0,0,(b*h-key)*4*17/length,0,0]),{}),
('Hollow guides',nom,{}),
('Higher conductivities and bypass',hi,{}),
('50 °C inlet air',nom,dict(Tin=50)),
('Extra 500 W at lower seat',nom,dict(bypass=500)),
('30% weaker convection',nom,dict(hfactor=.7)),
('Twice assumed bearing losses',nom,dict(load=2)),
('All four adverse changes plus high conduction',hi,dict(load=2,hfactor=.7,Tin=50,bypass=500)),
('Exterior air only',nom,dict(speed=0.)),
('48 added fins',nom,dict(extra=48)),
('96 added fins',nom,dict(extra=96)),
('96 fins, high conduction',hi,dict(extra=96)),
('96 fins, high conduction at 50 °C',hi,dict(extra=96,Tin=50)),
('96 fins, high conduction and lower h',hi,dict(extra=96,hfactor=.7)),
('96 fins, all adverse changes',hi,dict(extra=96,load=2,hfactor=.7,Tin=50,bypass=500)),
('Previous 0.10 K/W idealization',np.array([10.]),dict(lift=0.)),
('Original shell length with new break',nom,dict(lift=0.))]
results={s:assess(g,**k) for s,g,k in cases}
def save(name,header,d):
    with (root/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(header.split(','))
        for k,v in d.items():
            w.writerow([k,*v])
save('thermal','case,G_W_K,R_K_W,foot_kW,cool_face_C,total_kW,lower_C,upper_C',results)
print('preferred heat split W',nom*results['96 added fins'][2]*1000/sum(nom))
print('Conductances W/K',nom,hi)
raised_threshold=brentq(lambda R:solve(lift=length,base=R,flow=1.5,speed=30)['low']-80,.01,.5)
# Free expansion and axial differential. This neglects constraints, hot stud
# anchorage and washer thickness. It is not a retained preload prediction.
Tc=results['96 added fins'][3]
dr=r*(18e-6*(537-20)-17e-6*(Tc-20))
mismatch=length*(14-9.9)*1e-6*((537+Tc)/2-20)
print('growth mm, axial difference mm, stud-only tension change kN',dr*1000,mismatch*1000,mismatch*180e9*353e-6/.178/1000)
W=25000*CIRC.rounded_gravity
X=50000
M=.3*W*2.3+X*1.02
P=.3*W+X
torque=1e6/(CIRC.speed_rpm*pi/30)
T=42000.
# 100 kN downward or upward axial reaction. Linear reactions, rigid rings.
def structure(weight=W,thrust=100000.,lever=2.3,clamp=75000.):
    m=.3*weight*lever+X*1.02
    fmin=(weight-thrust)/n-2*m/(n*r)
    fmax=(weight+thrust)/n+2*m/(n*r)
    f=clamp+fmax
    # Maximum stud stress assumes the entire separating increment goes into stud.
    return [(clamp+fmin)/1000, f/1000,f/pad/1e6,f*length/(180e9*pad)*1e3,
          (clamp+max(0,-fmin))/353,6*fmax*(r-.4135)/(.15*.068**2)*1e-6]
save('reactions','case,min_pad_kN,max_pad_kN,pad_MPa,pad_shortening_mm,stud_envelope_MPa,foot_strip_MPa',{
'25 t nominal':structure(),'50 kN retained':structure(clamp=50000.),
'100 kN retained':structure(clamp=100000.),'35 t and 150 kN':structure(35000*CIRC.rounded_gravity,150000.),
'25 t and 250 kN':structure(thrust=250000.),
'35 t and 250 kN':structure(35000*CIRC.rounded_gravity,250000.)})
print('W M P torque',W,M,P,torque)
# Illustrate the sensitivity to a compliant spring in series with the stud.
axial=180e9*353e-6/.178
spr=50e6
print('stud w/ spring, kN preload change',mismatch/(1/axial+1/spr)/1e3)
print('minimum clamp at 35 t and 250 kN',-(35000*CIRC.rounded_gravity-250000)/n/1e3+2*(.3*35000*CIRC.rounded_gravity*2.3+50000*1.02)/(n*r)/1e3)
print('seat sliding drag kN at nominal weight, downward thrust, assumed mu=.15',.15*(75000*n+W+100000)/1e3)
def guide(f):
    arm=.130
    return [f/1e3,f*arm*h/2/I/1e6, f/(2*t*(h-2*t))/1e6,f*arm**3/(3*175e9*I)*1000]
save('guides','case,load_kN,bend_MPa,web_shear_MPa,bend_mm',{
'Equal sharing':guide(P/2+T/(4*.414)),
'Twice local demand':guide(P+T/(2*.414))})
# Circular annulus with a free inner edge and clamped outer support.
# w = A + B ln(r) + C r² + D r² ln(r). Match w, slope and radial
# moment, with a shear jump at the pad ring. Axisymmetric load only.
def cover(R,thick):
    a=.237
    v=.30
    D=156e9*thick**3/(12*(1-v*v))
    def row(x,i,j):
        z=log(x)
        u=np.array([[1,z,x*x,x*x*z],[0,1/x,2*x,x*(2*z+1)],
           [0,-1/x**2,2,2*z+3],[0,0,0,4/x]])
        return np.pad([*u,u[2]+v*u[1]/x,u[2]*v+u[1]/x][i],(4*j,4*(1-j)))
    A=[row(a,3,0),row(a,4,0),row(R,0,1),row(R,1,1)]+[row(r,i,0)-row(r,i,1) for i in range(4)]
    c=np.linalg.solve(A,[0,0,0,0,0,0,0,-(W+1e5)/(2*pi*r*D)])
    peak=max(abs(row(x,i,int(x>r))@c)*6*D/thick**2 for x in np.linspace(a,R,501) for i in (4,5))
    return [row(r,0,1)@c*1000,row(a,0,0)@c*1000,peak/1e6]
save('cover','case,pad_circle_mm,inner_edge_mm,peak_bending_MPa',{
f'{R:.3f} m clamp, {thick*1000:.0f} mm equivalent plate':cover(R,thick)
for R in [1.075,1.291] for thick in [.064,.100]})
