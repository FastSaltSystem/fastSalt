"""Compare WISTR well geometry variants at prescribed hot wall temperatures.
Uses vessel_air.py for the installed geometry and repeats its unfinned case
as a regression test. All lengths in metres and all temperatures in K.
"""
from math import pi, sqrt, tanh
from pathlib import Path
import platform
import scipy
from scipy.optimize import least_squares
import vessel_air as ref
from vessel_air import (g,cp,sigma,rho,r,inlet,down,outlet,side,head,floor,
    covered,tank_in,tank_out,baffle_lo,baffle_hi,baffle,outer,duct,stack)

depth,thick,pitch,conductivity=.05,.005,.10,20.
def solve(height=1., diameter=1.30, n=0, hole_d=.20, ring=2.50, cd=.61,
          fins=False, fin_k=1.25, coverage=1., exponent=1., ambient=298.15, low=810., high=890.,
          eps=.6, hscale=1., turn=1., free=.90, other=1., upper_draft=1.,
          tank_link=1., start=6., shared=.25, bore_limit=True):
    opening=diameter/2
    holes=n*pi*(hole_d/2)**2
    divider=pi*(4.16**2-opening**2)-holes
    approach,discharge=[2*pi*opening*gap*height for gap in (.220,.168)]
    throat=min(discharge,pi*opening**2) if bore_limit else discharge
    # dp = m² B/(2 rho). Partition a small amount of the allowance
    # into shared paths outside the hole ring. Remainder is in parallel.
    total=turn*(.5/(free*approach)**2+2/(free*throat)**2)
    common=total*shared*(opening/ring)**2
    centre_area=1/sqrt(total-common)
    equiv=centre_area+cd*holes
    bypass=cd*holes/equiv
    assert 0<opening<ring<r and divider>0 and holes<floor-pi*opening**2
    assert abs(total-(common+1/centre_area**2))<1.e-10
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
        hf = hscale*12*(m/6)**.8 / height**exponent
        # Fixed-property radial passage approximation. Holes reduce the
        # inner radial flow while outer sections still carry the full stream.
        inner_ratio=(1-bypass)**.8
        hd=hf*(1-(1-inner_ratio)*(ring**2-opening**2)/(4.16**2-opening**2))
        hv=hf*(1-(1-inner_ratio)*ring**2/r**2)
        # Adiabatic-tip straight fins. No added radiation area.
        u = depth*sqrt(2*h/(conductivity*thick))
        efficiency=tanh(u)/u
        gain=(2*depth*efficiency-thick)/pitch*coverage if fins else 0.
        fin_area=gain*(side-covered+head)
        # Physical blockage and a separate sensitivity to vertical passage drag.
        lower_area=7.-(side-covered)/4.71*thick*depth/pitch*fins*coverage
        upper_area=outlet-head/1.67*thick*depth/pitch*fins*coverage
        drag=fin_k if fins else 1.
        # Each source goes into just one sink. Thermal nodes have no net storage.
        vi = rad(low,inner,side-covered)+rad(high,inner,head)
        vt = rad(low,tank,covered)
        cross = tank_link*rad(tank,back,tank_in)
        ti = rad(back,inner,tank_out)
        io = rad(inner,shield,baffle)
        vp = rad(low,plate,floor-pi*opening**2-holes)
        ou,od = h*outer*(shield-up), h*outer*(shield-dn)
        idn,il,ih = h*baffle*(inner-dn), h*baffle_lo*(inner-lo), h*baffle_hi*(inner-hi)
        ta = h*tank_in*(tank-lo)
        tb = h*tank_out*(back-lo)
        pin,pout = hd*divider*(plate-inside),hd*divider*(plate-outside)
        bottom = hv*floor*(low-outside)
        barrel,top = h*(side+gain*(side-covered))*(low-lo),h*head*(1+gain)*(high-hi)
        surfaces = [vt-cross-ta, cross-ti-tb, vi+ti-io-idn-il-ih, io-ou-od, vp-pin-pout]
        pickup = [ou,od+idn,pin,pout+bottom,barrel+ta+tb+il,top+ih]
        air = [q-m*cp*(v-u) for q,u,v in zip(pickup,temps,temps[1:])]
        # Column heights add to 34.50 m including 29.67 m above exhaust branch.
        columns = [(5.45,up),(-6.54-.278*(height-1),dn),(.206+.194*(height-1),t3),(4.794+.084*(height-1),lo),(.92,hi),
                   (12.77,t6),(16.90,t6)]
        heads = [g*dz*(rho(ambient)-rho(t)) for dz,t in columns]
        heads[-1] *= upper_draft
        # Trial lumped losses. Each K uses its own local reference area and density.
        paths = [
            ('Fresh header and duct',duct,ambient,3.*other),
            ('Outer rise and reversal',inlet,up,2.*other),
            ('Downflow to floor',down,dn,2.*other),
            ('Parallel floor paths',equiv,t3,1.),
            ('Shared radial segments',1.,t3,common),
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
                    rad=radiated/1e6,pickup=pickup,gap_speed=m*(1-bypass)/(rho(t3)*free*discharge),
                    bypass=bypass,central=m*(1-bypass),efficiency=efficiency,fin_area=fin_area,hd=hd,hv=hv,
                    share=sum(losses[3:5])/sum(losses),tank=tank,back=back,inner=inner,shield=shield,
                    plate=plate,closure=abs(heat-direct-radiated),mismatch=abs(residual))
    sol = least_squares(balance,[start,330,390,415,450,510,535,700,690,620,530,655],
                        bounds=([.1]+[250]*11,[60]+[1200]*11),x_scale='jac',
                        ftol=1e-12,xtol=1e-12,gtol=1e-12)
    assert sol.success
    return balance(sol.x,True)

tall=dict(height=2)
wider=dict(height=2,diameter=2.)
cases=[
    ('Original 1.30 m opening, no fins',{}),
    ('1.30 m opening, double gaps',tall),
    ('2.00 m opening, original gaps',dict(diameter=2.)),
    ('1.60 m opening, double gaps',dict(tall,diameter=1.60)),
    ('2.00 m opening, double gaps',wider),
    ('2.60 m opening, double gaps',dict(tall,diameter=2.60)),
    ('Original + holes',dict(n=12)),
    ('Original + fins',dict(fins=True)),
    ('2.00 m, double gaps + holes',dict(wider,n=12)),
    ('2.00 m, double gaps + fins',dict(wider,fins=True)),
    ('2.00 m, double gaps + both',dict(wider,n=12,fins=True)),
    ('2.00 m, 1.5 times original gaps',dict(height=1.5,diameter=2.)),
    ('2.00 m, double gaps + half fin coverage',dict(wider,fins=True,coverage=.5)),
    ('2.60 m, double gaps + fins',dict(height=2.,diameter=2.60,fins=True)),
    ('2.00 m, 1.5 times gaps + fins',dict(height=1.5,diameter=2.,fins=True)),
    ('2.60 m, original gaps + fins',dict(diameter=2.60,fins=True))]

def publish():
    """Rebuild browser report and the numeric inputs for a separate Hurmet check."""
    import json
    out=Path(__file__).resolve().parent/'outputs'/'vessel-air-options'
    out.mkdir(exist_ok=True,parents=True)
    rows=[]
    for label,params in cases:
        a=solve(**params)
        alt=solve(start=16.,**params)
        assert all(abs(alt[key]-a[key])<1e-6 for key in ['heat','m','central'])
        assert abs(a['central']+a['bypass']*a['m']-a['m'])<1.e-9
        rows.append(a)
    base,wide,perf,fin=map(rows.__getitem__,[0,4,8,9])
    # Check the geometry shared by the two solvers before adding the fin banks.
    previous=ref.solve(bank=ref.single_pitch)
    current=ref.solve()
    for bank,target in [(ref.single_pitch,previous),(ref.double_fins,current)]:
        repeat=ref.solve(bank=bank,start=16.)
        assert abs(repeat['heat']-target['heat'])<1e-6 and abs(repeat['m']-target['m'])<1e-6
    old=ref.solve(bank=ref.bare)
    for key in ['heat','m','exit','draft','rad','direct']:
        assert abs(rows[11][key]-old[key])<1.e-7
    assert perf['central']<wide['central'] and perf['m']>wide['m']
    assert 0<fin['efficiency']<1
    assert abs(solve(n=0,ring=1.8)['m']-base['m'])<1.e-7
    def table(headings,body):
        return '\n'.join('| '+' | '.join(row)+' |' for row in [headings,['---']+['---:']*(len(headings)-1),*body])
    data=table(['Geometry','Total (kg/s)','Via center (kg/s)','Exhaust (°C)','Heat (MW)'],
        [[cases[i][0],f"{rows[i]['m']:.2f}",f"{rows[i]['central']:.2f}",f"{rows[i]['exit']:.0f}",
         f"{rows[i]['heat']:.3f}"] for i in [0,6,7,1,3,2,11,4,5,8,12,9,10,13,14,15]])
    installed=table(['Fin layout at 330/252 mm gaps','Air (kg/s)','Exhaust (°C)','Heat (MW)'],
        [[name,f"{row['m']:.2f}",f"{row['exit']:.0f}",f"{row['heat']:.3f}"]
         for name,row in [('No fins',old),('100 mm pitch',previous),('Current 50 mm pitch',current)]])
    grid=[]
    for diam in (1.3,1.6,2.,2.6):
        rr=[solve(height=h,diameter=diam) for h in (1.,1.5,2.)]
        grid.append([f'{diam:.2f} m']+[f"{a['m']:.1f} / {a['heat']:.2f}" for a in rr])
    sweep=table(['Opening diameter','Original gaps','1.5 × gaps','2 × gaps'],grid)
    srows=[]
    for label,change in [('Reference assumptions',{}),('Floor coefficient varies with mass flow alone',dict(exponent=0)),
                         ('Floor film varies with air speed to power 0.8',dict(exponent=.8)),
                         ('Half floor loss coefficients',dict(turn=.5)),('Double floor loss coefficients',dict(turn=2)),
                         ('Double losses elsewhere',dict(other=2)),('Emissivity 0.20',dict(eps=.2)),
                         ('Half all air film coefficients',dict(hscale=.5)),('Half draft above stack junction',dict(upper_draft=.5)),
                         ('Double vertical loss coefficients with fins',dict(fin_k=2))]:
        vals=[solve(**cases[i][1],**change)['heat'] for i in (0,4,8,9)]
        srows.append([label]+[f'{v:.2f}' for v in vals])
    sensitivity=table(['Assumption varied','Original','Enlarged','With holes','With fins'],srows)
    text=f"""# Vessel cooling with taller passages, openings and fins

## Current model

The [natural draft worksheet](vessel-air-check.md) uses the [merged geometry](https://github.com/FastSaltSystem/fastSaltModels/tree/2b7c8f03d177515263358a493ce8c8c711c54a6a) with a 2.00 m opening, 330 and 252 mm passages and no extra holes. Both fin layouts include the passages behind the tanks and use actual lengths after cutouts. The fin projection is 50 mm and thickness is 5 mm.

{installed}

The closer spacing adds **{(current['heat']-previous['heat'])*1000:.0f} kW** at the assumed fin surface coefficient. The [main report](vessel-air-check.md) also tests weaker heat transfer between the fins.

## Earlier geometry study

**The 2.00 m opening and doubled gaps increase calculated airflow by {wide['m']/base['m']-1:.0%} and heat removal by {wide['heat']/base['heat']-1:.0%}.** This is a comparison at the same prescribed vessel wall temperatures. The reference for this earlier study has the original 1.30 m opening, 220 and 168 mm gaps and no fins. The cases below use idealized fins only on exposed walls. None represents the current fin layout.

### Where the restriction moves with doubled gaps

The inward passage grows from 220 to 440 mm and the outward passage from 168 to 336 mm. The divider stays 12 mm thick. The floor would have to move down 388 mm if the vessel stayed in place. The resulting support depth would be 788 mm, up from 400 mm. Support and foundation clearances have not been checked.

At a 2.00 m opening, with both gaps doubled, the following estimates apply.

- Inlet volume flow increases from {base['flow']:.2f} to {wide['flow']:.2f} m³/s. Air speed at the start of the outward passage falls from {base['gap_speed']:.1f} to {wide['gap_speed']:.1f} m/s.
- The floor pressure loss falls from {sum(base['losses'][3:5]):.0f} to {sum(wide['losses'][3:5]):.0f} Pa. The fresh and exhaust ducts with their connections now consume {wide['losses'][0]+wide['losses'][7]:.0f} Pa together. The cooler exhaust reduces available draft from {base['draft']:.0f} to {wide['draft']:.0f} Pa.
- Heat carried away equals mass flow × specific heat × air temperature rise. The air warms by {wide['exit']-25:.0f} K instead of {base['exit']-25:.0f} K. This limits the benefit of higher flow.

### Earlier variants

All cases use 25 °C air, lower and upper exterior wall proxies of 537 °C and 617 °C, emissivity 0.60, empty maintenance tanks and no other flow entering the stack. Extra digits show small differences between calculations. They do not indicate measurement accuracy.

{data}

**Extra holes.** Twelve 200 mm holes on a 2.50 m radius add {12*pi*.1**2:.3f} m². With enlarged passages about {perf['bypass']:.0%} of the total air bypasses the center. Estimated heat pickup increases by only {(perf['heat']-wide['heat'])*1000:.0f} kW while center flow drops by {1-perf['central']/wide['central']:.0%}. Local floor temperatures and jet impingement are unresolved. This small gain could disappear with different mixing or support losses.

**Vertical fins.** The trial fins project 50 mm, are 5 mm thick and repeat every 100 mm across the exposed lower and upper shells. The covered parts behind the tanks are excluded. At 20 W/(m·K) assumed metal conductivity, the estimated fin efficiency is {fin['efficiency']:.0%}, adding {fin['fin_area']:.0f} m² of effective convective area. The full case assumes uninterrupted contact over {side-covered+head:.0f} m² of shell. Half coverage allows for penetrations and attachments. The model holds projected radiation exchange fixed and increases the two vertical loss coefficients by 25%. Actual fin interaction with radiation, mounting and local flow is unknown.

## Diminishing returns

Each entry gives **airflow in kg/s / heat in MW** with no extra holes or fins.

{sweep}

For the 2.00 m opening increasing the gaps from 1.5 to 2 times their original heights adds only {1000*(wide['heat']-rows[11]['heat']):.0f} kW in this model. The alternative floor heat-transfer assumptions below change the result by much more. This comparison cannot resolve an optimum gap height.

## Sensitivity of heat removal in MW

The three right columns all have doubled gaps and a 2.00 m opening. The last two add holes or fins separately.

{sensitivity}

## Calculation basis

The model carries over the baseline five metal temperatures, six air segments, signed buoyancy balance, insulated stack and 10% blockage allowance. Geometry comes from [fastSaltModels 5e6ab28](https://github.com/FastSaltSystem/fastSaltModels/tree/5e6ab28639d8740bd979eb0e944abf8ccc2e8d42). The baseline uses constant heat capacity of 1.02 kJ/(kg·K). These are steady hot-wall estimates. They cannot establish transient decay heat removal, local wall temperatures or safety margins.

- **Floor heat transfer.** The original 12 W/(m²·K) floor coefficient at 6 kg/s scales with mass flow to the power 0.8. At fixed radius the flow area and hydraulic diameter both scale with gap height. Thus Reynolds number approximately cancels the height dependence at fixed flow. For the comparison we divide the coefficient by the height ratio. This follows the dimensional form of [ASHRAE's internal-flow correlations](https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch04/f25_ch04_si.aspx), extrapolated to radial passages. The central turn is not a developed straight duct.
- **Pressure and flow split.** The original inward and turn loss coefficients are 0.5 and 2.0. The latter uses the smaller of the hole area and outward rim area. For the perforated cases the parallel conductances add, with 0.61 times the open hole area as an assumed bypass conductance. The assumed shared fraction of original floor resistance is 0.25 × (opening radius / hole-ring radius)². The floor film inside the hole ring uses center flow only, weighted by area. Radiation and divider area decrease at the holes. A single mixed temperature represents each radial pass, without predicting individual jets. [Orifice contraction](https://www.usbr.gov/tsc/techreferences/mands/wmm/chap02_08.html) depends on the approach geometry.
- **Fins.** The straight-fin approximation uses η = tanh(u)/u with u = depth × √(2h/(conductivity × thickness)). The model subtracts fin footprints and solid blockage. The [Argonne RVACS study](https://www.osti.gov/biblio/5478071) examines these same types of design changes in a different reactor. Its results are not used as WISTR performance data.

## Reproduction

The [comparison solver](vessel_air_options.py) imports the [baseline calculation](vessel_air.py). Run `python3 vessel_air_options.py` with Python {platform.python_version()} and SciPy {scipy.__version__}. The {len(rows)} comparison cases matched from two starting flows. Energy residuals are under 0.1 W and pressure residuals under 0.001 Pa. The two solvers agree on the unfinned case with the current opening and floor gaps. Numerical checks do not validate the estimated losses or heat-transfer coefficients.

The [Hurmet worksheet](Vessel%20air%20options%20-%20Hurmet.md) checks the air heat balance from imported flows and temperatures. Run `node check_vessel_air_options.cjs` with the project Hurmet and Temml bundles and Pandoc for the saved sheet and browser report.
"""
    (out.parent.parent/'vessel-air-options.md').write_text(text)
    lines=['# Vessel air cooling options','¢` format = "h3" `',
           'The comparison solver supplies the air mass flows and outlet temperatures. Hurmet checks the energy balance. The current geometry comes from vessel_air.py at model revision 2b7c8f0. Run vessel_air_options.py again after changing the source inputs.',
           '¢` AmbientAir = 298.15 K `','¢` AirHeat = 1.02 kJ/kg/K `']
    checks={}
    lines.append('## Current geometry and previous fin count')
    lines.append('Both use the 2.00 m opening, 330 and 252 mm gaps and 5 mm thick fins projecting 50 mm. The fins also run behind the maintenance tanks. The current nominal pitch is 50 mm. The previous pitch was 100 mm.')
    for key,row in [('Current',current),('Previous',previous)]:
        lines.extend([f"¢` Mass{key} = {row['m']:.14g} kg/s `",
                      f"¢` Exit{key} = {row['temps'][-1]:.14g} K `",
                      f"¢%%` Heat{key} = Mass{key} * AirHeat * (Exit{key} - AmbientAir) = %% MW `"])
        checks['Heat'+key]=row['heat']
    lines.append('¢%%` GainDoubleFins = HeatCurrent - HeatPrevious = %% kW `')
    checks['GainDoubleFins']=1000*(current['heat']-previous['heat'])
    lines.append('## Earlier geometry study')
    lines.append('The following historical alternatives use the original 220 and 168 mm gaps as their starting point. Their idealized fins cover exposed surfaces only. The 1.5 times gap case without fins has the current floor dimensions.')
    for i,key in [(0,'Base'),(1,'Tall'),(2,'Larger'),(11,'Intermediate'),(4,'Wide'),(5,'Double'),(8,'Holes'),(9,'Fins'),(10,'Both')]:
        row=rows[i]
        lines.extend(['### '+cases[i][0],f"¢` Mass{key} = {row['m']:.14g} kg/s `",
                      f"¢` Exit{key} = {row['temps'][-1]:.14g} K `",
                      f"¢%%` Heat{key} = Mass{key} * AirHeat * (Exit{key} - AmbientAir) = %% MW `"])
        checks['Heat'+key]=row['heat']
    for key in ('Holes','Fins'):
        lines.append(f"¢%%` Added{key} = Heat{key} - HeatWide = %% kW `")
        checks['Added'+key]=1000*(checks['Heat'+key]-checks['HeatWide'])
    lines.insert(-2,'## Gains relative to the 2.00 m opening with doubled gaps')
    lines.append('The original gaps are 220 and 168 mm. The hole case adds twelve 200 mm holes. The earlier study fins project 50 mm at 100 mm pitch and are 5 mm thick. See vessel-air-options.md for assumptions and sensitivity.')
    (out/'audit-input.md').write_text('---------------\ndecimalFormat: 1,000,000.\nfontSize: 12\npageSize: letter\ndateFormat: yyyy-mm-dd\n---------------\n\n'+'\n\n'.join(lines)+'\n')
    (out/'checks.json').write_text(json.dumps(checks,indent=2)+'\n')
    print(len(rows),'geometry checks and baseline comparison passed')

if __name__=='__main__':
    publish()
