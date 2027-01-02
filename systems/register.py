"""Generate the subsystem guide, check its sources or list related systems."""
import argparse
import ast
import json
from collections import Counter
from pathlib import Path
import re
import tomllib
from urllib.parse import quote

if __package__:
    from . import coolant_audit, impact, inconsistencies
else:
    import coolant_audit, impact, inconsistencies

HERE = Path(__file__).resolve().parent
HUB = HERE.parent
MODELS = HUB / "geometry"
INDEX = HERE / "README.md"
SOURCE = HERE / "subsystems.toml"
GEOMETRY_LINK = "../geometry"


def model_files(models):
    return {path.relative_to(models).as_posix()
            for folder in ("scripts", "src", "models", "docs", "tests", "references", "results")
            for path in (models / folder).rglob("*") if path.is_file()}


def overview_folders(data, key):
    """Shared site-only records point to the owner's viewing file."""
    row = data[key]
    return data[row.get("shared_view", key)]["first_look"]


def check_views(data, current):
    seen = set()
    for key, row in data.items():
        views = row.get("first_look", {})
        if not row["stages"]:
            if views or not data.get(row.get("shared_view"), {}).get("first_look"):
                raise ValueError(f"Missing shared view for {key}")
            continue
        if not views or "shared_view" in row or not views.keys() <= set(current).intersection(row["stages"]):
            raise ValueError(f"Invalid FirstLook stage for {key}")
        if row["folder"] != next(iter(views.values())):
            raise ValueError(f"FirstLook must accompany the {key} guide")
        for folder in views.values():
            guide = (HUB / folder / "README.md").resolve()
            if (not guide.is_relative_to(HUB) or guide in seen or not guide.is_file()
                    or "FirstLook.blend" not in guide.read_text()):
                raise ValueError(f"Check FirstLook guide for {key} in {folder}")
            seen.add(guide)


def check(data, models):
    """Parse this checkout's build map without executing Blender code."""
    files = model_files(models)
    tree = ast.parse((models / "models/plant_build.py").read_text())
    calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call)
             and isinstance(n.func, ast.Name) and n.func.id == "step"]
    dependencies = {}
    builders = {}
    for call in calls:
        stage, script = (ast.literal_eval(arg) for arg in call.args[:2])
        if stage in dependencies:
            raise ValueError(f"Duplicate model stage {stage}")
        needs = call.args[3] if len(call.args) > 3 else next(
            (kw.value for kw in call.keywords if kw.arg == "needs"), None)
        dependencies[stage] = ast.literal_eval(needs).split() if needs else []
        path = f"{script}.py" if "/" in script else f"geometry/scripts/{script}.py"
        builders[stage] = impact.selector(path)
        if not (models.parent / path).is_file():
            raise ValueError(f"Missing builder for {stage}")
    impact.ordered(dependencies, dependencies)
    stages = Counter(dependencies.keys())
    assigned = Counter(stage for item in data.values() for stage in item["stages"])
    if not stages or stages != assigned or any(n != 1 for n in assigned.values()):
        raise ValueError(f"Check build stages. Missing {stages-assigned}, extra {assigned-stages}")
    for key, row in data.items():
        if not row["name"] or not row["scope"] or not row["hub"] or not row["models"]:
            raise ValueError(f"Incomplete record for {key}")
        folder = row.get("folder")
        if not folder or not (HUB / folder / "README.md").is_file():
            raise ValueError(f"Missing subsystem guide for {key}")
        views = row.get("first_look", {})
        if any(not Path(view).is_relative_to(folder) for view in views.values()):
            raise ValueError(f"FirstLook outside {folder}")
        for stage in row["stages"]:
            # Historical builders can live alongside any of the owner's assemblies.
            allowed = [views[stage]] if stage in views else views.values()
            prefixes = tuple(impact.selector((Path(path) / "geometry").as_posix() + "/") for path in allowed)
            if not builders[stage].startswith(prefixes):
                raise ValueError(f"{stage} builder outside the geometry folders for {key}")
        for other in row["review"]:
            if other not in data or other == key:
                raise ValueError(f"Invalid review reference {key} -> {other}")
        for target in row["models"].values():
            if not (HUB / target).is_file():
                raise ValueError(f"{key} missing model source {target}")
        for target in row["hub"].values():
            path, _, anchor = target.partition("#")
            file = HUB / path
            if not file.is_file():
                raise ValueError(f"{key} missing hub source {target}")
            if anchor:
                headings = re.findall(r"^#+ (.+)$", file.read_text(), re.M)
                if anchor not in {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                                  for h in headings}:
                    raise ValueError(f"{key} missing section {target}")
    current = impact.ordered(dependencies, ["plant"])
    check_views(data, current)
    rules = tomllib.loads((HERE / "dependencies.toml").read_text())
    # The circulation adapter pins the approved source files. A change to a
    # worksheet requires adoption review before it can drive a geometry rebuild.
    basis = tomllib.loads((HUB / coolant_audit.BASIS).read_text())
    rules["work"]["adoption"]["inputs"].extend("hub:" + v["path"] for v in basis["sources"].values())
    impact.validate(rules, data, current, files, HUB)
    earlier = [name for name in dependencies if name not in current]
    return current, earlier, dependencies, builders, rules


def render(data, count, earlier, records):
    def related(key):
        return f'[{data[key]["name"]}](#{key})'

    def links(paths, prefix):
        return " · ".join(f"[{label}]({prefix}{quote(path, safe='/#')})"
                          for label, path in paths.items())

    lines = [
        "<!-- Generated by register.py from subsystems.toml -->",
        "# Fast Salt System subsystem register",
        "",
        "Start with a physical subsystem below. Follow its source links to see the design "
        "inputs, calculations and Blender geometry. **Review after a change** identifies "
        "the first places to check. The author of a change decides which studies need to be rerun.",
        "",
        "Working design **D-096** · [Geometry source](../geometry/models/plant_build.py) "
        "· [Inconsistency register](inconsistencies.md) · [Engineering decisions](../decisions/index.md) · [Maintenance instructions](#maintaining-the-register)",
        "",
        "The [v0.2 review](../results/2027-01-02/README.md) records D-096. The [v0.1 review](../results/2026-12-30/README.md) preserves D-093. "
        "Check the revision of each linked study before using it for the current installation.",
        "",
        " · ".join([related(k) for k in data][:6]), "",
        " · ".join([related(k) for k in data][6:11]), "",
        " · ".join([related(k) for k in data][11:]), "",
        "## Where to start",
        "",
        "Open `FirstLook.blend` beside the guide for each model. "
        "The [Compact build](../geometry/docs/plant-rebuild.md#first-look) creates the files locally. "
        "The local browser register links directly to each available file.",
        "",
        "- **Change tracking.** [Tube dimensions](steam-generator-impact.md) · [Pump geometry](pump-impact.md) · [Coolant routing](circulation-impact.md) · [Storage](storage-impact.md) · [Shaft diameter](shaft-impact.md) · [Main bore](bore-impact.md) · [Parameter register](coolant-parameters.md) · [Run the tracker](tracking.md). "
        "Compare an edit with the current model and follow the affected calculations, P&ID and interfaces.",
        "- **Steam generator example.** Build `module` for the five-section unit, `bank` for a ten-module "
        "generator or `gallery-d096` for the six-generator gallery. All three build without the site. "
        "The `install-gallery` stage connects the gallery to the site. The `plant` stage checks the installed banks.",
        "- **Coolant storage example.** Run `python3 scripts/rebuild_plant.py coolant-storage --run` "
        "from `geometry/`. The tank, silo and preparation room build in one stage.",
        "- **Turbine example.** Run `python3 scripts/rebuild_plant.py turbine-d096 --run` "
        "from `geometry/`. The [turbine plant](#power-plant) uses the power-cycle sizing file and no Blender inputs.",
        "- **Coolant circulation example.** Run `python3 scripts/rebuild_plant.py circulation --run` "
        "from `geometry/` to build [all three loops](#coolant) and the pump row without the site or gallery.",
        "- **Reactor building example.** Run `python3 scripts/rebuild_plant.py reactor-building --run` "
        "for the [empty building](#reactor-building). Use `reactor-site` to include its contents without the gallery.",
        "- **Site buildings example.** Run `python3 scripts/rebuild_plant.py site-buildings --run` for the "
        "[service rooms and stacks](#site). Scene 02 exposes the partition and scene 03 shows the shared wall in plan.",
        "- **Core example.** Run `python3 scripts/rebuild_plant.py reactor-core --run` to build the "
        "[six seated sectors](#reactor-core). Scene 05 shows the coolant passages and scene 07 shows the frames installed in D-096.",
        "- **Vessel example.** Run `python3 scripts/rebuild_plant.py vessel-well --run` to build the "
        "[vessel and well](#reactor-vessel) independently. Open scene 06 for a cutaway.",
        "- **Vessel cooling example.** Run `python3 scripts/rebuild_plant.py vessel-cooling --run` to build the "
        "[cooling system](#vessel-cooling) around the vessel and well. Scene 02 shows the fins, scene 03 the baffles and scene 06 the cooling passages.",
        "- **Insulation example.** Run `python3 scripts/rebuild_plant.py insulated-covers --run` for the "
        "[six covers and fixed exhaust jacket](#reactor-vessel). Scene 02 shows the lift and scene 05 shows the underside.",
        "- **Absorber example.** Run `python3 scripts/rebuild_plant.py absorber-system --run` for the "
        "[absorber system](#absorber). Scene 02 shows the six internal tanks and scene 04 isolates one tank with both reservoirs.",
        "- **Fuel maintenance example.** Run `python3 scripts/rebuild_plant.py fuel-maintenance --run` to build "
        "the [fuel maintenance system](#fuel-maintenance) in one stage. Scene 02 shows all services and scene 04 shows a tank cutaway.",
        "- **Gas services example.** Run `python3 scripts/rebuild_plant.py gas-services --run` to build "
        "[shared gas services](#gas-services). Scene 03 identifies the pump connections. Scene 04 shows all three installed room feeds.",
        f"- **Build map.** The build map covers {count} current plant stages and {len(earlier)} earlier stages. "
        + "Historical targets include " + ", ".join(f"`{name}`" for name in earlier) + ".",
        "- **Inspection access.** The [D-108 gallery check]("
        "../heat-transport/steam-generator-gallery/geometry/docs/sg-gallery-d096.md#maintenance-access) clears all 80 tool positions per bank with the existing frame. "
        "Eight end positions use a 2.5° tilt toward the center. Handling and reach depend on the selected tool.",
        "- **Shared information.** Keep values in the linked engineering sources. "
        "Follow [D-097](../calculations/README.md#new-engineering-studies) for new studies. "
        "See the [interface record](../design/interfaces.md) for responsibilities across systems.",
        "",
    ]
    for key, item in data.items():
        guides = {stage: str(Path(folder) / "README.md")
                  for stage, folder in overview_folders(data, key).items()}
        label = "Shared site view" if "shared_view" in item else "FirstLook guides"
        labels = ", ".join(f"`{s}`" for s in item["stages"]) or "Shared site geometry only"
        recipients = ", ".join(map(related, item["review"])) or "Check the integrated views and review package"
        pending = " · ".join(f"[{i}](inconsistencies.md#{i.lower()})"
                             for i in inconsistencies.related(records, key))
        lines.extend([
            f'<a id="{key}"></a>', "", f'### {item["name"]}', "", item["scope"], "",
            "| Record | Where to look |", "| --- | --- |",
            f"| {label} | " + links(guides, "../") + " |",
            "| Engineering | " + links(item["hub"], "../") + " |",
            "| Geometry | " + links(item["models"], "../") + " |",
            f"| Build stages | {labels} |", f"| Review after a change | {recipients} |",
            *([f"| Open findings | {pending} |"] if pending else []), "",
        ])
    lines.extend([
        "## Maintaining the register", "",
        "Edit [subsystems.toml](subsystems.toml) and regenerate this page. "
        "Each Blender stage appears once under its main responsibility. A stage can build parts "
        "of several systems. The [build map](" + GEOMETRY_LINK + "/models/plant_build.py) "
        "determines actual build order. Review links can run in both directions.",
        "",
        "Run with Python 3.11 or later from the fastSalt root. The lookup works without Blender "
        "or a second checkout. Run the Blender commands above from `geometry/`.",
        "", "```sh", "python3 systems/register.py affected steam-generator",
        "python3 systems/register.py impact shaft", "python3 systems/register.py impact bore",
        "python3 systems/register.py impact storage", "python3 systems/register.py impact allowance",
        "python3 systems/register.py impact pump", "python3 systems/register.py impact circulation",
        "python3 systems/register.py impact steam-generator", "python3 systems/register.py impact changes",
        "python3 systems/register.py --local", "python3 systems/register.py --write", "python3 systems/register.py --check", "```", "",
        "Use `--local` to refresh the local register and the change report in `systems/outputs/impact.html`.", "",
        "When changing the build map, review stage ownership and the affected entries. "
        "The check verifies paths, stage ownership, review references, [dependency rules](dependencies.toml) and the generated pages. It also compares selected coolant inputs and saved results in the working tree. "
        "Engineering applicability and completeness of review links require human review.",
        "",
    ])
    return "\n".join(lines)


def local_view(data, models, records):
    """Write a portable browser index for this checkout."""
    from html import escape
    from os.path import relpath

    out = HERE / "outputs" / "index.html"
    out.parent.mkdir(exist_ok=True)
    def links(root, records):
        return " · ".join(
            f'<a href="{quote(relpath(root / path.split("#")[0], out.parent))}">{escape(label)}</a>'
            for label, path in records.items())

    def jump(key):
        return f'<a href="#{key}">{escape(data[key]["name"])}</a>'

    rows = []
    for key, item in data.items():
        review = " · ".join(map(jump, item["review"])) or "Review the integrated installation"
        stages = " · ".join(f'<code>{s}</code>' for s in item["stages"]) or "Included in site geometry"
        views = overview_folders(data, key)
        available = {stage: str(Path(folder) / "FirstLook.blend")
                     for stage, folder in views.items() if (HUB / folder / "FirstLook.blend").is_file()}
        label = "Shared site view" if "shared_view" in item else "FirstLook.blend"
        overview = f"<dt>{label}</dt><dd>{links(HUB, available)}</dd>" if available else ""
        working = ""
        if key in {"steam-generator", "steam-generator-gallery", "coolant-pump", "site", "reactor-core", "gas-services", "coolant", "reactor-building", "reactor-vessel", "absorber", "fuel-maintenance", "vessel-cooling", "coolant-storage"}:
            candidates = {
                "Five-section module": "outputs/sg-secondary-access/WISTR-secondary-access.blend",
                "Ten-module bank": "outputs/sg-bank-d096/WISTR-bank-D096.blend",
            } if key == "steam-generator" else {
                "Standalone gallery": "outputs/sg-gallery-standalone/WISTR-standalone-gallery.blend",
                "Installed plant": "outputs/sg-gallery-d096/WISTR-gallery-D096.blend",
            } if key == "steam-generator-gallery" else {
                "Standalone pump": "outputs/salt-pump/WISTR-mixed-flow-pump.blend",
                "Pump views": "outputs/salt-pump/index.html",
                "Installed pumps": "outputs/gallery-pumps/WISTR-gallery-pumps.blend",
                "Installed views": "outputs/gallery-pumps/index.html",
                "Connection checks": "outputs/gallery-pumps/checks.json",
            } if key == "coolant-pump" else {
                "Site buildings": "outputs/site-buildings/WISTR-site-buildings.blend",
                "Exterior": "outputs/site-buildings/site.png",
                "Rooms and partition": "outputs/site-buildings/rooms.png",
                "Plan": "outputs/site-buildings/plan.png",
                "Receiving doors": "outputs/site-buildings/doors.png",
                "Building checks": "outputs/site-buildings/checks.json",
                "Building guide": "../site/service-buildings/geometry/docs/site-buildings.md",
            } if key == "site" else {
                "Independent core": "outputs/reactor-core/WISTR-reactor-core.blend",
                "Six sectors": "outputs/reactor-core/sectors.png",
                "Sector with reflectors": "outputs/reactor-core/sector.png",
                "Coolant passages": "outputs/reactor-core/plan.png",
                "Service tubes": "outputs/reactor-core/tubes.png",
                "Installed frames": "outputs/reactor-core/frames.png",
                "Core checks": "outputs/reactor-core/checks.json",
                "Core guide": "../reactor/core/geometry/docs/reactor-core.md",
                "Reactor study": "outputs/reactor-study/wistr-reactor-study.blend",
                "Fuel tank sector supports": "outputs/sector-caps/WISTR-sector-caps.blend",
                "Support on fuel tank": "outputs/sector-caps/fuel-sector.png",
                "One support and plug": "outputs/sector-caps/support.png",
                "Six support frames": "outputs/sector-caps/frames.png",
            } if key == "reactor-core" else {
                "Gas Services": "outputs/gas-services/WISTR-gas-services.blend",
                "Annotated plan": "outputs/gas-services/distribution.png",
                "Room feeds": "outputs/gas-services/rooms.png",
                "Interfaces": "outputs/gas-services/checks.json",
                "Build guide": "../site/gas-services/geometry/docs/gas-services.md",
            } if key == "gas-services" else {
                "Building structure": "outputs/reactor-building/WISTR-reactor-building.blend",
                "Structure overview": "outputs/reactor-building/structure.png",
                "Structure guide": "../site/reactor-building/structure/geometry/docs/reactor-building.md",
                "Assembled site": "outputs/reactor-site/WISTR-reactor-site.blend",
                "Plan": "outputs/reactor-site/plan.png",
                "Site checks": "outputs/reactor-site/checks.json",
                "Build guide": "../site/reactor-building/geometry/docs/reactor-site.md",
            } if key == "reactor-building" else {
                "Vessel cooling": "outputs/vessel-cooling/WISTR-vessel-cooling.blend",
                "Overview": "outputs/vessel-cooling/overview.png",
                "Fin banks": "outputs/vessel-cooling/fins.png",
                "Baffles": "outputs/vessel-cooling/baffles.png",
                "Bottom turn": "outputs/vessel-cooling/bottom.png",
                "Rim collector": "outputs/vessel-cooling/collector.png",
                "Section": "outputs/vessel-cooling/section.png",
                "Geometry counts": "outputs/vessel-cooling/checks.json",
                "Build guide": "../reactor/vessel-cooling/geometry/docs/vessel-cooling.md",
            } if key == "vessel-cooling" else {
                "Vessel and well": "outputs/vessel-well/WISTR-vessel-well.blend",
                "Section": "outputs/vessel-well/section.png",
                "Vessel": "outputs/vessel-well/vessel.png",
                "Well": "outputs/vessel-well/well.png",
                "Geometry counts": "outputs/vessel-well/checks.json",
                "Build guide": "../reactor/vessel/geometry/docs/vessel-well.md",
                "Insulation covers": "outputs/insulated-covers/WISTR-removable-covers.blend",
                "Lift": "outputs/insulated-covers/lift.png",
                "Fixed outlet": "outputs/insulated-covers/outlet.png",
                "Pickup": "outputs/insulated-covers/pickup.png",
                "Underside": "outputs/insulated-covers/underside.png",
                "Cover checks": "outputs/insulated-covers/fit.json",
                "Sector caps and plugs": "outputs/sector-caps/WISTR-sector-caps.blend",
                "Six caps": "outputs/sector-caps/overview.png",
                "Caps from below": "outputs/sector-caps/underside.png",
                "One sector": "outputs/sector-caps/sector.png",
                "Plug detail": "outputs/sector-caps/plug.png",
                "Cap checks": "outputs/sector-caps/checks.json",
                "Cap guide": "../reactor/vessel/sector-caps/geometry/docs/sector-caps.md",
            } if key == "reactor-vessel" else {
                "Standalone model": "outputs/absorber-system/WISTR-absorber-system.blend",
                "Internal tanks": "outputs/absorber-system/interior.png",
                "One tank": "outputs/absorber-system/station.png",
                "Services": "outputs/absorber-system/services.png",
                "Checks": "outputs/absorber-system/checks.json",
                "Build guide": "../reactor/absorber/geometry/docs/absorber-system.md",
            } if key == "absorber" else {
                "Standalone model": "outputs/fuel-maintenance/WISTR-fuel-maintenance.blend",
                "Overview": "outputs/fuel-maintenance/overview.png",
                "Services": "outputs/fuel-maintenance/services.png",
                "One tank": "outputs/fuel-maintenance/tank.png",
                "Tank cutaway": "outputs/fuel-maintenance/cutaway.png",
                "Checks": "outputs/fuel-maintenance/checks.json",
                "Build guide": "../reactor/fuel-maintenance/geometry/docs/fuel-maintenance.md",
            } if key == "fuel-maintenance" else {
                "Standalone model": "outputs/coolant-storage-standalone/WISTR-coolant-storage.blend",
                "Plan": "outputs/coolant-storage-standalone/plan.png",
                "Layout checks": "outputs/coolant-storage-standalone/layout.json",
                "Build guide": "../heat-transport/coolant-storage/geometry/docs/coolant-storage-fit.md",
            } if key == "coolant-storage" else {
                "Standalone model": "outputs/coolant-circulation/WISTR-coolant-circulation.blend",
                "Plan": "outputs/coolant-circulation/plan.png",
                "Interface checks": "outputs/coolant-circulation/checks.json",
                "Build guide": "../heat-transport/coolant-circuit/geometry/docs/coolant-circulation.md",
            }
            present = {label: path for label, path in candidates.items() if (models / path).is_file()}
            if present:
                working = f"<dt>Local files</dt><dd>{links(models, present)}</dd>"
        links_open = " · ".join(f'<a href="inconsistencies.html#{i}">{i}</a>'
                                for i in inconsistencies.related(records, key))
        findings = f"<dt>Open findings</dt><dd>{links_open}</dd>" if links_open else ""
        rows.append(f"""<section id="{key}"><h2>{escape(item["name"])}</h2>
<p>{escape(item["scope"])}</p>
<dl>{overview}<dt>Engineering</dt><dd>{links(HUB, item["hub"])}</dd>
<dt>Geometry</dt><dd>{links(HUB, item["models"])}</dd>
{working}{findings}<dt>Build stages</dt><dd>{stages}</dd>
<dt>Related systems</dt><dd>{review}</dd></dl></section>""")
    text = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Subsystem register · Fast Salt System</title>
<style>
*{box-sizing:border-box}body{color:#183348;background:#fafbf9;font:16px/1.55 system-ui;margin:auto;max-width:1180px}
header{padding:24px 4%;background:#122f46;color:white;border-bottom:4px solid #3eb7ab}
h1,h2,p,dl{margin:0 0 10px}h1{font-size:clamp(26px,4vw,38px)}h2{font-size:24px}small,dt{font-weight:650}
main{display:grid;grid-template-columns:240px 1fr;gap:4%;padding:18px 4%}nav{position:sticky;top:10px;align-self:start;max-height:96vh;overflow:auto}
nav a{display:block;padding:4px 0;text-decoration:none}a{color:#006965;text-underline-offset:3px}a:hover{text-decoration:underline}
section{padding:18px 0;border-bottom:1px solid #bdd1d3;scroll-margin:8px}section:target h2{color:#006965}
dl{display:grid;grid-template-columns:175px 1fr;gap:8px}dd{margin:0}code{white-space:nowrap;background:#e7efef;padding:2px 4px}
aside{padding:12px 16px;background:#fff1d6;color:#674413;margin-bottom:4px}
@media(max-width:780px){main,dl{display:block}nav{position:static;max-height:none;columns:2;font-size:14px}dt{margin-top:10px}}
@media print{nav{display:none}main{display:block}section{break-inside:avoid}}
</style><header><small>FAST SALT SYSTEM &nbsp; / &nbsp; D-096</small><h1>Subsystem register</h1>
<p>Follow the source files in this checkout. Review links identify related systems that may need attention.</p>
<small>Geometry in this checkout · Links open local working files</small></header>
<main><nav aria-label="Subsystems">@NAV@</nav><div>
<p><strong><a href="inconsistencies.html">Inconsistency register · Decisions, corrections and evidence gaps →</a></strong></p>
<p><strong><a href="impact.html">Change report · Working files, pump and generator examples, parameter checks →</a></strong></p>
<aside><strong>Inspection access · D-108</strong> · The <a href="#steam-generator-gallery">gallery</a>
frame clears all 80 modeled tool positions per bank. The eight end positions use a 2.5° tilt toward
the center. Handling and reach depend on the selected tool.</aside>@ROWS@</div></main></html>"""
    out.write_text(text.replace("@NAV@", "".join(map(jump, data)))
                   .replace("@ROWS@", "\n".join(rows)))
    print(out)


def main():
    data = tomllib.loads(SOURCE.read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--local", action="store_true", help="Build a local browser view")
    parser.add_argument("action", nargs="?", choices=["affected", "impact"])
    parser.add_argument("key", nargs="?", help="Subsystem for affected, or example name / changes for impact")
    parser.add_argument("--file", action="append", help="Repository path (also models:PATH or hub:PATH), optionally with #dotted.key for tracked TOML inputs")
    parser.add_argument("--base", "--hub-base", default="HEAD", help="fastSalt commit for change detection")
    parser.add_argument("--json", action="store_true", help="Print a machine-readable impact plan")
    args = parser.parse_args()
    if args.action and (args.write or args.local or args.check):
        parser.error("Use affected or impact on its own")
    if args.action != "impact" and (args.file or args.json):
        parser.error("--file and --json require impact")
    records = inconsistencies.load(HUB, data)
    if args.action == "affected":
        if args.key not in data:
            parser.error("Choose a subsystem from " + ", ".join(data))
        print(f'Direct review after changes to {data[args.key]["name"]}')
        for key in data[args.key]["review"]:
            print(f'  {key:26s} {data[key]["name"]}')
        pending = inconsistencies.related(records, args.key)
        if pending:
            print("Open findings in systems/inconsistencies.md · " + ", ".join(pending))
        print("Check the integrated plant for changes to shared interfaces or installed geometry.")
        return
    current, earlier, deps, builders, rules = check(data, MODELS)

    def evaluate(files):
        return impact.plan(files, current, deps, builders, rules)

    def changed_files():
        return {impact.selector(f) for f in impact.changed(HUB, args.base, rules)}

    examples = {}
    for name, example in rules["examples"].items():
        plan = evaluate(example["files"])
        if plan["unmapped"]:
            raise ValueError(f"Unmapped inputs in {name}")
        examples[name] = (example["title"], plan)
    if args.action == "impact":
        if args.file:
            if args.key:
                parser.error("Use --file without a scenario")
            title, plan = "Selected files", evaluate(impact.selector(f) for f in args.file)
        elif args.key in (None, "changes"):
            title, plan = "Working changes", evaluate(changed_files())
        elif args.key in examples:
            title, plan = examples[args.key]
        else:
            parser.error("Choose changes or " + ", ".join(examples))
        if args.json:
            print(json.dumps(dict(title=title, geometry_root="geometry", **plan), indent=2))
        else:
            print(impact.report(plan, data, title))
        return
    print(f"Checked {len(data)-1} subsystems, plant integration, {len(current)} current and "
          f"{len(earlier)} historical stages and {len(rules['work'])} engineering actions.")
    print(f"Checked {len(records)} findings in the inconsistency register.")
    audit = coolant_audit.compare(HUB, MODELS, local=args.local)
    if args.local:
        local_view(data, MODELS, records)
        destination = HERE / "outputs" / "inconsistencies.html"
        destination.write_text(inconsistencies.browser(records, data))
        print(destination)
        plans = {**examples, "changes": ("Working changes", evaluate(changed_files()))}
        impact.browser(HERE / "outputs" / "impact.html", plans, data, MODELS,
                       HUB, args.base, audit)
        return
    issues = [f"{label}: {issue}" for label, _, errors in audit for issue in errors]
    if issues:
        parser.error("Review coolant parameter differences before publishing.\n" + "\n".join(issues))
    print(f"Checked {len(audit)} groups of coolant inputs and saved results.")
    # Impact planning can fall back to file rules while a record is being
    # edited. Publishing the register requires all declared fields to exist.
    parameters = {}
    for token in impact.parameter_index(rules):
        file, key = token.split("#")
        if file not in parameters:
            doc = tomllib.loads((HUB / file.removeprefix("hub:")).read_text())
            parameters[file] = dict(impact.leaves(doc))
        if type(parameters[file].get(tuple(key.split(".")))) not in (float, int):
            parser.error(f"Missing or nonnumeric parameter {token}")
    print(f"Checked {len(impact.parameter_index(rules))} tracked numeric parameters.")
    pages = {INDEX: render(data, len(current), earlier, records),
             HERE / "inconsistencies.md": inconsistencies.markdown(records, data)}
    for key in ("steam-generator", "pump", "circulation", "storage", "shaft", "bore"):
        title, example = examples[key]
        pages[HERE / f"{key}-impact.md"] = ("<!-- Generated by register.py from dependencies.toml -->\n"
                                            + impact.report(example, data, title))
    for page, content in pages.items():
        if args.write:
            page.write_text(content)
        elif not page.is_file() or page.read_text() != content:
            parser.error(f"{page.name} is out of date. Regenerate with --write.")


if __name__ == "__main__":
    main()
