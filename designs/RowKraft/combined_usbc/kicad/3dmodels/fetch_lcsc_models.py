"""Download the RowKraft board's LCSC 3D models into 3dmodels/lcsc/ (git-ignored).

The models come from the JLCEDA/EasyEDA Official Library (https://lceda.cn/, https://easyeda.com).
JLCEDA/EasyEDA holds their copyright and does not license them for redistribution, so they are not
committed: each machine fetches its own copy. The board refers to them as ${KIPRJMOD}/3dmodels/lcsc/<name>.

  J1  LCSC C3197714  Mill-Max 897-43-004-90-000000  ->  USB-B-TH_897-43-004-90-000000.step  (about 3.2 MB)

SW1 (C5123508) has no model in the EasyEDA library; it uses the generated SW_V_SimRoller_Bottom.wrl.

Usage:  python fetch_lcsc_models.py     (downloads only the files that are missing)
"""
import sys

if any(a in ('-h', '--help') for a in sys.argv[1:]):
    print(__doc__)
    sys.exit(0)

import json
import os
import urllib.request

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lcsc')
PARTS = {'C3197714': 'USB-B-TH_897-43-004-90-000000.step'}


def get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()


def main():
    os.makedirs(HERE, exist_ok=True)
    for lcsc, name in PARTS.items():
        path = os.path.join(HERE, name)
        if os.path.exists(path):
            print('have', path)
            continue
        info = json.loads(get(f'https://easyeda.com/api/products/{lcsc}/components?version=6.4.19.5'))
        shapes = info['result']['packageDetail']['dataStr']['shape']
        uuid = next(json.loads(s.split('~', 1)[1])['attrs']['uuid'] for s in shapes if s.startswith('SVGNODE'))
        data = get(f'https://modules.easyeda.com/qAxj6KHrDKw4blvCG8QJPs7Y/{uuid}')
        if not data.startswith(b'ISO-10303-21'):
            sys.exit(f'{lcsc}: the download is not a STEP file')
        with open(path, 'wb') as f:
            f.write(data)
        print('wrote', path, len(data), 'bytes')


if __name__ == '__main__':
    main()
