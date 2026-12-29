import math
from pathlib import Path
import sys
import unittest
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import build


class Library(unittest.TestCase):
    def test_inventory(self):
        rows = list(build.records())
        self.assertEqual(len(rows), len({r['id'] for r in rows}))
        self.assertEqual(len(rows), len({r['name'] for r in rows}))
        for r in rows:
            self.assertRegex(r['id'], r'^[a-z][a-z0-9-]{1,63}$')
            self.assertTrue(r['id'].startswith(r['source_id'] + '-'))
            url = urlparse(r['source'])
            self.assertIn(url.hostname, {'research.fs.usda.gov', 'github.com'})
            self.assertEqual(url.scheme, 'https')
            self.assertTrue(0 < r['density_kg_m3'] < 30000)
            self.assertTrue(all(math.isfinite(x) for x in r.values() if type(x) in (float, int)))
            if 'poisson' in r:
                self.assertTrue(-1 < r['poisson'] < .5)
            if 'young_GPa' in r:
                self.assertGreater(r['young_GPa'], 0)
            if 'yield_MPa' in r and 'ultimate_MPa' in r:
                self.assertLessEqual(r['yield_MPa'], r['ultimate_MPa'])
            if r['source_id']=='emd':
                self.assertEqual(set(r['refs']), {k for k,v in r.items() if type(v) in (int,float)})
            if r['source_id']=='fpl':
                self.assertAlmostEqual(r['density_kg_m3'],1120*r['specific_gravity'])
            if r['source_id']=='fdm' or r.get('directional'):
                self.assertIsNone(build.elasticity(r))
            self.assertAlmostEqual(build.solid(r)['params']['density_g_cm3']*1000,r['density_kg_m3'])

    def test_export(self):
        rows = list(build.records())
        names = [s['params']['name'] for s in build.field(rows)[1:]]
        self.assertEqual(len(names),len(set(names)))
        self.assertEqual(len(names),sum(build.elasticity(r) is not None for r in rows))
        for r in rows:
            if 'estimated_LRT' not in r:
                continue
            field, solid = build.elasticity(r, True), build.elasticity(r)
            a,b,c = field['young']
            self.assertGreater(min(a,b,c,*field['shear']),0)
            u,v,w = field['poisson']
            self.assertAlmostEqual(v*c/a,solid['poisson_ratios'][2])
            self.assertEqual(field['shear'],[solid['shear_moduli_pa'][i] for i in (0,2,1)])
            self.assertGreater(1-u*u*b/a,0)
            self.assertGreater(1-u*u*b/a-v*v*c/a-w*w*c/b-2*u*v*w*c/a,0)

    def test_observations(self):
        credits = (ROOT / 'data/CREDITS.md').read_text(encoding='utf8')
        for r in build.read('experiments'):
            self.assertIn(r['source'], credits)
            self.assertTrue(r['locator'])
            self.assertEqual(r['unit'],'MPa')
            for mode in ('tensile','compressive','flexural'):
                x,s = r[mode+'_modulus'],r[mode+'_sd']
                self.assertTrue(x is None or 0 < x < 1e6)
                self.assertTrue(s is None or (x is not None and 0 <= s < 1e6))


if __name__ == '__main__':
    unittest.main()
