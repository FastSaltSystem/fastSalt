from thermal import *
import csv
prior=json.load(open(root/'previous.json'))
hall=json.load(open(root/'gallery.json'))
n=GEN.bundle.rows
ns,nw,na,L=counts(n)
target=float(GEN.bundle.active_leg_m)
v=evaluate(n)
old=evaluate(364)
maxmass=3700.
def circle(d):return pi*d*d/4
def write(file,head,values):
 with (root/file).open('w',newline='') as f:
  a=csv.writer(f);a.writerow(head.split('|'));a.writerows(values)
def sheet(m,bore):return m/circle(bore)
vol=ms/density(CIRC.hot);high=maxmass/density(CIRC.hot)
Vc=ms/density(v['Ts'])
def atfixed(leg=7.,**kw):
 x=brentq(lambda y:evaluate(load=y,**kw)['leg']-leg,.4,1.02)
 a=evaluate(load=x,**kw)
 return [x*Duty/1e6,a['out'],a['cold']]
# Axial speeds immediately either side of centered connections for a uniform feed.
# Take 890 K for the bounding high-share velocity in every salt section.
oval=min(min(z[3] for z in a) for a in data['salt'].values())*1e-6
rhoh=density(CIRC.hot)
salt=[
 ('Formed tube',ns,sa,vol),
 ('Lower oval',ns,oval,vol),
 ('Round tube end',ns,A,vol),
 ('Top crossover',25,circle(.200),Vc),
 ('Upper chamber half bay',50,circle(GEN.salt.upper_m)/2,Vc),
 ('Lower connection',10,circle(GEN.header.drop_m),vol),
 ('Lower chamber half bay',20,circle(GEN.salt.lower_m)/2,vol),
 ('Plant branch',1,circle(CIRC.branch),vol)]
flows=[(name,k,a*1e6,q/(k*a),high/(k*a)) for name,k,a,q in salt]
sizes=GEN.header.bores
stepped=[(x,1-i*.2,vol*(1-i*.2)/circle(x),high*(1-i*.2)/circle(x)) for i,x in enumerate(sizes)]
# Physical lengths from exported paths, adding straight length only.
def integrate(a):
 a=np.array(a)
 dl=np.hypot(*np.diff(a[:,:2],axis=0).T)*.001
 return np.r_[sum(dl),dl@(.5*(a[1:,2:4]+a[:-1,2:4]))*1e-6]
sl,steel,fluid=np.mean([integrate(x) for x in data['salt'].values()],axis=0)
wl= np.mean([integrate(x)[0] for x in data['water']])
al=integrate(data['air'])[0]
def inventory(height):
 extra=height-GEN.reference.profile_leg_m
 ls=2*ns*(sl+extra);lw=nw*(wl+2*extra); la=na*(al+extra)
 tubes=2*ns*(fluid+extra*sa+2*GEN.salt.sheet_mm/1000*A)
 chambers=L*pi*((GEN.salt.upper_m/2)**2+(GEN.salt.lower_m/2)**2)
 bridges=25*circle(.2)*(.144+pi*.165+.2098)
 return ls,lw,la,tubes,chambers,bridges,tubes+chambers+bridges
# Estimate hot and cold ends separately using actual oval and round areas.
# Ignore bends in the Darcy integration. K values below cover both ends combined.
def resist(q,rho,T,area,dh,length=0,k=0):
 G=q/area;Re=G*dh/mu(T)
 return (k+length*(.79*np.log(Re)-1.64)**-2/dh)*G**2/(2*rho)*.001
def ends(flow,t):
 a,b=(v/2000 for v in GEN.tube.oval_inner_mm)
 oval_d=4*oval/(pi*(3*(a+b)-np.sqrt((3*a+b)*(a+3*b))))
 out=[]
 for path in data['salt'].values():
  x=np.array(path)
  dl=np.hypot(*np.diff(x[:,:2],axis=0).T)*.001
  u=.5*(x[1:,3]+x[:-1,3])*1e-6
  dh=np.interp(u,[oval,.000313263,sa],[oval_d,D,4*sa/sp])
  assert (dl>6.9).sum()==1
  out.append(sum(resist(flow,density(t),t,u,dh,dl)*(dl<6.9)))
 return np.array(out)
t=v['Ts']; cold=v['cold']
fr=ends(ms/ns,CIRC.hot)+ends(ms/ns,cold)
# Upper and lower headers redistribute, so each end has equal assumed tube flow.
dev=geom['crossover_study']
crossLen=.144+pi*.165+.2098
def bridge(count,bore,k):
 return resist(ms/count,density(t),t,circle(bore),bore,crossLen,k)
kends=sum(resist(ms/ns,density(temp),temp,A,D,k=1.5)+resist(ms/ns,density(temp),temp,oval,.016,k=1) for temp in [CIRC.hot,cold])
formed=v['dp']*target/v['leg']
fixed=formed+fr.mean()+bridge(25,.2,0)
losses=[fixed+f*(kends+bridge(25,.2,3)-bridge(25,.2,0)) for f in [.5,1,2]]
orig=ms/density(old['Ts'])/(12*circle(.146))
choice=[(k,bore*1000,Vc/(k*circle(bore)),high/(k*circle(bore))) for k,bore in [(12,.146),(12,.29),(20,.225),(25,.2)]]
water=[(name,mw/w(temp,R)/circle(GEN.secondary.bore_mm/1000),mw/w(temp,R)/(nw*A),mw/w(temp,R)/(2*circle(d))) for name,temp,d in [('Water',tin,.195),('Steam',tout,.22)]]
crit=brentq(lambda x:evaluate(n,hc=x)['leg']-target,1500,10000)
cases=[('Reference',{}),('Reduced conductance',dict(hc=2000)),('Narrow contact',dict(angle=25)),('Wide contact',dict(angle=45)),('Upflow deterioration correlation',dict(case='deteriorated')),('20% lower water film coefficient',dict(film=.8)),('Lower film and conductance',dict(hc=2000,film=.8))]
results=[(name,kw.get('angle',arc),kw.get('hc',GEN.thermal.contact_W_m2K),evaluate(364,**kw)['leg'],evaluate(n,**kw)['leg']) for name,kw in cases]
options=[(r,counts(r)[3],counts(r)[1],evaluate(r)['leg'],evaluate(r,hc=2000)['leg'],evaluate(r)['flux']) for r in [364,400,440,480,632]]
out=atfixed()
if __name__=='__main__':
 write('profiles.csv','distance_from_water_inlet_m|water_K|salt_K|transferred_MW',zip(v['X'],v['T'],v['S'],v['Q']))
 write('options.csv','rows|length_m|water_U|leg_m|leg_hc2000_m|mass_flux_kg_m2_s',options)
 write('sensitivity.csv','scenario|arc_deg|conductance_W_m2K|leg364_m|leg400_m',results)
 write('velocity.csv','section|paths|individual_area_mm2|nominal_m_s|high_m_s',flows)
 print(out,crit,inventory(10),inventory(12),water,choice,flows,stepped)
 print(formed,fr.mean(),fr.min(),fr.max(),kends,bridge(25,.2,3),losses)
 print(v['leg'],v['UA'],v['Ts'],v['Tw'],v['heel'],v['width'],v['parts'])

# Header length follows the prior stepped study. Change diameter just after
# every even drop, then include a 300 mm land and a 400 mm conical transition.
pitch=L/10
header_volume=2*sum(circle(d)*pitch*m for d,m in zip(sizes,[1.5,2,2,2,2.5]))
header_volume+=2*sum(.30*(circle(d)-circle(e))+.40*(pi*(d*d+d*e+e*e)/12-circle(e)) for d,e in zip(sizes,sizes[1:]))
# Approximate wetted length from outside of side chamber to header surface.
drop_volume=4*circle(GEN.header.drop_m)*sum((2.110-.248-.310-d/2)+.31*pi/2-.029 for d in sizes)
