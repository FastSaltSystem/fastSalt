"""Static gravity study, one bank, SI units. Run after export.py or use geometry.json."""
from pathlib import Path
import sys
# This study runs both from its source folder and an isolated working directory.
hub = next(p for p in Path(__file__).resolve().parents if (p/'heat-transport/steam-generator/parameters.toml').is_file())
sys.path.insert(0, str(hub/'design/engineering'))
from fast_salt_engineering import steam_generator, circulation
GEN = steam_generator.load()
CIRC = circulation.load()
import json,math
from math import pi,sqrt
import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
p=Path(__file__).resolve().parent
d=json.loads((p/'geometry.json').read_text())
def key(k):return next(x for x in d if x.startswith(k))
def group(k):return d[key(k)]
def weight(o):
    if len(o)==2:return mass(o[1])
    if o[3]:return o[2]*7850
    # Unsealed end rings in the common tube and upper half shells.
    if o[0].startswith('Upper half'):return pi/2*((GEN.salt.radius_mm/1000)**2-(GEN.salt.upper_m/2)**2)*GEN.bundle.module_m*7850
    assert 'common tube' in o[0]
    return pi*(GEN.crossover.gas_od_mm/2000)**2*GEN.bundle.module_m*7850
def mass(k):
    c=group(k)
    return sum(mass(ch) for ch in c['children'])+sum(weight(o) for o in c['items'])
def subset(k,sub):
    return sum(weight(o) for o in group(k)['items'] if sub in o[0])
def tube(t):return GEN.bundle.sections*subset('Repeat | 126',t)
def circle(D):return pi*D**2/4
g=9.80665
rho=CIRC.density(723.15)
module=mass('Source |')
primary=mass('X2 |')
links=mass('J |') # full cross frame allocation for one interior bank
metal=primary+links
allowance=1.05
jacket=89674.27331*(2*GEN.bundle.half_m)/GEN.bundle.active_m
casing=45128.948603*(2*GEN.bundle.half_m)/GEN.bundle.active_m
dampers=mass('Air | two')
dry=(metal+jacket+casing+dampers)*allowance
# Prior leg and chamber geometry. Re-integrate the two 23.3 m stepped bores.
header,ref,crossovers=GEN.header,GEN.reference,GEN.crossover
ds=header.bores
runs=steam_generator.header_runs(GEN)
barrels=2*sum(circle(D)*L for D,L in zip(ds,runs))
reducers=2*header.reducer_m*sum(pi*(a*a+a*b+b*b)/12 for a,b in zip(ds,ds[1:]))
headers=barrels+reducers
assert abs(sum(runs)+(len(ds)-1)*header.reducer_m-2*header.half_m)<1e-8
# Keep the same flooded tee case as the inventory until the cover review.
risers=2*header.drops_per_size*circle(header.drop_m)*sum(header.rise_m-D/2+ref.inventory_drop_allowance_m for D in ds)
cross=crossovers.count*circle(crossovers.bore_m)*(2*(ref.rise_m+ref.blind_reach_m)+crossovers.span_m)
profiles=hub/'heat-transport/steam-generator/calculations/counterflow/straight-support-stability/inputs.json'
# The original support worksheet used the leg takeoff rounded to 14 decimal places.
legs=2*GEN.bundle.parallel*round(steam_generator.leg_volume(GEN,json.loads(profiles.read_text())['salt']),14)
vSalt=legs+pi*GEN.bundle.active_m*((GEN.salt.upper_m/2)**2+(GEN.salt.lower_m/2)**2)+headers+risers+cross
salt=vSalt*rho
# Flood all water and steam tubes at 1000 kg/m3 for the weight case.
vTubes=tube('Water')/7850*circle(GEN.tube.id_mm/1000)/(circle(GEN.tube.od_mm/1000)-circle(GEN.tube.id_mm/1000))
water=(vTubes+2*circle(GEN.secondary.bore_mm/1000)*GEN.bundle.active_m+1.0)*1000
gross=dry+salt+water
assert abs(primary-GEN.bundle.modules*module-sum(mass(k) for k in ('G |','V1 |','V2 |','V3 |')))<.01
parts=dict(module=module,installedMetal=primary,links=links,jacket=jacket,casing=casing,dampers=dampers,dry=dry,
    saltVolume=vSalt,headers=headers,risers=risers,crossovers=cross,waterTubeVolume=vTubes,salt=salt,water=water,gross=gross)
E=200e9
Fy=250e6
omega=1.67
L=2*GEN.bundle.step_m
stations=np.array(GEN.frame.stations)
centres=np.array(GEN.bundle.stations)
def capacity(b,tw=.016):
    h=GEN.frame.depth_mm/1000;t=GEN.frame.flange_mm/1000;hw=h-2*t
    A=2*b*t+hw*tw
    I=(b*h**3-(b-tw)*hw**3)/12
    S=I/(h/2)
    Z=b*t*(h-t)+tw*hw**2/4
    Iy=(2*t*b**3+hw*tw**3)/12
    J=(2*b*t**3+hw*tw**3)/3
    ho=h-t
    Cw=2*(t*b**3/12)*(ho/2)**2
    rts=sqrt(sqrt(Iy*Cw)/S)
    lp=1.76*sqrt(Iy/A*E/Fy)
    u=J/(S*ho)
    lr=1.95*rts*E/(.7*Fy)*sqrt(u+sqrt(u*u+6.76*(.7*Fy/E)**2))
    assert b/(2*t)<.38*sqrt(E/Fy) and hw/tw<3.76*sqrt(E/Fy) and hw/tw<1.1*sqrt(5.34*E/Fy)
    def bending(lb):
        Mp=Fy*Z
        if lb<=lp:mn=Mp
        elif lb<=lr:mn=Mp-(Mp-.7*Fy*S)*(lb-lp)/(lr-lp)
        else:mn=pi**2*E*S/(lb/rts)**2*sqrt(1+.078*u*(lb/rts)**2)
        return mn/omega
    return dict(A=A,I=I,S=S,Z=Z,Lp=lp,Lr=lr,Mallow=bending(L),Mtwice=bending(2*L),Mfull=bending(23.5),
        elastic=Fy*S/omega,Vallow=.6*Fy*h*tw/omega,Aw=hw*tw)
def post(w,k=1):
    b=GEN.frame.post_width_mm/1000;inside=b-2*w
    A=b*b-inside**2
    I=(b**4-inside**4)/12
    r=sqrt(I/A)
    assert inside/w<1.40*sqrt(E/Fy)
    Fe=pi*pi*E/(k*2.2/r)**2
    Fcr=Fy*.658**(Fy/Fe) if Fy/Fe<=2.25 else .877*Fe
    return dict(A=A,r=r,P=Fcr*A/omega,weight=(A*2.138+.384*.41*.034+.382*.34*.028)*7850*g)
# Ten equal 2.214 m seat loads, or ten concentrated group loads at the module centers.
# Timoshenko elements with point loads at nodes. Refine the grid for distributed loads.
def solve(b,share,point=False,wall=.016,n=8,scale=1.,rigid=False,tw=.016):
    info=capacity(b,tw);col=post(wall)
    girder=subset('Frame | three','Central' if b>.3 else 'Steam')
    girder+=(tw-.016)*.448*23.5*7850
    x0=sorted(set(np.round([*stations,*centres,*(centres-GEN.bundle.module_m/2),*(centres+GEN.bundle.module_m/2),-11.75,11.75],6)))
    x=np.array([a+(c-a)*j/n for a,c in zip(x0,x0[1:]) for j in range(n)]+[x0[-1]])
    nd=2*len(x);K=lil_matrix((nd,nd));P=np.zeros(nd)
    ix=lambda t:2*np.argmin(abs(x-t))
    seat=share*gross*g*scale
    for j,l in enumerate(np.diff(x)):
        z=(x[j]+x[j+1])/2
        phi=12*E*info['I']/(E/2.60*info['Aw']*l**2)
        ke=E*info['I']/((1+phi)*l**3)*np.array([
            [12,6*l,-12,6*l],[6*l,(4+phi)*l*l,-6*l,(2-phi)*l*l],
            [-12,-6*l,12,-6*l],[6*l,(2-phi)*l*l,-6*l,(4+phi)*l*l]])
        for a in range(4):
            for c in range(4):K[2*j+a,2*j+c]+=ke[a,c]
        q=girder*g/23.5
        if not point and min(abs(centres-z))<GEN.bundle.module_m/2:q+=seat/GEN.bundle.active_m
        P[2*j]+=q*l/2;P[2*j+2]+=q*l/2
    if point:
        for t in centres:P[ix(t)]+=seat/GEN.bundle.modules
    dofs=np.array([ix(t) for t in stations])
    spring=col['A']*E/2.20
    if not rigid:
        for i in dofs:K[i,i]+=spring
    U=np.zeros(nd)
    free=np.setdiff1d(np.arange(nd),dofs) if rigid else np.arange(nd)
    K=K.tocsr()
    U[free]=spsolve(K[free,:][:,free],P[free])
    R=(P-K@U)[dofs] if rigid else spring*U[dofs]
    assert abs(sum(R)/(seat+girder*g)-1)<.000015 and min(R)>0
    assert np.max(abs(R-R[::-1]))/max(R)<.00002
    forces=-P[::2].copy();forces[dofs//2]+=R
    V=np.cumsum(forces)
    M=np.r_[0,np.cumsum(V[:-1]*np.diff(x))]
    assert abs(M[-1])<.0002*max(abs(M))
    relative=U[::2]-np.interp(x,stations,U[dofs])
    return dict(share=share,mass=seat/g+girder,M=max(abs(M)),V=max(abs(V)),stress=max(abs(M))/info['S'],
        flex=max(abs(M))/info['Mallow'],shear=max(abs(V))/info['Vallow'],
        R=max(R),reactions=list(R),sag=max(abs(relative))*1000,drop=max(U[::2])*1000,
        Pbase=max(R)+col['weight'],pressure=(max(R)+col['weight'])/(.384*.41)),U[::2],x
cases={}
for name,f in [('outerHeavy',.20),('nominal',.40),('centralHeavy',.60),('sideLimit',0.),('overload',.60)]:
    for point in (False,True):
        groupcase={};dis=[]
        for k,b,a in [('center',.382,f),('feed',.260,(1-f)*.48),('steam',.260,(1-f)*.52)]:
            ans,u,x=solve(b,a,point,scale=1.10 if name=='overload' else 1.)
            dis.append(u)
            groupcase[k]=ans
        groupcase['differential']=float(np.ptp(np.array(dis),axis=0).max()*1000)
        cases[name+('Point' if point else '')]=groupcase
for k,b,a in [('center',.382,.60),('steam',.260,.416)]:
    r=cases[('centralHeavy' if k=='center' else 'outerHeavy')][k]
    finer=solve(b,a,n=16)[0]
    assert all(abs(r[nm]/finer[nm]-1)<.005 for nm in ('M','sag','R'))
    print(k,capacity(b))
for k,v in cases.items():
    print(k,[[round(s[n]*scale,2) for n,scale in [('M',.001),('R',.001),('stress',1e-6),('flex',100),('sag',1),('shear',100)]] for s in [v['center'],v['steam']]],round(v['differential'],2))
print(parts)
posts={}
for w in [.006,.008,.010,.012,.016,.105]:
    stats={}
    for k in [1,2]:
        a=post(w,k)
        r=solve(.382,.60,True,wall=w)[0]
        rn=solve(.382,.40,False,wall=w)[0]
        stats[k]=dict(**a,demand=r['Pbase'],ordinary=rn["Pbase"],ratio=r["Pbase"]/a["P"],pressure=r['pressure'])
    posts[int(w*1000)]=stats
    print(int(w*1000),[round(v['P']/1000,1) for v in stats.values()],round(r['Pbase']/1000,2))
# Independent rigid-support upper reaction comparison and a reference simple span.
rigid=solve(.382,.60,True,rigid=True)[0]
ref=capacity(.382)
uniform=(.40*gross+subset('Frame | three','Central'))*g/23.5
simple=dict(moment=uniform*L**2/8,shear=uniform*L/2,sag_mm=1000*(5*uniform*L**4/(384*E*ref['I'])+uniform*L**2/(8*(E/2.60)*ref['Aw'])))
assert abs(10*module+mass('G |')+mass('V1 |')+mass('V2 |')+mass('V3 |')-primary)<.01
for name,b in [('Feedwater',.260),('Central',.382),('Steam',.260)]:
    items=group('Frame | three')['items']
    for kind,expected in [('head',(b,23.50,.026)),('web',(.016,23.50,.448))]:
        o=next(o for o in items if o[0]==name+' | '+kind)
        assert all(abs(y-x-v)<1e-6 for (x,y),v in zip(o[1],expected))
    ps=[o for o in group('Frame | plenum')['items'] if o[0].startswith(name) and o[0].endswith('| post')]
    assert len(ps)==6 and np.allclose(sorted(sum(o[1][1])/2 for o in ps),stations)
    for o in ps:assert np.allclose([b-a for a,b in o[1]],[.21,.21,2.138])
alternate=solve(.382,.60,True,scale=1.10,tw=.020)[0]
results=dict(alternate=alternate,simple=simple,rigid=rigid,parts=parts,cases=cases,posts=posts,center=capacity(.382),side=capacity(.26))
(p/'results.json').write_text(json.dumps(results,indent=2)+'\n')
