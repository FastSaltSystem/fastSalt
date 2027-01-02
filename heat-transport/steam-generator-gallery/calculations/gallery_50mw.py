"""Size equal parallel supply fans for a specified net heat load in the SG gallery."""
import json
from pathlib import Path
from scipy.optimize import brentq
from gallery_pumped import (coupled, FLOW, COUNT, EXTRA_K, FAN_EFF, DRIVE_EFF,
                            PUMP_EFF, MOTOR_EFF, a, c)

OUT = Path(__file__).resolve().parent / 'outputs/gallery-50mw'
TARGET_MW, FRACTION = 50., .30
OUTLET = 16.92 * .09290304  # m², Twin City Fan catalog 400, size 542 BCS

def target(n=128, **opts):
    def residual(p):
        return coupled(FRACTION, p, n, **opts)['netMW'] - TARGET_MW
    pressure = brentq(residual, 1600., 9500., xtol=.002)
    r = coupled(FRACTION, pressure, n, **opts)
    # The coupled solution uses net plenum assist. Replace its old axial fan
    # outlet and power estimates without changing the required assist.
    v = r['fanVolume']
    vp = .5 * a.rho(r['tin']) * (v / OUTLET)**2
    r['velocityPa'] = vp
    r['totalPa'] = r['addedPa'] + EXTRA_K * vp
    r['staticPa'] = r['totalPa'] - vp
    r['fanShaft'] = v * r['totalPa'] / FAN_EFF / 1000
    r['fanKW'] = COUNT * r['fanShaft'] / DRIVE_EFF
    r['totalKW'] = r['fanKW'] + r['pumpMW'] * 1000
    assert abs(r['netMW'] - TARGET_MW) < 1.e-4
    assert abs(r['airMW'] - r['heat']) < 1.e-6
    for loop in r['loops']:
        for i in range(2):
            losses = (loop['airFriction'][i] + loop['airLocal'][i] + loop['duct']
                      + loop['common'] + loop['flue'])
            assert abs(loop['airDrive'][i] + r['addedPa'] - losses) < .001
    return r

def study():
    OUT.mkdir(parents=True, exist_ok=True)
    data = {}
    for key, opts in [('base', {}), ('warm', dict(air_in=313.15)), ('cool', dict(hot=850.)),
                      ('both', dict(hot=850., air_in=313.15)), ('crown', dict(crown=8.)),
                      ('small', dict(shape=a.same_area)), ('fine', dict(n=512))]:
        r = data[key] = target(**opts)
        print(key, *(round(r[k], 4) for k in ('fanVolume','totalPa','fanShaft','fanKW','totalKW')), flush=True)
    assert abs(data['fine']['totalPa'] - data['base']['totalPa']) < 1.
    (OUT/'results.json').write_text(json.dumps(data, indent=2) + '\n')
    return data

def worksheet(results):
    cells=['''---------------
decimalFormat: 1,000,000.
fontSize: 12
pageSize: letter
dateFormat: yyyy-mm-dd
---------------

# Supply fans for 50 MW of net cooling''','¢` format = "h3" `']
    refs={}
    add=cells.append
    def val(name,v,u=''):
        add(f'¢` {name} = {v:.14g} {u} `')
    def calc(name,expr,u,ref):
        add(f'¢%%` {name} = {expr} = %% {u} `')
        refs[name]=ref
    r=results['base']
    add('The solver varies common plenum pressure until the six generators remove the requested heat plus pump work. These equations check the resulting operating point. Changes to the duty, air passages or inlet conditions require a new flow solution.')
    add('## Heat transferred from the salt')
    val('Target',TARGET_MW,'MW')
    val('Nominal',FLOW,'kg/s')
    val('Fraction',FRACTION)
    calc('Salt','Nominal * Fraction','kg/s',r['salt'])
    val('Hot',r['hot'],'K')
    val('ReturnSalt',r['cold'],'K')
    val('SaltCapacity',c.saltcp((r['hot']+r['cold'])/2)/1000,'kJ/kg/K')
    calc('Gross','Salt * SaltCapacity * (Hot - ReturnSalt)','MW',r['heat'])
    val('PumpEfficiency',PUMP_EFF)
    val('MotorEfficiency',MOTOR_EFF)
    for name,loop in zip(('North','Middle','South'),r['loops']):
        val(name+'Rise',loop['rise']/1000,'kPa')
        val(name+'Density',c.density(loop['cold']),'kg/m3')
        calc(name+'Power',f'Salt / 3 * {name}Rise / {name}Density','kW',1000*loop['hydraulicMW'])
    calc('PumpShaft','(NorthPower + MiddlePower + SouthPower) / PumpEfficiency','kW',1000*r['shaftMW'])
    calc('NetHeat','Gross - PumpShaft','MW',r['netMW'])
    add('## Airflow at the cold inlet')
    val('Inlet',r['tin'],'K')
    val('Exhaust',r['airK'],'K')
    val('AirCapacity',(a.enthalpy(r['airK'])-a.enthalpy(r['tin']))/(r['airK']-r['tin'])/1000,'kJ/kg/K')
    val('AirDensity',a.rho(r['tin']),'kg/m3')
    val('Fans',COUNT)
    calc('Air','(Target + PumpShaft) / (AirCapacity * (Exhaust - Inlet))','kg/s',r['air'])
    calc('FanVolume','Air / (Fans * AirDensity)','m3/s',r['fanVolume'])
    add('## Pressure per fan')
    add('The first air bank in the middle pair illustrates the pressure balance. All banks see the same assist. Local losses include acceleration as the air heats up.')
    l=r['loops'][1]
    for name,pressure in [('CommonLoss',l['common']),('Friction',l['airFriction'][0]),
                          ('LocalLoss',l['airLocal'][0]),('DuctLoss',l['duct']),
                          ('FlueLoss',l['flue']),('Draft',l['airDrive'][0])]:
        val(name,pressure,'Pa')
    calc('Assist','CommonLoss + Friction + LocalLoss + DuctLoss + FlueLoss - Draft','kPa',r['addedPa']/1000)
    val('OutletArea',OUTLET,'m2')
    val('LossFactor',EXTRA_K)
    calc('VelocityHead','AirDensity * (FanVolume / OutletArea)^2 / 2','Pa',r['velocityPa'])
    calc('TotalPressure','Assist + LossFactor * VelocityHead','kPa',r['totalPa']/1000)
    calc('StaticPressure','TotalPressure - VelocityHead','kPa',r['staticPa']/1000)
    add('## Shaft power per fan and electrical demand for all three circuits')
    val('FanEfficiency',FAN_EFF)
    val('DriveEfficiency',DRIVE_EFF)
    calc('FanShaft','FanVolume * TotalPressure / FanEfficiency','kW',r['fanShaft'])
    calc('FanElectric','Fans * FanShaft / DriveEfficiency','kW',r['fanKW'])
    calc('PumpElectric','PumpShaft / MotorEfficiency','kW',1000*r['pumpMW'])
    calc('Combined','FanElectric + PumpElectric','kW',r['totalKW'])
    add('## Allowance for fan selection')
    add('These are rounded flow and pressure pairs for comparing catalog curves. The first covers either temperature change separately. The second covers both changes together.')
    for tag,q,p in [('Single',26,3.5),('Together',28,3.8)]:
        val(tag+'Volume',q,'m3/s')
        val(tag+'Pressure',p,'kPa')
        calc(tag+'Shaft',f'{tag}Volume * {tag}Pressure / FanEfficiency','kW',q*p/FAN_EFF)
    (OUT/'audit-input.md').write_text('\n\n'.join(cells)+'\n')
    (OUT/'checks.json').write_text(json.dumps(refs,indent=2)+'\n')

if __name__=='__main__':
    worksheet(study())
