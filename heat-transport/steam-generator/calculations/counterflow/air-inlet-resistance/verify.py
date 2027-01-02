from resistance import *
from urllib.parse import unquote
import re
res=load('results.json')
for key,c in cases.items():
    m=c['air']/12
    base=res[key]['Base']
    for s,r in [('feedwater','feed'),('steam','steam')]:
        leg=base[r]
        flows=np.asarray(leg['paths'])
        assert abs(flows.sum()-m)<1e-7 and min(flows)>0
        assert np.allclose(openings(m,s,fixed=flows),leg['slot'],rtol=1e-6)
        assert abs(sum(leg[n] for n in ['damper','spread','turn','mouth','slot','wall'])-leg['total'])<1e-6
        assert abs(solve(c,s,m,n=1024)['wall']/leg['wall']-1)<.0001
    for scen in scenarios:
        rr=res[key][scen]
        assert abs(rr['share_feed']+rr['share_steam']-100)<1e-7
    for n in ('1.5','10.0'):
        a=np.asarray(res[key]['lanes'+n]['relative_per_tube'])
        assert a.min()>0 and abs((a @ [.25,.5,.25]).mean()-1)<1e-7
for page in ('index.html','worksheet.html'):
    st=(root/page).read_text()
    for href in re.findall('href="([^"]+)"',st):
        if not href.startswith(('http','#','../')):
            assert (root/unquote(href)).is_file(),href
    assert '<merror' not in st and 'NaN' not in st
print('Path pressures, flow closure, mesh convergence and internal file links verified.')
