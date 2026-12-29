from lower_bends import *
# Arbitrarily oriented free bending response of a uniform cantilever along -x.
# Retain only the root fixity by statically releasing the tip moment and x.
length=1500.
Am,Af,I=140.,310.,8400.
# Test the fixed-guided version of the standard beam where both end rotations
# are fixed, the loaded tip translates vertically and horizontal travel is zero.
raw['bench']=[[x,0,Am,Af,I,12] for x in [1510.,1500.,0.,-10.]]
r=tube('bench','equal')
del raw['bench']
q=G*RHO*Am*1e-9
checks=[(-r['U'][-2,2],length**3/(12*E*I)),(-r['U'][-2,0],q*length**4/(24*E*I)),
        (abs(r['Q'][0,2,2]),length/2),(abs(r['Q'][0,2,0]),q*length**2/3)]
for a,b in checks:assert np.isclose(a,b,rtol=1e-6),(a,b)
print('Analytic fixed-guided cantilever unit and distributed loads passed.')
for case in ['shared','bands','guided','equal']:
    normal=calc(case)
    fine=calc(case,step=15)
    keys=['arc_down_mm','arc_MPa','root_MPa','lower_down_mm','lower_MPa']
    for bank in ['left','right']:
        for k in keys:
            a,b=[max(v[k] for v in result if v['bank']==bank) for result in (normal,fine)]
            assert abs(a/b-1)<0.001,(case,bank,k,a,b)
print('Mesh sensitivity of peak results below 0.1% for both banks in all cases.')
