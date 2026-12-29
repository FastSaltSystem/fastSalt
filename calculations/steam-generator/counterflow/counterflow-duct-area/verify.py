from circulation import *
import re
from urllib.parse import unquote
db=load('results.json')
v=db['Double']
assert len(db)==14
for key in ('width','height','dh'):
    assert abs(db['Square'][key]-2.13)<1e-9

for k,q in db.items():
    for loop in ['air','salt']:
        loss=sum(np.array(x) for x in q[loop+'Loss'].values())
        assert np.max(abs(loss-np.array(q[loop+'Head'])))<1e-4
    assert np.isclose(sum(q['loop']),q['salt'])
    assert np.isclose(sum(q['pairAir']),q['air'])
    assert abs(sum(q['axial'])-q['heat'])<1e-7
    hot=q['hot']
    for i,t in enumerate(q['coldK']):
        assert t<q['crossK'][i]<hot
        salt=q['loop'][i]*cp(.5*(hot+t))*(hot-t)
        air=2*np.dot(q['bankAir'][i],H(np.array(q['bankOut'][i]))-H(q['tin']))
        assert abs(air-salt)<1 and abs(air-q['pairHeat'][i]*1e6)<1
    assert q['errorPa']<1e-4 and np.isfinite(q['minWall'])
    rhoB=rho(q['mix'][1])
    assert abs(q['velocity'][1]*q['area']*rhoB-q['pairAir'][1])<1e-6
    assert abs(q['width']*q['height']-q['area'])<1e-7
    t=q['options'].get('fixed',0)
    loss=(2.5*(1-t)+.02*22.85/q['dh'])*rhoB*q['velocity'][1]**2/2+2.5*t*(q['pairAir'][1]/2.2624)**2/(2*rhoB)
    assert abs(loss-q['airLoss']['duct'][1][0])<1e-4
for k in ('heat','salt','air','center','minWall'):
    assert abs(db['Fine'][k]/v[k]-1)<.0001
    assert abs(db['Current'][k]/load('../counterflow-natural/results.json')['Reference'][k]-1)<1e-7
for m,a in [(145,2.15),(290,3.10)]:
    assert np.allclose(solve(ratio=2.,seed=[m]*3+[a]*6)['solution'],v['solution'],rtol=1e-6)
for page in ['index.html','worksheet.html']:
    s=(root/page).read_text()
    for link in re.findall('href="([^"]+)"',s):
        if link.startswith(('http','#')):continue

        assert (root/unquote(link)).is_file(),link
    assert not re.search(r'NaN|<merror|\?\?',s)
print(len(db),'cases verified, baseline reproduced, restarts and mesh agree. Links checked.')
