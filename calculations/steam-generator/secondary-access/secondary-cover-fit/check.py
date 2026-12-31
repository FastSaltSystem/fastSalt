"""Nominal pressure-thrust comparison. Units N, mm, MPa."""
import csv
with open('loads.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['Service','Differential MPa','Clear width mm','Clear length mm','Pressure thrust MN','Nominal share kN per 64-way split','Mean stress MPa over 64 M18 coarse tensile areas','Long edge kN/m assuming equal edges'])
 for p in (23.9,30):
  for service in ('Feedwater','Steam'):
   F=p*305*2214
   row=[service,p,305,2214,F/1e6,F/64000,F/(64*192),p*305/2]
   print(row)
   w.writerow(row)
