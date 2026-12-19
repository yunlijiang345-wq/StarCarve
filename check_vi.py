"""Recompute StarCarve VI summary statistics from the public table. Python 3."""
import csv
import json
import re
import xml.etree.ElementTree as ET
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(value, why):
    if not value:
        raise ValueError(why)


def main():
    with (ROOT / 'evidence-vi.csv').open(encoding='utf-8-sig', newline='') as fp:
        table = list(csv.reader(fp))
    check(table[0] == ['frame', 'before_mm', 'after_mm', 'head_error_mm',
                       'left_local_mm', 'scope'], 'CSV columns')
    rows = [[int(n), a, b, h, local, scope] for n, a, b, h, local, scope in table[1:]]
    check([r[0] for r in rows] == list(range(1, 122)), 'Frame numbers')
    for _, a, b, h, local, scope in rows:
        check(all(D(x).is_finite() for x in (a, b, h, local or '0')), 'Finite values')
        check(D(h) >= 0 and scope in ('full', 'left', 'none'), 'Scope or error')
        check(bool(local) == (scope == 'left'), 'Local samples')
    def frames(col, limit='-0.01'):
        return [r[0] for r in rows if D(r[col]) < D(limit)]
    old, new = frames(1), frames(2)
    check(old == [14, 15, 16, 17, 33, 34, 35, 36] and not new, 'Threshold')
    check(not set([1, 25, 49, 73, 97, 121]).intersection(old), 'Six samples')
    check(len(frames(2, '0')) == 73, 'Zero threshold')
    check(min(D(r[1]) for r in rows) == D('-14.69852'), 'Minimum before')
    check([r[0] for r in rows if D(r[1]) == D('-14.69852')] == [16, 34], 'Minima')
    check(min(D(r[2]) for r in rows) == D('-0.00001'), 'Minimum after')
    check(max((D(r[3]), r[0]) for r in rows) == (D('0.0000278'), 49), 'Head')
    check(D(rows[15][4]) == D('4.08183'), 'Left foot at F16')
    check([r[0] for r in rows if r[5] == 'full'] == [1, 25, 49, 73, 97], 'Full checks')
    check([r[0] for r in rows if r[5] == 'left'] == list(range(14, 23)), 'Local checks')
    page = (ROOT / 'StarCarve-VI.html').read_text(encoding='utf-8')
    data = re.search(r'<script id="frames" type="application/json">(.*?)</script>', page)
    check(data and json.loads(data.group(1)) == rows, 'Viewer data')
    svg = (ROOT / 'jiyue-B05-steps.svg').read_text(encoding='utf-8')
    check(''.join(svg.splitlines()) in page, 'Embedded chart')
    curves = ET.fromstring(svg).findall('.//{http://www.w3.org/2000/svg}polyline')
    check(len(curves) == 2, 'Chart series')
    for col, line in enumerate(curves, 1):
        expected = ['{},{:.3f}'.format(110 + (r[0]-10)*32, 158 - 14.4*float(r[col]))
                    for r in rows[9:40]]
        check(line.attrib['points'].split() == expected, 'Chart samples')
    print('PASS 121 frames | below -0.01 mm: 8 -> 0 | below zero: {} -> 73'.format(len(frames(1,'0'))))
    print('F16/F34: -14.69852 mm | head max F49: 0.0000278 mm | scope: 5 full, 9 local, 107 unchecked')
    print('CSV, SVG and offline viewer agree. No 3D simulation was run.')


if __name__ == '__main__':
    main()
