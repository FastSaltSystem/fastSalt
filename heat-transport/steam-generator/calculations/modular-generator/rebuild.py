"""Rebuild the three 30 December module studies from their saved Blender inputs."""
import argparse
from html import escape
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'outputs' / HERE.name
STUDIES = {
    'counterflow-shipping': (
        'Steam generator shipping modules', ('estimate.py', 'report.py'),
        'The five- and ten-section loads include extensions and removable end covers. '
        'The later design uses solid ends and tee access.'),
    'sg-five-reinforcement': (
        'Side opening reinforcement', ('estimate.py',),
        'This comparison covers the earlier angled connections and elbows. '
        'The later vertical inspection tees require a separate assessment.'),
    'sg-open-plenum': (
        'Open plenum supports', ('study.py', 'worksheet.py', 'report.py'),
        'The gravity study compares 16 and 20 mm center webs. '
        'The later model adds bracing and uses a 20 mm center web.'),
}


def check_links(page):
    for link in re.findall(r'''(?:href|src)=["']([^"']+)["']''', page.read_text()):
        if link.startswith(('https:', 'http:', '#', 'data:')):
            continue
        path = page.parent / unquote(link.split('#')[0])
        if not path.is_file():
            raise FileNotFoundError(f'{page.name}: {path}')


def build(key, title, scripts, note):
    # Keep the three-study report together while reading the frame from the gallery.
    owner = HERE.parents[2] / 'steam-generator-gallery/calculations/modular-generator' if key == 'sg-open-plenum' else HERE
    work = OUT / key
    work.mkdir(parents=True, exist_ok=True)
    for src in (owner / key).iterdir():
        if src.suffix in ('.png', '.json', '.py') and src.name != 'expected.json':
            shutil.copyfile(src, work / src.name)
    for script in scripts:
        with (work / (script + '.log')).open('w') as log:
            subprocess.run([sys.executable, '-B', script], cwd=work, stdout=log, check=True)

    expected = json.loads((owner / key / 'expected.json').read_text())
    values = json.loads((work / 'refs.json').read_text())
    if expected.keys() != values.keys():
        raise ValueError(f'Result names changed for {key}')
    for name, original in expected.items():
        if not math.isclose(values[name], original, rel_tol=1e-6, abs_tol=1e-10):
            raise ValueError(f'{key}: {name} was {original}, got {values[name]}')

    sheet = title + ' - Hurmet.md'
    scope = 'Historical study, 30 December 2026. ' + note
    source = work / 'source.txt'
    marker = '=format = "h3"'
    text = source.read_text()
    if text.count(marker) != 1:
        raise ValueError(f'Missing display format in {key}')
    source.write_text(text.replace(marker, marker + '\n\n' + scope))
    subprocess.run(['node', str(HERE / 'worksheet.cjs'), sheet], cwd=work, check=True)

    # The opening study has a hand-authored illustrated report and frozen table.
    # Only publish that table after comparing all of its reference results.
    page = work / 'index.html'
    template = owner / key / 'report.html'
    if template.exists() and not all((owner / key / pic).is_file() for pic in ('01.png', '03.png')):
        raise FileNotFoundError('Both archived side-opening views are required.')
    html = (template if template.exists() else page).read_text()
    banner = ('<p><a href="../index.html">Module studies</a> · '
              '<b>30 December 2026</b></p><p>' + escape(note) + '</p>')
    page.write_text(html.replace('<h1>', banner + '<h1>', 1))
    if (owner / key / 'verify.cjs').exists():
        subprocess.run(['node', str(owner / key / 'verify.cjs')], cwd=work, check=True)

    report = os.path.relpath(work / 'index.html', owner)
    saved = (work / sheet).read_text().replace(
        '[1]: index.html', f'[1]: {report}'
    ).replace('[2]: ../../../Twin%', '[2]: ../Twin%')
    return owner / sheet, saved


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh', action='store_true',
                        help='replace permanent worksheets after all studies pass')
    args = parser.parse_args()
    if not __debug__ or os.getenv('PYTHONOPTIMIZE'):
        sys.exit('Run with Python assertions enabled.')
    runtime = os.environ.get('HURMET_RUNTIME')
    if not runtime or not all((Path(runtime) / f).is_file() for f in ('hurmet.cjs', 'temml.mjs')):
        sys.exit('Set HURMET_RUNTIME to the folder containing hurmet.cjs and temml.mjs.')
    os.environ['HURMET_RUNTIME'] = str(Path(runtime).resolve())
    sheets, rows = [], []
    for key, (title, scripts, note) in STUDIES.items():
        print(title, flush=True)
        sheets.append(build(key, title, scripts, note))
        rows.append(f'<h2><a href="{key}/index.html">{title}</a></h2><p>{escape(note)} '
                    f'<a href="{key}/worksheet.html">Hurmet preview</a></p>')
    index = OUT / 'index.html'
    index.write_text("""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Modular steam generator studies</title>
<style>body{max-width:800px;margin:3em auto;padding:0 5%;font:17px/1.5 system-ui;color:#19384b}
h1,h2{line-height:1.2}a{color:#00645d}h2{margin-top:1.5em;font-size:1.22em}</style>
<main><b>FAST SALT SYSTEM &nbsp; / &nbsp; 30 DECEMBER 2026</b>
<h1>Modular steam generator studies</h1>
<p>Three historical comparisons show how the module, inspection access and support frame evolved.</p>
""" + ''.join(rows) + '</main></html>\n')
    check_links(index)
    for key in STUDIES:
        check_links(OUT / key / 'index.html')
        check_links(OUT / key / 'worksheet.html')
    for path, text in sheets:
        if args.refresh:
            path.write_text(text)
        if not path.is_file() or path.read_text() != text:
            sys.exit(f'Compare the rebuilt worksheet with {path} before using --refresh.')
    print(f'All three saved worksheets match. Open {index}')


if __name__ == '__main__':
    main()
