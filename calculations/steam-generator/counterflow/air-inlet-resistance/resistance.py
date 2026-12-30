"""Bottom-entry comparison at fixed benchmark air mass flows. SI inputs.
Python 3 with NumPy and SciPy. Uses saved project inputs, no 3D edits."""
import json, math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
root=Path(__file__).resolve().parent
def load(n): return json.loads((root/n).read_text())
geo=load('geometry.json')
cases=load('flows.json')
bottom=load('bottom.json')
area=geo['area']*geo['per_bank']
diam=4*geo['area']/geo['perimeter']
length=geo['length']
bank=bottom['bank_m']
air_in=cases['new']['tin']
def rho(t):return 101325/(287.05*t)
def mu(t):return 1.716e-5*(t/273.15)**1.5*384.15/(t+111)
def f(re,lam=64):
    w=np.clip((re-2300)/1700,0,1)
    return (1-w)*lam/re+w/(.79*np.log(np.maximum(re,2300))-1.64)**2
def q(m,A,T):return (m/A)**2/(2*rho(T))
def tube(m,out,beta,n=256):
    # The temperature trajectory is imposed to isolate the inlet geometry.
    x=(np.arange(n)+.5)/n
    t=air_in+(out-air_in)*(x if beta==0 else np.expm1(-beta*x)/np.expm1(-beta))
    re=m/area*diam/mu(t)
    return length/diam*np.mean(f(re)*q(m,area,t))
def spread(m,t):
    r=geo['approach']
    z,A,W=np.array([[v['z'],v['inside'],v['wet']] for v in r]).T
    D=4*A/W
    dp=f(m/A*D/mu(t))*q(m,A,t)/D
    return sum(np.diff(z)*(dp[:-1]+dp[1:])/2)
def openings(m,side,k=1.5,t=air_in,active=1.,fixed=None,modular=False):
    # Three slots carry parallel paths. Resolve the individual flows at equal drop.
    steam=side=='steam'
    gap=np.array(bottom[side]['clear_widths_mm'])*.001
    sa=bank*gap*active
    # Only the outer path turns under the outer shell, then crosses the web openings.
    depth=.2846 if steam else .2144
    gap_under=(.79 if modular else .65)-(.5108 if steam else .4113)
    web_area=(bank-50*.120-.110)*(.605-depth-.14)
    if modular:
        # Original web clearance plus the lower 140 mm course with wider risers.
        web_area=(bank-50*.120)*(.605-depth-.14)+(bank-50*.095)*.140
    # Approximate gap run length by the depth of the vertical faces. The outer skirt
    # diverges 27 mm below the sheet. Use a 27 mm land there.
    lands=np.array([depth,depth,.027])
    d=2*gap
    access=np.array([0.,0.,1/(bank*gap_under)**2+1/web_area**2])
    if fixed is not None:
        re=fixed*d/(mu(t)*sa)
        return (k+access*sa**2+f(re,96)*lands/d)*q(fixed,sa,t)
    # K=1 for each lateral passage under the shell and through the web.
    # Vectorized bisection over pressure with fixed point friction correction.
    def rates(dp):
        coeff=k+access*sa**2
        v=np.sqrt(2*dp/rho(t)/coeff)
        for _ in range(12):
            re=np.maximum(1.,rho(t)*v*d/mu(t))
            v=np.sqrt(2*dp/rho(t)/(coeff+f(re,96)*lands/d))
        return rho(t)*sa*v
    dp=brentq(lambda p:sum(rates(p))-m,1e-9,1e5,xtol=1e-11)
    flows=rates(dp)
    assert abs(sum(flows)-m)<1e-7
    return dp,flows
# Subtract 30 mm side rails, two 20 mm ends and 49 open blades from one slot.
deck=(.65-.06)*(21.70-.04)-49*.024*.586
def solve(c,side,m,k=1.5,beta=3,active=1.,pre=air_in,turn=1.,mouth=.5,drag=1.,n=256):
    slot,flows=openings(m,side,k,pre,active)
    approach=spread(m,pre)
    turnloss=turn*q(m,geo['approach'][-1]['inside'],pre)
    entry=mouth*q(m,area,pre)
    damper=2*q(m,deck,air_in)
    wall=drag*tube(m,c['airK'],beta,n)
    inlet=damper+slot+approach+turnloss+entry
    return dict(slot=slot,damper=damper,spread=approach,turn=turnloss,mouth=entry,wall=wall,
                inlet=inlet,total=inlet+wall,flow=m,paths=flows.tolist(),slot_pct=100*slot/wall,inlet_pct=100*inlet/wall)
def compare(c,only_steam=None,**kw):
    m=c['air']/12
    def leg(side,x):
        opt={**kw,**(only_steam or {})} if side=='steam' else kw
        return solve(c,side,x,**opt)
    u,v=leg('feedwater',m),leg('steam',m)
    d=lambda a:leg('feedwater',m*(1+a))['total']-leg('steam',m*(1-a))['total']
    a=brentq(d,-.65,.65)
    assert abs(d(a))<1e-5
    # Equal heat profile and tube loss law on both sides. System losses excluded.
    return dict(feed=u,steam=v,share_feed=50*(1+a),share_steam=50*(1-a),
      gap_delta=v['slot']-u['slot'],delta_pct=100*(v['slot']-u['slot'])/v['wall'],
      re_in=m/area*diam/mu(air_in),re_out=m/area*diam/mu(c['airK']))
scenarios={'Base':{},'K = 4 on both sides':dict(k=4.),'K = 10 on both sides':dict(k=10.),
 'Steam-side K = 10 only':dict(only_steam={'k':10.}),
 'Half steam slot area':dict(only_steam={'active':.5}),
 'Steam-side approach adds one tube velocity head':dict(only_steam={'mouth':1.5}),
 'Linear rise in tubes':dict(beta=0.),'Early heating in tubes':dict(beta=6.),
 'Tube friction reduced 30%':dict(drag=.7),'No heating':{}}
def islands(c,k=1.5):
    # Thought experiment: three isolated lanes, one quarter, one half and
    # one quarter of each bank's tubes. This allocation is hypothetical.
    from scipy.optimize import root as solve_root
    fractions=np.array([.25,.5,.25])
    m=c['air']/12
    def errors(x):
        losses=[]
        for side,row in zip(('feedwater','steam'),x[:6].reshape((2,3))):
            total=sum(row)
            slot=openings(total*m,side,k,fixed=row*m)
            for y,r,dp in zip(row,fractions,slot):
                meq=m*y/r
                losses.append(tube(meq,c['airK'],3)+spread(meq,air_in)+
                     q(meq,geo['approach'][-1]['inside'],air_in)+.5*q(meq,area,air_in)+
                     2*q(total*m,deck,air_in)+dp-x[6])
        return [*losses,sum(x[:6])-2]
    x0=np.r_[fractions,fractions,tube(m,c['airK'],3)]
    r=solve_root(errors,x0)
    assert r.success and np.max(abs(np.array(errors(r.x))))<1e-4
    return dict(relative_per_tube=(r.x[:6].reshape(2,3)/fractions).tolist(),share_steam=sum(r.x[3:6])*50)
if __name__=='__main__':
    assert abs(2*area-1.5708)<.0001 and abs(length-10.156)<.00001
    store={}
    for key,c in cases.items():
        table={}
        for title,opts in scenarios.items():
            p=compare(c if title!='No heating' else {**c,'airK':air_in},**opts)
            table[title]=p
            if title=='Base':print(key,p)
            else:print(title, *(round(x,3) for x in [p['steam']['wall'],p['steam']['slot'],p['delta_pct'],p['share_steam']]))
        exact=compare(c,n=1024)
        assert abs(exact['steam']['wall']/table['Base']['steam']['wall']-1)<.0001
        for k in [1.5,10.]:
            row=islands(c,k)
            print('Isolated',k,row)
            table['lanes'+str(k)]=row
        store[key]=table
    (root/'results.json').write_text(json.dumps(store,indent=2,default=float)+'\n')
