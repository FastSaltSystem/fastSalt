"""Recreate the counterflow reports in the ignored outputs tree."""
import argparse
from html import escape
from urllib.parse import unquote
import re
import os
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "outputs" / "counterflow"
SALTS, WATER, FRAME, SIZE, INLET, NATURAL, DUCT, WOOL = (
    "lower-bend-gravity", "water-leg-gravity", "straight-support-stability",
    "counterflow-sizing", "air-inlet-resistance", "counterflow-natural",
    "counterflow-duct-area", "enclosure-insulation",
)
MODELS = {SALTS: "lower_bends", WATER: "run", FRAME: "run", SIZE: "study",
          INLET: "resistance", NATURAL: "circulation", DUCT: "study", WOOL: "insulation"}
SHEETS = {SIZE: "Counterflow sizing", INLET: "Air inlet resistance",
          NATURAL: "Counterflow natural circulation", DUCT: "Exhaust duct area",
          WOOL: "Enclosure insulation"}


def build(name, refresh):
    print(f"Building {name}", flush=True)
    work = OUT / name
    work.mkdir(parents=True, exist_ok=True)
    files = list((HERE / name).glob("*"))
    if name in (SIZE, NATURAL, DUCT):
        files.append(HERE / FRAME / "inputs.json")
    if name in (NATURAL, DUCT):
        files.extend(HERE / INLET / f for f in
                     ("resistance.py", "bottom.json", "flows.json", "geometry.json"))
    if name == DUCT:
        files.extend(HERE / NATURAL / f for f in ("circulation.py", "gallery.json", "prior.json"))
    for f in files:
        if f.is_file() and f.suffix in (".py", ".json", ".csv", ".txt", ".md"):
            shutil.copyfile(f, work / ("source.txt" if f.name == "worksheet.txt" else f.name))

    env = os.environ.copy()
    env["PYTHONPATH"] = os.pathsep.join(filter(None, (
        str(HERE.parents[3] / "design/engineering"), env.get("PYTHONPATH"))))

    def run(script, log):
        with (work / log).open("w") as stdout:
            subprocess.run([sys.executable, "-B", script + ".py"], cwd=work, check=True, stdout=stdout, env=env)

    run(MODELS[name], "run.txt")
    if name not in SHEETS:
        run("validate", "checks.txt")
    elif name == SIZE:
        run("verify", "checks.txt")
    if name != WOOL:
        run("report", "report.txt")
    if name in SHEETS:
        sheet = SHEETS[name] + " - Hurmet.md"
        subprocess.run(["node", str(HERE / "worksheet.cjs"), sheet], cwd=work, check=True)
        if name in (INLET, NATURAL, DUCT):
            run("verify", "checks.txt")
        saved = (work / sheet).read_text().replace("[1]: index.html", "[1]: ../outputs/counterflow/" + name + "/index.html")
        if refresh:
            (HERE / sheet).write_text(saved)
        elif saved != (HERE / sheet).read_text():
            raise ValueError(f"{sheet} changed. Review the rebuilt copy before using --refresh.")
    for page in work.glob("*.html"):
        for href in re.findall(r"""href=["']([^"']+)["']""", page.read_text()):
            if not href.startswith(("http:", "https:", "#")):
                assert (work / unquote(href.split("#")[0])).is_file(), (page, href)
    print(f"Passed {name}", flush=True)


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--refresh", action="store_true", help="Update the permanent Hurmet worksheets")
    args.add_argument("--only", choices=MODELS, help="Select one study and its dependencies")
    options = args.parse_args()
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        raise RuntimeError("Run with Python assertions enabled")
    os.environ["HURMET_RUNTIME"] = str(Path(os.environ["HURMET_RUNTIME"]).resolve())
    dependencies = {WATER: [SALTS], NATURAL: [SIZE, INLET], DUCT: [SIZE, INLET, NATURAL]}
    steps = list(MODELS) if not options.only else dependencies.get(options.only, []) + [options.only]
    for name in steps:
        build(name, options.refresh)
    links = []
    for name in MODELS:
        if (OUT / name / "index.html").exists():
            title = escape(SHEETS.get(name, name.replace("-", " ").capitalize()))
            link = f'<a href="{name}/index.html">{title}</a>'
            if name in SHEETS:
                link += f' · <a href="{name}/worksheet.html">Hurmet preview</a>'
            links.append(f"<li>{link}</li>")
    (OUT / "index.html").write_text("""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Counterflow studies</title>
<style>body{max-width:800px;margin:3em auto;padding:0 5%;font:18px/1.6 system-ui;color:#18364b}
a{color:#00665e}li{margin:.6em 0}h1{line-height:1.1}</style>
<main><h1>Counterflow steam generator studies</h1>
<p>The first three structural studies use earlier 7 m legs. The thermal and flow studies
cover the 50-section option. The 2.13 m square comparison retains the earlier duct lengths.
The insulation study uses the stepped jacket in the wider gallery.</p><ul>"""
        + "".join(links) + "</ul></main></html>")


if __name__ == "__main__":
    main()
