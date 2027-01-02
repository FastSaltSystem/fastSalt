"""Check the installed D-096 baseline, its shared inputs and the earlier study basis."""
import importlib.util
from pathlib import Path
import sys
import tomllib
import unittest

ENGINEERING = Path(__file__).resolve().parents[1] / "design" / "engineering"
sys.path.insert(0, str(ENGINEERING))
from fast_salt_engineering import steam_generator as sg


class SteamGeneratorTests(unittest.TestCase):
    def setUp(self):
        self.doc, self.coolant, self.insulation = [
            tomllib.loads(path.read_text())
            for path in (sg.DEFAULT_MODEL, ENGINEERING.parents[1] / "heat-transport/coolant-circuit/parameters.toml", ENGINEERING / "insulation.toml")
        ]

    def resolve(self):
        return sg.from_records(self.doc, self.coolant, self.insulation)

    def test_installed_tube_field(self):
        gen = sg.load()
        self.assertEqual((gen.banks, gen.per_loop), (6, 2))
        b = gen.bundle
        self.assertEqual((b.sections, b.parallel, b.legs_per_module), (50, 3600, 720))
        self.assertEqual((b.air_per_section, b.water_per_section), (64, 126))
        self.assertEqual((b.active_m, b.module_m, b.step_m, b.extension_m), (22.14, 2.214, 2.36, 3))

    def test_crossover_and_earlier_tee_are_distinct(self):
        gen = self.resolve()
        c = gen.crossover
        self.assertEqual((c.count, c.axis_mm, c.gas_z_mm), (30, 14126, 14493))
        self.assertAlmostEqual(gen.reference.cross_m, 1.0298)
        self.assertAlmostEqual(gen.reference.drop_m, 2.204)
        self.doc["cover"]["thickness_mm"] += 1
        changed = self.resolve()
        self.assertEqual(changed.crossover.axis_mm, c.axis_mm + 1)
        self.assertEqual(changed.reference.tee_axis_z_m, 14.006)
        self.assertEqual(changed.reference.cross_m, gen.reference.cross_m)

    def test_header(self):
        gen = self.resolve()
        self.assertEqual(gen.header.bores, (1, .9, .8, .65, .45))
        self.assertAlmostEqual(sum(sg.header_runs(gen)) + 4 * gen.header.reducer_m, 23.3)
        segments = list(sg.header_segments(gen))
        self.assertEqual([s[1] for s in segments], [b for b in gen.header.bores for _ in range(2)])

    def test_values_owned_by_other_records(self):
        self.coolant["gallery"]["branch_bore_mm"] = 1010
        self.coolant["cases"]["normal"]["generator_duty"]["value"] = 251
        self.insulation["generator"]["end_wool_mm"] = 460
        gen = self.resolve()
        self.assertEqual((gen.header.bores[0], gen.duty_W, gen.end_m), (1.01, 251e6, .466))

    def test_reject_unsupported_inputs(self):
        for group, key, value in (("bundle", "modules", 9), ("tube", "pitch_mm", 20),
                                  ("thermal", "contact_W_m2K", float("nan")),
                                  ("header", "reduced_bores_mm", [900, 900, 650, 450])):
            with self.subTest(key=key):
                old = self.doc[group][key]
                self.doc[group][key] = value
                with self.assertRaises(ValueError):
                    self.resolve()
                self.doc[group][key] = old

    @unittest.skipUnless(importlib.util.find_spec("numpy"), "The profile study needs numpy")
    def test_formed_profile_matches_counterflow_study(self):
        area, perimeter, arc = sg.formed_section(self.resolve().tube)
        self.assertAlmostEqual(area, 0.0004908636913235592, places=14)
        self.assertAlmostEqual(perimeter, 0.08529173692755548, places=12)
        self.assertAlmostEqual(arc, 34.02960899782118, places=10)
