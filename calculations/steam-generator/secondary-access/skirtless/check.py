from sweep import *
choices={'Water':(420,230,90),'Steam':(570,330,155)}
allresults=[]
for tag,(d,h,w) in choices.items():
 E,S,T,old,C,F,n=DATA[tag]
 for m,eff,wall,label in [(5,.45,old,'thin'),(9,.45,w,'mesh'),(6,.45,w,'mesh'),(4,.3,w,'soft'),(4,.6,w,'stiff'),(4,.45,w,'mesh'),(3,.45,w,'base')]:
  DATA[tag]=(E,S,T,wall,C,F,n)
  s=light(model(tag,'sheet',d,m,eff))
  f=light(model(tag,'flange',h,m))
  for gap in ([.0,.10,.20,.25,.275,.30,.35,.5,1.] if label=='base' else [.3]):
   for k in ([20,50,100] if label=='base' or label in ['soft','stiff'] else [50]):
    rs=cases(tag,s,f,gap,k)
    for r,l in zip(rs,['assembly','low','high']):
     r.update(tag=tag,ref=label,m=m,eff=eff,wall=wall,case=l,ne=s['nel']+f['nel'])
     if r['contact']<=0:r.update(contact=None,valid=False)
     else:r.update(valid=True)
     allresults.append(r)
    if gap in [.25,.275,.30] and (k==50 or label=='base'):
     print(tag,label,m,gap,k,stats(rs).round(2))
Path('result.json').write_text(json.dumps(allresults,indent=1,default=float))
