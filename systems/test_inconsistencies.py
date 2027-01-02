"""Checks for the shared register, its two views and the TK-401 comparison."""
from copy import deepcopy
import json
from pathlib import Path
import tomllib
import unittest

if __package__:
    from . import inconsistencies as inc
else:
    import inconsistencies as inc

ROOT = Path(__file__).resolve().parents[1]


class RegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.systems = tomllib.loads((ROOT / "systems/subsystems.toml").read_text())
        cls.records = inc.load(ROOT, cls.systems)

    def test_bad_records(self):
        original = next(r for r in self.records if r["id"] == "INC-022")
        for change in (dict(id="bad"), dict(status="done"), dict(title=""),
                       dict(systems=["unknown"]), dict(sources=[]),
                       dict(sources=["README.md#no-such-section"]),
                       dict(sources=["no-file.md"]), dict(next="See INC-999999"),
                       dict(status="Correction"), dict(evidence=""), dict(closed=None)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                inc.validate([original | change], self.systems, ROOT)
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            inc.validate([original, original], self.systems, ROOT)

    def test_subsystem_links_are_open_only(self):
        for key in self.systems:
            expected = [r["id"] for r in self.records
                        if key in r["systems"] and r["status"] != "Closed"]
            self.assertEqual(inc.related(self.records, key), expected)

    def test_views_keep_closed_history(self):
        records = deepcopy(self.records)
        records[0]["title"] = "Heat < loss & flow"
        html = inc.browser(records, self.systems)
        md = inc.markdown(records, self.systems)
        self.assertIn("Heat &lt; loss &amp; flow", html)
        self.assertNotIn("@ROWS@", html)
        for record in records:
            self.assertEqual(html.count(f'id="{record["id"]}"'), 1)
            self.assertIn(f'### {record["id"]}\n', md)
        self.assertIn(f'**{sum(r["status"] != "Closed" for r in records)} open**', md)

    def test_tee_reference_and_installed_case_are_distinct(self):
        inventory = json.loads((ROOT / "heat-transport/steam-generator/calculations/installed-hydraulics/results.json")
                               .read_text())["inventory"]
        earlier = inventory["reference"]["margin_m3"]
        installed = inventory["nominal"]["margin_m3"]
        self.assertGreater(earlier, installed)
        self.assertGreater(installed, 0)
        record = next(r for r in self.records if r["id"] == "INC-001")
        self.assertEqual(record["status"], "Closed")
        self.assertIn(f"{installed:.2f} m³", record["next"])
        for path in ("design/design-basis.md", "heat-transport/coolant-storage/geometry/docs/coolant-storage-fit.md"):
            text = (ROOT / path).read_text()
            for label in ("D-092", "D-096", "inconsistencies.md#inc-001",
                          "installed-hydraulics/README.md", f"{abs(installed):.2f} m³"):
                self.assertIn(label, text, f"{path} missing {label}")


if __name__ == "__main__":
    unittest.main()
