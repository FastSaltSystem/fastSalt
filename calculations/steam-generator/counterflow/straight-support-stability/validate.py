from study import *
n=128;H=10000.; L=np.full(n,H/n); ix=np.arange(n)[:,None]*3+np.arange(6)
for plane in ('in','out'):
    _,_,k,b=element(L,np.zeros(n),np.ones(n),plane,A,I,2*I)
    K=assemble(k,ix,3*n+3)[3:,3:]
    for P,expected,scale in [(np.ones(n),pi**2/4,H**2),(H-np.cumsum(L)+L/2,7.83735,H**3)]:
        v=factor(K,assemble(b*P[:,None,None],ix,3*n+3)[3:,3:])[0]*scale/(E*I)
        print(plane,'column benchmark',v,expected)
        assert abs(v/expected-1)<.0001
for last in (True,False):
    p=box(last)
    a=levels-p[3]
    for axis in [1,2]:
        C=compliance(last,axis)
        assert np.linalg.eigvalsh(C).min()>0
        np.testing.assert_allclose(np.diag(C),a**3/(3*E*p[axis]))
        # Independent cubic-beam displacement check at all stations.
        ll=np.diff(np.r_[0,a])
        _,_,k,_=element(ll,np.zeros(5),np.ones(5),'in',p[0],p[axis])
        mat=assemble(k,np.arange(5)[:,None]*3+np.arange(6),18)[3:,3:].toarray()
        np.testing.assert_allclose(np.linalg.inv(mat)[::3,::3],C,rtol=1e-9)
results={r['name']:r for r in csv.DictReader((here/'results.csv').open())}
for name in ['Open','Five contacts','End engaged']:
    for a in ('fx','fy'):
        rel=abs(float(results[name][a])/float(results[{'Open':'Open, refined','Five contacts':'Engaged, refined','End engaged':'End, refined'}[name]][a])-1)
        print(name,a,'relative shift',rel)
        assert rel<1e-3
gap=json.loads((here/'gap.json').read_text())
for j,d in enumerate(gap):
    assert len(d['states'])==1
    h=d['states'][0]
    k=10. if j==3 else 1e9
    delta=np.array(h['y_mm'])-h['box_mm']-np.array(h['guide_N'])/k
    assert max(abs(delta))<1.500001
    assert np.max(abs((abs(delta)-1.5)*h['guide_N']))<1e-4
    if j!=3:
        assert h['pattern']==[0,0,0,0,1]
        assert abs(d['top_threshold_N_mm']*h['y_mm'][-1]-h['guide_N'][-1])<1e-5
    print(j,d['top_threshold_N_mm'],h['y_mm'][-1])
assert abs(gap[0]['states'][0]['y_mm'][-1]/gap[1]['states'][0]['y_mm'][-1]-1)<1e-4
print('All checks passed.')
