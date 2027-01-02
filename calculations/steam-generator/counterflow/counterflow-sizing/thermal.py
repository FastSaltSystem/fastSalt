"""Counterflow sizing screen. SI except K, kJ/kg in workbook, angles in degrees."""
import numpy as np, json
from math import pi
from pathlib import Path
from scipy.optimize import brentq
from scipy.integrate import cumulative_trapezoid
from fast_salt_engineering.circulation import load as load_circulation
CIRC = load_circulation()
root=Path(__file__).resolve().parent
T,H,R,C,M,K=np.loadtxt(root/'water.csv',delimiter=',').T
def w(t,x):return np.interp(t,T,x)
density=CIRC.density
def cp(t):return 1437.88-.5*t
def mu(t):return .00070645*np.exp(1204.1/t)
I=cumulative_trapezoid(R,T,initial=0.)
def integral(t):
 j=np.searchsorted(T,t)-1
 return I[j]+.5*(t-T[j])*(R[j]+w(t,R))
g=CIRC.rounded_gravity; D=.020; A=pi*D**2/4; Duty=250e6
mw=Duty/(1000*(w(830,H)-w(560,H)))
ms=CIRC.flow/2
def sout(q,flow):
 return CIRC.hot-2*q/flow/(cp(CIRC.hot)+np.sqrt(cp(CIRC.hot)**2+q/flow))
data=json.load(open(root/'inputs.json'))
geom=json.load(open(root/'model.json'))
def profile():
 # 48-point Blender section and angle of unblended saddle in build_sg_detail.py
 t=np.arange(48)*pi/24
 u=np.array([np.cos(t),np.sin(t)]).T
 lo=np.zeros(48);hi=lo+20
 def blend(x,y,b):return np.minimum(x,y)-np.maximum(b-np.abs(x-y),0)**2/(4*b)
 top=15.2+(49.2-np.sqrt(3)*24.6)/2
 for _ in range(40):
  r=(lo+hi)/2;x,y=abs(u*r[:,None]).T
  h=blend(24.6-np.sqrt(np.maximum(12.23**2-(12.3-x)**2,0)),top,2.9)
  ok=blend(12.03-x,h-y,1.55)>0
  lo=np.where(ok,r,lo);hi=np.where(ok,hi,r)
 v=u*lo[:,None]*.000835
 p=np.linalg.norm(np.roll(v,1,axis=0)-v,axis=1).sum()
 a=np.sum(v[:,0]*np.roll(v[:,1],-1)-v[:,1]*np.roll(v[:,0],-1))/2
 arc=np.rad2deg(np.arccos((24.6-top+2.9)/12.23)-np.arcsin((12.3-12.03+1.55)/12.23))
 return a,p,arc
sa,sp,arc=profile()
def counts(rows):
 assert rows%2==0
 boxes=(rows+7)//8
 return rows*9,14*(rows+boxes),8*rows,(rows+boxes)*.0492
def evaluate(rows=364,hc=3700,angle=arc,case='normal',step=.5,legacy=False,film=1.,load=1.):
 # Heat from hot salt in series through two equal-length banks, ignoring heat at bends.
 ns,nw,_,_=counts(rows)
 flow=ms; water=mw; area=sa; per=sp
 if legacy:
  ns,nw=4902,6536
  flow=500e6/(80*cp(850));water=mw*2;area=A;per=D*pi;angle=60
 d=4*area/per
 arcsize=np.deg2rad(angle)
 ncontact=4*ns/nw
 width=.012*arcsize*ncontact
 flux=water/nw/A
 gs=flow/ns/area
 b=np.linspace(560,830,round(270/step)+1) if load==1 else np.linspace(560,np.interp(w(560,H)+load*(w(830,H)-w(560,H)),H,T),round(270/step)+1)
 h=w(b,H)
 s=sout((h[-1]-h)*1000*water,flow)
 q=np.diff(h)*1000*water/nw
 dt=s-b
 assert min(dt)>0
 lm=np.diff(dt)/np.log(dt[1:]/dt[:-1])
 bulk=(b[1:]+b[:-1])/2; S=(s[:-1]+s[1:])/2
 Rs=gs*d/mu(S);ks=.65318-.00026*S;Ps=cp(S)*mu(S)/ks
 f=(.79*np.log(Rs)-1.64)**-2
 hs=(f/8)*(Rs-1000)*Ps/(1+12.7*np.sqrt(f/8)*(Ps**(2/3)-1))*ks/d
 rho,vis,k,hb=[w(bulk,x) for x in (R,M,K,H)]
 re=flux*D/vis
 # MSU fin model generalized by conserving the contact count at both surfaces.
 # Use the same 1:2 division of free water arcs as the reference.
 def calc(down):
  tw=bulk+lm*.5
  for _ in range(100):
   pr=1000*(w(tw,H)-hb)/(tw-bulk)*vis/k
   rm=(integral(tw)-integral(bulk))/(tw-bulk)
   bu=g*D**3*rho*(rho-rm)/(vis**2*re**2.7*pr**.5)
   phi=np.where(bu<1.e-4,np.maximum(.001,1-3000*bu),7000*bu)**.295
   if case=='deteriorated':
    phi=np.where(bu<4.5e-5,np.maximum(.001,1.27-19500*bu)**.7,(2600*bu)**.305)
   if down:phi=(1+30000*bu)**.295
   hw=.021*re**.8*pr**.55*(w(tw,R)/rho)**.35*phi*k/D*film
   tc=(tw+S)/2-273.15
   kw=np.interp(tc,[300,400,500,600,700],[14.5,15.7,17.1,18.4,20.2])
   km=18.3+.018*(tc-500)
   def fin(h,length,kcond):
    v=length/2*np.sqrt(h/(.002*kcond))
    return np.tanh(v)/v
   free=2*pi-ncontact*arcsize
   pw=.01*(2*pi-free+free/3*(fin(hw,.011*free/3,kw)+2*fin(hw,.022*free/3,kw)))
   fs=min(1.,4*.012*arcsize/(per*.012/.010 if legacy else per/.835))
   ps=per*ns/nw*(fs+(1-fs)*fin(hs,(.011*pi/3 if legacy else per*(1-fs)/2),km))
   rr=np.array([1/(pw*hw),1/(ps*hs),.002/width*(1/kw+1/km),np.full_like(S,1/(hc*width))])
   qr=lm/rr.sum(axis=0)
   nxt=bulk+qr*rr[0]
   if np.max(abs(tw-nxt))<1e-6:break
   tw=(tw+nxt)/2
  else:raise ValueError('wall iteration failed')
  return q/qr,rr,tw
 up,ru,tu=calc(False)
 dn,rd,td=calc(True) if not legacy else (up,ru,tu)
 cs=lambda a:np.r_[0.,a.cumsum()]
 i=np.arange(len(b))
 cut=np.interp(dn.sum(),cs(up)+cs(dn),i)
 pick=lambda a:np.interp(cut,i,a)
 alpha=np.clip(cut-i[:-1],0,1)
 length=cs(up*alpha+dn*(1-alpha))
 leg=pick(cs(up))
 assert abs(length[-1]-2*leg)<1e-8
 return dict(leg=float(leg),UA=(q*nw/lm).sum()/1e6,Tw=pick(b),Ts=pick(s),cold=s[0],width=width*1000,
    T=b,S=s,X=length,flux=flux,Q=cs(q)*nw/1e6,heel=pick(cs(q))*nw/1e6,
    dp=(np.diff(length)*f/d*gs**2/2/density(S)).sum()/1000,
    parts=((ru*alpha+rd*(1-alpha))*q/lm).sum(axis=1)/2,Re=min(Rs),out=b[-1])
if __name__=='__main__':
 print(sa,sp,arc,mw,sout(Duty,ms))
 for kw in [dict(legacy=True),dict(angle=60),dict(angle=45),{},dict(hc=2000),dict(hc=10000),dict(case='deteriorated'),dict(film=.8),dict(rows=440),dict(rows=512),dict(rows=600),dict(rows=728)]:
  v=evaluate(**kw)
  print(kw,*(round(v[k],3) for k in ['leg','UA','Tw','Ts','width','flux','dp','heel','Re']),v['parts'].round(2))
