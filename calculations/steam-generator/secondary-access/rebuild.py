"""Recalculate D-096 in an isolated output directory. Run with HURMET_RUNTIME set."""
import argparse
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote

src = Path(__file__).resolve().parent
out = src.parent / "outputs" / "secondary-access"
args = argparse.ArgumentParser(description=__doc__)
args.add_argument("--solve", action="store_true", help="repeat the coupled elasticity cases and grid")
args.add_argument("--blender", help="Blender executable to repeat mesh extraction and shoulder clearance")
options = args.parse_args()
if not os.environ.get("HURMET_RUNTIME"):
    sys.exit("Set HURMET_RUNTIME to the directory with hurmet.cjs and temml.mjs.")
os.environ["OPENBLAS_NUM_THREADS"] = "1"
out.mkdir(parents=True, exist_ok=True)
for f in src.rglob("*"):
    if f.is_file() and f.suffix in {".md",".py",".csv",".json",".png",".txt"}:
        dest = out / f.relative_to(src)
        dest.parent.mkdir(parents=True, exist_ok=True)
        # Reports live one directory deeper in outputs than the saved worksheets.
        if f.suffix in {".py", ".md"}:
            dest.write_text(f.read_text().replace("../../Twin%", "../../../Twin%").replace("../../modular-generator/", "../../../modular-generator/"))
        else:
            shutil.copyfile(f, dest)

def run(folder, *command, capture=None):
    result = subprocess.run(command, cwd=out/folder, text=True, stdout=subprocess.PIPE)
    if result.returncode:
        print(result.stdout[-1600:])
        result.check_returncode()
    if capture:
        (out/folder/capture).write_text(result.stdout)
    return result.stdout

def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a: compare(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b): compare(x,y)
    elif isinstance(a,float):
        assert math.isclose(a,b,rel_tol=1e-6,abs_tol=1e-7),(a,b)
    else:
        assert a==b,(a,b)

def verify(name):
    compare(json.loads((src/name).read_text()),json.loads((out/name).read_text()))

if options.blender:
    models = src.parents[3] / "fastSaltModels"
    cmd = [options.blender,"--background","--factory-startup","--disable-autoexec","--python-exit-code","1"]
    run("manifold-shoulders",*cmd,str(models/"baselines/sg-lower-covers-2026-12-31/WISTR-lower-assembly.blend"),"-P","fit.py")
    verify("manifold-shoulders/fit.json")
    run("skirtless-mass",*cmd,"-P","extract.py")
    verify("skirtless-mass/parts.json")
    print("Blender fit and mass inputs reproduced.")
if options.solve:
    for script in ("check","bandcheck","gridcheck"):
        run("skirtless",sys.executable,script+".py",capture=script+".txt")
    verify("skirtless/result.json")
    assert "Steam range 0" in (out/"skirtless/gridcheck.txt").read_text()

run("secondary-cover-fit",sys.executable,"check.py")
run("secondary-cover-fit",sys.executable,"full-cover.py")
studies = {
    "secondary-v-clamp":["estimate"],
    "manifold-strongbacks":["estimate"],
    "manifold-shoulders":["estimate"],
    "shared-strongback":["estimate","report"],
    "double-lobe":["estimate","report"],
    "sealed-center-bolts":["check"],
    "removable-domes":["estimate","report"],
    "round-cover-flanges":["report"],
    "skirtless":["report"],
    "skirtless-mass":["worksheet","report"],
}
pages=[]
for folder,steps in studies.items():
    here=out/folder
    sheet,=here.glob("* - Hurmet.md")
    for step in steps:
        run(folder,sys.executable,step+".py")
    msg=run(folder,"node",str(src.parent/"modular-generator/worksheet.cjs"),sheet.name,"2026-12-31")
    assert sheet.read_text()==(src/folder/sheet.name).read_text(),sheet
    print(folder,msg.strip())
    for target in re.findall(r'(?:href|src)="([^"]+)"',(here/"index.html").read_text()):
        if not target.startswith(("https:","http:","#")):
            assert (here/unquote(target.split("#")[0])).is_file(),(folder,target)
    pages.append(f'<li><a href="{folder}/index.html">{sheet.stem.split(" - ")[0]}</a> · <a href="{folder}/worksheet.html">Worksheet</a></li>')
verify("skirtless-mass/results.json")
assert (out/"skirtless-mass/parts.csv").read_text()==(src/"skirtless-mass/parts.csv").read_text()
assert sum(len(r["axes_y_mm"]) for r in json.loads((src/"access-checks.json").read_text())["manifolds"].values())==12
(out/"index.html").write_text('<!doctype html><meta charset="utf-8"><title>D-096 studies</title><style>body{margin:3em auto;max-width:800px;font:18px/1.8 system-ui;color:#16364a}a{color:#006760}</style><h1>Water and steam manifold access</h1><p>D-096 retains welded manifolds with two extra ports each. <a href="skirtless-mass/index.html">Compare dry masses</a></p><ol>'+''.join(pages)+'</ol>')
print("Verified",out/"index.html")
