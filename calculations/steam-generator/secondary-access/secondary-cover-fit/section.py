from PIL import Image,ImageDraw,ImageFont
from math import *
from pathlib import Path
k=2
im=Image.new("RGB",(k*1600,k*855),'white')
d=ImageDraw.Draw(im)
ink='#142F46'; muted='#465E6B'; orange='#BF5827'; gold='#E19556'; blue='#237B9F'; red='#A74623'; steel='#B7CBD7'; navy='#3C5967'
def txt(x,y,s,size=22,c=ink,b=False,an='la'):
 f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if b else '')+'.ttf',size*k)
 d.text((k*x,k*y),s,fill=c,font=f,anchor=an)
def poly(p,c):d.polygon([(round(k*x),round(k*y)) for x,y in p],fill=c)
def line(p,c,w=2):d.line([(round(k*x),round(k*y)) for x,y in p],fill=c,width=round(w*k))
def rect(x,y,X,Y,c):poly([(x,y),(X,y),(X,Y),(x,Y)],c)
txt(54,37,'Can the water and steam covers drop out?',39,ink,True)
txt(55,95,'D-095   /   Transverse section at a support station   •   Same scale on both sides   •   Dimensions in mm',22,muted)
rect(55,143,1545,145,steel)
for mid,svc,r,h,col in [(411,'Feedwater',196.9,214.4,blue),(1189,'Steam',226.2,284.6,red)]:
 sc=.64
 def X(x):return mid+(x-575)*sc
 def Y(y):return 260+y*sc
 def box(a,b,x,y,c):rect(X(a),Y(b),X(x),Y(y),c)
 def arc(cx,r,tmax=pi):return [(X(cx-r*cos(tmax*i/180)),Y(h+r*sin(tmax*i/180))) for i in range(181)]
 txt(mid,181,svc,28,col,True,'ma')
 gap=480-2*r
 box(96.5,525,841+r,595,navy)
 poly([(X(96.5),Y(525)),(X(96.5),Y(h))]+arc(335,r+6)+arc(815,r+6,pi-asin(146/(r+6)))+[(X(841+r),Y(h+146)),(X(841+r),Y(525))],gold)
 for cx in (335,815):
  box(cx-r,0,cx+r,h,steel)
  poly(arc(cx,r),col);poly(arc(cx,152.5),'#F2F8FA')
  for i in range(-3,4):box(cx+42*i-12,0,cx+42*i+12,h,'#F2F8FA')
  txt(X(cx),Y(h+60),'305',20,ink,True,'mm')
  line([(X(cx-r-6),Y(h)),*arc(cx,r+6,pi if cx==335 else pi-asin(146/(r+6)))],orange,1)
 a=X(335+r);b=X(815-r);yy=Y(82)
 line([(a-47,yy),(a,yy)],ink);line([(b,yy),(b+47,yy)],ink)
 for x,v in [(a,-1),(b,1)]:
  poly([(x,yy),(x+v*10,yy-5),(x+v*10,yy+5)],ink)
 line([(mid,yy),(mid,246)],ink)
 txt(mid,217,f'{gap:.1f} gap',21,ink,True,'ma')
 txt(mid,Y(560),'Fixed outrigger',20,'white',True,'mm')
 txt(mid,669,f'{525-r-h:.1f} mm from shell bottom to outrigger',21,muted,False,'ma')
line([(800,178),(800,691)],steel,1)
rect(55,734,1545,831,'#F1F5F7')
rect(72,751,92,771,gold);txt(105,750,'Contoured gusset',21,ink,True)
txt(318,750,'All four shells touch these supports after about 6 mm of downward travel.',21,ink)
txt(73,789,'Five support stations per module. The section omits lugs, side rails, branch fittings and tube details for clarity.',20,muted)
im.resize((1600,855),Image.Resampling.LANCZOS).save('section.png')
