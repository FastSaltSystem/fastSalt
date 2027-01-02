"""Steady vessel air path screening model. SI inputs, temperatures in K.
Run python3 vessel_air.py with SciPy. The coupled solution is external to Hurmet.
"""
from math import pi, sqrt, tanh
from pathlib import Path
import platform
from typing import NamedTuple
import scipy
from scipy.optimize import least_squares

g, cp, R, pressure, sigma = 9.80665, 1020., 287.05, 101325., 5.670374419e-8
def rho(t):
    return pressure/(R*t)

# SI snapshot of fastSaltModels 2b7c8f0, outputs/{wide-turn,double-fins}/fit.json.
# Use the occupied stations for blockage and the clipped lengths for the faces.
class FinBank(NamedTuple):
    lower_count: int
    upper_count: int
    lower_length: float
    upper_length: float
    drag: float  # assumed multiplier of both vertical loss coefficients

double_fins = FinBank(408, 474, 1707.385, 638.530, 1.50)
single_pitch = FinBank(204, 237, 852.979, 319.265, 1.25)
bare = FinBank(0, 0, 0., 0., 1.)
depth, thick, conductivity = .050, .005, 20.
gap_in, gap_out, opening = .330, .252, 1.
height_ratio = gap_in/.220
assert abs(height_ratio-gap_out/.168) < 1e-10
approach, discharge = 2*pi*opening*gap_in, 2*pi*opening*gap_out
r, upper = 3.27, 3.902
inlet = pi*(5.10**2-4.742**2)
down = pi*(4.730**2-4.17**2)
outlet = pi*(4.152**2-upper**2)
side, head = 2*pi*r*4.71, 2*pi*upper*1.67
floor, divider = pi*r*r, pi*(4.16**2-opening**2)
covered = 2*pi*r*4.05*264/360
tank_in, tank_out = [2*pi*x*4.05*264/360 for x in (3.41,3.908)]
baffle_lo, baffle_hi = 2*pi*4.0*4.71, 2*pi*4.152*1.67
baffle = baffle_lo+baffle_hi
outer = 2*pi*4.736*6.45
duct, stack = pi*(1-.003)**2, pi*(1.8-.003)**2

def solve(ambient=298.15, low=810., high=890., eps=.6, hscale=1.,
          turn=1., free=.90, other=1., upper_draft=1., tank_link=1., single=False, start=6.,
          bank=double_fins, film=1., fin_k=None):
    drag = bank.drag if fin_k is None else fin_k
    lower_area = 7. - bank.lower_count*depth*thick
    upper_area = outlet - bank.upper_count*depth*thick
    assert min(film, drag, lower_area, upper_area) > 0
    # The floor moved down by the sum of both gap increases. Column endpoints
    # follow the midplanes of the two passages. Stack elevations are unchanged.
    drop_in = gap_out-.168 + (gap_in-.220)/2
    drop_out = (gap_out-.168)/2
    # Grey-surface exchange, approximate equal areas and unit view factor.
    def rad(a,b,area):
        return area*sigma*(a**4-b**4)/(2/eps-1)
    def balance(x, report=False):
        m,t1,t2,t3,t4,t5,t6,tank,back,inner,shield,plate = x
        temps = (ambient,t1,t2,t3,t4,t5,t6)
        up,dn,inside,outside,lo,hi = [(u+v)/2 for u,v in zip(temps,temps[1:])]
        # Effective air-film assumptions at 6 kg/s. Vertical exchange includes
        # a free convection contribution. Radial flow is mainly forced.
        h = hscale*6*(m/6)**.25
        hf = hscale*12*(m/6)**.8/height_ratio
        # Adiabatic tips. The film sensitivity acts only on the two fin faces.
        u = depth*sqrt(2*h*film/(conductivity*thick))
        efficiency = tanh(u)/u
        gain = 2*depth*efficiency*film - thick
        extra_lower = gain*bank.lower_length
        extra_upper = gain*bank.upper_length
        # Each source goes into just one sink. Thermal nodes have no net storage.
        vi = rad(low,inner,side-covered)+rad(high,inner,head)
        vt = rad(low,tank,covered)
        cross = tank_link*rad(tank,back,tank_in)
        ti = rad(back,inner,tank_out)
        io = rad(inner,shield,baffle)
        vp = rad(low,plate,floor-pi*opening**2)
        ou,od = h*outer*(shield-up), h*outer*(shield-dn)
        if single:
            # Counterfactual with the same fresh header allowance and no outer sheet.
            ou,od,io = 0.,0.,0.
        idn,il,ih = h*baffle*(inner-dn), h*baffle_lo*(inner-lo), h*baffle_hi*(inner-hi)
        ta = h*tank_in*(tank-lo)
        tb = h*tank_out*(back-lo)
        pin,pout = hf*divider*(plate-inside),hf*divider*(plate-outside)
        bottom = hf*floor*(low-outside)
        barrel,top = h*(side+extra_lower)*(low-lo),h*(head+extra_upper)*(high-hi)
        surfaces = [vt-cross-ta, cross-ti-tb, vi+ti-io-idn-il-ih, io-ou-od, vp-pin-pout]
        if single:
            surfaces[3] = (ambient-shield)*1e3
        pickup = [ou,od+idn,pin,pout+bottom,barrel+ta+tb+il,top+ih]
        air = [q-m*cp*(v-u) for q,u,v in zip(pickup,temps,temps[1:])]
        # Column heights add to 34.50 m including 29.67 m above exhaust branch.
        columns = [(5.45,up),(-6.54-drop_in,dn),(.206+drop_in-drop_out,t3),(4.794+drop_out,lo),(.92,hi),
                   (12.77,t6),(16.90,t6)]
        if single:
            columns[:2] = [(0.,up),(-5.92-drop_in,dn)]
        heads = [g*dz*(rho(ambient)-rho(t)) for dz,t in columns]
        heads[-1] *= upper_draft
        # Trial lumped losses. Each K uses its own local reference area and density.
        paths = [
            ('Fresh header and duct',duct,ambient,3.*other),
            ('Outer rise and reversal',inlet,up,0. if single else 2.*other),
            ('Downflow to floor',pi*(5.10**2-4.17**2) if single else down,dn,2.*other),
            ('Inward radial approach',free*approach,t3,.50*turn),
            ('Center turn and outward passage',free*discharge,t3,2.*turn),
            ('Lower riser, mixed paths',lower_area,lo,3.*other*drag),
            ('Upper vessel annulus',upper_area,hi,2.*other*drag),
            ('Collector, exhaust duct and junction',duct,t6,3.*other),
            ('Stack and exit',stack,t6,1.3*other)]
        losses = [k*m*m/(2*rho(t)*a*a) for _,a,t,k in paths]
        residual = sum(heads)-sum(losses)
        if not report:
            return [q/1e5 for q in air+surfaces]+[residual/100]
        direct = bottom+barrel+top
        radiated = vt+vi+vp
        heat = m*cp*(t6-ambient)
        assert abs(heat-direct-radiated)<.1 and abs(residual)<.001
        assert max(abs(q) for q in air+surfaces)<.1
        assert min(x[1:])>=ambient-1e-6 and max(x[1:])<=max(low,high)+1e-6
        return dict(m=m,heat=heat/1e6,flow=m/rho(ambient),hot=m/rho(t6),
                    temps=temps,exit=t6-273.15,heads=heads,draft=sum(heads),
                    paths=paths,losses=losses,h=h,hf=hf,direct=direct/1e6,
                    rad=radiated/1e6,pickup=pickup,gap_speed=m/(rho(t3)*free*discharge),
                    share=sum(losses[3:5])/sum(losses),tank=tank,back=back,inner=inner,shield=shield,
                    efficiency=efficiency,fin_area=extra_lower+extra_upper,
                    plate=plate,closure=abs(heat-direct-radiated),mismatch=abs(residual))
    sol = least_squares(balance,[start,330,390,415,450,510,535,700,690,620,530,655],
                        bounds=([.1]+[250]*11,[60]+[1200]*11),x_scale='jac',
                        ftol=1e-12,xtol=1e-12,gtol=1e-12)
    assert sol.success
    return balance(sol.x,True)

cases = [
    ('Current model, 50 mm pitch',{}),
    ('Same passages without fins',dict(bank=bare)),
    ('100 mm pitch behind and between tanks',dict(bank=single_pitch)),
    ('Fin film coefficient 20% lower',dict(film=.8)),
    ('Fin film coefficient 40% lower',dict(film=.6)),
    ('Vertical loss factors 2.5 times bare',dict(fin_k=2.5)), ('40 °C ambient',dict(ambient=313.15)),
    ('Both wall temperatures 100 K lower',dict(low=710.,high=790.)),
    ('Uniform 400 °C wall',dict(low=673.15,high=673.15)),
    ('Surface emissivity 0.2',dict(eps=.2)),('Surface emissivity 0.85',dict(eps=.85)),
    ('Half the air film coefficients',dict(hscale=.5)),('1.5 times the air film coefficients',dict(hscale=1.5)),
    ('Half the floor loss coefficients',dict(turn=.5)),('Double the floor loss coefficients',dict(turn=2.)),
    ('70% free floor area',dict(free=.7)),('Double the other losses',dict(other=2.)),
    ('Half the upper stack draft',dict(upper_draft=.5)),
    ('No heat link across empty tanks',dict(tank_link=0.)),
    ('Nearly isothermal empty tanks',dict(tank_link=100.)),
    ('One baffle, high inlet, same duct K',dict(single=True))]

def publish():
    """Generate the Hurmet audit and the Markdown tables for browser display."""
    results = [(label,solve(**opts)) for label,opts in cases]
    a = results[0][1]
    for label,opts in cases:
        alt=solve(start=16.,**opts)
        ref=dict(results)[label]
        assert abs(alt['heat']-ref['heat'])<1e-6 and abs(alt['m']-ref['m'])<1e-6
    t0,t1,t2,t3,t4,t5,t6=a['temps']
    bank=double_fins
    length=bank.lower_length+bank.upper_length
    nofin,previous,weak,weaker=[row for _,row in results[1:5]]
    lines = ['# Natural draft around the WISTR vessel','¢` format = "h3" `']
    def entry(name,value,unit):
        lines.append(f'¢` {name} = {value:.14g} {unit} `')
    def cell(name,formula,unit):
        lines.append(f'¢%%` {name} = {formula} = %% {unit} `')
    lines.append('''Steady two-baffle estimate with empty maintenance tanks. The Python model solves the coupled air, metal and pressure balances. This worksheet checks the imported solution. Editing a cell changes the check only. Re-run vessel_air.py to solve a different case.''')
    lines.append('## Air heat balance')
    lines.append(f"The current vessel has a 2.00 m opening, 330 and 252 mm floor passages and fins at 50 mm nominal pitch, including behind all six tanks. Air enters at 25 °C and leaves at {a['exit']:.1f} °C. The solver supplies the mass flow and exhaust temperature.")
    for name,value,unit in [('AirMass',a['m'],'kg/s'),('SpecificHeat',cp/1000,'kJ/kg/K'),
                            ('Inlet',t0,'K'),('Exhaust',t6,'K'),
                            ('Atmosphere',pressure/1000,'kPa'),('GasConstant',R,'J/kg/K')]:
        entry(name,value,unit)
    cell('InletFlow','AirMass * GasConstant * Inlet / Atmosphere','m3/s')
    cell('HotFlow','AirMass * GasConstant * Exhaust / Atmosphere','m3/s')
    cell('HeatRemoved','AirMass * SpecificHeat * (Exhaust - Inlet)','MW')
    lines.append('## What doubling the fin count changes')
    lines.append('All three layouts use the same floor passages. The vertical loss factors are 1, 1.25 and 1.50 times the bare values for no fins, 100 mm pitch and 50 mm pitch respectively.')
    for suffix,case in [('Bare',nofin),('Previous',previous)]:
        entry('Mass'+suffix,case['m'],'kg/s')
        entry('Exit'+suffix,case['temps'][-1],'K')
        cell('Heat'+suffix,'Mass'+suffix+' * SpecificHeat * (Exit'+suffix+' - Inlet)','MW')
    cell('AddedHeat','HeatRemoved - HeatPrevious','kW')
    cell('GainPercent','100 * AddedHeat / HeatPrevious','')
    lines.append('GainPercent gives the increase in percent relative to the 100 mm pitch layout.')
    lines.append('## Fin geometry and heat transfer')
    lines.append('Lengths sum the installed segments after cuts for brackets and nozzles. The counts describe occupied angular positions. The calculation excludes tip area and subtracts the wall covered by fin roots.')
    for name,value,unit in [('NominalPitch',50,'mm'),('Projection',depth*1000,'mm'),('Thickness',thick*1000,'mm'),
                            ('LowerCount',bank.lower_count,''),('UpperCount',bank.upper_count,''),
                            ('LowerLength',bank.lower_length,'m'),('UpperLength',bank.upper_length,'m'),
                            ('MetalConductivity',conductivity,'W/m/K'),('AirFilm',a['h'],'W/m2/K')]:
        entry(name,value,unit)
    cell('ClearSpacing','NominalPitch - Thickness','mm')
    cell('FinLength','LowerLength + UpperLength','m')
    cell('FinFaces','2 * Projection * FinLength','m2')
    cell('FinParameter','Projection * sqrt(2 * AirFilm / (MetalConductivity * Thickness))','')
    cell('FinEfficiency','tanh(FinParameter) / FinParameter','')
    cell('NetArea','FinEfficiency * FinFaces - Thickness * FinLength','m2')
    lines.append('## Floor turn')
    lines.append('Air moves inward below the 12 mm divider and outward above it. The area at each rim includes a 10% allowance for support blockage.')
    for name,value,unit in [('OpeningDiameter',2*opening,'m'),('GapIn',gap_in*1000,'mm'),('GapOut',gap_out*1000,'mm'),
                            ('FreeFraction',.9,''),('TurnTemperature',t3,'K'),('ApproachLoss',.5,''),('TurnLoss',2.,'')]:
        entry(name,value,unit)
    cell('AreaIn','π * OpeningDiameter * GapIn * FreeFraction','m2')
    cell('AreaOut','π * OpeningDiameter * GapOut * FreeFraction','m2')
    cell('TurnDensity','Atmosphere / (GasConstant * TurnTemperature)','kg/m3')
    cell('SpeedOut','AirMass / (TurnDensity * AreaOut)','m/s')
    cell('FloorLoss','AirMass^2 / (2 * TurnDensity) * (ApproachLoss / AreaIn^2 + TurnLoss / AreaOut^2)','Pa')
    lines.append('## Pressure balance')
    lines.append('The air pressure is absolute. The draft and losses below are pressure differences.')
    entry('Gravity',g,'m/s2')
    entry('StackHeight',29.67,'m')
    cell('StackDraft','Gravity * StackHeight * Atmosphere / GasConstant * (1 / Inlet - 1 / Exhaust)','Pa')
    entry('WellDraft',sum(a['heads'][:5]),'Pa')
    lines.append('The vertical flow areas use the occupied positions to estimate blockage. The assumed loss multiplier acts on these two paths only.')
    entry('RiserMultiplier',bank.drag,'')
    for i,key,area,k in [(5,'Lower',7.,3.),(6,'Upper',outlet,2.)]:
        entry(key+'Gross',area,'m2')
        entry(key+'Air',a['paths'][i][2],'K')
        cell(key+'Free',key+'Gross - '+key+'Count * Thickness * Projection','m2')
        cell(key+'Loss',f'{k:g} * RiserMultiplier * AirMass^2 * GasConstant * {key}Air / (2 * Atmosphere * {key}Free^2)','Pa')
    lines.append('Other losses include the inlet, baffle reversal, downflow, exhaust and stack exit.')
    entry('OtherLosses',sum(a['losses'][:3]+a['losses'][7:]),'Pa')
    cell('Draft','WellDraft + StackDraft','Pa')
    cell('PressureLoss','FloorLoss + LowerLoss + UpperLoss + OtherLosses','Pa')
    lines.append('The stack height is measured above the reactor branch. The well contribution includes the negative draft from air descending between the baffles. The reference case excludes flow from other stack branches.')
    lines.append('## Assumptions and sensitivity')
    lines.append('Air enters at 25 °C. Lower and upper shell temperatures of 810 K and 890 K use the project coolant temperatures as proxies. The assumed emissivity of each surface is 0.6. The coupled model uses provisional film and loss coefficients. See the companion report for the complete set of assumptions, air temperatures and pressure losses.')
    lines.append('With half and double the floor resistance, respectively, the model gives '+
                 ' and '.join(f"{x['m']:.2f} kg/s at {x['heat']:.2f} MW" for label,x in results if 'floor loss coefficients' in label)+
                 '. These are separate calculations with one assumption varied. They do not bound performance.')
    lines.append(f"Reducing the coefficient on fin faces alone by 20% or 40% gives {weak['heat']:.2f} MW or {weaker['heat']:.2f} MW. The model groups the parallel passages into one riser. It cannot resolve flow between individual fins.")
    lines.append('Geometry from fastSaltModels 2b7c8f0. The reference case assumes steady hot walls. It does not establish decay heat capacity or predict a transient.')
    here=Path(__file__).resolve().parent
    out=here/'outputs'/'vessel-air'
    out.mkdir(parents=True,exist_ok=True)
    (out/'audit-input.md').write_text('---------------\ndecimalFormat: 1,000,000.\nfontSize: 12\npageSize: letter\ndateFormat: yyyy-mm-dd\n---------------\n\n'+'\n\n'.join(lines)+'\n')
    import json
    check=dict(InletFlow=a['flow'],HotFlow=a['hot'],HeatRemoved=a['heat'],AreaIn=approach*.9,
               AreaOut=discharge*.9,TurnDensity=rho(t3),SpeedOut=a['gap_speed'],FloorLoss=sum(a['losses'][3:5]),
               StackDraft=sum(a['heads'][5:]),Draft=a['draft'],PressureLoss=sum(a['losses']))
    check.update(HeatBare=nofin['heat'],HeatPrevious=previous['heat'],
                 AddedHeat=1000*(a['heat']-previous['heat']),GainPercent=100*(a['heat']/previous['heat']-1),
                 ClearSpacing=50-thick*1000,FinLength=length,FinFaces=2*depth*length,
                 FinParameter=depth*sqrt(2*a['h']/(conductivity*thick)),
                 FinEfficiency=a['efficiency'],NetArea=a['fin_area'],
                 LowerFree=a['paths'][5][1],UpperFree=a['paths'][6][1],
                 LowerLoss=a['losses'][5],UpperLoss=a['losses'][6])
    (out/'checks.json').write_text(json.dumps(check,indent=2)+'\n')
    print('Generated inputs for',len(check),'Hurmet checks')
    return results,out

def report(results,out):
    a = results[0][1]
    # Churchill and Chu free vertical plate scale check for the lower shell.
    avg = sum(a['temps'][4:6])/2
    tf = (810+avg)/2
    mu = 1.716e-5*(tf/273.15)**1.5*384.15/(tf+111)
    pr = .70
    ra = g*(810-avg)*4.71**3*pr/tf/(mu/rho(tf))**2
    hv = cp*mu/pr/4.71*(.825+.387*ra**(1/6)/(1+(.492/pr)**(9/16))**(8/27))**2
    stations=['Over the outer baffle','Bottom of the downflow passage','Center opening',
              'After the outward floor passage','Base of the hot plenum','Exhaust to the stack']
    def table(names,rows):
        return '\n'.join('| '+' | '.join(row)+' |' for row in [names,['---']+['---:']*(len(names)-1),*rows])
    comparison=table(['Fin layout','Air (kg/s)','Outlet (°C)','Heat (MW)'],
        [[results[i][0],f"{results[i][1]['m']:.2f}",f"{results[i][1]['exit']:.0f}",f"{results[i][1]['heat']:.2f}"] for i in (1,2,0)])
    previous=results[2][1]
    length=double_fins.lower_length+double_fins.upper_length
    profile=table(['Air leaving each section','Air (°C)','Heat pickup (kW)'],
                  [[n,f'{t-273.15:.0f}',f'{q/1000:.0f}'] for n,t,q in zip(stations,a['temps'][1:],a['pickup'])])
    loss=table(['Air path','Area (m²)','Trial K','Speed (m/s)','Loss (Pa)'],
               [[n,f'{area:.3f}',f'{k:g}',f"{a['m']/rho(temp)/area:.2f}",f'{dp:.1f}'] for (n,area,temp,k),dp in zip(a['paths'],a['losses'])])
    sensitivity=table(['Change from reference','Flow (kg/s)','Outlet (°C)','Heat (MW)'],
                 [[n,f"{v['m']:.2f}",f"{v['exit']:.0f}",f"{v['heat']:.2f}"] for n,v in results])
    text=f"""# Natural draft around the WISTR vessel

**{a['m']:.2f} kg/s of air carries away {a['heat']:.2f} MW** in the steady two-baffle case. Air enters at 25 °C and leaves at {a['exit']:.0f} °C. The corresponding volume flows are {a['flow']:.2f} m³/s at the inlet and {a['hot']:.1f} m³/s at the vessel exhaust.

The estimate assumes the vessel stays hot, the maintenance tanks are empty and the other air branches are isolated. It gives the heat drawn from the vessel under those conditions. It does not establish how much decay heat reaches the wall after shutdown or whether material temperatures stay within limits.

## What changed

The [current model](https://github.com/FastSaltSystem/fastSaltModels/blob/2b7c8f03d177515263358a493ce8c8c711c54a6a/docs/tank-air.md#double-fins) has a 2.00 m center opening, a 330 mm inward passage below the divider and a 252 mm outward passage above it. All three cases below use these passages.

{comparison}

Doubling the fin count adds **{1000*(a['heat']-previous['heat']):.0f} kW ({a['heat']/previous['heat']-1:.1%})** relative to the 100 mm pitch layout. The air mass flow rises by {a['m']/previous['m']-1:.1%}. Most of the gain comes from the {a['exit']-previous['exit']:.1f} °C rise in exhaust temperature. If the air film coefficient on the closer fin faces drops by 20%, the estimate falls to {results[3][1]['heat']:.2f} MW.

![Spacing behind a maintenance tank](../../../geometry/outputs/double-fins/passage.png)

The 5 mm thick fins project 50 mm from the wall, including behind the six maintenance tanks. Nominal pitch is 50 mm. The lower and upper banks have {double_fins.lower_count} and {double_fins.upper_count} occupied positions. After bracket and nozzle cutouts their combined length is {length:,.1f} m. Their broad faces add {2*depth*length:.1f} m². At {a['efficiency']:.1%} fin efficiency, subtracting the root footprints leaves **{a['fin_area']:.1f} m² of additional effective convective area**.

## Where the air picks up heat

![Air path before installation of fins, showing the enlarged floor passages](../../../geometry/outputs/wide-turn/path.png)

{profile}

The air has already reached {a['temps'][3]-273.15:.0f} °C at the center opening. Radiation from the vessel heats the surrounding metal, which then warms the incoming air. Of the total vessel loss, {a['direct']:.2f} MW goes directly to air by convection and {a['rad']:.2f} MW first goes to other surfaces by radiation. The model counts this heat once. It assigns no internal heat generation to the maintenance tanks.

## What limits circulation

The stack provides {sum(a['heads'][5:]):.0f} Pa and the well contributes a net {sum(a['heads'][:5]):.0f} Pa. The two floor passages and turn consume {sum(a['losses'][3:5]):.0f} Pa of the {a['draft']:.0f} Pa available. This **{a['share']:.0%} share** depends strongly on the assumed local losses. It makes the center turn the first place to check with better pressure-drop data.

The 2.00 m opening has {pi*opening**2:.2f} m² of area. At its rim the air passes through 2πrh. There is {approach:.3f} m² on the way in and just {discharge:.3f} m² on the way out, before allowing 10% blockage for supports. The 25 cm side passage at the hot plenum has {outlet:.2f} m² before fin blockage and {a['paths'][6][1]:.2f} m² after it.

{loss}

The collector has a direct side outlet in addition to the rim connection. This calculation assumes access to that direct outlet. The loss factors combine friction and local fittings at the listed areas. They are estimates, particularly for radial flow, support blockage, distribution around the vessel and convergence into the exhaust. The model groups the parallel passages around the tanks into one riser and takes no extra heat transfer credit for the tank air tubes.

## Sensitivity to individual assumptions

{sensitivity}

The first three rows compare fin layouts at fixed passage dimensions. The remaining rows vary one assumption about the current model. The one-baffle comparison uses a high inlet at the exhaust elevation and the same inlet duct loss coefficient. In that comparison the inner baffle faces an insulated boundary with no net radiant sink. The second baffle adds an air-cooled surface but preheats the descending air. The difference of {1000*(a['heat']-results[-1][1]['heat']):.0f} kW is small compared with the effects of the assumed surface properties. The individual cases are not upper or lower performance limits.

## Model and boundaries

- **Wall temperatures.** The [project coolant worksheet](../../core/calculations/core-coolant-loss-check.md) supplies 810 K and 890 K. These are proxies for exterior metal temperatures of 537 °C at the lower shell and bottom and 617 °C at the upper shell. No heat is assigned to the insulated top, shoulder, pipe penetrations, concrete or tank contents.
- **Geometry.** The lower and upper barrels are 6.54 m and 7.804 m in diameter with heights of 4.71 m and 1.67 m. The six tanks screen {covered:.1f} m² of the {side:.1f} m² lower barrel. The upper wall and bottom contribute {head:.1f} m² and {floor:.1f} m² respectively. The stack lip is at +26.90 m and the vessel branch at −2.77 m, giving 29.67 m of hot column. The shared header joins at +10 m. The sensitivity case halves only the draft above that junction.
- **Circulation.** Dry air at 101.325 kPa absolute uses ρ = p/(RT), R = 287.05 J/(kg·K) and constant specific heat 1.02 kJ/(kg·K). The solver balances g Σ[(ρambient − ρair) Δz] against Σ[K ṁ²/(2ρA²)] using signed vertical heights and local densities. The descending column subtracts {abs(a['heads'][1]):.1f} Pa. There is no wind, leakage, duct cooling or imposed header pressure.
- **Heat transfer.** Each air section gains ṁ cp ΔT from adjacent metal by hA(Tmetal − Tmean air). Radiation between facing surfaces uses σA(T₁⁴ − T₂⁴)/(2/ε − 1) with equal-area approximations, view factor one and ε = 0.60 on both sides. Five metal balances represent the two tank faces, two upright baffles and horizontal divider. The model treats each of these surfaces as isothermal. It uses a radiative link between the empty tank faces.
- **Air films.** At 6 kg/s, provisional side and floor coefficients are 6 and 12 W/(m²·K). They vary with mass flow divided by 6 kg/s to the powers 0.25 and 0.8, respectively. The 50% larger floor gaps divide the original floor coefficient by 1.5. A Churchill–Chu free vertical plate check gives about {hv:.1f} W/(m²·K) at the lower wall with air properties at {tf:.0f} K and Pr = 0.70. The vertical plate gives an order of magnitude only. Neither it nor the trial floor coefficient resolves opposed buoyancy, turns or separated flow.
- **Fin model.** For [straight rectangular fins](https://courses.washington.edu/mengr503/Fins_Incropera.pdf#page=15) with insulated tips, η = tanh(u)/u and u = projection × √(2h/(k × thickness)). The reference uses k = {conductivity:.0f} W/(m·K) and h = {a['h']:.2f} W/(m²·K). The fin sensitivity changes h on fin faces alone. The projected radiation area stays fixed. The two riser areas each lose one fin cross section per occupied position. Assumed riser loss factors are 1.25 times bare at 100 mm pitch and 1.50 times bare at 50 mm pitch. The model does not resolve local flow between fins.
- **Model inputs.** Fin lengths and counts come from the two banks in the Blender builder’s `double-fins/fit.json` and `tank-gap-fins/fit.json`. The floor dimensions come from `wide-turn/fit.json`. The Python file stores the inputs so the worksheet can be rebuilt without Blender.

The most useful further checks are actual vessel skin temperatures and emissivity, pressure loss through the supported floor turn, and simultaneous flows in the common stack. Flow reversal, startup and changes in metal temperature over time are outside this steady balance.

## Reproduction and checks

[Blender geometry source](https://github.com/FastSaltSystem/fastSaltModels/tree/2b7c8f03d177515263358a493ce8c8c711c54a6a/scripts) · [Stack geometry](https://github.com/FastSaltSystem/fastSaltModels/blob/2b7c8f03d177515263358a493ce8c8c711c54a6a/models/wistr_installation.py) · [Python calculation](vessel_air.py) · [Hurmet balance check](Vessel%20air%20cooling%20-%20Hurmet.md)

Run `python3 vessel_air.py` with Python {platform.python_version()} and SciPy {scipy.__version__}. The {len(results)} cases converged to matching flow and heat results from starting flows of 6 and 16 kg/s. Energy and draft residuals were below 0.1 W and 0.001 Pa respectively. These checks test the equations and numerical solution. They do not validate the geometry assumptions.

Run `node check_vessel_air.cjs` with HURMET_ENGINE and TEMML_ENGINE pointing to the project Hurmet and Temml bundles. The worksheet checks 25 quantities from the Python solution, including the air energy balance, fin efficiency, net area and pressure losses. With Pandoc installed, the checker also builds the browser report from this Markdown file.

The signed pressure calculation follows the [ASHRAE discussion of stack pressure](https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch16/F25_Ch16_si.aspx). The [ASHRAE chapter on heat transfer](https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch04/f25_ch04_si.aspx) describes free and mixed convection. [Argonne's RVACS experiment](https://www.osti.gov/servlets/purl/6260134#page=2) illustrates the roles of radiation and convection in a different vessel cooling geometry.
"""
    (out.parent.parent/'vessel-air-check.md').write_text(text)

if __name__=='__main__':
    report(*publish())
