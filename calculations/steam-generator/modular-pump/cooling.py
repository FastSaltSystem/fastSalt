"""Pump pedestal screening model. Python + NumPy + SciPy. SI with temperatures in deg C."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation
CIRC = load_circulation()

from math import exp,pi, log, tanh, sqrt

import numpy as np
from scipy.linalg import solve_banded


def solve(flow=2.,extra=0,base=0.,shaft=.30,load=1.,Tin=40.,hfactor=1.,speed=0.,Tfoot=537.,lift=0., N=268, bypass=0.,Thot=537.):
    # Annular channels under a 50 mm deep shroud. 12 existing ribs,
    # optional 4 mm x 36 mm infill fins. Ignore heat from the shroud.
    k=20.; rho=1.09; cp=1007.; mu=1.97e-5; ka=.028; Pr=.71
    r=.439; ri=.388; H=.05; L=2.04-.968-lift; dz=L/N
    width=12*.036+extra*.004
    As=pi*(r*r-ri*ri)+12*.036*.036
    area=pi*((r+H)**2-r*r)-width*.036
    per=2*pi*(2*r+H)+2*.036*(12+extra)
    D=4*area/per
    v=flow/area
    Re=rho*v*D/mu
    f=(.79*log(Re)-1.64)**-2
    h=hfactor*ka/D*(f/8)*(Re-1000)*Pr/(1+12.7*sqrt(f/8)*(Pr**(2/3)-1))
    def fin(t):
        x=(.036+t/2)*sqrt(2*h/(k*t))
        return (2*.036+t)*tanh(x)/x
    UA=h*L*(2*pi*r-width+12*fin(.036)+extra*fin(.004))
    # Three external bands, locally smaller free area. Illustrative loss
    # coefficients 0.5 per band at throat speed and 2 for inlet and outlet.
    throat=pi*((r+H)**2-.464**2)-width*(.475-.464)
    dp=rho/2*((2+f*L/D)*v*v+1.5*(flow/throat)**2)
    # Axial wall conduction to the two seat bands, air enters at hot end.
    # Seat cooling is separate from the exterior air stream.
    centres=np.array([1.2,1.8])-.968-lift
    z=(np.arange(N)+.5)*dz
    weights=np.maximum(0,np.minimum(z+dz/2,centres[:,None]+.09)-
                          np.maximum(z-dz/2,centres[:,None]-.09))/.18
    assert np.allclose(weights.sum(axis=1),1)
    # Outer race OD to shell mean plus half-wall resistance to air.
    Rseat=log(((r+ri)/2)/.272)/(2*pi*k*.18)
    # Optional separate, enclosed air ways in stationary seats. Treat the
    # ring at 300 mm as isothermal. Holes pass through the 180 mm seat.
    pre=log(.300/.272)/(2*pi*k*.18) if speed else 0.
    Rseat-=pre
    direct=aux=loss=0.
    if speed:
        Dp=.016
        aux=80*pi*Dp**2/4*speed
        Rep=rho*speed*Dp/mu
        fp=(.79*log(Rep)-1.64)**-2
        hp=hfactor*ka/Dp*(fp/8)*(Rep-1000)*Pr/(1+12.7*sqrt(fp/8)*(Pr**(2/3)-1))
        Cp=aux*rho*cp
        direct=Cp*(1-exp(-hp*80*pi*Dp*.18/Cp))
        loss=(2.5+fp*.18/Dp)*rho*speed**2/2
    Gair=1/(N/UA+log(r/((r+ri)/2))/(2*pi*k*dz))
    Gbase=1/(base+dz/(2*k*As))
    Gshaft=pi*(CIRC.shaft_ro**2-CIRC.shaft_ri**2)*k/shaft
    # Friction scenarios, 250 mm bore, 460 rpm, equivalent loads 50 and 100 kN.
    friction=load*np.array([.001*50000,.002*100000])*CIRC.shaft_ro*CIRC.speed_rpm*pi/30
    G=k*As/dz
    M=np.full((3,N),-G)
    M[1]=2*G+Gair
    M[1,0]+=Gbase-G
    M[1,-1]-=G
    C=rho*cp*flow
    # Response to 1 W on each seat. Solve two seat temperatures implicitly.
    def lin(q):return solve_banded((1,1),M,q)
    resp=lin(weights.T)
    R=weights@resp+np.eye(2)*Rseat
    Gin=np.array([Gshaft,0.])
    gen=friction+np.array([bypass,0.])
    # Two series nodes per bearing, heat in at OD and tap at passage radius.
    S=1+Gin*pre
    P=(gen+Gin*Thot)/S+direct*Tin
    Geff=Gin/S
    air=np.full(N,Tin)
    for it in range(30):
        rhs=Gair*air
        rhs[0]+=Gbase*Tfoot
        empty=lin(rhs)
        T=np.linalg.solve(np.eye(2)+R*(Geff+direct),weights@empty+R@P)
        wall=empty+resp@(P-(Geff+direct)*T)
        q=Gair*(wall-air)
        avg=Tin+(np.cumsum(q)-q*.5)/C
        if np.max(np.abs(avg-air))<1e-7:break
        air=avg
    Qbase=(Tfoot-wall[0])*Gbase
    taps=T.copy()
    T=(T+pre*(gen+Gin*Thot))/S
    Qshaft=(Thot-T[0])*Gshaft
    heat=Qbase+Qshaft+friction.sum()+bypass
    assert abs(heat-q.sum()-direct*sum(taps-Tin))<.001 and it<29
    return dict(velocity=v, throat_v=flow/throat,Re=Re,h=h,UA=UA,dp=dp,aux=aux,loss=loss,UAseat=direct,kWe=(flow+2*aux)*max(dp,loss)/600,
                foot_kW=Qbase/1000,shaft_kW=Qshaft/1000,heat_kW=heat/1000,air_out=Tin+q.sum()/C,
                low_wall=(weights@wall)[0],low=T[0],high=T[1],seat_K_kW=Rseat*1000)
