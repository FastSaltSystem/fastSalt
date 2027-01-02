"""Screening calculation for simultaneous loss of torque. Run from fastSalt with Python, numpy and scipy."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'design/engineering'))
from fast_salt_engineering.circulation import load as load_circulation, hub, tip
from fast_salt_engineering import steam_generator
CIRC = load_circulation()
GEN = steam_generator.load()

import csv
import json
from math import pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
if not __debug__:
    raise SystemExit('Assertions must be enabled')
root=Path(__file__).resolve().parents[4]
sg=Path(__file__).resolve().parent.parent
r=json.loads((sg/'modular-pump/routes.json').read_text())
p=json.loads((root/'heat-transport/coolant-circuit/calculations/coolant-pressure-tee-reference.json').read_text())
if p['circulation_inputs_sha256'] != CIRC.fingerprint():
    raise ValueError('Review and refresh the pressure results before running coastdown')
nom=p['cases']['Nominal']
assert p['revision']=='D-091' and set(nom['circuits'])==set('ABC')
circuits={k:nom['circuits'][k] for k in 'ABC'}
w=CIRC.speed_rpm*2*pi/60
rho=p['cold_density_kg_m3']
Q=p['flow_m3_s']
dp=np.mean([o['rise_kPa'] for o in circuits.values()])*1000
P=dp*Q/p['pump_efficiency']
eta=p['pump_efficiency']
assert abs(P-997666)<1
# Source: fastSaltModels c2833be scripts/build_salt_pump.py. Dimensions in m.
# Exact solids of revolution by horizontal section. Neglect bevels, blade root overlap and rolling elements.
steel=7850.
def annulus(a,b,dz):
    return steel*pi*dz*np.array([b*b-a*a,(b**4-a**4)/2])
def turn(path):
    # Three-point Gauss quadrature integrates r^4 exactly on each segment.
    x,g=np.polynomial.legendre.leggauss(3)
    return sum(annulus(0,ri+(ro-ri)*(1+t)/2,(zo-zi)*weight/2)
           for (ri,zi),(ro,zo) in zip(path,path[1:]+path[:1]) for t,weight in zip(x,g))
h=turn([(.0001,-.37),(.08,-.352),(.136,-.285)]+[hub(t) for t in np.linspace(0,1,33)]+
       [(.395,.13),(CIRC.shaft_ro,.13),(CIRC.shaft_ro,-.2),(.0001,-.2)])
def blade(div=32):
    # Integrate thickness times meridional area with polar weight r^2, all five blades
    t,u=np.meshgrid((np.arange(div)+.5)/div,(np.arange(div)+.5)/div)
    ri,zi=hub(t); ri-=.004
    ro,zo=tip(t)
    radius=ri+(ro-ri)*u
    rt=(.04+.388*t)*(1-u)+.1985*1.65*t**.65*u
    zt=.318*(1-u)+.128*u
    dA=np.abs(rt*(zo-zi)-zt*(ro-ri))
    m=5*steel*2*(.006+.017*np.sin(pi*t)**.6)*dA
    return np.array([m.mean(),(m*radius**2).mean()])
bl=blade(256)
assert np.allclose(bl,blade(128),rtol=.001)
shaft=annulus(CIRC.shaft_ri,CIRC.shaft_ro,2.125)+annulus(.0001,CIRC.shaft_ri,.028)+annulus(CIRC.shaft_ro,.182,.011)
collars=2*annulus(CIRC.shaft_ro,.164,.168)+annulus(CIRC.shaft_ro,.244,.058)
coupling=annulus(CIRC.shaft_ro,.218,.123)+annulus(CIRC.shaft_ro,.191,.042)+annulus(.001,CIRC.shaft_ro,.13)+annulus(CIRC.shaft_ri,CIRC.shaft_ro,.045)
dry=h+bl+shaft+collars+coupling
print("mass (kg), polar J (kg m²)",dict(hub=h,blades=bl,shaft=shaft,collars=collars,coupling=coupling,dry=dry))
# Annular salt inside runner passages. Full entrainment at shaft speed gives a scale, not a prediction.
path=[tip(t) for t in np.linspace(0,1,129)]+[hub(t) for t in np.linspace(1,0,129)]
wet=(turn(path)-bl)*rho/steel
print("runner salt if solid rotation",wet)
# Loop inertia expressed as sum L/A times the squared fraction of the circuit's mass flow.
def A(d):return pi*d*d/4
def group(n,d,L):return L/(2*n*A(d)) # n paths per generator
data=json.loads((root/'heat-transport/steam-generator/calculations/counterflow/straight-support-stability/inputs.json').read_text())['salt']
def tube(path):
    x=np.array(path)
    length=.001*np.hypot(*np.diff(x[:,:2],axis=0).T)
    area=.5e-6*(x[1:,3]+x[:-1,3])
    assert (length>6.9).sum()==1
    return np.sum(length/area)+GEN.bundle.extension_m/formed_area+2*GEN.salt.sheet_mm/1000/A(GEN.tube.id_mm/1000)
formed_area=steam_generator.formed_section(GEN.tube)[0]
tubes=np.mean([tube(x) for x in data.values()])/GEN.bundle.parallel
def header():
    total=0.
    for f,d,L,b in steam_generator.header_segments(GEN):
        if b is not None:
            total+=f*f*(GEN.header.land_m/A(b)+GEN.header.reducer_m/(pi*b*d/4))
        total+=f*f*L/A(d)
    return total # two headers per unit, two units in parallel
def loop(k):
    def route(name):return r[k+name]
    mains=sum(route(x)['length'] for x in (' hot supply',' cold',' suction'))/A(CIRC.main)
    ties=0.
    for side,datum in [('hot',route(' hot supply')['ends'][1][1]),('cold',route(' suction')['ends'][0][1])]:
        branch=[route(j+' '+side+' tie')['ends'][1][1] for j in '12']
        ties+=sum(route(j+' '+side+' tie')['length']*.25/A(CIRC.branch) for j in '12')
        span=sorted([datum]+branch)
        for a,b in zip(span,span[1:]):
            f=sum(min(x,datum)<(a+b)/2<max(x,datum) for x in branch)/2
            mains+=f*f*(b-a)/A(CIRC.main)
    return dict(mains=mains,ties=ties,nozzles=p['nozzle_length_m']/A(1.33),core=3*3.95/(24576*A(.014)),tubes=tubes,
                headers=header(),drops=2*group(GEN.bundle.modules,GEN.header.drop_m,GEN.reference.drop_m),
                crossover=group(GEN.crossover.count,GEN.crossover.bore_m,GEN.reference.cross_m),
                chambers=sum(2*group(2*n,d,GEN.bundle.active_m/(6*n))*2 for d,n in [(GEN.salt.lower_m,GEN.bundle.modules),(GEN.salt.upper_m,GEN.crossover.count)]))
L={k:sum(loop(k).values()) for k in circuits}
inertance=rho*np.mean(list(L.values()))
tf=inertance*Q/dp
print("L/A",loop('A'),L,"tf",tf,"kinetic energy of salt (MJ)",inertance*Q**2/2e6)
# Simultaneous trip. Use return density for inertance with a single flow coordinate per loop.
# Fit energy-consistent dimensionless speed n and flow q. For n,q >= 0
# torque*n - eta*head*q = (.10-b)*n^3 + b*n + .10*q^3, nonnegative.
# c sets the unknown off-design torque and head slope. No drive torque after trip.
# Frozen buoyancy and resistance coefficients. Equal nominal flow in A,B,C.
B=p['buoyancy_kPa']*1.e3
core=nom['core_kPa']*1.e3
rises=np.array([x['rise_kPa']*1e3 for x in circuits.values()])
times=np.array([L[k] for k in circuits])*rho*Q
shared=loop('A')['core']*rho*Q
M=np.diag(times-shared)+np.ones((3,3))*shared/3
b=31.25*w/(rises*Q/eta)
out=sg/'outputs'/'pump-coastdown'
out.mkdir(parents=True,exist_ok=True)
summary=[]
def run(J,c=.9,bias=B,scale=1,exp=2.,step=.05,label='',*,rises=rises,M=M,b=b):
    assert eta==.8

    def rhs(t,y):
        n=y[:3]; q=y[3:]
        torque=(.10-b)*n*n+((.9+c)*n-c*q)*q+b
        head=(((.9+c)*n-c*q)*n-.10*q*q)/eta
        change=rises*head+bias-(rises+bias-core)*q**exp-core*q.mean()**exp
        return np.r_[-torque*rises*Q/eta/(J*w*w),np.linalg.solve(M*scale,change)]
    assert np.max(np.abs(rhs(0,np.ones(6))[3:]))<1e-10
    sol=solve_ivp(rhs,(0,15),np.ones(6),dense_output=True,rtol=1e-9,atol=1e-11,max_step=step)
    assert sol.success and sol.y.min()>0
    def values(t):
        y=sol.sol(t)
        return np.r_[np.mean(y[:3]),np.mean(y[3:]),y[:3],y[3:]]
    def when(i,x):
        return brentq(lambda t:values(t)[i]-x,0,15) if values(15)[i]<x else np.nan
    half=when(1,.5)
    head=lambda t: np.mean((((.9+c)*sol.sol(t)[:3]-c*sol.sol(t)[3:])*sol.sol(t)[:3]-.10*sol.sol(t)[3:]**2)/eta)
    a=[label,J,c,bias,scale,exp,when(0,.5),half,when(1,.25),when(1,.2),*[when(i,.5) for i in [5,6,7]]]
    summary.append(a)
    print(label, np.round(a[6:],3),'mean head at 1s,2s,5s',*[round(head(t),3) for t in [1,2,5]])
    return values

# KONCAR catalog 6AJV6 / 6SBV6 at ~495 rpm. All case speeds start at 460 rpm.
# Assumed virtual inertia = 1/2 of the solid-body passage-salt scale.
motor_J=251
salt_share=.5
J0=round((motor_J+dry[1]+salt_share*wet[1])/5)*5
assert J0==335
sims={'reference':run(J0,label='Reference, 1250 kW analog'),
      'light':run(195+dry[1],label='1000 kW analog, no entrainment'),
      'heavy':run(467+dry[1]+wet[1],label='2000 kW analog, full entrainment scale'),
      'lowSlope':run(J0,c=.3,label='Shallower head curve'),
      'highSlope':run(J0,c=1.5,label='Steeper head curve'),
      'exp18':run(J0,exp=1.8,label='Resistance exponent 1.8'),
      'lowInertance':run(J0,scale=.8,label='80% liquid inertance'),
      'highInertance':run(J0,scale=1.2,label='120% liquid inertance'),
      'noLift':run(J0,bias=0,label='Zero buoyancy, renormalized loss')}
f=sims['reference']
refined=run(J0,step=.01,label='Step check')
assert max(abs(f(t)-refined(t)).max() for t in np.linspace(0,15,151))<1e-6
summary.pop()
assert abs(f(.00001)[0]-1+.00001*P/(J0*w*w))<1e-8
assert abs(f(.00001)[1]-1)<1e-8
assert np.allclose(f(0),1)
assert np.all(np.diff(np.array([f(t) for t in np.linspace(0,15,301)]),axis=0)<0)
print('Rated torque kNm, rotational MJ, simple half-time',P/w/1e3,J0*w*w/2e6,J0*w*w/P)
with (out/'sensitivity.csv').open('w') as g:
    a=csv.writer(g)
    a.writerow(['screening_case','rotor_J_kg_m2','curve_c','buoyancy_Pa','loop_inertance_factor','loss_exponent','half_mean_speed_s','half_total_flow_s','quarter_flow_s','fifth_flow_s','half_flow_A_s','half_flow_B_s','half_flow_C_s'])
    for case in summary:
        a.writerow([case[0],*[round(x,5) for x in case[1:]]])
with (out/'coastdown.csv').open('w') as g:
    a=csv.writer(g)
    a.writerow(['time_s','mean_speed_rpm','total_flow_kg_s','mean_speed_fraction','total_flow_fraction','speed_A_rpm','speed_B_rpm','speed_C_rpm','flow_A_kg_s','flow_B_kg_s','flow_C_kg_s'])
    for t in np.arange(301)/20:
        z=f(t)
        row=np.r_[t,z[0]*CIRC.speed_rpm,z[1]*CIRC.total_flow,z[:2],CIRC.speed_rpm*z[2:5],CIRC.flow*z[5:]]
        a.writerow(np.round(row,7))
        if t in (0,.5,1,2,2.5,3,5,7.5,10,15):print(np.round(row[:5],4))

# Guard the rounded D-091 times quoted in the report and study guide.
assert np.allclose(summary[0][6:], [.89970, 2.51373, 7.32944, 10.12808, 2.68968, 2.19856, 2.69527],
                   rtol=0, atol=.000005)
# Render the two calculated quantities on one common percentage scale.
svg=['<svg viewBox="0 0 880 370" role="img" aria-label="Speed reaches half at 0.9 seconds and flow at 2.5 seconds" xmlns="http://www.w3.org/2000/svg" font-size="14" fill="#263f50">']
X=lambda t: 59+t*53
Y=lambda y: 310-280*y
for t in [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]:
    svg.append(f'<text x="{X(t)}" y="334" text-anchor="middle">{t}</text>')
for per in (0,25,50,75,100):
    y=Y(per/100)
    svg.append(f'<path d="M59 {y}H854" stroke="#b6c7d1"/><text x="48" y="{y+5}" text-anchor="end">{per}%</text>')
svg.append('<text x="454" y="362" text-anchor="middle">Time after power loss (s)</text>')
for i,color in enumerate(['#b24712','#00688a']):
    def points(fun):
        return ' '.join(f'{X(t):.2f},{Y(fun(t)[i]):.2f}' for t in np.arange(301)/20)
    for case in ['light','heavy']:
        svg.append(f'<polyline points="{points(sims[case])}" stroke="{color}" opacity=".65" stroke-width="1.4" stroke-dasharray="4 4" fill="none"/>')
    t=summary[0][6+i]
    svg.append(f'<polyline points="{points(f)}" stroke="{color}" stroke-width="3.5" fill="none"/><circle cx="{X(t)}" cy="170" r="5" fill="{color}"/>')
    svg.append(f'<text x="{X(t)+10}" y="164" fill="{color}" font-weight="bold">{t:.1f} s</text>')
svg.append('<text x="432" y="46" font-weight="bold" fill="#00688a">Total salt flow</text><text x="432" y="70" fill="#b24712" font-weight="bold">Mean shaft speed</text><text x="432" y="99">Solid lines show the reference case.</text><text x="432" y="120">Dashed lines show two other inertia assumptions.</text></svg>')
rows=''.join(f'<tr><td>{row[0]}</td>'+''.join(f'<td>{row[i]:.2f}</td>' for i in [1,6,7,8,9])+'</tr>' for row in summary)
(out/'index.html').write_text("""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Coolant pump coastdown | WISTR</title>
<style>body{font:17px/1.54 system-ui;color:#1c3546;max-width:910px;margin:4% auto;padding:0 3%}h1,h2{line-height:1.2;color:#132c3f}h1{font-size:2.15em;margin:.3em 0}h2{font-size:1.3em;margin-top:1.7em}small,a{color:#00688a}table{font-size:.9em;border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{padding:6px;border-bottom:1px solid #ccd8df;text-align:right}th:first-child,td:first-child{text-align:left}th{color:#305771}tbody tr:first-child{background:#e8f4f7}svg{width:100%}div{overflow:auto}code{white-space:normal}summary{cursor:pointer;font-weight:bold}details{margin:1.3em 0}@media print{table,svg{break-inside:avoid}}</style>
<small>WISTR &nbsp; / &nbsp; MODULAR GALLERY &nbsp; / &nbsp; PRELIMINARY TRANSIENT ESTIMATE</small>
<h1>Coolant pump coastdown after a blackout</h1>
<p>With all three drives disconnected at full flow, the shafts reach half speed in <b>0.9 s</b> and the salt reaches half flow in <b>2.51 s</b>. At 1 s, about 75% of the starting flow remains. The moving salt stores about 0.86 MJ per circuit compared with 0.39 MJ in each rotating assembly.</p>
""" + ''.join(svg) + """
<p><a href="coastdown.csv">Time series by circuit (CSV, 0.05 s)</a> &nbsp; · &nbsp; <a href="sensitivity.csv">Case results (CSV)</a> &nbsp; · &nbsp; <a href="../../modular-pump/coastdown.py">Python calculation</a></p>
<h2>Effect of individual assumptions</h2>
<p>Times in seconds to reach the indicated percentage of the initial speed or flow. Each row changes one assumption relative to the first row. These cases do not establish upper or lower safety limits.</p>
<div><table><thead><tr><th>Case</th><th>J (kg·m²)</th><th>Speed 50%</th><th>Flow 50%</th><th>Flow 25%</th><th>Flow 20%</th></tr></thead><tbody>"""+rows+"""</tbody></table></div>
<h2>What to use in a station blackout study</h2>
<p>The early transient assumes an immediate loss of motor torque, free rotation, no added flywheel, no drive braking and all three paths open. The middle circuit has less piping and falls to half flow at 2.20 s, compared with 2.69 and 2.70 s in the two outer circuits.</p>
<p>Use the traces for comparison only. In a model that already solves fluid momentum, prescribing this flow trace alongside a pump coastdown would count the same effect twice. Obtain the installed rotor inertia, trip behavior and head and torque maps through free rotation. Let the thermal model calculate changing buoyancy. The fixed 3.01 kPa initial buoyancy and simplified drag make the later points increasingly uncertain. Neither standstill nor sustained natural circulation is predicted.</p>
<details open><summary>Calculation basis and reproducibility</summary>
<p><a href="../../modular-pump/README.md">Pump studies</a> and <a href="../../../../../heat-transport/coolant-circuit/calculations/coolant-pressure-check.md">D-091</a> give 18,500 kg/s, 460 rpm, mean 214.36 kPa rise and 997.7 kW shaft load per pump. The 2 MW motor envelope is a space reservation. The <a href="https://github.com/FastSaltSystem/fastSaltModels/blob/c2833be/scripts/build_salt_pump.py">rotor geometry</a> gives about 60 kg·m² at an assumed steel density of 7,850 kg/m³. Stationary parts and rolling elements are excluded. Allow half of the estimated 45 kg·m² for salt if the whole runner passage rotated rigidly, plus 251 kg·m² for the motor, rounded to 335 kg·m² total. The <a href="https://d3pcsg2wjq9izr.cloudfront.net/files/53589/download/792899/0-1-2.pdf#page=18">KONČAR 12-pole table</a> gives reference inertias of 195, 251 and 467 kg·m² for 1,000, 1,250 and 2,000 kW machines near 495 rpm. They are examples only. The light and heavy cases combine these with zero and full passage entrainment, respectively.</p>
<p>The model solves three angular momentum balances and three coupled liquid momentum balances. <a href="https://www.sciencedirect.com/science/article/abs/pii/S002954931000631X">Published coastdown work</a> motivates separating the two inertias. The following pump map is an assumption for this estimate. With normalized speed n and flow q, let u = (0.9 + c)n − cq. Normalized torque is (0.1 − b)n² + uq + b, and head is (un − 0.1q²)/0.8. The bearing term b is 31.25 N·m divided by rated torque. The slope parameter c is 0.9, tested at 0.3 and 1.5. A separate speed-only check with torque proportional to n² gives Jω₀²/P₀ = 0.78 s to half speed.</p>
<p>Mean flow sets the shared core loss and acceleration term. Local losses scale as q². Effective liquid inertia uses 1,656 kg/m³ times the sum of length divided by flow area, weighted by squared circuit flow shares. The three effective sums are 79.8, 62.7 and 80.0 m⁻¹. Large plenums and internal pump through-flow are omitted. The zero-buoyancy case rescales resistance to preserve initial equilibrium. The numerical step check compares 0.05 s and 0.01 s maximum steps.</p>
<p>Run <code>python3 -B heat-transport/coolant-pump/calculations/modular-pump/coastdown.py</code> from the fastSalt root with NumPy and SciPy. Based on fastSalt 8a769fc and fastSaltModels 5bd4b5b.</p></details></html>""",encoding='utf8')
