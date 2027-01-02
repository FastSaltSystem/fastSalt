"""Build a browser view of the geometry review with links to local worksheets."""
from pathlib import Path
import subprocess
from html.parser import HTMLParser
from os.path import relpath
from urllib.parse import unquote

here=Path(__file__).resolve().parent
out=here/'outputs/geometry-review'
out.mkdir(exist_ok=True,parents=True)
page=subprocess.check_output(['pandoc','-f','gfm','-t','html5','geometry-reconciliation.md'],
                             cwd=here,text=True)
targets={
    '../heat-transport/steam-generator-gallery/calculations/modular-generator/Modular gallery review - Hurmet.md':
        '../heat-transport/steam-generator-gallery/calculations/outputs/geometry-review/worksheet.html',
    '../reactor/fuel-maintenance/calculations/Curved maintenance tank capacity - Hurmet.md':'../reactor/fuel-maintenance/calculations/outputs/curved-tanks/worksheet.html',
    '../heat-transport/coolant-storage/calculations/coolant-inventory-check.md':'../heat-transport/coolant-storage/calculations/outputs/coolant-inventory/coolant-inventory.html',
    '../heat-transport/coolant-circuit/calculations/coolant-pressure-check.md':'../heat-transport/coolant-circuit/calculations/outputs/coolant-pressure/coolant-pressure.html',
    '../heat-transport/coolant-pump/calculations/modular-pump/README.md':'../heat-transport/coolant-pump/calculations/outputs/modular-pump/index.html',
    '../design/pids/coolant-system/README.md#normal-pump-duty':
        '../design/pids/coolant-system/outputs/current/WISTR-coolant-PID.pdf',
}
class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        global page
        href=dict(attrs).get('href','')
        if not href or href.startswith(('http','#')):
            return
        ref=unquote(href)
        assert (here/ref.split('#')[0]).exists(),ref
        path=targets.get(ref,ref)
        if not (here/path.split('#')[0]).exists():
            path=ref
        page=page.replace('href="'+href+'"','href="../../'+path.replace(' ','%20')+'"')
Links().feed(page)
# Local renders are optional so a calculations-only checkout remains usable.
models=here.parent/'geometry/outputs'
def gallery(section, pictures):
    global page
    cards=[]
    for path,caption in pictures:
        image=models/(path+'.png')
        if image.is_file():
            url=relpath(image,out)
            cards.append(f'<figure><a href="{url}"><img loading="lazy" src="{url}" alt="{caption}"></a><figcaption>{caption}</figcaption></figure>')
    if cards:
        at=page.index('</h',page.index(f'id="{section}"'))
        at=page.index('>',at)+1
        page=page[:at]+'<div class="pictures">'+''.join(cards)+'</div>'+page[at:]

gallery('generator-end-insulation',[
    ('insulation-fit/salt','Salt end and pipe jackets'),
    ('insulation-fit/steam','Steam and feedwater openings'),
    ('insulation-fit/gas','Gas connection at the upper edge')])
gallery('removable-vessel-covers',[
    ('insulation-fit/covers','Raised covers and fixed outlet'),
    ('insulated-covers/lift','Sector 2 lifted 2.55 m'),
    ('insulated-covers/pickup','Lifting head and raised pickups')])
page=page.replace('</h1>','</h1><nav><a href="#generator-end-insulation">Generator ends</a> · <a href="#removable-vessel-covers">Reactor covers</a></nav>',1)
assert page.count('<table')==3
style="""body{max-width:970px;margin:2.8rem auto 5rem;padding:0 5%;font:17px/1.55 -apple-system,system-ui,sans-serif;color:#203848}
h1,h2,h3{line-height:1.18;color:#12394d}h2{border-top:2px solid #117671;padding-top:.8em;margin-top:2em}
a{color:#086b68;text-underline-offset:3px}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th,td{padding:9px 12px;text-align:right;border-bottom:1px solid #cedade}th{background:#163f51;color:white}
th:first-child,td:first-child{text-align:left}tbody tr:nth-child(even){background:#f1f6f6}
pre{background:#eff4f6;padding:14px;overflow:auto}li{margin:.6em 0}h1{font-size:1.95em}
.pictures{display:grid;grid-template-columns:repeat(auto-fit,minmax(205px,1fr));gap:14px}
figure{margin:0}figure img{width:100%;height:auto;display:block}figcaption{font-size:.88em;margin-top:.3em}
@media print{body{margin:0;font-size:11pt}table,tr{break-inside:avoid}h2,h3{break-after:avoid}}
@media(max-width:660px){table{display:block;overflow-x:auto;font-size:.88em}}"""
(out/'index.html').write_text('<!DOCTYPE html><html lang="en"><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width, initial-scale=1">'
    '<title>WISTR geometry and calculations</title><style>'+style+'</style><body>'+page+'</body></html>')
print(out/'index.html')
