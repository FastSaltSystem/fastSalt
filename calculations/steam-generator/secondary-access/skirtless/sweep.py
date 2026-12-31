from coupled import *
def light(obj):
 return {k:obj[k] for k in ['contact','face','rel','rot','cuts','t','nel']}
def cases(tag,s,v,g=.3,k=50):
 return [solve(tag,s,v,k,pre,pr,g) for pre,pr in [(high,False),(low,True),(.9*high,True)]]
cols=['field','edge','rim','shellmem','shell','boltMPa']
def stats(rs):
 return np.array([max(r[k] for r in rs) for k in cols]+[min(r['contact'] for r in rs),max(abs(r['rotation']) for r in rs)])
if __name__=='__main__':
 for tag in DATA:
  E,S,T,w,C,F,n=DATA[tag]
  d0,h0=(320,130) if tag=='Water' else (430,170)
  sheets={d:light(model(tag,'sheet',d,9)) for d in range(d0,d0+201,10)}
  flanges={h:light(model(tag,'flange',h,9)) for h in range(h0,(361 if tag=='Water' else 391),10)}
  out=[]
  for d,s in sheets.items():
   for h,f in flanges.items():
    a=stats(cases(tag,s,f))
    out.append([d,h,*a])
  np.savetxt(tag+'.csv',out,delimiter=',',header=','.join(['sheet','flange',*cols,'minSeal','mrad']),fmt='%.5f')
  q=np.array(out)
  print(tag,S,T, 'd,h,field,edge,rim,mem,peak,bolt,seat,rot')
  ok=q[(np.max(q[:,2:5],axis=1)<=S)&(q[:,7]<=T)&(q[:,8]>=seat*1e-6)]
  if len(ok):
   print('min combined',ok[(ok[:,0]+ok[:,1]).argmin()].round(2),'min shell',ok[ok[:,6].argmin()].round(2))
  for h in flanges:
   if h%30:continue
   c=ok[ok[:,1]==h]
   print((c[0] if len(c) else q[(q[:,0]==d0+130)&(q[:,1]==h)][0]).round(2))
