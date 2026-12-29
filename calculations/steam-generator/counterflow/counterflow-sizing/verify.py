from study import *
import re
s=(root/'source.txt').read_text()
s=re.sub('Rise = [0-9.]+ kJ',f'Rise = {w(830,H)-w(560,H):.11f} kJ',s)
s=re.sub('CrossDensity = [0-9.]+ kg',f'CrossDensity = {density(t):.10f} kg',s)
s=re.sub('Required = [0-9.]+ m',f'Required = {v["leg"]:.10f} m',s)
(root/'source.txt').write_text(s)
ref=dict(Duty=250,Salt=ms,Water=mw,Length=L,Extended=L+.8,Crown=14.736,Excess=10-v['leg'],Paths=ns,Pieces=ns*2,Utubes=nw,Air=na,High=maxmass,Volume=Vc,OldSpeed=choice[0][2],MinBore=1000*np.sqrt(high/(25*3)*4/pi),Speed=choice[-1][2],Fast=choice[-1][3],Spacing=L*1000/25,DropSpeed=flows[5][-1],OvalSpeed=flows[1][-1],LegSpeed=flows[0][-1],Section=circle(.305),FeedSpeed=water[0][1],SteamSpeed=water[1][1],Flux=v['flux'])
(root/'refs.json').write_text(json.dumps(ref,indent=2))
assert abs(evaluate(legacy=True)['leg']*2-16.17)<.02
assert abs(evaluate(n,step=.25)['leg']-v['leg'])<.001
assert abs(v['Q'][-1]-250)<1e-7 and min(v['S']-v['T'])>=59.99
assert abs(ms*(890-cold)*cp((890+cold)/2)/1e6-250)<1e-7
assert max(row[-1] for row in flows+stepped)<3
assert np.allclose(geom['layout']['length_mm'],counts(364)[3]*1e3)
assert abs(1e6*sa-np.max(np.array(data['salt']['A10'])[:,3]))<.001
assert abs(v['leg']-sum(v['parts']))<1.e-7
assert abs(ref['Paths']*4*arc*pi/180*12/ref['Utubes']-v['width'])<1e-6
print('Passed baseline, grid convergence, geometry, duty, thermal resistance and salt area checks')
assert 20<header_volume<21 and 2<drop_volume<3
assert 420<6*(header_volume+drop_volume+inventory(10)[-1])<440
assert abs(v['Ts']-864.7)<.1 and v['flux']>59.
assert abs(2*ns*sl-2*ns*10.89)<6
