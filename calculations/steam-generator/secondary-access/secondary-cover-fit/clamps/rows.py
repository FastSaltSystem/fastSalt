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
im=Image.new('RGB',(k*1440,k*756),'white')
d=ImageDraw.Draw(im)
def arrow(x,y,u,v,c,w=5,z=16):
 L=hypot(u-x,v-y);a=(u-x)/L;b=(v-y)/L
 line([(x,y),(u-a*z/2,v-b*z/2)],c,w)
 poly([(u,v),(u-a*z-b*z*.55,v-b*z+a*z*.55),(u-a*z+b*z*.55,v-b*z-a*z*.55)],c)
def dot(x,y,c):
 d.ellipse(((x-5)*k,(y-5)*k,(x+5)*k,(y+5)*k),fill=c)
def dash(a,b,y,c):
 for x in range(a,b,16):line([(x,y),(min(x+9,b),y)],c,2)
teal='#006C6B'; gold='#F5B65C'; blue='#21597C'; gray='#E3ECF1'; bolt='#384B5D'; red='#AF4123'
im=Image.new('RGB',(k*1440,k*660),'white')
d=ImageDraw.Draw(im)
txt(40,25,'Where should the side bolts engage?',36,ink,True)
txt(42,82,'Section through one edge   /   Arrows show the forces on the clamp   /   Schematic only',21,muted)
for j,(title,ys,caption) in enumerate([('Tube sheet only',[292],'Pull above the joint'),('Cover only',[402],'Pull below the joint'),('Both shoulders',[292,402],'Centered if both pulls are equal')]):
 x=35+460*j
 rect(x,135,x+447,550,'#F2F6F8')
 txt(x+223,151,title,24,ink,True,'ma')
 def shape(pts,c):poly([(a+x,b) for a,b in pts],c)
 def box(l,t,r,b,c): rect(x+l,t,x+r,b,c)
 shape([(22,205),(158,205),(158,238),(176,238),(294,263),(294,345),(22,345)],steel)
 box(47,205,64,345,'white');box(91,205,108,345,'white')
 shape([(87,349),(294,349),(294,431),(176,456),(156,456),(132,489),(60,489),(87,445)],blue)
 box(103,340,133,354,teal)
 shape([(176,205),(351,205),(351,489),(176,489),(176,456),(308,428),(308,266),(176,238)],gold)
 for y in ys:
  box(149,y-12,351,y+12,'white');box(154,y-9,355,y+9,bolt)
  for a in range(157,245,8):line([(x+a,y-9),(x+a+5,y+9)],steel,1.2)
  box(351,y-17,368,y+17,bolt)
  arrow(x+(423 if j<2 else 402),y,x+371,y,teal,4,11)
 dash(x+163,x+326,347,ink);arrow(x+330,347,x+425,347,red,5,14)
 txt(x+223,507,caption,21,ink,True,'ma')
for x,c,s in [(43,steel,'Tube sheet'),(228,blue,'Cover'),(363,gold,'V-clamp'),(531,bolt,'Bolts')]:
 rect(x,581,x+22,603,c);txt(x+33,580,s,20,ink)
arrow(765,592,704,592,teal);txt(781,580,'Bolt pull',20,ink)
arrow(949,592,1010,592,red);txt(1026,580,'Outward thrust from the taper',20,ink)
im.resize((1440,660),Image.Resampling.LANCZOS).save('rows.png')
im.resize((864,396),Image.Resampling.LANCZOS).save('rows-small.png')
