from sweep import *
def test(tag,ts,hs,ws):
 E,S,T,old,C,F,n=DATA[tag]
 sheets={d:light(model(tag,'sheet',d,9)) for d in ts}
 out=[]
 for w in ws:
  DATA[tag]=(E,S,T,w,C,F,n)
  for h in hs:
   if (A+w)**2-h**2>(C-72.5-12)**2:continue
   f=light(model(tag,'flange',h,9))
   for d,s in sheets.items():
    base=stats(cases(tag,s,f))
    if base[6]<0: continue
    worst=np.maximum.reduce([base,*[stats(cases(tag,s,f,.3,k)) for k in [20,100]]])
    mg=min(stats(cases(tag,s,f,.3,k))[6] for k in [20,50,100])
    if mg<seat/1e6:continue
    out.append([d,h,w,*base[:5],*worst[:6],mg])
 a=np.array(out)
 np.savetxt(tag+'-joint.csv',a,delimiter=',',header='sheet,rim,wall,'+','.join(cols[:5])+','+','.join('worst_'+k for k in cols)+',minSeal',fmt='%.5f')
 for z in [3,8]:
  ok=a[(np.max(a[:,z:z+5],axis=1)<=S)&(a[:,13]<=T)]
  print(tag,'nominal' if z==3 else 'range',len(ok))
  if len(ok):
   print('min stack',ok[(ok[:,0]+ok[:,1]).argmin()].round(1))
   print('min dims',np.min(ok[:,:3],axis=0))
   for h in hs:
    c=ok[ok[:,1]==h]
    if len(c): print(h, c[(c[:,0]+c[:,2]).argmin()][[0,1,2,8,10,12,14]].round(2))
test('Water',range(360,481,10),range(180,321,10),[44.4,65,75,80,85,90,95])
test('Steam',range(470,661,10),range(250,391,10),[73.7,115,130,140,150,155,160])
