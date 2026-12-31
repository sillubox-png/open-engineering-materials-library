"""Build offline previews and explicit adapter inputs. No network required."""
from pathlib import Path
import argparse
import json
import math
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'build'
SOURCES = {'kc': 'Apache-2.0', 'emd': 'CC-BY-4.0',
           'fdm': 'CC0-1.0', 'fpl': 'LicenseRef-USGov'}
TITLES = {'kc': 'KittyCAD material-properties, converted to SI',
          'emd': 'Scott Roberts, Engineering Materials Database, selected fields',
          'fdm': 'UltiMaker fdm_materials, filament density',
          'fpl': 'D. Kretschmann, USDA FPL Wood Handbook ch. 5, estimates at 12% MC'}


def read(name):
    return json.loads((ROOT / 'data' / (name + '.json')).read_text(encoding='utf8'))


def validate_evidence(item):
    keys = {k for k, v in item.items() if type(v) in (float, int)}
    keys.update('estimated_LRT.' + k for k in item.get('estimated_LRT', {}))
    if set(item['evidence']) != keys:
        raise ValueError(f"Evidence mismatch for {item['id']}")
    for key, evidence in item['evidence'].items():
        if evidence['kind'] not in EVIDENCE_KINDS:
            raise ValueError(f"Unsupported evidence for {item['id']} / {key}")
        if evidence['kind'] in ('checked_reference', 'corroborated', 'range_selection') and not evidence.get('source'):
            raise ValueError(f"Missing comparison link for {item['id']} / {key}")


EVIDENCE_KINDS = frozenset(json.loads((ROOT / 'schema.json').read_text(encoding='utf8'))
                           ['properties']['records']['items']['properties']['evidence']
                           ['additionalProperties']['properties']['kind']['enum'])


def records():
    excluded = set(read('review')['withheld_ids'])
    for key, license_id in SOURCES.items():
        bundle = read(key)
        if (bundle['source_id'], bundle['license']) != (key, license_id):
            raise ValueError(f'Source identity mismatch for {key}')
        for item in bundle['records']:
            validate_evidence(item)
            if item['id'] in excluded:
                raise ValueError(f"Withheld record {item['id']}")
            yield dict(item, source_id=key, license=license_id)


def elasticity(r, field=False):
    if 'estimated_LRT' in r:
        m = r['estimated_LRT']
        e = [m['E' + i + '_MPa'] * 1e6 for i in 'LRT']
        g = [m['G' + i + '_MPa'] * 1e6 for i in ['LR', 'RT', 'TL']]
        v = [m['nu' + i] for i in ['LR', 'RT', 'TL']]
        if field:
            return dict(type='engineering_constants', young=e, shear=[g[0], g[2], g[1]],
                        poisson=[v[0], v[2] * e[0] / e[2], v[1]])
        return dict(symmetry='orthotropic', axes='wood_lrt', young_moduli_pa=e,
                    shear_moduli_pa=g, poisson_ratios=v)
    if 'young_GPa' in r and 'poisson' in r and not r.get('directional'):
        if field:
            return dict(type='isotropic', young=r['young_GPa'] * 1e9, poisson=r['poisson'])
        return dict(symmetry='isotropic', young_modulus_pa=r['young_GPa'] * 1e9,
                    poisson_ratio=r['poisson'])


def command(action, **params):
    return dict(command=action, params=params)


def solid(r):
    key = r['source_id']
    conditions = {'state': r.get('condition', r['group'])}
    if key == 'fpl':
        conditions.update(moisture_dry_basis_kg_kg=.12, state='Clear wood, estimated density and elastic constants')
    src = dict(id=key, title=TITLES[key], kind='public_reference',
               license=r['license'], reference=r['source'])
    data = [dict(kind='density', kg_m3=r['density_kg_m3'])]
    if elasticity(r):
        data.append(dict(kind='elasticity', model=elasticity(r)))
    props = [dict(source_id=key, conditions=conditions, data=d) for d in data]
    families = {'Engineering metals': 'metal', 'Wood products': 'wood',
                'Polymers': 'polymer', 'Elastomers': 'polymer'}
    family = {'kc': 'metal', 'fpl': 'wood', 'fdm': 'polymer'}.get(key, families.get(r['group'], 'other'))
    card = dict(schema_version=1, designation=r['name'], family=family,
                sources=[src], properties=props)
    return command('material.create', name=r['name'], density_g_cm3=r['density_kg_m3']/1000,
                   physical_card=card)


def field(rows):
    steps = [command('model.units', system='m-kg-s-N-Pa', temperature='K')]
    for r in rows:
        model = elasticity(r, True)
        if model:
            steps.append(command('model.material.create', name=r['id'].replace('-', '_'),
                                 density=r['density_kg_m3'], elastic=model))
    return steps


def write(name, obj):
    (OUT / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False)
                            + '\n', encoding='utf8')


def equivalent(actual, expected):
    """Allow serializer null defaults and floating-point round trips."""
    if isinstance(expected, dict):
        return (isinstance(actual, dict)
                and all(v is None or k in expected for k, v in actual.items())
                and all(k in actual and equivalent(actual[k], v) for k, v in expected.items()))
    if isinstance(expected, list):
        return (isinstance(actual, list) and len(actual) == len(expected)
                and all(equivalent(a, b) for a, b in zip(actual, expected)))
    if type(expected) in (float, int):
        return type(actual) in (float, int) and math.isclose(actual, expected, rel_tol=1e-12)
    return actual == expected


def build(cli=None):
    OUT.mkdir(exist_ok=True)
    rows = list(records())
    steps = field(rows)
    write('fieldcraft.json', steps)
    write('mapping.json', {r['id'].replace('-', '_'): r['name'] for r in rows if elasticity(r)})
    write('evidence.json', {
        r['id']: dict(name=r['name'], source=r['source'], license=r['license'],
                      fieldcraft=r['id'].replace('-', '_') if elasticity(r) else None,
                      refs=r.get('refs', {}), evidence=r['evidence'])
        for r in rows
    })
    for key in SOURCES:
        selected = [r for r in rows if r['source_id'] == key]
        commands = [solid(r) for r in selected]
        commands.append(command('library.export', path=key+'.json', id='oeml.'+key,
                                name='OEML preview '+key.upper(), overwrite=True))
        batch = dict(commands=commands)
        write('create-'+key+'.json', batch)
        if cli:
            subprocess.run([cli, 'run', '-'], cwd=OUT, input=json.dumps(batch),
                           encoding='utf8', check=True, stdout=subprocess.DEVNULL)
            catalog = json.loads((OUT / (key+'.json')).read_text(encoding='utf8'))
            entries = [e['definition']['value'] for e in catalog['entries']
                       if e['definition']['kind'] == 'material']
            if sorted(e['name'] for e in entries) != sorted(r['name'] for r in selected):
                raise ValueError('Catalog membership mismatch')
            expected = {c['params']['name']: c['params'] for c in commands[:-1]}
            for e in entries:
                params = expected[e['name']]
                if abs(e['density_g_cm3'] - params['density_g_cm3']) > 1e-10:
                    raise ValueError(e['name'])
                if not equivalent(e['physical_card']['properties'], params['physical_card']['properties']):
                    raise ValueError('Physical properties changed for ' + e['name'])
    template = (ROOT / 'tools' / 'browser.html').read_text(encoding='utf8')
    data = json.dumps([dict(r, model=(elasticity(r) or {}).get('symmetry','density'))
                       for r in rows], ensure_ascii=False).replace('<', r'\u003c')
    changes = json.dumps(read('review')['changes'], ensure_ascii=False).replace('<', r'\u003c')
    html = template.replace('/*ROWS*/', data).replace('/*CHANGES*/', changes)
    (OUT / 'Browse.html').write_text(html, encoding='utf8')
    for name in ['NOTICE.md','LICENSE']:
        shutil.copyfile(ROOT / name, OUT / name)
    (OUT / 'data').mkdir(exist_ok=True)
    shutil.copyfile(ROOT / 'data/CREDITS.md', OUT / 'data/CREDITS.md')
    shutil.copyfile(ROOT / 'data/review.json', OUT / 'data/review.json')
    shutil.copytree(ROOT / 'licenses', OUT / 'licenses', dirs_exist_ok=True)
    print(f'{len(rows)} catalog entries, {len(steps)-1} elastic definitions')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--solidcraft', help='Path or command name of installed SolidCraft CLI')
    build(parser.parse_args().solidcraft)
