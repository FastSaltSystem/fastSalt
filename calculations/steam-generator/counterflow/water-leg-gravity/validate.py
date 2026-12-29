"""Checks of the matrix implementation, independent of the project geometry."""
from screen import *
n=128
H=10000.
L=np.full(n,H/n)
ix=np.arange(n)[:,None]*3+np.arange(6)
size=3*n+3
for plane in ['in','out']:
    _,_,k,b=element(L,np.zeros(n),np.ones(n),plane)
    K=assemble(k,ix,size)[3:,3:]
    def solve_factor(p):
        return factor(K,assemble(b*p[:,None,None],ix,size)[3:,3:])[0]
    tip=solve_factor(np.ones(n))*H**2/(E*I)
    green=solve_factor(H-np.cumsum(L)+L/2)*H**3/(E*I)
    print(plane,'Euler',tip,'Greenhill',green)
    assert abs(tip/(np.pi/2)**2-1)<1e-5 and abs(green/7.83735-1)<.0001
    rhs=np.zeros(3*n);rhs[-3]=1
    u=splu(K).solve(rhs)
    assert abs(u[-3]*3*E*I/H**3-1)<1e-5
for case,portion in [('bands',0.),('guided',0.),('free',0.),('first',0.),('first',1.),('bands',1.)]:
    a,b=solve(case,transfer=portion)
    f,d=solve(case,step=55,transfer=portion)
    err=max(abs(a[k]/f[k]-1) for k in ['max_lower_MPa','root_MPa','down_mm','lateral_mm','pinned_in','pinned_out','in_factor','out_factor'])
    assert err<.001
    print('max relative change',case,portion,err)
print('checks passed')
