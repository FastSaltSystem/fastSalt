from sweep import *
for tag,d,h,w in [('Water',420,230,90),('Steam',570,330,155)]:
 E,S,T,old,C,F,n=DATA[tag];DATA[tag]=(E,S,T,w,C,F,n)
 for bands in [16,32]:
  s=light(model(tag,'sheet',d,4,bands=bands))
  f=light(model(tag,'flange',h,4,bands=bands))
  print(tag,bands,stats(cases(tag,s,f)).round(3))
