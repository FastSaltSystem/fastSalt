"""Run from fastSalt with python3 -B -m unittest discover -s systems."""
from copy import deepcopy
from pathlib import Path
import json
import re
import subprocess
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
        cls.rev = cls.data.pop("model_revision")
        cls.models = register.MODELS
        cls.current, cls.old, cls.graph, cls.builders, cls.rules = register.check(cls.data, cls.rev, cls.models)

    def plan(self, *paths):
        return impact.plan(paths, self.current, self.graph, self.builders, self.rules)

    def test_site_split(self):
        p = self.plan("models:scripts/build_site_buildings.py")
        self.assertEqual(list(p["build"]), ["site-buildings", "reactor-site", "install-gallery",
                                          "pumps", "insulation", "plant"])
        self.assertEqual(p["geometry_only"], ["site-buildings"])
        self.assertNotIn("reactor-building", p["build"])

    def test_tube_change(self):
        p = self.plan("models:scripts/sg_dimensions.py")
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

    def test_module_access_does_not_trigger_hydraulics(self):
        p = self.plan("models:scripts/build_sg_secondary_access.py")
        self.assertEqual(p["roots"], ["module"])
        self.assertEqual(set(p["tasks"]), {"access", "summary"})

    def test_inventory_result_flows_to_storage_and_pump(self):
        p = self.plan("hub:calculations/reactor/coolant-inventory-results.json")
        self.assertFalse(p["geometry_only"])
        self.assertEqual(p["roots"], ["coolant-storage"])
        self.assertNotIn("inventory", p["tasks"])
        for key in ("pump", "tank", "pressure", "gallery", "coastdown"):
            self.assertIn(key, p["tasks"])

    def test_calculation_only(self):
        p = self.plan("hub:calculations/steam-generator/modular-pump/study.py")
        self.assertFalse(p["build"])
        self.assertIn("pressure", p["tasks"])
        self.assertNotIn("inventory", p["tasks"])

    def test_multiple_roots_and_shared_descendants(self):
        p = self.plan("models:scripts/sg_dimensions.py", "models:scripts/coolant_headers.py")
        self.assertEqual(p["roots"], ["tube-layout", "circulation"])
        self.assertEqual(p["build"]["install-gallery"], ["gallery-d096", "circulation"])
        self.assertEqual(len(p["build"]), 15)
        text = impact.report(p, self.data, self.rev, "Mixed inputs")
        self.assertIn("plant --check", text)
        self.assertNotIn("--from", text)

    def test_unmapped_and_historical_are_visible(self):
        names = ["hub:unknown.md", "models:" + self.builders["ten"]]
        p = self.plan(*names)
        self.assertEqual(p["unmapped"], names)
        self.assertFalse(p["build"])
        self.assertFalse(self.plan()["tasks"])

    def test_bad_edges_fail(self):
        for graph in ({"a": ["a"]}, {"a": ["b"]}, {"a": ["b"], "b": ["a"]}):
            with self.assertRaises(ValueError):
                impact.ordered(graph, ["a"])
        files = set(register.git(self.models, "ls-tree", "-r", "--name-only", self.rev).splitlines())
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

    def test_matches_pinned_model_planner(self):
        # Use the checkout's own CLI only for this integration test, at the exact pin.
        if register.git(self.models, "rev-parse", "HEAD").strip() != self.rev:
            self.skipTest("Check out the pinned model for a runner comparison")
        for stage in self.current:
            text = subprocess.check_output([sys.executable, "-B", "scripts/rebuild_plant.py",
                                            "plant", "--from", stage], cwd=self.models, text=True)
            expected = re.findall(r"^ *[0-9]+ +([a-z0-9-]+) +", text, re.M)
            self.assertEqual(list(self.plan("models:" + self.builders[stage])["build"]), expected, stage)


if __name__ == "__main__":
    unittest.main()
