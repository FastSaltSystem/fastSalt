"""Axisymmetric Q4 static compliance study. mm N MPa. +z points away from joint on each half."""
from math import pi,sqrt,atan2,asin,ceil
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from pathlib import Path
import json
DATA={'Water':(178000.,120,220,44.4,455,540,18),'Steam':(155000.,80,200,73.7,490,575,20)}
P=30.; A=330.;G=340.;H=P*pi*G**2; R0=314.;mu=(35-24.7)/35
seat=2*pi*G*364.2638173127
low=H+seat
high=low*1.1/.9/.9
At=pi/4*(80-.9382*6)**2
def grid(m,points):
 return np.r_[np.concatenate([np.linspace(a,b,max(1,ceil((b-a)/m)),endpoint=False) for a,b in zip(points,points[1:])]),points[-1]]
def shape(a,b):
 i=np.array([-1.,1.,1.,-1.]);j=np.array([-1.,-1.,1.,1.])
 return (1+a*i)*(1+b*j)/4,np.array([i*(1+b*j),j*(1+a*i)])/4
def model(tag,part,t,m=12,eff=.45,bands=8):
 E,S,T,w,C,F,n=DATA[tag];O=A+w
 pad=72.5;bc=[C-pad,C,C+pad,F]
 if part=='sheet':
  x=grid(m,[0,100,200,270,300,R0,A,G,350,*bc])
  z=grid(m,[0,t]);X,Z=np.meshgrid(x,z)
  face=np.arange(len(x))
  outer=face+X.size-len(x)
  press=face[x<=G]
  axis=np.arange(0,X.size,len(x))
  seal=face[(x>=A)&(x<=350)]
  edge=outer[(x>=bc[0])&(x<=bc[2])]
  check=face[(x>=A)&(x<=350)]
 else:
  assert 0<t<O
  # Rays from the sphere center meet the rim OD, its back face or the outer sphere.
  limits=np.array([0]+[atan2(t,r) for r in [F,C+pad,C,C-pad]]+[asin(t/O),pi/2])
  assert np.all(np.diff(limits)>0)
  theta=grid(m/F,limits)
  out=np.maximum(O,np.minimum(F/np.maximum(np.cos(theta),1e-12),t/np.maximum(np.sin(theta),1e-12)))
  r=grid(m,[A,G,350,O,F])
  radii=A+(out[:,None]-A)*(r[None,:]-A)/(F-A)
  X=radii*np.cos(theta[:,None]);Z=radii*np.sin(theta[:,None])
  X[-1]=0
  axis=np.arange(X.size-len(r),X.size)
  face=np.arange(len(r));seal=face[(r>=A)&(r<=350)]
  press=np.arange(0,X.size,len(r))
  edge=press[(theta>=limits[2])&(theta<=limits[4])]+len(r)-1
  check=seal
 pts=np.stack([X.ravel(),Z.ravel()],axis=1)
 nr=X.shape[1]
 q=np.arange(X.size).reshape(X.shape)[:-1,:-1].ravel()
 el=q[:,None]+[0,1,nr+1,nr]
 dof=(2*el[:,:,None]+np.arange(2)).reshape(-1,8)
 pos=pts[el];mid=pos.mean(axis=1)
 nu=.3;D=np.zeros((4,4));D[:3,:3]=nu;np.fill_diagonal(D,1-nu);D[3,3]=(1-2*nu)/2
 D*=E/(1+nu)/(1-2*nu)
 factor=np.where(mid[:,0]<R0,eff,1.) if part=='sheet' else np.ones(len(el))
 def deriv(a,b):
  N,dN=shape(a,b)
  J=dN@pos;det=np.linalg.det(J)
  assert det.min()>0
  g=np.linalg.inv(J)@dN
  r=pos[:,:,0]@N
  B=np.zeros((len(el),4,8))
  B[:,0,::2]=B[:,3,1::2]=g[:,0]
  B[:,1,1::2]=B[:,3,::2]=g[:,1]
  B[:,2,::2]=N/r[:,None]
  return B,2*pi*det*r
 K=0
 for a in [-1/sqrt(3),1/sqrt(3)]:
  for b in [-1/sqrt(3),1/sqrt(3)]:
   strain,W=deriv(a,b)
   K=K+(strain.transpose(0,2,1)@D@strain)*(factor*W)[:,None,None]
 M=sp.coo_matrix((K.ravel(),(np.repeat(dof,8,axis=1).ravel(),np.tile(dof,(1,8)).ravel())),shape=(2*len(pts),)*2).tocsc()
 # Ring resultants at gasket and bolt bearings. Each vector sums to one N.
 def weights(ids):
  r=pts[ids,0];v=np.zeros(M.shape[0]);a=r[:-1];b=r[1:]
  for i,f in enumerate((2*a+b,a+2*b)):np.add.at(v,2*ids[i:i+len(a)]+1,np.abs(b-a)*f)
  return v/v.sum()
 seatvec=weights(seal); bolt=weights(edge)
 p=np.zeros(M.shape[0])
 if part=='sheet':p=H*weights(press)
 else:
  # Internal normal on sphere and pressure acting on land to effective seal diameter.
  r=pts[press,0];dz=np.diff(pts[press,1]);dr=np.diff(r)
  for i,f in enumerate((2*r[:-1]+r[1:],r[:-1]+2*r[1:])):
   ix=2*press[i:i+len(dr)]
   np.add.at(p,ix,P*pi/3*f*dz);np.add.at(p,ix+1,-P*pi/3*f*dr)
  p+=P*pi*(G*G-A*A)*weights(face[(radii[0]>=A)&(radii[0]<=G+1e-7)])
 assert abs(p[1::2].sum()/H-1)<1e-8
 # Outer land contact bands with nonnegative reactions. Same radii on both faces.
 edges=np.linspace(350,F,bands+1)
 fv=pts[face,0];av=[]
 for lo,hi in zip(edges,edges[1:]):
  target=np.linspace(lo,hi,25);weights_r=target.copy();weights_r[[0,-1]]*=.5
  j=np.clip(np.searchsorted(fv,target),1,len(fv)-1)
  lam=(target-fv[j-1])/(fv[j]-fv[j-1])
  row=np.zeros(len(p))
  np.add.at(row,2*face[j]+1,weights_r*lam)
  np.add.at(row,2*face[j-1]+1,weights_r*(1-lam))
  av.append(row/row.sum())
 av=np.array(av)-seatvec
 # Two balanced cases per half. Unit here means one MN of bolt force.
 rhs=np.stack([(seatvec-bolt)*1e6,p-H*seatvec,*list(av*1e6)],axis=1)
 assert np.max(abs(rhs[1::2].sum(0)))<.01
 free=np.ones(len(p),dtype=bool);free[2*axis]=False;free[2*axis[0]+1]=False
 u=np.zeros_like(rhs);u[free]=splu(M[free,:][:,free]).solve(rhs[free])
 assert np.max(abs((M@u-rhs)[free]))<.05
 rel=(bolt-seatvec)@u
 assert rel[0]<0
 rot=(u[2*check[-1]+1]-u[2*check[0]+1])/20*1000
 stress=(D@deriv(0,0)[0]@u[dof])*factor[:,None,None]
 # Through-thickness linearization on constant-radius cuts, actual curved domain.
 cuts=[]
 if part=='sheet':
  for j,r in enumerate((x[1:]+x[:-1])/2):
   if r>C-pad:continue
   st=stress[j::len(x)-1]
   scale=mu if r<R0 else 1
   cuts.append((r,'field' if r<R0 else 'edge',section(z,st)/scale))
 else:
  # Interpolate cell-center stresses at constant r inside full-depth flange.
  from scipy.spatial import cKDTree
  tree=cKDTree(mid)
  z=np.linspace(0,t,51)
  for r in np.linspace(350,C-pad,10):
   dist,ix=tree.query(np.column_stack([np.full(50,r),(z[1:]+z[:-1])/2]),k=5)
   a=1/np.maximum(dist,1e-8)**2
   st=np.sum(stress[ix]*a[:,:,None,None],axis=1)/a.sum(axis=1)[:,None,None]
   cuts.append((r,'rim',section(z,st)))
  for j in np.where(theta[:-1]>=limits[-2])[0]:
   if theta[j]>.997*pi/2:continue
   st=stress[j*(nr-1):(j+1)*(nr-1)]
   cuts.append((theta[j]*180/pi,'shell',section(radii[j],st)))
 facevalues=np.stack([np.interp(np.arange(330,F+1),pts[face,0],u[2*face+1,i]) for i in range(2+bands)],1)-seatvec@u
 return dict(contact=av@u,face=facevalues,rel=rel,rot=rot,cuts=cuts,mid=mid,st=stress,pts=pts,el=el,u=u,fac=factor,nel=len(el),t=t)
def section(z,s):
 dz=np.diff(z);x=(z[1:]+z[:-1])/2-(z[0]+z[-1])/2;h=z[-1]-z[0]
 avg=np.einsum('i,ijk->jk',dz,s)/h
 bend=np.einsum('i,ijk->jk',dz*x,s)*6/h**2
 return np.array([avg-bend,avg+bend])
def vm(s):
 r,z,h,t=np.moveaxis(s,-1,0)
 return np.sqrt(.5*((r-z)**2+(r-h)**2+(z-h)**2)+3*t*t)
def solve(tag,s,f,kg=50,pre=high,pressure=True,gap=1.,save=False):
 E,S,T,w,C,F,n=DATA[tag]
 cb=(s['t']+f['t']+80)*1e6/(E*At*n)
 rel=s['rel']+f['rel'];mat=s['contact']+f['contact']
 # b = B0 + change. c = bolt force - pressure - metal land reactions.
 # gap + relative outward displacement - seal compression >= 0.
 k=mat.shape[0]
 def equilibrate(pres,locked):
  full=np.zeros((k+2,k+2))
  full[0]=rel;full[0,0]-=cb
  full[1,1]=1;full[2:]=mat
  full[:,0]-=1/kg;full[:,1]+=H*1e-6/kg;full[:,2:]+=1/kg
  full[1]=0;full[1,1]=1
  rhs=np.r_[locked,pres,np.repeat(-gap,k)]
  if locked is None:
   full[0]=0;full[0,0]=1;rhs[0]=pre/1e6
  rhs=rhs.astype(float)
  active=[0,1]
  for _ in range(60):
   a=np.zeros(k+2);a[active]=np.linalg.solve(full[np.ix_(active,active)],rhs[active])
   missing=full@a-rhs
   if a[2:].min() < -1e-7:active.remove(2+np.argmin(a[2:]));continue
   if missing[2:].min() < -1e-7:active.append(2+np.argmin(missing[2:]));continue
   return a
  raise ValueError('contact iteration')
 init=equilibrate(0,None)
 def closure(a):return rel@a-cb*a[0]-(a[0]-H*1e-6*a[1]-a[2:].sum())/kg
 a=equilibrate(1,closure(init)) if pressure else init
 assert abs(closure(a)-closure(init))<1e-6
 b=a[0];metal=a[2:].sum();con=b-H*1e-6*a[1]-metal
 res=dict(sheet=s['t'],flange=f['t'],bolt=b,increment=b-init[0],contact=con,metal=metal,boltMPa=b*1e6/At/n,rotation=(s['rot']+f['rot'])@a,stiffness=kg,gap=gap)
 for half in (s,f):
  for k in set(i[1] for i in half['cuts']):
   vals=[(vm(c@a).max(),r) for r,i,c in half['cuts'] if i==k]
   res[k],res[k+'At']=max(vals)
 res['shellmem']=max(vm(c.mean(0)@a) for _,k,c in f['cuts'] if k=='shell')
 res['approach']=-np.min((s['face']+f['face'])[21:]@a)+con/kg
 res.update(tubemax=max(res['field'],res['edge']),covermax=max(res['rim'],res['shell']))
 if save:res['a']=a
 return res
