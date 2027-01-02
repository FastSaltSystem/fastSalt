from compare import *
src=Path('../skirtless/source.txt').read_text().split('# Skirtless')[0]+'''# Dry mass of water and steam manifolds

=format = "h3"

[Decision and comparison](../README.md). Each case serves 630 U-tubes. All volumes below are for five sections. The section average allocates shared welded hardware evenly. Metal extends to a common plane 1.45 m on each side of the central support. The assemblies exclude tube bundles, supports, salt hardware, insulation, fluids and common headers.

=Density = 7850 kg/m3

=Sections = 5

=Modules = 10

=Generators = 6

'''
refs={}
def put(name,expr,val,u='kg'):
 global src
 src+=('>'+name+' = '+expr+' = %% '+u).strip()+'\n\n'
 refs[name]=val
for k,tag in zip(types,['Welded','Round','Access']):
 src+='## '+names[k]+'\n\n'
 if k=='round':src+='The chamber includes the flange, hemisphere, elbow and integral pipe flange. The connection includes the mating flange, small joint bolts and trimmed stub. Fasteners are the peripheral M80 sets.\n\n'
 else:src+='The chamber includes solid ends and inspection plugs. The connection is the integral vertical tee and horizontal stub.\n\n'
 for s in services:
  src+='### '+s+'\n\n'
  keys=[]
  for b in groups:
   v=net[k][s][b]
   if not v:continue
   name=tag+s+b
   src+=f'={name}Volume = {v/rho:.13f} m3\n\n'
   put(name,'Density * '+name+'Volume',v)
   keys.append(name)
  put(tag+s,' + '.join(keys),total(k,s))
 put(tag+'Module',tag+'Water + '+tag+'Steam',total(k))
 put(tag+'Section',tag+'Module / Sections',total(k)/5)
 put(tag+'Generator',tag+'Module * Modules',total(k)*10)
 put(tag+'Plant',tag+'Generator * Generators',total(k)*60)
src+='## Differences\n\n'
put('AddedMass','RoundModule - WeldedModule',diff)
put('MassRatio','RoundModule / WeldedModule',m1/m0,'')
put('ExtraSheets','RoundWaterSheet + RoundSteamSheet - WeldedWaterSheet - WeldedSteamSheet',total('round',item='Sheet')-total('welded',item='Sheet'))
put('AddedPorts','AccessModule - WeldedModule',m2-m0)
put('AddedPerGenerator','AddedMass * Modules',diff*10)
put('AddedPerPlant','AddedPerGenerator * Generators',diff*60)
src+='## Preferred welded arrangement with eight extra ports\n\nCompare the skirtless trial with the selected D-096 assembly.\n\n'
put('SavedPerModule','RoundModule - AccessModule',m1-m2)
put('SavedPerGenerator','SavedPerModule * Modules',(m1-m2)*10)
put('SavedPerPlant','SavedPerGenerator * Generators',(m1-m2)*60)
Path('source.txt').write_text(src)
Path('refs.json').write_text(json.dumps(refs,indent=2))
