"""Use the existing girder, post and seven-band solvers at the new weights."""
import json,sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[2]/'steam-generator-gallery/calculations/modular-generator'))
import gallery_check as gallery
old=gallery.load(gallery.HERE/'gallery-check.json')
def run(**kw):
    gravity,bundle=gallery.supports(old['panels'],**kw)
    return dict(gravity=gravity,bundle=bundle)
if __name__=='__main__':
    if len(sys.argv)>1:
        m=gallery.load(here/'outputs'/'weights.json')
        new=run(flooded_kg=m['flooded_kg'],upper_kg=m['upper_wet_kg'])
        (here/'outputs'/'loads.json').write_text(json.dumps(new,indent=2,allow_nan=False)+'\n')
        sys.exit(0)
    ref=run()
    for key in ('center','steam','feed'):
        for field in ('shear','bending','post','post_k2'):
            assert abs(ref['gravity'][key][field]-old['gravity'][key][field]) < 1e-7
    for key in ('free','engaged','low_contact_stiffness','engaged_upper_supported'):
        for field in ('fx','fy'):
            assert abs(ref['bundle'][key][field]-old['bundle'][key][field]) < 1e-5
