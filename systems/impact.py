"""Compute review plans without executing model or calculation code."""
from pathlib import PurePosixPath
from urllib.parse import quote
import os
import math
import subprocess
import tomllib


def ordered(graph, roots):
    """Dependency-first order, preserving the order of siblings in the source."""
    result, visiting = [], set()

    def visit(key):
        if key not in graph:
            raise ValueError(f"Unknown dependency {key}")
        if key in visiting:
            raise ValueError(f"Dependency cycle at {key}")
        if key in result:
            return
        visiting.add(key)
        for parent in graph[key]:
            visit(parent)
        visiting.remove(key)
        result.append(key)

    for name in roots:
        visit(name)
    return result


def parameter_index(rules):
    index = {}
    for group in rules.get("parameters", []):
        for key in group["keys"]:
            token = group["file"] + "#" + key
            if token in index:
                raise ValueError(f"Duplicate parameter {token}")
            index[token] = group
    return index


def leaves(table, prefix=()):
    # Tuple paths keep quoted keys containing literal dots distinct.
    for key, value in table.items():
        path = prefix + (key,)
        if isinstance(value, dict) and value:
            yield from leaves(value, path)
        else:
            yield path, value


def parameter_changes(root, rev, paths, rules):
    """Narrow a hub diff only when every edit is a known numeric value."""
    result = set(paths)
    fields = {}
    for token in parameter_index(rules):
        name, key = token.split("#", 1)
        fields.setdefault(name.removeprefix("hub:"), {})[tuple(key.split("."))] = key
    for path in paths & fields.keys():
        try:
            raw = subprocess.check_output(["git", "-C", str(root), "show", f"{rev}:{path}"],
                                          stderr=subprocess.DEVNULL)
            before = dict(leaves(tomllib.loads(raw.decode())))
            after = dict(leaves(tomllib.loads((root / path).read_text(encoding="utf-8"))))
        except (OSError, ValueError, subprocess.CalledProcessError):
            continue
        if before.keys() != after.keys():
            continue
        edits = {k for k in before if type(before[k]) != type(after[k]) or before[k] != after[k]}
        if edits and edits <= fields[path].keys() and all(
                type(row[k]) in (int, float) and math.isfinite(row[k]) for k in edits for row in (before, after)):
            result.remove(path)
            result.update(path + "#" + fields[path][k] for k in edits)
    return result


def validate(rules, data, current, files, hub):
    def source(name):
        repo, _, path = name.partition(":")
        if not path or path.startswith("/") or ".." in PurePosixPath(path).parts:
            raise ValueError(f"Invalid dependency path {name}")
        if not ((repo == "models" and path in files) or (repo == "hub" and (hub / path).is_file())):
            raise ValueError(f"Missing dependency source {name}")

    work = rules["work"]
    ordered({key: row.get("after", []) for key, row in work.items()}, work)
    stages = set(rules["build"])
    for paths in rules["build"].values():
        for name in paths:
            source(name)
    for key, row in work.items():
        if row["owner"] not in data or row["action"] not in {"Check inputs", "Recalculate", "Review"}:
            raise ValueError(f"Invalid owner or action for {key}")
        if not row["title"] or not row["why"] or not any(row.get(k) for k in ("inputs", "stages", "after")):
            raise ValueError(f"Incomplete dependency record {key}")
        stages.update(row.get("stages", []))
        source("hub:" + row["record"])
        for name in row.get("inputs", []):
            source(name)
    if stages - set(current):
        raise ValueError(f"Unknown or historical stages in current rules: {sorted(stages-set(current))}")
    parameters = parameter_index(rules)
    for group in rules.get("parameters", []):
        name = group["file"]
        source(name)
        if (not name.startswith("hub:") or not name.endswith(".toml") or not group["keys"]
                or not group["tasks"] or set(group["tasks"]) - work.keys()
                or set(group.get("stages", [])) - set(current)):
            raise ValueError(f"Invalid parameter rule for {name}")
    for key, example in rules["examples"].items():
        if not example["title"] or not example["files"]:
            raise ValueError(f"Incomplete example {key}")
        for name in example["files"]:
            if name not in parameters:
                source(name)


def selector(path):
    """Keep rule names stable while using a single repository-relative diff."""
    if path.startswith(("models:", "hub:")):
        return path
    path = path.removeprefix("./")
    if path.startswith("geometry/"):
        return "models:" + path.removeprefix("geometry/")
    return "hub:" + path


def changed(root, base, rules=None):
    """Include both sides of renames, deletions, staged and unstaged edits and new files."""
    def paths(*args):
        raw = subprocess.check_output(["git", "-C", str(root), *args])
        return {os.fsdecode(p) for p in raw.split(b"\0") if p}

    rev = subprocess.check_output(["git", "-C", str(root), "rev-parse", "--verify",
                                   "--end-of-options", base + "^{commit}"], text=True).strip()
    files = (paths("diff", "--no-ext-diff", "--no-renames", "--name-only", "-z", rev, "--")
             | paths("ls-files", "--others", "--exclude-standard", "-z"))
    return parameter_changes(root, rev, files, rules) if rules else files


def plan(files, current, dependencies, builders, rules):
    """Follow actual model edges and declared engineering edges separately."""
    files = set(files)
    selected = {k: g for k, g in parameter_index(rules).items() if k in files}
    whole_stages = set()
    mapped, direct, build = set(), {}, {}
    for stage in current:
        inputs = {"models:" + builders[stage], *rules["build"].get(stage, [])}
        if files & inputs:
            whole_stages.add(stage)
        hits = sorted((files & inputs) | {k for k, g in selected.items() if stage in g.get("stages", [])})
        if hits:
            mapped.update(hits)
            direct[stage] = hits
        via = [dep for dep in dependencies[stage] if dep in build]
        if hits or via:
            build[stage] = hits + via

    # Only direct edits trigger engineering rules. An unchanged downstream
    # assembly may be rebuilt solely to contain an updated upstream object.
    work = rules["work"]
    graph = {key: row.get("after", []) for key, row in work.items()}
    tasks, engineering_inputs = {}, set()
    for key in ordered(graph, graph):
        row = work[key]
        sources = set(row.get("inputs", []))
        if row["action"] == "Recalculate":
            sources.add("hub:" + row["record"])
        hits = sorted((files & sources) | {k for k, g in selected.items() if key in g["tasks"]})
        mapped.update(hits)
        engineering_inputs.update(hits)
        # The pump builder and hydraulic calculation both have the key "pump".
        triggers = ["stage " + s if s in work else s for s in row.get("stages", []) if s in whole_stages]
        parents = [dep for dep in graph[key] if dep in tasks]
        if hits or triggers or parents:
            tasks[key] = dict(row, via=hits + triggers + parents)

    # A builder without an engineering rule has geometry coverage only.
    covered = {s for row in work.values() for s in row.get("stages", [])}
    roots = [s for s in direct if not any(d in build for d in dependencies[s])]
    return dict(files=sorted(files), unmapped=sorted(files - mapped),
                geometry_only=sorted(stage for stage, paths in direct.items()
                                     if stage not in covered and set(paths) - engineering_inputs),
                roots=roots, build=build, tasks=tasks)


def describe(plan, data):
    owners = {s: row["name"] for row in data.values() for s in row["stages"]}
    for stage, reasons in plan["build"].items():
        yield stage, owners[stage], ", ".join(reasons)


def work_rows(plan, data):
    for key, row in plan["tasks"].items():
        via = [plan["tasks"][v]["title"] if v in plan["tasks"] else v for v in row["via"]]
        yield (row["action"], row["title"], data[row["owner"]]["name"],
               row["record"], ", ".join(via), row["why"])


def report(plan, data, title):
    lines = [f"# {title}", "", "Local geometry · D-096 · Review plan only", ""]
    if not plan["files"]:
        return "\n".join(lines + ["No changed files in this checkout for the selected comparison.", ""])
    inputs = sorted(set(plan["files"]) - set(plan["unmapped"]))
    if inputs:
        lines += ["## Inputs covered by rules", ""] + [f"- `{s}`" for s in inputs]
    if plan["unmapped"]:
        lines += ["", "**No rule for these files. Check them manually.**", ""]
        lines += [f"- `{s}`" for s in plan["unmapped"]]
    if plan["geometry_only"]:
        lines += ["", "Only the build sequence is mapped for " + ", ".join(plan["geometry_only"]) + "."]
    lines += ["", f"## Rebuild · {len(plan['build'])} stages", ""]
    if plan["build"]:
        lines += ["| Stage | Subsystem | Trigger |", "|---|---|---|"]
        lines += [f"| `{stage}` | {owner} | {via} |" for stage, owner, via in describe(plan, data)]
        suffix = " --from " + plan["roots"][0] if len(plan["roots"]) == 1 else ""
        lines += ["", "Preview in `geometry/` after checking reused inputs.", "",
                  f"`python3 scripts/rebuild_plant.py plant{suffix} --check`", ""]
        if not suffix:
            lines += ["Several branches changed. The command checks the whole plant.", ""]
    lines += ["## Engineering work in dependency order", ""]
    if plan["tasks"]:
        lines += ["| Action | Study or record | Trigger | Reason |", "|---|---|---|---|"]
        lines += [f"| {action} | [{name}](../{quote(path)}) | {via} | {why} |"
                  for action, name, _, path, via, why in work_rows(plan, data)]
    else:
        lines += ["No engineering actions mapped for this selection. Check the subsystem register."]
    lines += ["", "Review the changed inputs before rerunning studies. A file edit can be cosmetic. "
              "This plan does not establish whether results are current or run any builds or calculations.", ""]
    return "\n".join(lines)


def browser(out, plans, data, models, hub, base, audit):
    """Self-contained local report. Paths are relative to the report, never remote."""
    from datetime import datetime
    from html import escape

    def link(path, label):
        return f'<a href="{quote(os.path.relpath(path, out.parent))}">{escape(label)}</a>'

    def file_link(name):
        repo, path = name.split(":", 1)
        root = models if repo == "models" else hub
        target = root / path.partition("#")[0]
        return link(target, name) if target.is_file() else escape(name)

    def items(names):
        return "".join(f"<li>{file_link(f)}</li>" for f in names)

    sections = []
    tabs = []
    for key, (title, plan) in plans.items():
        id_ = escape(key)
        tabs.append(f'<button type="button" data-panel="{id_}">{escape(title)}</button>')
        lines = [f'<section id="{id_}"><h2>{escape(title)}</h2>']
        if key == "changes":
            lines.append(f'<p>Local snapshot against fastSalt <code>{escape(base)}</code>. '
                         'Refresh with <code>python3 systems/register.py --local</code>.</p>')
        else:
            lines.append('<p>Example only. No files were changed to generate this plan.</p>')
        if not plan["files"]:
            lines.append('<p>No changed files in this checkout for this comparison.</p>')
        else:
            actions = [r["action"] for r in plan["tasks"].values()]
            counts = [("Build stages", len(plan["build"])), ("Input checks", actions.count("Check inputs")),
                      ("Recalculations", actions.count("Recalculate")), ("Reviews", actions.count("Review"))]
            lines.append('<div class="counts">' + "".join(f'<div><b>{n}</b> {label}</div>' for label,n in counts) + '</div>')
            matched = sorted(set(plan["files"]) - set(plan["unmapped"]))
            if matched:
                lines.append(f'<ul class="files">{items(matched)}</ul>')
            if plan["unmapped"]:
                lines.append(f'<details class="caution"><summary>{len(plan["unmapped"])} files without rules · '
                             f'Check manually</summary><ul>{items(plan["unmapped"])}</ul></details>')
            if plan["geometry_only"]:
                lines.append('<p class="caution">Only build dependencies are mapped for '
                             + escape(", ".join(plan["geometry_only"])) + '.</p>')
            if plan["build"]:
                rows = list(describe(plan, data))
                roots = ", ".join(plan["roots"])
                lines.append('<details><summary>Blender build order · ' + escape(roots)
                             + ' → plant</summary><ol>')
                for stage, owner, via in rows:
                    lines.append(f'<li><b>{escape(stage)}</b> · {escape(owner)}<br>From {escape(via)}</li>')
                lines.append('</ol></details>')
            if plan["tasks"]:
                lines.append('<h3>Engineering work in dependency order</h3>')
                for i, (action, name, owner, record, via, why) in enumerate(work_rows(plan, data), 1):
                    lines.append(f'<article><div><strong>{i:02d} &nbsp; {escape(action)}</strong><br>{escape(owner)}</div>'
                                 f'<div><b>{link(hub / record, name)}</b><br>{escape(why)}'
                                 f'<small>From {escape(via)}</small></div></article>')
            else:
                lines.append('<p>No engineering actions mapped for this selection. Check the subsystem register.</p>')
        sections.append("".join(lines) + '</section>')
    failed = sum(bool(errors) for _, _, errors in audit)
    label = f"Parameter checks ({failed} to review)" if failed else "Parameter checks"
    tabs.append(f'<button type="button" data-panel="parameters">{label}</button>')
    lines = ['<section id="parameters"><h2>Coolant parameter checks</h2>',
             '<p>Storage uses D-096 with the D-102 tank. The tee reference uses D-092 and pump pressures use D-103. '
             'Agreement checks the saved reference cases. For outstanding differences, see '
             '<a href="inconsistencies.html">the inconsistency register</a> and ' +
             link(hub / "systems/coolant-parameters.md", "the coolant parameter register") + '.</p>']
    for label, detail, issues in audit:
        style = ' class="caution"' if issues else ''
        status = 'Review' if issues else 'Agrees'
        lines.append(f'<article{style}><strong>{status}</strong><div><b>{escape(label)}</b><br>{escape(detail)}')
        for issue in issues:
            lines.append(f'<p>{escape(issue)}</p>')
        lines.append('</div></article>')
    sections.append("".join(lines) + '</section>')
    template = (hub / "systems/impact.html").read_text()
    out.write_text(template.replace("@WHEN@", datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z"))
                   .replace("@TABS@", "".join(tabs)).replace("@SECTIONS@", "\n".join(sections)))
    print(out)
