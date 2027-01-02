"""Run from fastSalt with python3 -B -m unittest discover -s systems."""
from copy import deepcopy
from pathlib import Path
import json
import re
import subprocess
import shutil
import sys
import tempfile
import tomllib
import unittest

if __package__:
    from . import impact, register
else:
    import impact
    import register


class ImpactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = tomllib.loads(register.SOURCE.read_text())
        cls.models = register.MODELS
        cls.current, cls.old, cls.graph, cls.builders, cls.rules = register.check(cls.data, cls.models)

    def plan(self, *paths):
        return impact.plan(paths, self.current, self.graph, self.builders, self.rules)

    def test_generator_owns_its_builders(self):
        row = self.data["steam-generator"]
        root = register.HUB / row["folder"]
        for stage in row["stages"]:
            self.assertTrue(self.builders[stage].startswith("hub:heat-transport/steam-generator/geometry/"))
        self.assertTrue((root / "parameters.toml").is_file())
        self.assertEqual(self.plan(impact.selector(row["folder"] + "/geometry/build_sg_bank.py"))["roots"], ["bank"])
        self.assertIn("plant", self.plan(impact.selector(row["folder"] + "/parameters.toml#tube.pitch_mm"))["build"])

    def test_gallery_owns_its_builders(self):
        row = self.data["steam-generator-gallery"]
        prefix = "hub:" + row["folder"] + "/geometry/"
        for stage in row["stages"]:
            self.assertTrue(self.builders[stage].startswith(prefix), stage)
        change = self.plan(prefix + "sg_gallery_frame.py")
        self.assertEqual(change["roots"], ["gallery-d096"])
        self.assertIn("install-gallery", change["build"])
        self.assertIn("plant", change["build"])
        self.assertNotIn("bank", change["build"])

    def test_reactor_ownership(self):
        keys = {key for key, row in self.data.items() if row.get("folder", "").startswith("reactor/")}
        self.assertEqual(keys, {"reactor-core", "reactor-vessel", "vessel-cooling", "absorber", "fuel-maintenance"})
        for key in keys:
            row = self.data[key]
            for stage, folder in row["first_look"].items():
                with self.subTest(stage=stage):
                    for section in ("design", "calculations", "verification"):
                        self.assertTrue((register.HUB / folder / section / "README.md").read_text().strip())
                    self.assertTrue(self.builders[stage].startswith(f"hub:{folder}/geometry/"))
                    self.assertIn("plant", self.plan(self.builders[stage])["build"])

    def test_reactor_inputs_reach_their_consumers(self):
        for path, stage, task in (
            ("absorber/design/pid/absorber-system.toml", "absorber-system", "absorber"),
            ("fuel-maintenance/design/pid/pid.toml", "fuel-maintenance", "fuel_maintenance"),
            ("vessel-cooling/geometry/fin_geometry.py", "vessel-cooling", "vessel_air"),
            ("vessel/geometry/vessel-crossings.json", "vessel-well", "vessel_air"),
        ):
            with self.subTest(path=path):
                p = self.plan("hub:reactor/" + path)
                self.assertIn(stage, p["roots"])
                self.assertIn("plant", p["build"])
                self.assertIn(task, p["tasks"])
        self.assertIn("inventory", self.plan("hub:reactor/core/calculations/core-coolant-loss-results.json")["tasks"])

    def test_heat_transport_ownership(self):
        folders = {key: row["folder"] for key, row in self.data.items()
                   if row.get("folder", "").startswith("heat-transport/")}
        self.assertEqual(set(folders), {"coolant", "coolant-storage", "coolant-pump",
                                       "steam-generator", "steam-generator-gallery"})
        for key, folder in folders.items():
            with self.subTest(subsystem=key):
                base = register.HUB / folder
                for section in ("design", "calculations", "verification"):
                    self.assertTrue((base / section / "README.md").read_text().strip())
                for stage in self.data[key]["stages"]:
                    self.assertTrue(self.builders[stage].startswith(f"hub:{folder}/geometry/"))
        # Editing the tank join should leave the site's independent builders alone.
        change = self.plan("hub:heat-transport/coolant-storage/geometry/storage_installation.py")
        self.assertEqual(change["roots"], ["install-gallery"])
        self.assertNotIn("reactor-site", change["build"])
        self.assertIn("plant", change["build"])

    def test_storage_sources(self):
        for path in ("models:models/wistr_reactor.py", "hub:" + register.coolant_audit.CORE):
            p = self.plan(path)
            self.assertIn(path, p["tasks"]["inventory"]["via"])
            self.assertIn("tank", p["tasks"])
        p = self.plan("hub:heat-transport/coolant-storage/geometry/build_coolant_storage.py")
        self.assertEqual(p["roots"], ["coolant-storage"])
        self.assertEqual(set(p["tasks"]), {"storage_fit", "tank", "passages", "summary"})
        self.assertIn("storage_fit", self.plan("hub:heat-transport/coolant-storage/geometry/storage_installation.py")["tasks"])

    def test_parameter_examples(self):
        def example(key):
            return self.rules["examples"][key]["files"][0]
        shaft = self.plan(example("shaft"))
        self.assertEqual(shaft["roots"], ["pump"])
        self.assertTrue({"pedestal", "coastdown", "fit"} <= shaft["tasks"].keys())
        self.assertFalse({"sizing", "inventory", "pressure"} & shaft["tasks"].keys())
        bore = self.plan(example("bore"))
        self.assertTrue({"inventory", "pump", "pressure", "tank"} <= bore["tasks"].keys())
        allowance = self.plan(example("allowance"))
        self.assertFalse(allowance["build"])
        self.assertEqual(set(allowance["tasks"]), {"tank", "passages", "summary", "pid"})
        tank = self.plan(example("storage"))
        self.assertEqual(tank["roots"], ["coolant-storage"])
        self.assertIn("storage_fit", tank["tasks"])
        combined = self.plan(example("storage"), example("shaft"))
        self.assertEqual(set(combined["tasks"]), shaft["tasks"].keys() | tank["tasks"].keys())
        self.assertIn("sizing", self.plan(example("shaft"), "hub:heat-transport/steam-generator/geometry/sg_dimensions.py")["tasks"])
        bad = example("shaft") + "_unknown"
        self.assertEqual(self.plan(bad)["unmapped"], [bad])

    def test_parameter_rules(self):
        for token in impact.parameter_index(self.rules):
            path, field = token.split("#")
            fields = dict(impact.leaves(tomllib.loads((register.HUB / path[4:]).read_text())))
            self.assertIn(tuple(field.split(".")), fields)
            self.assertFalse(self.plan(token)["unmapped"])
        bad = deepcopy(self.rules)
        bad["parameters"].append(bad["parameters"][0])
        with self.assertRaisesRegex(ValueError, "Duplicate parameter"):
            impact.parameter_index(bad)

    def test_numeric_git_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                subprocess.run(["git", "-C", tmp, *args], check=True, capture_output=True)
            git("init", "-q")
            rel = register.coolant_audit.BASIS
            target = root / rel
            target.parent.mkdir(parents=True)
            base = "[pump_geometry]\nshaft_od_mm = 250\nshaft_id_mm = 150\nother = 1\n"
            target.write_text(base)
            git("add", ".")
            git("-c", "user.email=test@example.org", "-c", "user.name=Test",
                "-c", "commit.gpgsign=false", "commit", "-qm", "fixture")
            edit = base.replace("250", "252")
            target.write_text(edit)
            git("add", ".")
            def changed():
                return impact.changed(root, "HEAD", self.rules)
            self.assertEqual(changed(), {rel + "#pump_geometry.shaft_od_mm"})
            target.write_text(edit.replace("150", "151"))
            self.assertEqual(changed(), {rel + "#pump_geometry.shaft_od_mm", rel + "#pump_geometry.shaft_id_mm"})
            for text in (edit + "new = 1", edit.replace("other = 1", "other = 2"), "bad toml",
                         edit.replace("252", "true"), base + "# comment"):
                target.write_text(text)
                self.assertEqual(changed(), {rel})
            target.unlink()
            self.assertEqual(changed(), {rel})

    def test_site_ownership(self):
        for key in ("gas-services", "reactor-building", "site"):
            for stage, folder in self.data[key]["first_look"].items():
                with self.subTest(stage=stage):
                    self.assertTrue(folder.startswith("site/"))
                    for section in ("design", "calculations", "verification"):
                        self.assertTrue((register.HUB / folder / section / "README.md").is_file())
                    self.assertIn("plant", self.plan(self.builders[stage])["build"])

    def test_fuel_cycle_shares_site_views(self):
        for key in ("fuel-conversion", "fuel-recycling"):
            self.assertTrue(self.data[key]["folder"].startswith("fuel-cycle/"))
            self.assertFalse(self.data[key]["stages"])
            self.assertEqual(register.overview_folders(self.data, key), self.data["site"]["first_look"])

    def test_site_layout_consumers(self):
        layout = "site/reactor-building/structure/geometry/reactor_building_layout.py"
        p = self.plan(impact.selector(layout))
        self.assertTrue({"gas-services", "reactor-building", "site-buildings"} <= set(p["roots"]))
        self.assertIn("plant", p["build"])

    def test_site_split(self):
        p = self.plan("hub:site/service-buildings/geometry/build_site_buildings.py")
        self.assertEqual(list(p["build"]), ["site-buildings", "reactor-site", "install-gallery",
                                          "pumps", "insulation", "plant"])
        self.assertEqual(p["geometry_only"], ["site-buildings"])
        self.assertNotIn("reactor-building", p["build"])

    def test_tube_change(self):
        p = self.plan("hub:heat-transport/steam-generator/geometry/sg_dimensions.py")
        self.assertEqual(p["roots"], ["tube-layout"])
        self.assertEqual(len(p["build"]), 14)
        self.assertFalse(set(p["build"]).intersection(self.old))
        self.assertNotIn("coolant-storage", p["build"])
        self.assertIn("tank", p["tasks"])
        self.assertIn("pid", p["tasks"])
        self.assertIn("turbine", p["tasks"])
        self.assertIn("gallery", p["tasks"])
        self.assertEqual(p["tasks"]["pressure"]["via"], ["pump"])
        self.assertEqual(p["tasks"]["coastdown"]["via"], ["pressure"])
        self.assertEqual(p["tasks"]["pid"]["action"], "Review")
        self.assertEqual(p["tasks"]["gallery"]["action"], "Recalculate")

    def test_installed_salt_passages(self):
        for key in ("cover.rim_mm", "header.elbow_radius_mm", "crossover.bend_radius_mm"):
            p = self.plan("hub:heat-transport/steam-generator/parameters.toml#" + key)
            self.assertTrue({"inventory", "passages", "summary"} <= set(p["tasks"]))
        study = self.plan("hub:heat-transport/steam-generator/calculations/installed-hydraulics/Study.jl")
        self.assertEqual(set(study["tasks"]), {"passages", "summary"})
        self.assertEqual(self.plan("hub:" + register.coolant_audit.INSTALLED)["roots"], ["coolant-storage"])

    def test_module_access_does_not_trigger_hydraulics(self):
        p = self.plan("hub:heat-transport/steam-generator/geometry/build_sg_secondary_access.py")
        self.assertEqual(p["roots"], ["module"])
        self.assertEqual(set(p["tasks"]), {"access", "manifold_mass", "summary"})

    def test_generator_parameter_paths(self):
        source = "hub:heat-transport/steam-generator/parameters.toml#"
        p = self.plan(source + "secondary.water.inspection_id_mm")
        self.assertEqual(p["roots"], ["module"])
        self.assertEqual(set(p["tasks"]), {"access", "manifold_mass", "summary"})
        p = self.plan(source + "thermal.contact_W_m2K")
        self.assertFalse(p["roots"])
        self.assertTrue({"sizing", "gallery", "pump"} <= set(p["tasks"]))
        p = self.plan(source + "header.axis_z_mm")
        self.assertEqual(set(p["roots"]), {"lower", "circulation"})
        p = self.plan(source + "tube.pitch_mm")
        self.assertIn("tube-layout", p["roots"])
        self.assertTrue({"inventory", "pressure"} <= set(p["tasks"]))

    def test_power_plant_ownership(self):
        row = self.data["power-plant"]
        prefix = "hub:" + row["folder"] + "/"
        for stage in row["stages"]:
            self.assertTrue(self.builders[stage].startswith(prefix + "geometry/"), stage)
        for name in ("geometry/turbine-layout.json", "geometry/turbine_piping.py",
                     "calculations/power-cycle/motor-equipment-sizing.json"):
            plan = self.plan(prefix + name)
            self.assertEqual(plan["roots"], ["turbine-d096"])
            self.assertIn("plant", plan["build"])
            self.assertIn("turbine", plan["tasks"])
        for name in ("geometry/turbine_layout.py", "calculations/power-cycle/reheat_model.py"):
            self.assertIn("turbine", self.plan(prefix + name)["tasks"])

    def test_turbine_interface_reaches_both_buildings(self):
        p = self.plan("hub:power-plant/geometry/turbine_interface.py")
        self.assertEqual(set(p["roots"]), {"gallery-d096", "turbine-d096"})

    def test_inventory_result_flows_to_storage_and_pump(self):
        p = self.plan("hub:heat-transport/coolant-storage/calculations/coolant-inventory-results.json")
        self.assertFalse(p["geometry_only"])
        self.assertEqual(p["roots"], ["coolant-storage"])
        self.assertNotIn("inventory", p["tasks"])
        for key in ("pump", "tank", "pressure", "gallery", "coastdown"):
            self.assertIn(key, p["tasks"])

    def test_calculation_only(self):
        p = self.plan("hub:heat-transport/coolant-pump/calculations/modular-pump/study.py")
        self.assertFalse(p["build"])
        self.assertIn("pressure", p["tasks"])
        self.assertNotIn("inventory", p["tasks"])

    def test_standalone_pump(self):
        p = self.plan("hub:heat-transport/coolant-pump/geometry/build_salt_pump.py")
        self.assertEqual(list(p["build"]), ["pump", "circulation", "install-gallery", "pumps", "insulation", "plant"])
        self.assertEqual(p["tasks"]["routes"]["via"], ["stage pump"])
        for task in ("routes", "fit", "inventory", "pump", "pressure", "coastdown", "balance",
                     "pedestal", "pump_sheets", "seals", "pid", "gallery", "tank"):
            self.assertIn(task, p["tasks"])
        self.assertNotIn("sizing", p["tasks"])
        self.assertNotIn("turbine", p["tasks"])
        self.assertEqual(list(p["tasks"])[-1], "summary")

    def test_routing_and_shared_pump_row(self):
        for script in ("coolant_routes", "coolant_interface", "build_coolant_circulation"):
            p = self.plan(f"hub:heat-transport/coolant-circuit/geometry/{script}.py")
            self.assertEqual(p["roots"], ["circulation"])
            self.assertIn("routes", p["tasks"])
            self.assertNotIn("pedestal", p["tasks"])
            self.assertNotIn("pump", p["build"])
        row = self.plan("hub:heat-transport/coolant-pump/geometry/pump_row.py")
        self.assertEqual(set(row["roots"]), {"gas-services", "gallery-d096", "pump"})
        self.assertIn("seals", row["tasks"])
        self.assertIn("pedestal", self.plan("hub:heat-transport/coolant-pump/geometry/coolant_pump_fit.py")["tasks"])
        self.assertEqual(set(self.plan("hub:heat-transport/coolant-circuit/geometry/coolant_headers.py")["roots"]),
                         {"gallery-d096", "circulation"})

    def test_local_seals_and_shared_gas_have_distinct_builds(self):
        for source, start in (("hub:heat-transport/coolant-pump/geometry/build_gallery_pumps.py", "pumps"),
                              ("hub:site/gas-services/geometry/gas_interface.py", "gas-services"),
                              ("hub:site/gas-services/geometry/build_gas_services.py", "gas-services")):
            p = self.plan(source)
            self.assertEqual(p["roots"], [start])
            self.assertEqual(set(p["tasks"]), {"seals", "pid", "summary"})
            self.assertNotIn("pump", p["build"])

    def test_saved_routes_and_pressure(self):
        p = self.plan("hub:heat-transport/coolant-pump/calculations/modular-pump/routes.json")
        self.assertFalse(p["build"])
        for key in ("inventory", "pump", "coastdown"):
            self.assertIn(p["files"][0], p["tasks"][key]["via"])
        p = self.plan("hub:heat-transport/coolant-circuit/calculations/coolant-pressure-results.json")
        self.assertIn("adoption", p["tasks"])
        self.assertIn("balance", p["tasks"])
        self.assertNotIn("pressure", p["tasks"])
        self.assertFalse(p["build"])

    def test_shared_record_and_pinned_sources(self):
        p = self.plan("hub:heat-transport/coolant-circuit/parameters.toml")
        self.assertEqual(set(p["roots"]), {"lower", "pump"})
        reader = self.plan("hub:design/engineering/fast_salt_engineering/circulation.py")
        self.assertEqual(set(reader["roots"]), {"gallery-d096", "pump"})
        for task in ("sizing", "inventory", "pump", "pressure", "coastdown", "balance", "pid"):
            self.assertIn(task, p["tasks"])
        basis = tomllib.loads((register.HUB / register.coolant_audit.BASIS).read_text())
        for source in basis["sources"].values():
            self.assertIn("adoption", self.plan("hub:" + source["path"])["tasks"])
        p = self.plan("hub:design/pids/coolant-system/coolant-gallery.toml")
        self.assertEqual(set(p["roots"]), {"reactor-site", "gas-services"})
        self.assertIn("pressure", p["tasks"])

    def test_thermal_and_report_edits_are_scoped(self):
        base = "hub:heat-transport/coolant-pump/calculations/modular-pump/"
        for source, expected in (("cooling.py", {"pedestal", "pump_sheets", "summary"}),
                                 ("julia-trial/report.qmd", {"balance", "summary"}),
                                 ("coastdown.py", {"coastdown", "pump_sheets", "passages", "summary"})):
            p = self.plan(base + source)
            self.assertFalse(p["build"])
            self.assertEqual(set(p["tasks"]), expected)
        for file in (register.HUB / register.coolant_audit.PUMP).glob("*.py"):
            self.assertFalse(self.plan(base + file.name)["unmapped"])

    def test_differences_and_missing_values_are_visible(self):
        # Copy just the selected files under test. The originals stay untouched.
        with tempfile.TemporaryDirectory() as tmp:
            hub = Path(tmp) / "fastSalt"
            models = hub / "geometry"
            def change(root, file, old, new):
                target = (hub if root == register.HUB else models) / file
                target.parent.mkdir(parents=True, exist_ok=True)
                text = (root / file).read_text()
                self.assertIn(old, text)
                target.write_text(text.replace(old, new, 1))
            # Small fixture consisting only of the audited sources.
            basis = tomllib.loads((register.HUB / register.coolant_audit.BASIS).read_text())
            pressure = json.loads((register.HUB / "heat-transport/coolant-circuit/calculations/coolant-pressure-results.json").read_text())
            paths = {r["path"] for r in basis["sources"].values()} | set(pressure["sources"])
            paths.update(["heat-transport/coolant-circuit/geometry/coolant_headers.py",
                          "heat-transport/coolant-pump/geometry/pump_row.py",
                          "heat-transport/coolant-pump/geometry/coolant_pump_fit.py",
                          "heat-transport/coolant-pump/geometry/build_salt_pump.py",
                          "design/engineering/insulation.toml", register.coolant_audit.CORE, register.coolant_audit.STORAGE,
                          register.coolant_audit.INSTALLED,
                          register.coolant_audit.BASIS, "design/pids/coolant-system/coolant-gallery.toml",
                          "heat-transport/coolant-storage/calculations/coolant_inventory.py",
                          "heat-transport/steam-generator-gallery/calculations/gallery_branches.py",
                          "heat-transport/steam-generator-gallery/calculations/modular-generator/gallery_check.py"])
            paths.update(str(p.relative_to(register.HUB)) for p in
                         (register.HUB / register.coolant_audit.PUMP).iterdir() if p.suffix in (".md", ".py"))
            for path in paths:
                (hub / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(register.HUB / path, hub / path)
            (models / "models").mkdir(parents=True, exist_ok=True)
            shutil.copyfile(self.models / "models/wistr_site.py", models / "models/wistr_site.py")
            def issues():
                return {key for key, _, items in register.coolant_audit.compare(hub, models) if items}
            self.assertEqual(issues(), set())
            result = hub / register.coolant_audit.INSTALLED
            prior = result.read_text()
            changed = json.loads(prior)
            changed["inventory"]["nominal"]["margin_m3"] += 1
            result.write_text(json.dumps(changed))
            self.assertEqual(issues(), {"TK-401 storage", "Shared source revisions"})
            changed = json.loads(prior)
            changed["hydraulic"]["current"]["electric_MW"] += 0.1
            result.write_text(json.dumps(changed))
            self.assertEqual(issues(), {"Pressure references", "Shared source revisions"})
            result.write_text(prior)
            storage = hub / register.coolant_audit.STORAGE
            original = storage.read_text()
            storage.write_text(original.replace("0.20", "0.30"))
            self.assertEqual(issues(), {"TK-401 storage"})
            self.assertIn("below the requirement", str(register.coolant_audit.compare(hub, models)))
            storage.write_text(original.replace("723.15", "720.15"))
            self.assertEqual(issues(), {"Coolant inventory"})
            storage.write_text(original)
            source = hub / register.coolant_audit.BASIS
            source.write_text(source.read_text().replace("value = 1.425", "value = 1.400"))
            self.assertEqual(issues(), {"Pipe sizes", "Routes and pump row", "Shared source revisions"})
            change(register.HUB, "heat-transport/coolant-pump/geometry/pump_row.py", "6.3702", "6.3712")
            source.write_text(source.read_text().replace("shaft_id_mm = 150", "shaft_id_mm = 152")
                              .replace("value = 18500", "value = 18501")
                              .replace("spacer_height_mm = 110", "spacer_height_mm = 111"))
            change(register.HUB, "design/pids/coolant-system/coolant-gallery.toml",
                   'bias_pressure_reference = "gauge"', 'bias_pressure_reference = "absolute"')
            self.assertEqual(issues(), {"Routes and pump row", "Shaft and speed", "Shared source revisions",
                                       "Operating inputs", "Pressure references", "Pipe sizes", "Pedestal spacers"})
            change(register.HUB, "heat-transport/coolant-pump/geometry/pump_row.py", "PUMP_X", "RENAMED_X")
            self.assertEqual(issues(), {"Coolant audit incomplete"})

    def test_multiple_roots_and_shared_descendants(self):
        p = self.plan("hub:heat-transport/steam-generator/geometry/sg_dimensions.py", "hub:heat-transport/coolant-circuit/geometry/coolant_headers.py")
        self.assertEqual(p["roots"], ["tube-layout", "circulation"])
        self.assertEqual(p["build"]["install-gallery"], ["gallery-d096", "circulation"])
        self.assertEqual(len(p["build"]), 15)
        text = impact.report(p, self.data, "Mixed inputs")
        self.assertIn("plant --check", text)
        self.assertNotIn("--from", text)

    def test_unmapped_and_historical_are_visible(self):
        names = ["hub:unknown.md", self.builders["ten"]]
        p = self.plan(*names)
        self.assertEqual(p["unmapped"], sorted(names))
        self.assertFalse(p["build"])
        self.assertFalse(self.plan()["tasks"])

    def test_bad_edges_fail(self):
        for graph in ({"a": ["a"]}, {"a": ["b"]}, {"a": ["b"], "b": ["a"]}):
            with self.assertRaises(ValueError):
                impact.ordered(graph, ["a"])
        files = register.model_files(self.models)
        for attr, value in [("owner", "absent"), ("inputs", ["hub:missing"]), ("after", ["summary"]),
                            ("stages", ["ten"]), ("inputs", ["models:missing.py"])]:
            rules = deepcopy(self.rules)
            rules["work"]["pump"][attr] = value
            with self.subTest(attr=attr), self.assertRaises(ValueError):
                impact.validate(rules, self.data, self.current, files, register.HUB)

    def test_json_cli(self):
        raw = subprocess.check_output([sys.executable, "-B", str(register.HERE / "register.py"),
                                       "impact", "access", "--json"])
        self.assertEqual(json.loads(raw)["roots"], ["module"])

    def test_git_change_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                subprocess.run(["git", "-C", tmp, *args], check=True, capture_output=True)
            git("init", "-q")
            for name in (".gitignore", "old", "removed", "edited", "staged"):
                (root / name).write_text("ignored\n")
            git("add", ".")
            git("-c", "user.email=test@example.org", "-c", "user.name=Test",
                "-c", "commit.gpgsign=false", "commit", "-qm", "fixture")
            self.assertFalse(impact.changed(root, "HEAD"))
            git("mv", "old", "new name")
            (root / "removed").unlink()
            for name in ("ignored", "edited", "staged", "other"):
                (root / name).write_text("new")
            git("add", "staged")
            self.assertEqual(impact.changed(root, "HEAD"),
                             {"old", "new name", "removed", "edited", "staged", "other"})

    def test_repository_paths(self):
        self.assertEqual(register.MODELS, register.HUB / "geometry")
        self.assertEqual(impact.selector("heat-transport/steam-generator/geometry/sg_dimensions.py"),
                         "hub:heat-transport/steam-generator/geometry/sg_dimensions.py")
        self.assertEqual(impact.selector("design/file.toml#value"), "hub:design/file.toml#value")
        self.assertEqual(impact.selector("heat-transport/coolant-pump/geometry/pump_row.py"), "hub:heat-transport/coolant-pump/geometry/pump_row.py")

    def test_matches_local_model_planner(self):
        for stage in self.current:
            text = subprocess.check_output([sys.executable, "-B", "scripts/rebuild_plant.py",
                                            "plant", "--from", stage], cwd=self.models, text=True)
            expected = re.findall(r"^ *[0-9]+ +([a-z0-9-]+) +", text, re.M)
            self.assertEqual(list(self.plan(self.builders[stage])["build"]), expected, stage)


if __name__ == "__main__":
    unittest.main()
