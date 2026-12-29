"""Elastic gravity screen for the twin top salt manifolds. N, mm, MPa."""
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
import csv, json
from math import pi
here=Path(__file__).resolve().parent
raw=json.loads((here/'raw.json').read_text())
G=9.80665
E=156000.   # nominal 316H, uniform 550 C
RHO=7850.
SALT=1640.  # average tube contents
L=17.958; n=364*9
plate=(.378*L-n*pi*.01235**2)*.03*RHO
shell=pi/2*(.189**2-.181**2)*L*RHO
liquid=pi/2*.181**2*L*1611.165
header=G*(plate+shell+liquid)/n
levels=np.arange(2872.,8873.,1500.)
def refine(r,step):
    # Inner faces of the two tube sheets. Split at every restraint.
    r=np.array(r)[1:-1]
    sub=[]
    for a,b in zip(r,r[1:]):
        k=int(np.ceil(np.linalg.norm(a[:2]-b[:2])/step))
        t=np.arange(k)/k
        if b[1]-a[1]>5000:
            t=np.unique(np.r_[0.,(levels-a[1])/(b[1]-a[1]),1.])
            t=np.concatenate([np.linspace(u,v,int(np.ceil((v-u)*(b[1]-a[1])/step)),endpoint=False)
                              for u,v in zip(t,t[1:])])
        sub.extend(a+(b-a)*t[:,None])
    return np.vstack([*sub,r[-1]])
def tube(name,case,step=40.,contents=SALT,mod=E):
    r=refine(raw[name],step)
    N=len(r); size=3*N
    x,z=r[:,:2].T
    dx,dz=np.diff(r[:,:2],axis=0).T
    ell=np.hypot(dx,dz)
    c=dx/ell;s=dz/ell
    Am,Af,I,h=(.5*(r[1:,2:]+r[:-1,2:])).T
    steel=G*RHO*Am*1e-9
    salt=G*contents*Af*1e-9
    # Local axial and transverse DOFs plus in-plane rotation.
    T=np.zeros((N-1,6,6))
    for j in (0,3):
        T[:,j,j]=T[:,j+1,j+1]=c
        T[:,j,j+1]=s; T[:,j+1,j]=-s; T[:,j+2,j+2]=1
    k=np.zeros_like(T)
    a=mod*Am/ell; b=mod*I/ell**3
    k[:,0,0]=k[:,3,3]=a; k[:,0,3]=k[:,3,0]=-a
    k[:,1,1]=k[:,4,4]=12*b; k[:,1,4]=k[:,4,1]=-12*b
    k[:,1,2]=k[:,1,5]=k[:,2,1]=k[:,5,1]=6*b*ell
    k[:,4,2]=k[:,4,5]=k[:,2,4]=k[:,5,4]=-6*b*ell
    k[:,2,2]=k[:,5,5]=4*b*ell**2; k[:,2,5]=k[:,5,2]=2*b*ell**2
    # Columns for steel, salt and a 1 N downward load at the upper sheet.
    nc=8 if case=="bands" else 3
    f=np.zeros((N-1,6,nc))
    for j,q in enumerate((steel,salt)):
        f[:,0,j]=f[:,3,j]=-s*q*ell/2
        f[:,1,j]=f[:,4,j]=-c*q*ell/2
        f[:,2,j]=-c*q*ell**2/12; f[:,5,j]=-f[:,2,j]
    TT=T.transpose(0,2,1)
    ix=np.arange(N-1)[:,None]*3+np.arange(6)
    rr,cc=np.broadcast_arrays(ix[:,:,None],ix[:,None,:])
    K=coo_matrix(((TT@k@T).ravel(),(rr.ravel(),cc.ravel())),shape=(size,size)).tocsc()
    F=np.zeros((size,nc));np.add.at(F,ix,TT@f);F[-2,2]=-1
    stations=3*np.array([np.argmin(abs(z-hh)) for hh in levels])
    if case=="bands":F[stations,3:]=np.eye(5)
    fixed=[0,1,2,size-3,size-1]
    if case=='guided':
        fixed.extend([3*np.argmin(abs(z-hh)) for hh in levels])
    free=np.setdiff1d(np.arange(size),fixed)
    U=np.zeros_like(F)
    U[free]=splu(K[free,:][:,free]).solve(F[free])
    return dict(name=name,r=r,U=U,Q=k@T@U[ix]-f,kg=np.array([steel@ell,salt@ell])/G,
                residual=(K@U-F),fixed=fixed,ix=ix,stations=stations)
def calc(case,step=40.,contents=SALT,mod=E,head=header):
    ref={}
    for name in sorted(raw):
        ref[name]=tube(name,case,step,contents,mod)
    rows=[]
    for bank in ('left','right'):
        tubes=[t for k,t in ref.items() if (int(k[1:])<=9)==(bank=='left')]
        w=np.array([-t['U'][-2] for t in tubes])
        own=w[:,0]+w[:,1]; flex=w[:,2]
        assert np.all(flex>0)
        # Rigid level manifold, free to translate vertically. Pressure forces omitted.
        drop=(len(tubes)*head+sum(own/flex))/sum(1/flex)
        loads=np.full(len(tubes),head) if case=='equal' else (drop-own)/flex
        assert abs(loads.mean()-head)<1e-6
        if case=='bands':
            # Use downward force and five rightward guide forces as generalized
            # loads. Displacements are common at each level within each bank.
            A=[];g=[]
            for t in tubes:
                D=np.vstack([-t['U'][-2],t['U'][t['stations']]])
                assert np.allclose(D[:,2:],D[:,2:].T,atol=1e-5)
                A.append(np.linalg.inv(D[:,2:]))
                g.append(D[:,:2].sum(axis=1))
            bankload=np.r_[len(tubes)*head,np.zeros(5)]
            sol=np.linalg.solve(sum(A),bankload+sum(a@v for a,v in zip(A,g)))
            drop=sol[0]
            forces=[a@(sol-v) for a,v in zip(A,g)]
            assert np.allclose(sum(forces),bankload,atol=1e-4)
        else:forces=[[p] for p in loads]
        for t,reactions in zip(tubes,forces):
            p=reactions[0]
            r=t['r']; x,z=r[:,:2].T
            fac=np.r_[1.,1.,reactions]
            u=(t['U']@fac).reshape(-1,3)
            q=t['Q']@fac
            res=t['residual']@fac
            assert abs(res[1]-G*t['kg'].sum()-p)<.02
            if case!='equal':assert abs(u[-1,1]+drop)<1e-5
            # End-fibre bending stresses using the local section at each node.
            M=np.r_[-q[:,2],q[-1,5]]
            stress=np.abs(M)*r[:,5]/r[:,4]
            orig=np.array(raw[t['name']])
            arc=(z>=orig[12,1]-.001)&(z<=orig[38,1]+.001)
            lower=z<=2372.01
            def peak(a,mask):return np.argmax(np.where(mask,a,-np.inf))
            hot=peak(stress,lower); bend=peak(stress,arc); sag=peak(-u[:,1],lower)
            if case=='bands':
                assert np.allclose(u[t['stations']//3,0],sol[1:],atol=1e-5)
            rows.append(dict(case=case,bank=bank,path=t['name'],steel_kg=t['kg'][0],salt_kg=t['kg'][1],
                manifold_N=p,root_N=res[1],manifold_down_mm=-u[-1,1],arc_down_mm=max(-u[arc,1]),
                arc_MPa=stress[bend],arc_x_mm=x[bend],arc_z_mm=z[bend],root_MPa=stress[0],
                lower_down_mm=-u[sag,1],lower_MPa=stress[hot],peak_x_mm=x[hot],peak_z_mm=z[hot],
                sideways_mm=max(abs(u[:,0])),lower_lateral_mm=max(abs(u[lower,0])),
                root_M_Nm=abs(M[0])/1000,arc_M_Nm=abs(M[bend])/1000,
                overall_MPa=max(stress)))
    return rows
def run():
    rows=[]
    print('header',plate,shell,liquid,header)
    for case in ('equal','shared','bands','guided'):
        result=calc(case)
        rows+=result
        for bank in ('left','right'):
            rr=[t for t in result if t['bank']==bank]
            print(case,bank)
            for key in ['manifold_N','root_N','manifold_down_mm','arc_down_mm','arc_MPa','root_MPa','lower_MPa','lower_down_mm','sideways_mm','overall_MPa']:
                b=max(rr,key=lambda t:t[key])
                print(key,round(min(t[key] for t in rr),3),round(b[key],3),b['path'])
    with open(here/'results.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader()
        for t in rows:w.writerow({k:round(float(v),6) if k not in ('case','path','bank') else v for k,v in t.items()})
if __name__=='__main__':run()
