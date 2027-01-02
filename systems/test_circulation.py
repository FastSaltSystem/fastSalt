"""Check the shared engineering inputs without running solvers or Blender."""
from copy import deepcopy
from pathlib import Path
import sys
import tempfile
import tomllib
import unittest

HUB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HUB / 'design/engineering'))
from fast_salt_engineering import circulation, coolant


class CirculationTests(unittest.TestCase):
    def setUp(self):
        self.record = tomllib.loads(circulation.DEFAULT_MODEL.read_text())

    def test_one_edit_reaches_studies_and_both_legs(self):
        record = self.record
        record['specifications']['common']['bore']['value'] = 1.45
        record['gallery']['branch_bore_mm'] = 950
        record['cases']['normal']['total_mass_flow']['value'] = 18000
        inputs = circulation.from_record(record)
        self.assertEqual(inputs.flow, 6000)
        self.assertEqual(inputs.branch, .95)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'model.toml'
            # Keep the published file and its pinned worksheets untouched.
            path.write_text(circulation.DEFAULT_MODEL.read_text()
                            .replace('value = 1.425', 'value = 1.45')
                            .replace('branch_bore_mm = 1000', 'branch_bore_mm = 950')
                            .replace('value = 18500', 'value = 18000'))
            self.assertEqual(circulation.load(path), inputs)
            model = coolant.resolve(tomllib.loads(path.read_text()))
        projection = coolant.pid_projection(model)
        for side, line in (('hot', 'L-101'), ('cold', 'L-201')):
            self.assertEqual(coolant.pipe_specs(model)[side]['bore'], inputs.main)
            self.assertEqual(projection['lines'][line]['bore_mm'], inputs.main * 1000)
            self.assertEqual(projection['lines'][line+'A']['bore_mm'], inputs.branch * 1000)
        self.assertEqual(coolant.value(model, 'mass_flow'), inputs.flow)

    def test_input_fingerprint_excludes_result_pins(self):
        original = circulation.from_record(self.record)
        self.record['sources']['gallery_results']['sha256'] = '0' * 64
        self.record['gallery']['circuits']['101']['pump_rise_Pa'] += 1
        self.assertEqual(original.fingerprint(), circulation.from_record(self.record).fingerprint())
        self.record['hydraulics']['branch_k'] += .1
        self.assertNotEqual(original.fingerprint(), circulation.from_record(self.record).fingerprint())

    def test_reject_conflicting_dimensions_and_bad_units(self):
        for section, key, value in (
                ('pump_geometry', 'shaft_id_mm', 300), ('pump_geometry', 'spacer_count', 16.5),
                ('hydraulics', 'main_k', float('nan')), ('gallery', 'branch_bore_mm', 1500),
                ('specifications.hot', 'wall', {}), ('cases.normal', 'mass_flow', {}),
                ('cases.normal.hot_temperature', 'unit', 'C')):
            with self.subTest(key=key), self.assertRaises(ValueError):
                record = deepcopy(self.record)
                target = record
                for name in section.split('.'):
                    target = target[name]
                target[key] = value
                circulation.from_record(record)
