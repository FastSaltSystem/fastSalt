"""Earlier cover comparison. Distances in mm, pressure in MPa, preload in kN.

D-094 reuses the load estimate. Plate thickness terms are from the through-stud
comparison and do not establish tapped rim strength.
"""
from math import sqrt

sizes={12:(84.3,13.5),14:(115,15.5),16:(157,18),18:(192,20),20:(245,22)}
def calc(d,l,b,p=.1,k=None,extra=.3,scatter=.1,x=26):
    area,hole=sizes[d]
    s,r=(2234+2*x)/l,(378+2*x)/b
    if k is None:k=42/(50-x)
    q=1600*4.4482216152605/25.4*(1+extra)
    f=q*max(s,r)*k/(1-scatter)
    high=f*(1+scatter)
    H=p*197
    vals=[]
    for pitch,a in [(s,x+4),(r,x+5)]:
        u=high*(x-8)/pitch+H*a
        v=(high/pitch+H)*pitch**2/(12*(50-hole))
        vals.append(sqrt(6*sqrt(u*u+u*v+v*v)/50))
    t=max(vals)
    return 2*(l+b),s,r,f/1000,high/area,t+3.91,t,(high+H*max(s,r))/area
