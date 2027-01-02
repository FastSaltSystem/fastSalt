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
from math import hypot
from pathlib import Path
im=Image.new('RGB',(1600*k,900*k),'white')
d=ImageDraw.Draw(im)
teal='#087578'; pale='#EDF4F7'; marine='#21597C'; dk='#173346'; ochre='#E7A043'; carbon='#3B4A56'
def arrow(x,y,u,v,col,w=4,sz=13):
 L=hypot(u-x,v-y);a=(u-x)/L;b=(v-y)/L
 line([(x,y),(u-a*sz/2,v-b*sz/2)],col,w)
 poly([(u,v),(u-a*sz-b*sz*.56,v-b*sz+a*sz*.56),(u-a*sz+b*sz*.56,v-b*sz-a*sz*.56)],col)
def dot(x,y,col):
 d.ellipse(((x-5)*k,(y-5)*k,(x+5)*k,(y+5)*k),fill=col)
def label(x,y,t,col,pts):
 txt(x,y,t,21,col,True)
 line(pts,col,2)
 dot(*pts[-1],col)
def textblock(x,y,lines):
 for j,s in enumerate(lines): txt(x,y+31*j,s,22,ink)
txt(54,36,'Segmented clamps along the manifold edges',41,ink,True)
txt(55,95,'Water and steam manifolds    /    Section through one shoulder    /    Concept only, not to scale',23,muted)
rect(54,146,1546,148,steel)
rect(54,181,914,769,'#F5F8FA')
# The mating rim has an inner seal, a draw bolt and an outboard shoulder.
poly([(86,236),(481,236),(481,341),(670,341),(670,446),(86,446)],steel)
rect(137,236,173,446,'white');rect(228,236,264,446,'white')
rect(150,236,160,446,steel);rect(241,236,251,446,steel)
rect(86,446,305,659,'#D8EEF4')
poly([(305,453),(670,453),(670,563),(370,563),(370,624),(305,711),(259,664),(305,584)],marine)
poly([(86,652),(222,652),(305,584),(305,477),(86,477)],'#D8EEF4')
rect(327,438,364,461,teal)
rect(395,446,665,453,'#CBD9E2')
rect(411,375,445,591,carbon)
for i in range(7):line([(409,380+i*9),(447,387+i*9)],'white',1.4)
rect(392,563,464,572,'#899BA7')
poly([(398,572),(458,572),(458,599),(451,606),(405,606),(398,599)],carbon)
# Clamp and fitted packing
poly([(505,256),(782,256),(782,657),(505,657),(505,585),(699,585),(699,341),(505,341)],ochre)
rect(512,563,670,585,teal)
arrow(588,314,588,389,dk,6,18);arrow(588,621,588,519,dk,6,18)
arrow(136,480,136,589,marine,5,16)
txt(160,555,'Pressure',20,marine,True)
txt(286,267,'Fixed tube',23,ink,True);txt(286,295,'sheet',23,ink,True)
txt(485,471,'Cover lip',21,'white',True)
txt(379,206,'C-clamp segment',22,'#864414',True)
line([(585,221),(624,221),(624,283)],'#864414',2);dot(624,283,'#864414')
label(177,499,'Metal seal',teal,[(282,512),(292,512),(313,485),(344,449)])
label(346,703,'Draw bolt',carbon,[(426,693),(426,600)])
label(560,704,'Fitted shim',teal,[(637,692),(637,675),(490,675),(490,574),(542,574)])
arrow(796,437,892,437,dk,4,14)
txt(842,391,'Slide out',18,dk,True,'ma')
txt(842,414,'locally',17,dk,False,'ma')
txt(958,194,'What carries the pressure?',27,marine,True)
textblock(958,243,['The cover lip bears on a fitted shim.','The clamp wraps around both shoulders','and transfers load into the fixed tube sheet.'])
txt(958,369,'What seats the seal?',27,marine,True)
textblock(958,418,['Smaller bolts pull the cover up from below.','Contact at both jaws must be maintained','as pressure and temperature change.'])
txt(958,548,'Where does it come out?',27,marine,True)
textblock(958,597,['Each segment needs space to slide sideways','and then lower into the plenum. A captive','keeper must prevent sideways migration.','The keeper and end restraints are omitted.'])
rect(54,803,1546,868,pale)
txt(74,823,'Check first',23,marine,True);txt(234,823,'Clamp flexure, seal unloading, corner reactions and the removal path between adjacent shells.',22,ink)
im.resize((1600,900),Image.Resampling.LANCZOS).save('clamp-section.png')
