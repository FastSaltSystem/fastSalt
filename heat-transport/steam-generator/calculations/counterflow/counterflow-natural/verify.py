from circulation import *
import re
from urllib.parse import unquote
db=load('results.json')
v=db['Reference']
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
for k in ('heat','salt','air','center','minWall'):
    assert abs(db['Finer mesh'][k]/v[k]-1)<.0001
for m,a in [(145,2.15),(290,3.10)]:
    assert np.allclose(solve(seed=[m]*3+[a]*6)['solution'],v['solution'],rtol=1e-6)
for page in ['index.html','worksheet.html']:
    s=(root/page).read_text()
    for link in re.findall('href="([^"]+)"',s):
        if link.startswith(('http','#')):continue

        assert (root/unquote(link)).is_file(),link
    assert not re.search(r'NaN|<merror|\?\?',s)
print(len(db),'cases verified, two independent restarts, mesh convergence, energy and pressure closure, links checked.')
