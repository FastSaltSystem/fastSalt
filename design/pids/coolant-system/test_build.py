"""Checks for edit mistakes that could make the drawing disagree with its data."""
import copy, csv, json, tempfile, unittest
from xml.etree import ElementTree
from pathlib import Path
import build

class ModelWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.model=build.load(build.ROOT/'coolant-gallery.toml')
        self.layout=build.load(build.ROOT/'gallery-layout.toml')

    def test_storage_inputs(self):
        tank=self.model["equipment"]["TK-401"]
        self.assertEqual((tank["bare_diameter_m"],tank["bare_height_m"]),(12,16))
        study=build.ROOT.parents[2]/"heat-transport/steam-generator/calculations/installed-hydraulics/results.json"
        self.assertAlmostEqual(tank["working_m3"],json.loads(study.read_text())["inventory"]["working_m3"])
        self.assertEqual(self.model["equipment"]["TK-401"]["radial_insulation_mm"], 350)
        self.assertIn("storage_sha256", self.model["shared_provenance"])
        view = build.parse((build.ROOT/"coolant-gallery.toml").read_text())
        source = build.shared_coolant.read()
        with tempfile.TemporaryDirectory() as tmp:
            storage = Path(tmp)/"coolant-storage.toml"
            basis = build.ROOT.parents[2]/"heat-transport/coolant-storage/parameters.toml"
            storage.write_text(basis.read_text().replace("0.350", "0.360").replace("12.0", "12.5"))
            model = build.shared_coolant.merge_pid(view, source, storage)
            self.assertEqual(model["equipment"]["TK-401"]["radial_insulation_mm"], 360)
            self.assertGreater(model["equipment"]["TK-401"]["working_m3"],tank["working_m3"])
            view["equipment"]["TK-401"]["radial_insulation_mm"] = 350
            with self.assertRaisesRegex(ValueError, "override"):
                build.shared_coolant.merge_pid(view, source, storage)

    def test_return_cannot_join_clean_nitrogen(self):
        self.model['lines']['G-403']['to']='B-602.nitrogen_makeup'
        with self.assertRaisesRegex(build.ModelError,'G-403: gas interface'):
            build.validate(self.model,self.layout)

    def test_return_is_outgoing_and_process_header_stays_bidirectional(self):
        for tag,direction in [('G-403','bidirectional'),('G-400','from_to')]:
            model=copy.deepcopy(self.model)
            model['lines'][tag]['flow_direction']=direction
            with self.assertRaisesRegex(build.ModelError,tag):
                build.validate(model,self.layout)

    def test_control_review_uses_existing_measurements_and_pump_states(self):
        self.model['operating_states']['expansion']['pump_P401']='test direction'
        build.validate(self.model,self.layout)
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)
            build.render(self.model,self.layout,out)
            svg=(out/'FS-CS-007.svg').read_text()
            self.assertIn('Test direction',svg)
            for tag in self.model['instruments']:
                self.assertIn(tag,svg)
            for tag in self.model['relief_devices']:
                self.assertIn(tag,svg)
            self.assertIn('FS-AS-005',svg)

    def test_missing_state_purpose_rejected(self):
        del self.model['control_review']['purpose']['gas_sweep']
        with self.assertRaisesRegex(build.ModelError,'exactly one purpose'):
            build.validate(self.model,self.layout)

    def test_duplicate_review_state_rejected(self):
        self.layout['sheets'][6]['elements'][0]['state_order'].append('normal')
        with self.assertRaisesRegex(build.ModelError,'exactly one purpose'):
            build.validate(self.model,self.layout)

    def test_missing_control_review_rejected(self):
        self.layout['sheets'].pop()
        with self.assertRaisesRegex(build.ModelError,'control and protection review'):
            build.validate(self.model,self.layout)

    def test_temperature_edit_reaches_drawing_and_register(self):
        self.model['lines']['L-101']['temperature_C']=610
        build.validate(self.model,self.layout)
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp);build.render(self.model,self.layout,out)
            self.assertIn('hot salt ~610 C',(out/'FS-CS-001.svg').read_text())
            with (out/'lines.csv').open() as f:
                rows={r['tag']:r for r in csv.DictReader(f)}
            self.assertEqual(rows['L-101']['temperature_C'],'610')
            self.assertEqual(rows['L-102']['temperature_C'],'616.85')

    def test_relief_is_dedicated_and_sizing_is_unresolved(self):
        for i in (str(n)+x for n in (101,102,103) for x in 'AB'):
            line=self.model['lines'][f'L-{i}R']
            self.assertEqual(line['from'],f'SG-{i}.relief_high')
            self.assertNotEqual(line['from'],self.model['lines'][f'L-{i}G']['from'])
            self.assertIsNone(line['bore_mm'])
            self.assertIsNone(self.model['relief_devices'][f'RD-{i}']['burst_differential_pressure_Pa'])
        build.validate(self.model,self.layout)

    def test_relief_cannot_use_normal_gas_port(self):
        self.model['lines']['L-101AR']['from']='SG-101A.gas_top'
        with self.assertRaisesRegex(build.ModelError,'dedicated high SG port'):build.validate(self.model,self.layout)

    def test_relief_cannot_be_isolated_by_gas_valve(self):
        self.model['valves']['V-101AG']['line']='L-101AR'
        with self.assertRaisesRegex(build.ModelError,'isolation valve'):build.validate(self.model,self.layout)

    def test_relief_symbol_cannot_disappear(self):
        self.layout['sheets'][4]['elements']=[e for e in self.layout['sheets'][4]['elements'] if e.get('tag')!='RD-101A']
        with self.assertRaisesRegex(build.ModelError,'Missing or extra drawn relief_devices'):build.validate(self.model,self.layout)

    def test_unknown_port_rejected(self):
        self.model['lines']['L-101']['to']='SG-101A.nonexistent'
        with self.assertRaisesRegex(build.ModelError,'unknown endpoint'):build.validate(self.model,self.layout)

    def test_valid_rewire_requires_layout_change(self):
        self.model['lines']['L-101']['to']='H-102.main'
        with self.assertRaisesRegex(build.ModelError,'incorrect gallery path'):build.validate(self.model,self.layout)

    def test_measurement_reassignment_requires_correct_tap(self):
        self.model['instruments']['TT-101H']['on']='L-102'
        with self.assertRaisesRegex(build.ModelError,'not on its model line'):build.validate(self.model,self.layout)

    def test_duplicate_toml_table_is_not_silently_overwritten(self):
        with self.assertRaisesRegex(build.ModelError,'Invalid TOML'):
            build.parse('[equipment.P-101]\nname="First"\n[equipment.P-101]\nname="Second"\n')

    def test_unresolved_values_are_restored_without_changing_types(self):
        data=build.parse('[lines.L-401]\nod_mm=50.0\nheated=true\nunresolved_fields=["wall_mm"]\n')
        self.assertEqual(data['lines']['L-401'], {'od_mm':50.0,'heated':True,'wall_mm':None})

    def test_assigned_value_cannot_also_be_unresolved(self):
        with self.assertRaisesRegex(build.ModelError,'both assigned and unresolved'):
            build.parse('wall_mm=3\nunresolved_fields=["wall_mm"]\n')

    def test_missing_information_requires_explicit_unresolved_status(self):
        del self.model['lines']['L-401']['wall_mm']
        with self.assertRaisesRegex(build.ModelError,'missing wall_mm'):build.validate(self.model,self.layout)

    def test_inconsistent_bore_and_wall_rejected(self):
        self.model['lines']['L-101']['wall_mm']=30
        with self.assertRaisesRegex(build.ModelError,'bore .*wall must equal OD'):build.validate(self.model,self.layout)

    def test_layout_only_change_keeps_engineering_data(self):
        before=copy.deepcopy(self.model)
        text=next(e for e in self.layout['sheets'][0]['elements'] if e['kind']=='text')
        text['args'][0]+=2
        build.validate(self.model,self.layout)
        self.assertEqual(self.model,before)

    def test_deleted_symbol_does_not_silently_disappear(self):
        self.layout['sheets'][0]['elements']=[e for e in self.layout['sheets'][0]['elements'] if e.get('tag')!='FT-101']
        with self.assertRaisesRegex(build.ModelError,'Missing or extra drawn instruments'):build.validate(self.model,self.layout)


class GalleryTests(unittest.TestCase):
    def setUp(self):
        self.model = build.load(build.ROOT/'coolant-gallery.toml')
        self.layout = build.load(build.ROOT/'gallery-layout.toml')

    def test_pairs_and_registers(self):
        m=self.model
        counts=build.validate(m,self.layout)
        self.assertEqual(counts,dict(equipment=30,lines=56,instruments=38,valves=22,
                                     relief_devices=6,route_segments=59))
        profile = json.loads((build.ROOT.parents[2]/'heat-transport/coolant-circuit/calculations/coolant-pressure-results.json').read_text())
        self.assertEqual(profile['revision'], 'D-103')
        nominal = profile['cases']['Nominal']
        self.assertAlmostEqual(m['basis']['total_electric_MW'],nominal['total_electrical_MW'])
        self.assertAlmostEqual(m['basis']['total_electric_MW'],3.04661420)
        self.assertAlmostEqual(m['basis']['mean_head_m'],12.89692806)
        self.assertAlmostEqual(m['basis']['pump_rise_kPa'],209.47467884)
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)
            build.render(m,self.layout,out)
            pages={i:(out/f'FS-CS-00{i}.svg').read_text() for i in range(1,8)}
            with (out/'equipment.csv').open() as f:
                equipment={r['tag']:r for r in csv.DictReader(f)}
            for k,letter in enumerate('ABC',1):
                pump=equipment[f'P-10{k}']
                self.assertEqual(pump['gallery_id'],'P-'+letter)
                loop = nominal['circuits'][letter]
                for key, expected in [('head_m',loop['head_m']),
                                      ('pressure_rise_pa',loop['rise_kPa']*1000),
                                      ('shaft_kw',loop['shaft_kW']),
                                      ('electrical_kw',loop['electrical_kW']),
                                      ('suction_pressure_bar_g',loop['pressures_bar_g']['Suction']),
                                      ('discharge_pressure_bar_g',loop['pressures_bar_g']['Discharge'])]:
                    self.assertAlmostEqual(float(pump[key]),expected)
                self.assertIn(f"{loop['rise_kPa']:.1f} kPa",pages[1])
                self.assertIn(f"{loop['electrical_kW']:.0f} kW",pages[1])
                self.assertIn(f"{loop['head_m']:.2f} m",pages[1])
                for station in ['Suction','Discharge']:
                    self.assertIn(f"{loop['pressures_bar_g'][station]:.2f} bar(g)",pages[1])
                self.assertEqual(m['lines'][f'L-20{k}']['via'],[f'P-10{k}'])
                for j,x in enumerate('AB',1):
                    n=f'10{k}{x}'
                    sg=equipment['SG-'+n]
                    self.assertEqual(sg['gallery_id'],letter+str(j))
                    self.assertAlmostEqual(float(sg['duty_MWth']),250)
                    for prefix in ('1','2'):
                        tag=f'L-{prefix}0{k}'
                        self.assertEqual(m['lines'][tag]['bore_mm'],1425)
                        self.assertEqual(m['lines'][tag+x]['bore_mm'],1000)
                        self.assertIn(tag+x,pages[1])
                    for page,tags in [(1,['SG-'+n]),(3,['AC-'+n,'V-'+n+'G']),
                                      (5,['RD-'+n,'L-'+n+'R']),
                                      (7,['PT-'+n+'G','LT-'+n+'G','RD-'+n])]:
                        for tag in tags:self.assertIn(tag,pages[page])
            self.assertIn('All six SG gas valves',pages[4])
            self.assertIn('3.05 MW',pages[1])
            self.assertIn('209.5 kPa',pages[1])
            self.assertIn('12.90 m of salt',pages[1])
            bottom = sum(v['pressures_bar_g']['Bottom'] for v in nominal['circuits'].values())/3
            self.assertAlmostEqual(float(equipment['R-101']['bottom_pressure_bar_g']),bottom)
            self.assertIn(f'{bottom:.2f} bar(g) mean',pages[1])

    def test_gallery_requires_elevation_corrected_port_pressures(self):
        model = build.shared_coolant.read()
        circuit = model['gallery']['circuits']['101']
        circuit['discharge_pressure_bar_g'] = circuit['suction_pressure_bar_g']+circuit['pump_rise_Pa']/1e5
        with self.assertRaisesRegex(ValueError, 'port pressures'):
            build.shared_coolant.pid_projection(model)

    def test_pressure_reference_must_agree_with_sheet_three(self):
        self.model['gas_pressure_control']['bias_pressure_Pa'] = 50000
        with self.assertRaisesRegex(build.ModelError, 'gas bias'):
            build.validate(self.model,self.layout)

    def test_pump_seal_routes_and_references(self):
        build.validate(self.model, self.layout)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            build.render(self.model, self.layout, out)
            with (out/'lines.csv').open() as f:
                lines = {row['tag']: row for row in csv.DictReader(f)}
            pages = {i: (out/f'FS-CS-00{i}.svg').read_text() for i in (1, 3, 6, 7)}
            for i, x in enumerate('ABC', 1):
                pump = f'P-10{i}'
                self.assertIn(pump, pages[6])
                for tag, start, end in (
                    ('N-604'+x, 'H-604.'+x, pump+'.seal_supply'),
                    ('G-404'+x, pump+'.seal_return', 'H-404.'+x)):
                    line = lines[tag]
                    self.assertEqual((line['from'], line['to'], line['od_mm']), (start, end, '25'))
                    for sheet in (1, 6):
                        self.assertIn(tag, pages[sheet])
            for tag in ('N-604', 'G-404'):
                self.assertEqual(lines[tag]['od_mm'], '50')
            for sheet in (3, 6, 7):
                self.assertIn('G-404', pages[sheet])
            self.assertNotEqual(lines['G-403']['to'], lines['G-404']['to'])

    def test_mechanical_seal_regulators(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            build.validate(self.model, self.layout)
            build.render(self.model, self.layout, out)
            with (out/'valves.csv').open() as f:
                valves = {r['tag']: r for r in csv.DictReader(f)}
            sheet = (out/'FS-CS-006.svg').read_text()
            for i, suffix in enumerate('ABC', 1):
                tag = 'PDCV-604'+suffix
                self.assertIn(tag, sheet)
                self.assertEqual(valves[tag]['line'], 'N-604'+suffix)
                self.assertEqual(valves[tag]['reference_pump'], f'P-10{i}')
                self.assertEqual(valves[tag]['differential_setpoint_kPa'], 'TBD')
            controls = ElementTree.parse(out/'FS-CS-007.svg')
            self.assertIn(self.model['control_review']['seal_gas'], controls.getroot().itertext())

    def test_regulators_require_own_pump_and_supply(self):
        for key, value in [('reference_pump','P-102'), ('line','G-404A')]:
            m = copy.deepcopy(self.model)
            m['valves']['PDCV-604A'][key] = value
            with self.assertRaisesRegex(build.ModelError, 'PDCV-604A'):
                build.validate(m, self.layout)

    def test_seal_services_cannot_cross_or_reverse(self):
        for tag, key, value in [('N-604A', 'to', 'P-102.seal_supply'),
                                ('G-404C', 'from', 'P-103.seal_supply'),
                                ('G-404', 'to', 'B-404.coolant_return'),
                                ('N-604', 'from', 'H-601.coolant'),
                                ('G-404B', 'flow_direction', 'bidirectional')]:
            with self.subTest(tag=tag):
                model = copy.deepcopy(self.model)
                model['lines'][tag][key] = value
                with self.assertRaisesRegex(build.ModelError, tag):
                    build.validate(model, self.layout)

    def test_outlet_temperatures_and_common_flow(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)
            build.render(self.model,self.layout,out)
            with (out/'instruments.csv').open() as f:
                instruments={r['tag']:r for r in csv.DictReader(f)}
            self.assertEqual({k:v['on'] for k,v in instruments.items() if v['type']=='FT'},
                             {f'FT-10{i}':f'L-20{i}' for i in '123'})
            controls=(out/'FS-CS-007.svg').read_text()
            sheet=self.layout['sheets'][0]['elements']
            for i in '123':
                self.assertEqual(instruments[f'TT-10{i}C']['on'],f'L-20{i}')
                for suffix in 'AB':
                    tag=f'TT-10{i}{suffix}C'
                    line=f'L-20{i}{suffix}'
                    self.assertIn(tag,controls)
                    self.assertEqual(instruments[tag]['on'],line)
                    tap=next(e for e in sheet if e.get('tag')==tag)['args'][2:]
                    route=next(e for e in sheet if e.get('line')==line and e['kind']=='route')
                    self.assertNotIn(tap,[route['args'][0][0],route['args'][0][-1]])

    def test_outlet_sensor_cannot_move_to_mixed_return(self):
        self.model['instruments']['TT-102BC']['on']='L-202'
        with self.assertRaisesRegex(build.ModelError,'own cold outlet'):
            build.validate(self.model,self.layout)

    def test_crossed_pair_rejected(self):
        self.model['lines']['L-201B']['to']='H-202.B'
        with self.assertRaisesRegex(build.ModelError,'incorrect gallery path'):
            build.validate(self.model,self.layout)

    def test_no_silent_grouping_of_different_gas_positions(self):
        self.model['operating_states']['normal']['valves']['V-103BG']='closed'
        with self.assertRaisesRegex(build.ModelError,'six SG valve'):
            build.validate(self.model,self.layout)

    def test_relief_cannot_share_termination(self):
        self.model['lines']['L-102BR']['to']='B-501.sg102A'
        with self.assertRaisesRegex(build.ModelError,'incorrect gallery path'):
            build.validate(self.model,self.layout)

    def test_instruments_cannot_swap_vessels(self):
        self.model['instruments']['LT-101BG']['on']='AC-101A'
        with self.assertRaisesRegex(build.ModelError,'incorrect gas or relief'):
            build.validate(self.model,self.layout)

    def test_storage_modes_and_six_generator_valves(self):
        modes = self.model['operating_states']
        expected = {
            'normal': ('stopped','closed','closed','closed','open','closed'),
            'drain': ('reactor to storage','open','open','closed','open','open'),
            'refill': ('storage to reactor','open','open','closed','open','open'),
            'tank_empty': ('stopped','closed','closed','open','closed','open'),
        }
        expected.update(expansion=expected['drain'], contraction=expected['refill'],
                        gas_sweep=expected['tank_empty'])
        self.assertEqual(set(modes),set(expected))
        for key,(pump,inlet,transfer,prep,gas,tank) in expected.items():
            valves = {'V-401':inlet,'V-402':transfer,'V-403':prep,'V-402G':tank}
            valves.update({f'V-{i}{x}G':gas for i in (101,102,103) for x in 'AB'})
            self.assertEqual(modes[key]['pump_P401'],pump,key)
            self.assertEqual(modes[key]['valves'],valves,key)

if __name__=='__main__':unittest.main()
