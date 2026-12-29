from study import *
cases=[
('Open',dict(case='open')),('Lowest only',dict(case='first')),('Highest only',dict(case='highest')),
('Five contacts',{}),('Rigid guides',dict(case='rigid')),
('End open',dict(last=True,case='open')),('End engaged',dict(last=True)),
('Water alone',dict(scope='water',hangers=False,case='open')),('Water guided',dict(scope='water',hangers=False)),
('Salt alone',dict(scope='salt',case='open')),('Salt guided',dict(scope='salt')),
('Free rotations',dict(cap='hinged')),('Held headers, open',dict(case='open',cap='held')),
('Half support EI',dict(support=.5)),('Low torsion',dict(rot=.35)),('Twice header load',dict(headmult=2.)),
('1 N/mm per contact',dict(spring=1)),('10 N/mm per contact',dict(spring=10)),
('Open, refined',dict(case='open',step=65)),('Engaged, refined',dict(step=65)),('End, refined',dict(last=True,step=65))]
results={}
for label,kw in cases:
    v=solve(**kw);results[label]=v
    print(label,*[round(v[k],4) for k in ['mass_kg','fx','fy']],v['peak_y_z'],flush=True)
with (here/'results.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['name',*v])
    w.writeheader()
    for label,v in results.items():w.writerow(dict(name=label,**v))
gap_results=[gap_solve(),gap_solve(step=65),gap_solve(last=True),gap_solve(k=10)]
print(gap_results)
(here/'gap.json').write_text(json.dumps(gap_results,indent=2))
