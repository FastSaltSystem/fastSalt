"""Check the working drawing set in isolation without overwriting review files."""
import csv
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET


class FuelDrawingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        root = Path(__file__).resolve().parent
        folder = Path(tmp.name)
        for name in ('build.py', 'pid.toml', 'layout.toml', 'fuel-maintenance.toml'):
            shutil.copyfile(root / name, folder / name)
        shutil.copytree(root / 'sources', folder / 'sources')
        subprocess.run([sys.executable, str(folder / 'build.py')], check=True, stdout=subprocess.PIPE)
        cls.out = folder / 'outputs/current'
        cls.data = json.loads((cls.out / 'pid-checks.json').read_text())
        cls.pages = [' '.join(ET.parse(p).getroot().itertext())
                     for p in sorted(cls.out.glob('FS-FM-*.svg'))]

    def test_sheets(self):
        self.assertEqual(len(self.pages), 4)
        self.assertEqual(self.data['sheet_count'], 4)
        for n, page in enumerate(self.pages, 1):
            self.assertIn(f'SHEET {n} OF 4', page)

    def test_curved_tank_cooling_note(self):
        self.assertIn('No separate tank air ducts', self.pages[1])
        self.assertIn('12 vertical air tubes per tank', self.pages[1])
        self.assertNotIn('Fresh-air connection', self.pages[1])
        self.assertNotIn('Exhaust-air connection', self.pages[1])

    def test_selector_and_mode_distinction(self):
        with (self.out / 'operating-modes.csv').open(newline='') as f:
            modes = {r['mode']: r for r in csv.DictReader(f)}
        self.assertEqual(set(modes), {'Maintain Operation', 'Maintain Storage', 'Fill Core',
                                      'Empty Core', 'Add Fuel', 'Remove Fuel'})
        self.assertEqual(len(self.data['selector_positions']), 4)
        for name in modes:
            self.assertIn(name, self.pages[2])
        for field in ('core_selector', 'storage_selector'):
            for name in ('Maintain Operation', 'Maintain Storage'):
                self.assertEqual(modes[name][field], 'Maintain (entry)')
                self.assertIn(name, self.pages[3])
            self.assertEqual(modes['Remove Fuel'][field], 'Unassigned')

    def test_hold_entry_mapping(self):
        self.assertEqual(self.data['hold_entry_from'], {
            'maintain_operation': 'fill_core', 'maintain_storage': 'empty_core'})
        self.assertIn('Sensor thresholds unspecified', self.pages[3])
        self.assertIn('Retention unverified', self.pages[3])

    def test_normal_inventory_and_additions(self):
        with (self.out / 'operating-modes.csv').open(newline='') as f:
            modes = {r['mode']: r for r in csv.DictReader(f)}
        normal = modes['Maintain Operation']
        self.assertIn('all maintenance tanks empty', normal['objective'])
        self.assertIn('only in Add Fuel mode', normal['description'])
        self.assertIn('after maintenance', modes['Fill Core']['objective'])
        for page in self.pages[2:]:
            self.assertIn('only in Add Fuel mode', ' '.join(page.split()))
        self.assertIn('All 18 compartments must be empty', self.pages[3])
        self.assertIn('Interlock logic unspecified', self.pages[3])

    def test_lt_derived_empty_indication(self):
        pages = [' '.join(page.split()) for page in self.pages]
        title = 'Indicated empty (LT-derived)'
        self.assertEqual([n for n, page in enumerate(pages, 1) if title in page], [4])
        row = pages[3].split(title, 1)[1].split('PRESSURE CONTROL', 1)[0]
        self.assertIn('LT-FM-01 to LT-FM-18', row)
        self.assertIn('Valid LT reading below the empty threshold', row)
        self.assertIn('low-level accuracy and allowable residual inventory remain under review', row)
        self.assertNotIn('US-FM-', row)

    def test_transfer_indications_pending_review(self):
        with (self.out / 'operating-modes.csv').open(newline='') as f:
            pending = {row['mode'] for row in csv.DictReader(f)
                       if 'Completion criterion pending review' in row['description']}
        self.assertEqual(pending, {'Fill Core', 'Empty Core', 'Add Fuel'})

    def test_retired_detectors_absent_from_active_drawings_and_registers(self):
        for path in self.out.iterdir():
            if path.suffix in ('.svg', '.json', '.csv'):
                with self.subTest(file=path.name):
                    self.assertNotRegex(path.read_text().lower(),
                                        r'gd-fm-|gas_sensor|gas detector|gas detection|lt [ +]*gd|gas appears|presence of gas')

    def test_storage_region_mapping(self):
        with (self.out / 'sector-tag-schedule.csv').open(newline='') as f:
            regions = list(csv.DictReader(f))
        self.assertEqual(len(regions), 18)
        for n, row in enumerate(regions, 1):
            sector, compartment = divmod(n - 1, 3)
            self.assertEqual(row['storage'], f"TK-FM-{sector+1:02d}{'ABC'[compartment]}")
            for key, prefix in [('level_sensor', 'LT'), ('high_point_sensor', 'US'), ('transfer_line', 'F')]:
                self.assertEqual(row[key], f'{prefix}-FM-{n:02d}')

    def test_line_assumptions_by_mode(self):
        with (self.out / 'operating-modes.csv').open(newline='') as f:
            modes = {r['mode']: r['description'] for r in csv.DictReader(f)}
        self.assertIn('unfrozen transfer path', modes['Maintain Operation'])
        self.assertIn('Gas clearing', modes['Maintain Storage'])
        self.assertIn('pressure equalization between core and storage', modes['Maintain Storage'])
        page = ' '.join(self.pages[3].split())
        self.assertIn('Pressure-driven return remains a separate concern', page)
        self.assertIn('does not establish removal time', page)

    def test_storage_equalization_and_protection(self):
        protection = self.data['storage_protection']
        self.assertEqual(protection['gas_spaces'],
                         ['Core gas space', 'Storage gas space'])
        self.assertIn('MAINTAIN STORAGE ONLY', self.pages[0])
        self.assertIn('No separate high-point gas connection', self.pages[0])
        source = protection['high_point_source']
        self.assertEqual(source, 'Core gas via the fuel transfer line')
        for index in (0, 2, 3):
            text = ' '.join(self.pages[index].split())
            self.assertIn(source, text)
            self.assertNotIn('three-point', text.lower())
        for point in protection['gas_spaces']:
            self.assertIn(point, self.pages[0])
            self.assertIn(point.lower(), ' '.join(self.pages[3].split()).lower())
        with (self.out / 'operating-modes.csv').open(newline='') as f:
            modes = {r['mode']: r['description'] for r in csv.DictReader(f)}
        self.assertEqual([name for name, desc in modes.items() if 'Anti-siphon' in desc],
                         ['Maintain Storage'])
        for index in (0, 2, 3):
            self.assertIn('Anti-siphon', self.pages[index])

    def test_one_dual_indication_sensor_per_high_point(self):
        with (self.out / 'sector-tag-schedule.csv').open(newline='') as f:
            circuits = list(csv.DictReader(f))
        self.assertEqual(len(circuits), 18)
        with (self.out / 'instruments.csv').open(newline='') as f:
            sensors = {r['tag']: r for r in csv.DictReader(f) if r['tag'].startswith('US-FM-')}
        self.assertEqual(len(sensors), 3)
        for i, circuit in enumerate(circuits, 1):
            tag = f'US-FM-{i:02d}'
            self.assertEqual(circuit['high_point_sensor'], tag)
            self.assertEqual(circuit['transfer_line'], f'F-FM-{i:02d}')
            if i <= 3:
                self.assertEqual(sensors[tag]['location'], circuit['transfer_line'])
                self.assertIn('flow and liquid presence at transfer-line high point', sensors[tag]['description'])
        self.assertEqual(self.pages[0].count('Flow / Liquid presence'), 3)
        monitor = ' '.join(self.pages[3].split())
        for label in ('Flow', 'Liquid presence'):
            self.assertIn('High point / '+label+' US-FM-01 to US-FM-18', monitor)
        self.assertIn('Signal loss means unknown', monitor)

    def test_no_freeze_valve_hardware_or_controls_in_working_set(self):
        self.assertNotIn('secondary', self.data['storage_protection'])
        for path in self.out.iterdir():
            if path.suffix in ('.svg', '.json', '.csv'):
                with self.subTest(file=path.name):
                    self.assertNotRegex(path.read_text().lower(),
                                        r'freeze[ _-]valve|trace[ _-]heater|fz-fm-|ht-fm-|thaw|blocked plug')

    def test_proposed_us_lt_completion_indication_on_sheet_four(self):
        title = 'US/LT transfer completion'
        pages = [' '.join(page.split()) for page in self.pages]
        self.assertEqual([n for n, p in enumerate(pages, 1) if title in p], [4])
        row = pages[3].split(title, 1)[1].split('Backflow detection', 1)[0]
        for label in ('Fill Core, Empty Core and Add Fuel', 'proposed indication',
                      'high-point flow and liquid presence (US)',
                      "level trend in the same circuit's storage compartment (LT)",
                      'Acceptance criteria pending review', 'No automatic action assigned'):
            self.assertIn(label, row)

    def test_backflow_detection_on_sheet_four(self):
        pages = [' '.join(page.split()) for page in self.pages]
        self.assertEqual([n for n, p in enumerate(pages, 1) if 'Backflow detection' in p], [4])
        row = pages[3].split('Backflow detection', 1)[1].split('Shared equipment', 1)[0]
        for label in ('Maintain Storage only', 'flow toward the core (US)', 'falling level',
                      "same circuit's maintenance tank compartment (LT)", 'possible backflow',
                      'No automatic action specified'):
            self.assertIn(label, row)
        with (self.out / 'sector-tag-schedule.csv').open(newline='') as f:
            for circuit in csv.DictReader(f):
                number = circuit['transfer_line'].split('-')[-1]
                self.assertEqual(circuit['high_point_sensor'], 'US-FM-' + number)
                self.assertEqual(circuit['level_sensor'], 'LT-FM-' + number)

    def test_emergency_use_is_reviewed_under_empty_core(self):
        self.assertNotIn('emergency_removal', self.data['operating_modes'])
        self.assertNotIn('Emergency Fuel Removal', ' '.join(self.pages[2].split()))
        review = ' '.join(self.pages[3].split()).split('Empty Core / emergency use', 1)[1]
        for text in ('Empty Core', 'sustained gas indication at the high point (US)',
                     'transferred inventory (LT)', 'US signal loss means unknown',
                     'Missing or conflicting readings are inconclusive', 'No safety credit'):
            self.assertIn(text, review)

    def test_control_references(self):
        self.assertEqual(self.data['sector_circuits'], 18)
        for unit in self.data['shared_units']:
            for key in ('controller', 'compressor', 'pressure_sensor', 'surge_sensor'):
                self.assertIn(unit[key], self.pages[3])
        self.assertIn('No safety credit', self.pages[3])
        self.assertIn('Backflow protection unverified', self.pages[3])
        for sheet in self.data['drawings'][2:]:
            self.assertEqual(sheet['routes'], [])


if __name__ == '__main__':
    unittest.main()
