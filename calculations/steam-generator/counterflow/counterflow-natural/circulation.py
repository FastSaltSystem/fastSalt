"""Steady coupled SI screen for the 50-section generator. Uses local checked geometry.
Run python3 circulation.py with scipy and numpy. Each pair shares one pump path and flue.
"""
import numpy as np, json
from math import pi
from scipy.optimize import root as find, brentq
import resistance as inlet
from resistance import load,root,mu,rho
from fast_salt_engineering.circulation import load as load_circulation
from fast_salt_engineering import steam_generator
CIRC = load_circulation()
GEN = steam_generator.load()
old=load('prior.json')
gal=load('gallery.json')
g=CIRC.gravity
z0=gal['deck_above_grade']+gal['tube_sheet_above_deck']+inlet.geo['approach'][-1]['z']+.00001
L=gal['active_leg_m']
N=gal['air_tubes']//2
Ns=gal['salt_tubes']//2
A=inlet.geo['area']; P=inlet.geo['perimeter']; D=4*A/P
airLength=inlet.length
assert (Ns,N,L)==(3600,1600,10) and abs(z0-5.122)<1e-5
def ar(d):return pi*d*d/4
density=CIRC.density
def visc(t):return GEN.thermal.viscosity_factor_Pa_s*np.exp(GEN.thermal.viscosity_exponent_K/t)
def cp(t):return GEN.thermal.cp_intercept_J_kgK-GEN.thermal.cp_slope_J_kgK2*t
def acp(t):return 1005+.08*(t-300)+.00022*(t-300)**2
def H(t):return 1005*(t-300)+.04*(t-300)**2+.00022*(t-300)**3/3
def cooled(t,h):return t-2*h/(cp(t)+np.sqrt(cp(t)**2+h))
def mixed(h):
    t=300+h/1060
    for i in range(5):t=t+(h-H(t))/acp(t)
    return t
def dp(m,t,d,length,k,area=None):
    flux=m/(ar(d) if area is None else area)
    return (inlet.f(flux*d/visc(t))*length/d+k)*flux**2/(2*density(t))
# Average end losses for both staggered rows. The 7 m straight segment was
# lengthened to 10 m in Blender. Its loss is handled separately.
paths=np.array(list(load('inputs.json')['salt'].values()))
oval=paths[:,:,3].min()*1e-6
a,b=.0135,.0055
od=4*oval/(pi*(3*(a+b)-np.sqrt((3*a+b)*(a+3*b))))
def end_geometry():
    segs=[]
    for path in paths:
        dl=np.hypot(*np.diff(path[:,:2],axis=0).T)*.001
        weights=np.where(dl<6.9,dl,0)
        assert (dl>6.9).sum()==1
        u=(path[1:,3]+path[:-1,3])*5e-7
        de=np.interp(u,[oval,.000313263,A],[od,.020,D])
        segs.append([weights.sum(),(weights/(de**2*u)).sum()])
    return np.mean(segs,axis=0)
endlen,endconst=end_geometry()
def ends(m,t):
    # Laminar end friction integrates 32 mu m L/(rho D^2 A).
    return 32*visc(t)*m*endconst/density(t)+dp(m,t,.02,.06,1.5)+dp(m,t,od,0,1.,oval)
def tie(dx,dz,r):
    x=np.r_[0.,np.linspace(.08,.92,41),1.]
    z=.5*dz*(1-np.cos(pi*np.clip((x-.08)/r,0,1)))
    return np.hypot(dx*np.diff(x),np.diff(z)).sum()
connection=tie(5.4692,1.33,.65)+tie(3.0692,1.37,.84)
def distribute(m,t):
    # Mean hydraulic work of a header with ten equal takeoffs. Use mean
    # segment bores for the four tapered sections. Same in reverse on return.
    tot=0
    sizes=[1,.9,.8,.65,.45]
    for j in range(10):
        y=(10-j)/10
        d=sizes[j//2]
        length=gal['bank_m']/10*(1 if j else .5)
        if j and j%2==0:
            prev=sizes[j//2-1]
            tot+=y*(dp(m*y,t,prev,.30,0)+dp(m*y,t,(prev+d)/2,.4,.15))
            length-=.70
        tot+=y*dp(m*y,t,d,length,.10)
    drop=dp(m/10,t,.325,2.2,2.)
    # Half a lower chamber bay and half an upper bay, distributed flows.
    for dia,n in [(.358,10),(.362,25)]:
        dh=pi*dia/(pi+2)
        tot+=dp(m/(2*n),t,dh,gal['bank_m']/(6*n),1.,ar(dia)/2)
    return tot+drop
def solve(hot=CIRC.hot,tin=298.15,pump=5.,crown=2.,film=1.,bridge=2000.,flat=100.,slotK=1.5,
          manifold=1.,transition=(2300.,4000.),contact_arc=34.03,fric=1.,n=128,seed=None,heat_z=3.53,ratio=1.,fixed=0.,aspect="similar",gallery=None):
    assert ratio>0 and 0<=fixed<=1
    area=2.02*1.12*ratio
    width={"similar":2.02*np.sqrt(ratio),"wider":2.02*ratio,"taller":2.02,"square":np.sqrt(area)}[aspect]
    height=area/width
    dh=2*area/(width+height)
    central=np.array([11.,0.,-11.])
    mains=np.array(old['mains'])
    dz=L/n
    base=z0 if gallery is None else gallery.active_base
    z=base+(np.arange(n)+.5)*dz
    # Order is steam (up-going hot salt), feedwater (down-going return salt).
    # Each of the 6 modeled air paths represents one bank in both identical units of a pair.
    def state(x,detail=False):
        loop=x[:3]; m=loop/2
        af=x[3:].reshape(3,2)
        ma=af[:,:,None]
        G=ma/(N*A)
        ts=np.full((3,2,n),float(hot))
        ta=np.full_like(ts,tin)
        w=.002/19
        arc=.012*np.deg2rad(contact_arc)
        dist=pi*.024/6
        for it in range(120):
            re=G*D/mu(ta)
            f=(.79*np.log(re)-1.64)**-2
            frac=np.clip((re-transition[0])/(transition[1]-transition[0]),0,1)
            nt=(f/8)*(re-1000)*.7/(1+12.7*np.sqrt(f/8)*(.7**(2/3)-1))
            ha=film*(3.66+frac*(nt-3.66))*mu(ta)*acp(ta)/(.7*D)
            f=64/re+frac*(f-64/re)
            hs=3.66*(.65318-.00026*ts)/D
            direct=.04/(1/hs+2*w+1/flat)
            indirect=4/((1/hs+2*w+2/bridge)/arc+dist/(19*.002)) if bridge else 0.
            conductance=1/(1/(direct+indirect)+1/(P*ha))
            beta=conductance*N*dz/(ma*acp(ta))
            decay=np.exp(-np.cumsum(beta,axis=2))
            out=decay*(tin+np.cumsum(-ts*np.expm1(-beta)/decay,axis=2))
            start=np.concatenate((np.full((3,2,1),tin),out[:,:,:-1]),axis=2)
            q=ma*(H(out)-H(start))
            path=np.concatenate((q[:,0,:],q[:,1,::-1]),axis=1)
            t=cooled(hot,(np.cumsum(path,axis=1)-.5*path)/m[:,None])
            fresh=np.stack((t[:,:n],t[:,n:][:,::-1]),axis=1)
            newair=.5*(start+out)
            err=max(np.max(abs(fresh-ts)),np.max(abs(newair-ta)))
            if err<1.e-6:break
            ts=.6*fresh+.4*ts
            ta=.6*newair+.4*ta
        assert err<1.e-5
        Q=q.sum(axis=(1,2))
        cross=cooled(hot,q[:,0,:].sum(axis=1)/m)
        cold=cooled(hot,Q/m)
        ret=cooled(hot,2*Q.sum()/loop.sum())
        tm=(hot+cold)/2
        center=base+dz*(ts[:,0]-ts[:,1]).sum(axis=1)/(hot-cold)
        head=g*CIRC.density_slope*((hot-cold)*(center-heat_z)+(ret-cold)*(heat_z-1.83))
        flux=m[:,None,None]/(Ns*A)
        ReS=flux*D/visc(ts)
        straight=(64/ReS*dz/D*flux**2/(2*density(ts))).sum(axis=(1,2))
        common=dp(loop.sum(),(hot+ret)/2,.014,3.95,1.5,24576*ar(.014))
        if gallery is not None:
            distribution=gallery.distribution(loop,hot,cold,cross,manifold,dp)
        else:
            # Retain the dated non-modular comparison network.
            distribution=dict(crossover=manifold*dp(m/25,cross,.2,.144+pi*.165+.2098,3.),
                headers=manifold*(distribute(m,hot)+distribute(m,cold)),
                mains=dp(loop,tm,1.425,mains,3.1)+dp(loop,tm,1.33,4.53,1.5)+dp(m,tm,1.,connection,3.)+dp(m,tm,1.425,9.,0.))
        salt=dict(core=common+np.zeros(3),straight=straight,ends=ends(m/Ns,(hot+cross)/2)+ends(m/Ns,(cross+cold)/2),
             **distribution,
             stopped=dp(loop,cold,CIRC.main,0.,pump))
        ao=out[:,:,-1]
        mix=mixed((af*H(ao)).sum(axis=1)/af.sum(axis=1))
        fpair=2*af.sum(axis=1)
        ri=rho(tin)
        airhead=g*(dz*(ri-rho(ta)).sum(axis=2)+(ri-rho(ao))*(airLength-L)+(ri-rho(mix[:,None]))*(45-base-airLength))
        qi=G[:,:,0]**2/(2*ri)
        qo=G[:,:,0]**2/(2*rho(ao))
        friction=fric*((f*dz/D*G**2/(2*rho(ta))).sum(axis=2)+f[:,:,-1]*(airLength-L)/D*qo)
        intake=fpair.sum()**2/ri*(1/15.556162**2+1/(16.9572*1.14)**2+1/(21.94*2.30)**2)
        # fixed is the fraction of the local K charged at the original duct velocity.
        local=2.5*((1-fixed)+fixed*ratio**2)
        runs=22.85-central if gallery is None else gallery.trunks
        turn=19.184 if gallery is None else gallery.turn
        duct=(local+.02*runs/dh)*(fpair/area)**2/(2*rho(mix))
        flue=(1+.02*(45-turn)/2.03)*(fpair/2.03**2)**2/(2*rho(mix))
        slots=np.array([[inlet.openings(y,side,slotK,tin,modular=gallery is not None)[0] for y,side in zip(row,('steam','feedwater'))] for row in af])
        approach=np.array([[inlet.spread(y,tin) for y in row] for row in af])+inlet.q(af,inlet.geo['approach'][-1]['inside'],tin)
        deck=2*inlet.q(af,inlet.deck,tin) if gallery is None else gallery.entry(af,ri)
        air=dict(intake=np.full_like(af,intake),bottom=slots+approach+deck+.5*qi,
                 friction=friction,acceleration=qo-qi,exit=qo,crown=crown*qo,
                 duct=duct[:,None]+np.zeros_like(af),flue=flue[:,None]+np.zeros_like(af))
        residual=np.r_[head-sum(salt.values()),(airhead-sum(air.values())).ravel()]
        if not detail:return residual
        assert np.max(abs(residual))<1.e-4 and ReS.max()<2300
        assert np.max(np.abs(center-(z*(q/cp(ts))).sum(axis=(1,2))/(q/cp(ts)).sum(axis=(1,2))))<.003
        # Estimate the salt film drop at contacts, including the actual air entry.
        tedge=np.column_stack((np.full(3,hot),cold))
        re0=af*D/(N*A*mu(tin))
        w0=np.clip((re0-transition[0])/(transition[1]-transition[0]),0,1)
        f0=(.79*np.log(re0)-1.64)**-2
        nt0=(f0/8)*(re0-1000)*.7/(1+12.7*np.sqrt(f0/8)*(.7**(2/3)-1))
        ha0=film*(3.66+w0*(nt0-3.66))*mu(tin)*acp(tin)/(.7*D)
        hs0=3.66*(.65318-.00026*tedge)/D
        d0=.04/(1/hs0+2*w+1/flat)
        b0=4/((1/hs0+2*w+2/bridge)/arc+dist/(19*.002)) if bridge else 0.
        surface=tedge-(tedge-tin)/(1+(d0+b0)/(P*ha0))*np.maximum(d0/.04,b0/(4*arc))/hs0
        midwall=ts-q/(N*dz*(direct+indirect))*np.maximum(direct/.04,indirect/(4*arc))/hs
        minwall=min(surface.min(),midwall.min())
        heat=2*Q.sum()/1e6
        airK=mixed((af*H(ao)).sum()/af.sum())
        assert abs(heat-fpair.sum()*(H(airK)-H(tin))/1e6)<1e-6
        assert abs(heat-loop.sum()*cp((hot+ret)/2)*(hot-ret)/1e6)<1e-6
        return dict(width=width,height=height,area=area,dh=dh,velocity=(fpair/area/rho(mix)).tolist(),mix=mix.tolist(),minWall=minwall,entranceWall=surface.tolist(),salt=loop.sum(),air=fpair.sum(),heat=heat,hot=hot,cold=ret,tin=tin,airK=airK,
            center=np.average(center,weights=m*(hot-cold)),loop=loop.tolist(),pairAir=fpair.tolist(),pairHeat=(2*Q/1e6).tolist(),
            coldK=cold.tolist(),crossK=cross.tolist(),centers=center.tolist(),bankAir=af.tolist(),bankOut=ao.tolist(),
            saltHead=head.tolist(),airHead=airhead.tolist(),saltLoss={k:v.tolist() for k,v in salt.items()},airLoss={k:v.tolist() for k,v in air.items()},
            ReSalt=[ReS.min(),ReS.max()],ReAir=[re.min(),re.max()],axial=(2*q.sum(axis=(0,1)).reshape(8,-1).sum(axis=1)/1e6).tolist(),
            errorPa=max(abs(residual)),n=n,solution=x.tolist())
    if seed is None:seed=[205]*3+[2.55]*6
    sol=find(state,seed,tol=1e-9)
    assert sol.success and min(sol.x)>0,sol
    return state(sol.x,True)

if __name__=='__main__':
    cases={'Reference':{},'Finer mesh':dict(n=512),'Earlier bridge width':dict(contact_arc=60.),'Half air film':dict(film=.5),
        'Weaker interfaces':dict(bridge=100.,flat=50.),'Lower contact':dict(bridge=200.),'No wall bridges':dict(bridge=0.),'Sizing contact':dict(bridge=3700.),'Higher pump loss':dict(pump=100.),'Higher crown loss':dict(crown=8.),
        'Higher slot loss':dict(slotK=10.),'Double manifold losses':dict(manifold=2.),'Higher tube friction':dict(fric=1.3),
        'Later transition':dict(transition=(3000.,5000.)),'Warm ambient':dict(tin=313.15),'Lower salt temperature':dict(hot=850.),
        'Lower salt and pump restriction':dict(hot=850.,pump=100.),'Combined adverse':dict(film=.5,pump=100.,crown=8.,manifold=2.,slotK=10.,fric=1.3)}
    data={}
    for name,opt in cases.items():
        r=solve(**opt);r['options']=opt
        print(name,*(round(r[k],4) for k in ('salt','air','heat','cold','airK','center','minWall')),flush=True)
        data[name]=r
        (root/'results.json').write_text(json.dumps(data,indent=2,default=float)+'\n')
