"""Split headers with straight rectangular guides. Linear beam gravity and initial-stress eigenanalysis.
Geometry in mm, force in N, stress in MPa. No pressure or thermal strain.
"""
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu, eigsh, LinearOperator
import json, csv
import itertools
here=Path(__file__).resolve().parent
data=json.loads((here/'inputs.json').read_text())
levels=np.array(data['levels'])
E=156000.; nu=.30
A=np.pi*(12**2-10**2); I=np.pi*(12**4-10**4)/4
rho=7850.; g=9.80665
def element(L,c,s,plane,A,I,J=None):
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
    k=(E*A if plane=='in' else E*J/(2*(1+nu)))/L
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
    val,vec=eigsh(B,k=1,M=K,Minv=inv,which='LA',tol=1e-6,v0=np.random.default_rng(32).normal(size=K.shape[0]))
    assert val[0]>0
    return 1/val[0],vec[:,0]
def assemble(blocks,ix,size):
    rr,cc=np.broadcast_arrays(ix[:,:,None],ix[:,None,:])
    return sp.coo_matrix((blocks.ravel(),(rr.ravel(),cc.ravel())),shape=(size,size)).tocsc()
pi=np.pi
def box(last):
    b,h,l,z,t=data['boxes'][int(not last)]
    return (b*h-(b-2*t)*(h-2*t),(h*b**3-(h-2*t)*(b-2*t)**3)/12,
            (b*h**3-(b-2*t)*(h-2*t)**3)/12,z,l+10)
def compliance(last=False,axis=1):
    p=box(last)
    x=levels-p[3]
    a=np.minimum.outer(x,x);b=np.maximum.outer(x,x)
    return a**2*(3*b-a)/(6*E*p[axis])
# Same two fluid densities as the preceding water-leg calculation.
# Two upper half shells and two perforated sheets. Per salt path include
# 1/6552 of all 12 U-shaped crossovers, salt included. Omit nozzles and heads.
L=20.172; count=364*9
upper=(.378*L-count*pi*.01235**2)*.03*rho+pi/2*L*((.189**2-.181**2)*rho+.181**2*1611.165)
bridges=12*(2*.072+.165*pi+.2098)*pi*((.080**2-.073**2)*rho+.073**2*1611.165)
head=(upper+bridges/2)*g/count
def refined(seq,step):
    paths=[]
    for a,b in zip(seq,seq[1:]):
        a=np.asarray(a);b=np.asarray(b)
        u=[0.,1.]
        if abs(a[1]-b[1])>4000:
            u=sorted([*u,*((levels-a[1])/(b[1]-a[1]))])
        for t,v in zip(u,u[1:]):
            n=int(np.ceil((v-t)*np.linalg.norm(b[:2]-a[:2])/step))
            paths.extend(a+np.linspace(t,v,n,endpoint=False)[:,None]*(b-a))
    return np.array([*paths,seq[-1]])
def solve(case='closed',last=False,step=180,scope='both',spring=None,extra=0,headmult=1,rot=1.,content=1.,support=1.,cap="level",hangers=True,contact=False,side_gap=False):
    '''One repeat with tied translations at bands. Multiply paths by row multiplicity.
    Extra = hypothetical N per water leg below lowest band. Units N, mm.
    spring = N/mm in each contact. None means exact coincidence at active levels.
    '''
    nr=4 if last else 8
    parts=[]; weights=[]; tags=[]
    if scope!='salt':
        for v in data['water']:
            parts.append(refined(v,step))
            weights.append(nr+1);tags.append('W')
    if scope!='water':
        for s in (-1,1):
            for k,v in data['salt'].items():
                a=refined(v,step);a[:,0]*=s
                parts.append(a);weights.append(nr//2);tags.append('S')
    ends=np.cumsum([0]+list(map(len,parts)))
    n=ends[-1]; nodes=np.arange(3*n).reshape(-1,3)
    index=np.repeat(np.arange(len(parts)),np.diff(ends)-1)
    mult=np.array(weights)[index]
    is_s=np.array(tags)[index]=='S'
    r=np.vstack(parts); x,z=r[:,:2].T
    start=np.delete(np.arange(n),ends[1:]-1)
    pairs=np.c_[start,start+1]
    dx,dz=np.diff(r[:,:2],axis=0)[start].T
    length=np.hypot(dx,dz); c=dx/length;s=dz/length
    area,fluid,ixx,iyy=(.5*(r[start,2:]+r[start+1,2:])).T
    # Approximate non-round torsion by a scaled polar inertia.
    J=np.where(is_s,rot*(ixx+iyy),ixx+iyy)
    T,k,K,G=element(length,c,s,'in',area,ixx,J)
    den=np.where(is_s,1640.,np.where(x[start]+x[start+1]<0,764.5092,73.6284))
    weight=(rho*area+content*den*fluid)*1.e-9*g*length
    f=np.zeros((len(start),6))
    f[:,0]=f[:,3]=-s*weight/2;f[:,1]=f[:,4]=-c*weight/2
    f[:,2]=-c*weight*length/12;f[:,5]=-f[:,2]
    # Upper salt ends share transverse motion and a level header per side.
    # Free lateral translation, rotation held at the upper sheet.
    m=nodes.copy(); W=np.zeros(3*n);fix=[]
    for i,(a,b) in enumerate(zip(ends,ends[1:])):
        fix.extend(nodes[a])
        if tags[i]=='W':fix.extend(nodes[b-1])
        else:
            if cap!='hinged':fix.append(nodes[b-1,2])
            if cap=='held':fix.append(nodes[b-1,0])
            W[nodes[b-1,1]]-=weights[i]*head*headmult
    top=(ends[1:]-1)[np.array(tags)=='S']
    for sign in [-1,1]:
        pts=top[x[top]*sign>0]
        if len(pts):m[pts,:2]=m[pts[0],:2]
    # Apply air tubes, bands and strips as dead weight shared uniformly
    # among water legs at the bands. No credit for air tube stiffness.
    burden=hardware(last)*g/(len(levels)*28*(nr+1)) if hangers and scope!='salt' else 0.
    at=[]
    for j,h in enumerate(levels):
        pts=np.where(abs(z-h)<.001)[0]
        assert len(pts)==(28 if scope=='water' else 36 if scope=='salt' else 64)
        if case=='separate':
            for sign in (-1,1):
                sel=pts[x[pts]*sign>0]
                m[sel,0]=m[sel[0],0]
        elif case!='unstrapped':m[pts,0]=m[pts[0],0]
        at.append(pts[0])
        if burden or (j==0 and extra):
            for p in pts:
                if tags[np.searchsorted(ends,p,side='right')-1]=='W':W[nodes[p,1]]-=(burden+(extra if j==0 else 0.))*(nr+1)
    _,m=np.unique(m,return_inverse=True)
    m=m.reshape(n,3); size=int(m.max()+1)
    stations=m[at,0]
    fix=m.ravel()[fix]
    if case=='rigid':fix=np.r_[fix,stations]
    free=np.setdiff1d(np.arange(size),fix)
    ix=m[pairs].reshape(-1,6)
    def mat(a):
        return assemble(a*mult[:,None,None],ix,size)
    def sub(a):return a[free,:][:,free].tocsc()
    def guide(axis):
        S=sp.csc_matrix((size,size))
        if case in ('closed','first','highest','top2','bottom2'):
            sel={'closed':np.arange(len(levels)),'first':[0],'highest':[-1],'top2':[-2,-1],'bottom2':[0,1]}[case]
            C=compliance(last,axis)[np.ix_(sel,sel)]/support
            if spring:C+=np.eye(len(sel))/spring
            S=assemble(np.linalg.inv(C)[None,:,:],stations[sel][None,:],size)
        return S
    kin=mat(K)+guide(1)
    F=np.bincount(m.ravel(),weights=W,minlength=size)
    np.add.at(F,ix,np.einsum('nji,nj->ni',T,f)*mult[:,None])
    U=np.zeros(size); U[free]=splu(sub(kin)).solve(F[free])
    if side_gap:
        assert len(levels)==5, "Gap study is specific to five bands"
        # First-order static seating across the narrow direction under gravity.
        # Solve frictionless unilateral contact at each band. Update tube
        # compression before checking the other direction. No tangential friction.
        assert case=='open' and len(levels)==5
        lu=splu(sub(kin))
        seat=np.searchsorted(free,stations)
        influence=lu.solve(np.asarray(
            sp.csc_matrix((np.ones(5),(seat,np.arange(5))),shape=(len(free),5)).todense()))
        cx=compliance(last,1)
        h=influence[seat,:]+cx
        for pat in itertools.product((-1,0,1),repeat=5):
            sel=np.nonzero(pat)[0]
            force=np.zeros(5)
            force[sel]=np.linalg.solve(h[np.ix_(sel,sel)],(U[stations]-1.5*np.array(pat))[sel])
            if max(abs(U[stations]-h@force))<1.500001 and min(force*np.array(pat))> -1e-6:break
        else:raise RuntimeError('No transverse state')
        U[free]-=influence@force
        across=dict(box_mm=(cx@force).tolist(),force_N=force.tolist(),dx_mm=U[stations].tolist())
    react=kin@U-F
    assert abs(react[np.unique(m[:,1])].sum()+F[np.unique(m[:,1])].sum())<.1
    q=(k@T@U[ix][:,:,None]).squeeze(-1)-f
    comp=(q[:,0]-q[:,3])/2
    _,_,ko,go=element(length,c,s,'out',area,iyy,J)
    def mode(ks,geom):
        fac,v=factor(sub(ks),sub(mat(geom*comp[:,None,None])))
        vec=np.zeros(size);vec[free]=v
        a=vec[m[:,0]]
        return fac, np.round(a[at]/max(abs(a)),4).tolist(),z[np.argmax(abs(a))]
    fx,sx,zx=mode(kin,G)
    fy,sy,zy=mode(mat(ko)+guide(2),go)
    if contact:
        # Eliminate internal DOFs from the unrestrained gravity tangent
        # at 1x load. Solve a 5-coordinate unilateral gap problem.
        assert case=='open' and len(levels)==5
        tg=sub(mat(ko)-mat(go*comp[:,None,None]))
        st=np.searchsorted(free,stations)
        assert np.all(free[st]==stations)
        internal=np.setdiff1d(np.arange(len(free)),st)
        a=tg[internal,:][:,internal]
        cross=tg[internal,:][:,st].toarray()
        d=tg[st,:][:,st].toarray()-cross.T@splu(a).solve(cross)
        assert np.linalg.norm(d-d.T)<1e-4
        return (d+d.T)/2,across if side_gap else {}
    return dict(case=case,scope=scope,last=last,spring=spring,step=step,extra=extra,
                modulus_ratio=support,headmult=headmult,torsion_ratio=rot,
                header=cap,hangers=hangers,mass_kg=-F[np.unique(m[:,1])].sum()/g,fx=fx,fy=fy,
                band_dx_mm=np.round(U[stations],4).tolist(),mode_x=sx,mode_y=sy,
                peak_x_z=zx,peak_y_z=zy)

def hardware(last):
    air=data['air']
    n=4 if last else 8
    depth=(n+1)*49.2-25.2
    section=air[0][2]
    air_kg=section*(air[-1][1]-air[0][1])*n*8*rho*1e-9
    perimeter=2*(883.6+depth+4*9.5)-(8-2*pi)*19.5
    band_kg=len(levels)*(perimeter*54*3+2*(863.6+depth-20)*96*8)*rho*1e-9
    return air_kg+band_kg
def gap_solve(last=False,k=1e9,step=180,gap=1.5,side_gap=True):
    D,across=solve('open',last=last,step=step,contact=True,side_gap=side_gap)
    C=compliance(last,2)+np.eye(5)/k
    states=[]
    for pattern in itertools.product((-1,0,1),repeat=5):
        active=np.nonzero(pattern)[0]
        if not len(active):continue
        S=np.zeros_like(D)
        S[np.ix_(active,active)]=np.linalg.inv(C[np.ix_(active,active)])
        if np.linalg.eigvalsh(D+S)[0]<=0:continue
        y=np.linalg.solve(D+S,S@(gap*np.array(pattern)))
        force=-D@y
        delta=y-C@force
        if max(abs(delta))>gap+1e-5 or min(force*np.array(pattern))< -1e-5:continue
        if y[-1]>0:states.append(dict(pattern=pattern,y_mm=y.tolist(),guide_N=force.tolist(),box_mm=(compliance(last,2)@force).tolist()))

    assert np.linalg.eigvalsh(D[:4,:4])[0]>0
    threshold=D[-1,:4]@np.linalg.solve(D[:4,:4],D[:4,-1])-D[-1,-1]
    return dict(transverse=across,tangent_eigs=np.linalg.eigvalsh(D).tolist(),states=states,top_threshold_N_mm=threshold)
