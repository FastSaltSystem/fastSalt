"""Strapped twin-top study. Linear beam gravity and initial-stress eigenanalysis.
Geometry in mm, force in N, stress in MPa. No pressure or thermal strain.
"""
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu, eigsh, LinearOperator
import json, csv
here=Path(__file__).resolve().parent
data=json.loads((here/'paths.json').read_text())
levels=np.array(data['levels'])
E=156000.; nu=.30
A=np.pi*(12**2-10**2); I=np.pi*(12**4-10**4)/4
rho=7850.; g=9.80665
# Equal distribution of the prior salt study weight to both legs of 5110 U tubes.
extra=(2*3276*(16.197411+7.594317)+2*3373.31)*g/(2*5110)
def refine(seq,step):
    # Collapse exactly straight portions but retain the two flares and U return.
    seq=np.array(seq)
    pts=[seq[0]]
    for i in range(1,len(seq)-1):
        if abs(seq[i-1,0]-seq[i,0])+abs(seq[i,0]-seq[i+1,0])>1e-5:
            pts.append(seq[i])
    pts.append(seq[-1])
    sub=[]
    for a,b in zip(pts,pts[1:]):
        t=[0.,1.]
        if abs(b[1]-a[1])>4000:
            t=sorted([*t,*((levels-a[1])/(b[1]-a[1]))])
        for j,k in zip(t,t[1:]):
            n=int(np.ceil(np.linalg.norm(b-a)*(k-j)/step))
            sub.extend(a+(b-a)*np.linspace(j,k,n,endpoint=False)[:,None])
    return np.vstack([*sub,pts[-1]])
def element(L,c,s,plane):
    # T maps global DOFs to local [axial,transverse,rotation] in-plane
    # or [twist,lateral,slope] normal to the tube plane.
    n=len(L); T=np.zeros((n,6,6))
    for j in (0,3):
        if plane=='in':
            T[:,j,j]=T[:,j+1,j+1]=c
            T[:,j,j+1]=s; T[:,j+1,j]=-s; T[:,j+2,j+2]=1.
        else:
            # Global [lateral, rotation about x, rotation about z]
            T[:,j,j+1]=c;T[:,j,j+2]=s;T[:,j+1,j]=1.
            T[:,j+2,j+1]=-s;T[:,j+2,j+2]=c
    # Axial or torsional spring and standard cubic Hermite bending.
    K=np.zeros_like(T);B=np.zeros_like(T)
    k=(E*A if plane=='in' else E*I/(1+nu))/L
    K[:,0,0]=K[:,3,3]=k; K[:,0,3]=K[:,3,0]=-k
    for mat,a,b,d,e in ((K,12*E*I/L**3,6*E*I/L**2,4*E*I/L,2*E*I/L),
                         (B,36/(30*L),np.ones(n)/10,4*L/30,-L/30)):
        mat[:,1,1]=mat[:,4,4]=a
        mat[:,1,4]=mat[:,4,1]=-a
        mat[:,1,2]=mat[:,2,1]=mat[:,1,5]=mat[:,5,1]=b
        mat[:,4,2]=mat[:,2,4]=mat[:,4,5]=mat[:,5,4]=-b
        mat[:,2,2]=mat[:,5,5]=d;mat[:,2,5]=mat[:,5,2]=e
    TT=T.transpose(0,2,1)
    return T,K,TT@K@T,TT@B@T
def factor(K,B):
    lu=splu(K)
    inv=LinearOperator(K.shape,matvec=lu.solve)
    val,vec=eigsh(B,k=1,M=K,Minv=inv,which='LA',tol=1e-7,v0=np.random.default_rng(32).normal(size=K.shape[0]))
    assert val[0]>0
    return 1/val[0],vec[:,0]
def assemble(blocks,ix,size):
    rr,cc=np.broadcast_arrays(ix[:,:,None],ix[:,None,:])
    return sp.coo_matrix((blocks.ravel(),(rr.ravel(),cc.ravel())),shape=(size,size)).tocsc()
def solve(case='bands',step=125,content='split',transfer=0.,mod=E,save_modes=False):
    paths=[refine(x,step) for x in data['paths']]
    n=sum(map(len,paths))
    xyz=np.vstack(paths)
    x,z=xyz.T
    nodes=np.arange(3*n).reshape(n,3)
    ends=np.cumsum([0]+list(map(len,paths)))
    pairs=np.array([(i,i+1) for l,r in zip(ends,ends[1:]) for i in range(l,r-1)])
    start,stop=pairs.T
    dx,dz=(xyz[stop]-xyz[start]).T; L=np.hypot(dx,dz)
    c=dx/L; s=dz/L
    T,k,K,G=element(L,c,s,'in')
    k*=mod/E;K*=mod/E
    den={'split':np.where(x[start]+x[stop]<0,764.5092,73.6284),'full':1000.,'dry':0.}[content]
    weight=(rho*A+den*np.pi*100)*1e-9*g*L
    f=np.zeros((len(L),6))
    f[:,0]=f[:,3]=-s*weight/2; f[:,1]=f[:,4]=-c*weight/2
    f[:,2]=-c*weight*L/12; f[:,5]=-f[:,2]
    mapped=nodes.copy(); fixed=list(nodes[np.r_[ends[:-1],ends[1:]-1]].ravel())
    W=np.zeros(n*3); rings=[]
    for side in [-1,1]:
        for h in levels:
            sel=np.where((side*x>0)&(abs(z-h)<.001))[0]
            assert len(sel)==14
            rings.append(sel)
            if case=='bands' or (case=='first' and h!=levels[0]):mapped[sel,0]=nodes[sel[0],0]
            if case=='guided' or (case=='first' and h==levels[0]):fixed.extend(nodes[sel,0])
            if h==levels[0]:W[nodes[sel,1]]-=transfer*extra
    _,mapped=np.unique(mapped,return_inverse=True)
    mapped=mapped.reshape(n,3)
    size=mapped.max()+1
    fixed=mapped.ravel()[fixed]
    free=np.setdiff1d(np.arange(size),fixed)
    ix=mapped[pairs].reshape(-1,6)
    def cut(m):
        return assemble(m,ix,size)[free,:][:,free]
    stiffness=assemble(K,ix,size)
    F=np.bincount(mapped.ravel(),weights=W,minlength=size)
    np.add.at(F,ix,np.einsum('nji,nj->ni',T,f))
    U=np.zeros(size)
    U[free]=splu(stiffness[free,:][:,free]).solve(F[free])
    react=stiffness@U-F
    assert abs(react[mapped[:,1]].sum()+F[mapped[:,1]].sum())<.03
    assert abs(weight.sum()+28*transfer*extra+F[mapped[:,1]].sum())<1e-5
    q=(k@T@U[ix][:,:,None]).squeeze(-1)-f
    comp=(q[:,0]-q[:,3])/2
    G*=comp[:,None,None]
    fac,shape=factor(stiffness[free,:][:,free],cut(G))
    _,_,ko,go=element(L,c,s,'out')
    ko*=mod/E;go*=comp[:,None,None]
    fo,shape_o=factor(cut(ko),cut(go))
    if save_modes:
        v=np.zeros(size); v[free]=shape_o
        v=v[mapped[:,0]]
        v=v/v[np.argmax(abs(v))]
        mode=[]
        for j,(l,r) in enumerate(zip(ends,ends[1:])):
            for i in range(l,r):
                mode.append([j+1,*xyz[i],U[mapped[i,0]],U[mapped[i,1]],v[i]])
        np.savetxt(here/'mode.csv',mode,fmt='%.8g',delimiter=',',header='path,x_mm,z_mm,linear_dx_mm,linear_dz_mm,side_sway_normalized',comments='')
    details=[]
    for j,(l,r) in enumerate(zip(ends,ends[1:])):
        for side in (-1,1):
            el=np.where((start>=l)&(stop<r)&(x[start]*side>0)&(np.maximum(z[start],z[stop])<levels[0]+.01))[0]
            if side==1:el=el[::-1]
            nd=np.r_[start[el],stop[el[-1]]] if side<0 else np.r_[stop[el],start[el[-1]]]
            assert abs(z[nd[0]])<.01 and abs(z[nd[-1]]-levels[0])<.01
            # Local segment alone, fixed at sheet, pinned laterally at first strap.
            local=np.arange(len(el))[:,None]*3+np.arange(6)
            ns=len(el)*3+3
            locfac=[]
            for mat,bk in [(K,G),(ko,go)]:
                ids=np.setdiff1d(np.arange(ns),[0,1,2,ns-3])
                ee=np.sort(el)
                if side==1:ids=np.setdiff1d(np.arange(ns),[0,ns-3,ns-2,ns-1])
                def localmat(m):
                    return assemble(m[ee],local,ns)[ids,:][:,ids]
                locfac.append(factor(localmat(mat),localmat(bk))[0])
            bending=abs(q[el][:,[2,5]])*12/I
            hi=np.unravel_index(bending.argmax(),bending.shape)
            node=pairs[el[hi[0]],hi[1]]
            details.append(dict(case=case,fluid=content,share=transfer,slot=j+1,leg='water' if side<0 else 'steam',
                sheet_force_N=react[mapped[nd[0],1]],root_MPa=bending[0,0 if side<0 else 1],
                max_lower_MPa=bending.max(),height_mm=z[node],down_mm=max(-U[mapped[nd,1]]),
                lateral_mm=max(abs(U[mapped[nd,0]])),peak_compression_N=max(comp[el]),
                pinned_in=locfac[0],pinned_out=locfac[1]))
    result=dict(case=case,fluid=content,share=transfer,mean_U_kg=weight.sum()/14/g,
             peak_MPa=abs(q[:,[2,5]]).max()*12/I,full_lateral_mm=max(abs(U[mapped[:,0]])),
             full_vertical_mm=max(abs(U[mapped[:,1]])),in_factor=fac,out_factor=fo)
    for key in ['max_lower_MPa','root_MPa','down_mm','lateral_mm','peak_compression_N','pinned_in','pinned_out']:
        result[key]=(min if key.startswith('pinned') else max)(d[key] for d in details)
    return result,details
if __name__=='__main__':
    a,b=solve()
    print(a)
    print(b[-2:])
