import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import build


class Evidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r['id']: r for r in build.records()}
        cls.log = build.read('review')
        cls.extra = {r['id']: r for r in cls.log['reference_only']}

    def test_inventory(self):
        self.assertEqual(len(self.rows), 465)
        self.assertEqual(len(build.field(self.rows.values())) - 1, 163)
        self.assertEqual(len(self.log['withheld_ids']), 6)
        self.assertFalse(set(self.rows).intersection(self.log['withheld_ids']))
        self.assertEqual(set(self.extra), {i for i in self.log['withheld_ids'] if i.startswith('emd-')})
        for row in self.extra.values():
            build.validate_evidence(row)
            self.assertNotIn('density_kg_m3', row)
            self.assertIsNone(build.elasticity(row))

    def test_changes(self):
        changes = self.log['changes']
        self.assertEqual(len({(x['id'], x['field']) for x in changes}), 60)
        self.assertEqual(sum(x['issue'] != 'Unverified duplicate' for x in changes), 55)
        for x in changes:
            row = self.rows.get(x['id'], self.extra.get(x['id'], {}))
            if x['field'] != x['replacement']:
                self.assertNotIn(x['field'], row)
            if x['replacement']:
                self.assertIn(x['replacement'], row['evidence'])
            self.assertTrue(x['source'].startswith('https://'))
        for number in ('emd-58eebadfecaf', 'emd-b63d2d7863a4', 'emd-4bf2b97bd44a'):
            self.assertIsNone(build.elasticity(self.rows[number]))
        for row in self.rows.values():
            if 'compression_stress_10pct_MPa' in row:
                self.assertNotIn('compression_MPa', row)
        self.assertEqual(self.rows['emd-de8d2758251c']['bending_strength_MPa'], 25)
        self.assertIn('rupture_MPa', self.rows['emd-bd2348cd1902'])
        self.assertNotIn('yield_MPa', self.rows['emd-19da9e18fc53'])

    def test_incomplete_or_unrecognized_evidence_fails(self):
        row = copy.deepcopy(next(iter(self.rows.values())))
        row['evidence']['density_kg_m3']['kind'] = 'mystery'
        with self.assertRaises(ValueError):
            build.validate_evidence(row)
        del row['evidence']['density_kg_m3']
        with self.assertRaises(ValueError):
            build.validate_evidence(row)

    def test_companions(self):
        for row in build.read('experiments'):
            self.assertEqual(set(row['evidence']), {k for k, v in row.items() if type(v) in (float, int)})
        for curve in build.read('fatigue').values():
            self.assertIn(curve['evidence']['fatigue.curve']['kind'], ('fitted','published_fit'))
            self.assertNotIn('evidence', curve['fatigue'])
            self.assertEqual(set(curve['evidence']) - {'fatigue.curve'},
                             set(curve) - {'source','state','stress_unit','fatigue','basis',
                                           'license','attribution','series','evidence'})

    def test_export_matches_source(self):
        self.assertTrue(build.equivalent({'a': 1.0, 'extra': None}, {'a': 1}))
        self.assertFalse(build.equivalent({'a': 1, 'extra': 5}, {'a': 1}))
        self.assertFalse(build.equivalent([1, 0.3], [1, 0.32]))
