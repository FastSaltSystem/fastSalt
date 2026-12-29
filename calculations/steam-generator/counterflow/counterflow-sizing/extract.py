# Read only cached values in the supplied MSU workbook.
import sys,hashlib,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
path=Path(sys.argv[1])
z=zipfile.ZipFile(path)
s=ET.fromstring(z.read('xl/worksheets/sheet9.xml'))
d={c.get('r'):c.findtext('{*}v') for c in s.findall('.//{*}c')}
x=np.array([[float(d[k+str(i)]) for k in 'BCDEFG'] for i in range(5,1386)])
print(x[0],x[20],x[-1])
assert np.max(abs(x[:,0]-np.arange(555,900.01,.25)))<1e-7
np.savetxt('water.csv',x,delimiter=',',fmt='%.14g',header='MSU '+path.name+' (sha256 '+hashlib.sha256(path.read_bytes()).hexdigest()+') sheet 9 B5:G1385\nT_K,H_kJ_kg,rho_kg_m3,Cp_kJ_kgK,mu_Pas,k_W_mK')
