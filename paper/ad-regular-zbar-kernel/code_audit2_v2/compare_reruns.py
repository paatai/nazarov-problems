#!/usr/bin/env python3
"""Compare the regenerated outputs in rerun/ with the stored outputs in ../code (timing lines
ignored) and check the numbers quoted in Section 14 of main.tex. Writes rerun_summary.txt."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, '..', 'code')
RERUN = os.path.join(HERE, 'rerun')
TIMING = re.compile(r'elapsed|seconds|\btime\b', re.I)
NAMES = ['touching_T4', 'touching_T4R', 'crosscheck_T4', 'multipole_check', 'compare_bounds',
         'indep_cm', 'twisted_scan_H7', 'twisted_scan_T3', 'twisted_scan_Sq4']


def body(path):
    return [l for l in open(path).read().splitlines() if not TIMING.search(l)]


def rows(path):
    out = []
    for l in open(path).read().splitlines():
        p = l.split()
        if len(p) == 6 and re.fullmatch(r'\d+\.\d+', p[0]):
            out.append([float(x) for x in p])
    return out


lines = [open(os.path.join(RERUN, 'rerun_log.txt')).read().strip(), '']
for n in NAMES:
    a, b = os.path.join(CODE, n + '.txt'), os.path.join(RERUN, n + '.txt')
    same = body(a) == body(b)
    lines.append(f'{n:18s} regenerated output identical to code/{n}.txt (timing lines aside): {same}')

cb = open(os.path.join(RERUN, 'compare_bounds.txt')).read()
lines.append('compare_bounds: ' + re.search(r'worst ratio [0-9.]+', cb).group(0) + ' (paper: at most 0.31)')

for fam, quoted in [('H7', 'scanned 0.0147..0.0194; irrational 0.0193, 0.0156, 0.0164'),
                    ('T3', 'scanned 0.0518..0.0795; irrational 0.0792, 0.0640, 0.0509'),
                    ('Sq4', '0.0032 at alpha=0, about 6% change in extrapolation')]:
    r = rows(os.path.join(RERUN, f'twisted_scan_{fam}.txt'))
    scanned = [x for x in r if abs(x[0] * 12 - round(x[0] * 12)) < 1e-3]
    irr = [x for x in r if x not in scanned]
    s = (f'{fam}: scanned ratio(extrap) {min(x[5] for x in scanned):.5f}..{max(x[5] for x in scanned):.5f}; '
         f'irrational ' + ', '.join(f'{x[5]:.5f}' for x in irr))
    if fam == 'Sq4':
        z = [x for x in r if x[0] == 0.0][0]
        s += f'; alpha=0: ratio(L) {z[4]:.5f}, extrap {z[5]:.5f}, change {100 * (z[5] / z[4] - 1):.1f}%'
    lines.append(s + f'   [paper: {quoted}]')

open(os.path.join(HERE, 'rerun_summary.txt'), 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
