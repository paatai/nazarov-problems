# Curated by Paata Ivanisvili
"""Negative tests for check3.py / check4.py and the covers.     usage: python3 negative.py 3|4 cert_files...
Every alteration makes one condition false at an exactly known place, so it has to be refused; the same alteration by a smaller
amount keeps the certificate valid and has to be accepted (0.9 of the reserve in (C); 0.2 of min(-W) on the diagonal in (E) - not 0.5,
since the reserve of (E) can be smaller at other points: N910 has 0.375 at x = 1/H* + 0.4922 b, y = 1/H*, but min(-W) = 0.762)."""
import copy
import sys
import tempfile
import json
import os
import check3
import check4
from common import *
from cover3 import cover_ok

n = int(sys.argv[1])
K = check3 if n == 3 else check4
files = sys.argv[2:]


def verdict(d, parts='ABCDE'):
    ok, msg = K.spectral(d)
    if not ok:
        return msg if msg.startswith('(') or msg.startswith('k') else '(C)'
    if 'D' in parts:
        fs, a, b = K.chart_functions(d)
        for name, f in fs:
            if K.positive(f, a, b) is None:
                return '(D) ' + name
    if 'E' in parts:
        W, A, B, D, a, b = K.quadratic_part(d)
        if check3.negativity(W, A, B, D, mono(1, 1) - mono(0, 2), a, b, mono(12, 4) if n == 3 else mono(14, 4)) is None:
            return '(E)'
    return 'PASS'


def ev(P, big, small):
    return sum((c * big ** i * small ** k for (i, k), c in P.c.items()), O)


GRID = [(fmpq(i, 16), fmpq(k, 16)) for i in range(17) for k in range(17)]


def grid_min(P, a, b, div):
    """exact minimum of P/div on a grid of the triangle"""
    return min(ev(P, a + b * t, a + b * t * s) / ev(div, a + b * t, a + b * t * s) for t, s in GRID)


def reserve_C(d):
    """exact largest q such that (C) holds with M_00 lowered by less than q: bisection with exact arithmetic"""
    lo, hi = O, I1
    for _ in range(14):
        m = (lo + hi) / 2
        e = copy.copy(d)
        e['M'] = [r[:] for r in d['M']]
        e['M'][0][0] -= m
        if K.spectral(e)[0]:
            lo = m
        else:
            hi = m
    return lo, hi


def alter(d, **kw):
    e = copy.copy(d)
    e.update(kw)
    return e


def mat(M, i, k, v):
    M = [r[:] for r in M]
    M[i][k] = M[k][i] = v
    return M


bad = 0


def report(name, what, got, must):
    global bad
    good = (got == 'PASS') == (must == 'pass')
    bad += not good
    res.append('%s: %s%s' % (what, 'accepted' if got == 'PASS' else 'refused ' + got, '' if good else '  <-- WRONG'))


for fn in files:
    name, d, res = os.path.basename(fn), K.load(fn), []
    # 1. a box that contains the unit ball, which is a solution
    report(name, 'L_2 = 1', verdict(alter(d, L2=I1)), 'fail')
    # 2. without the information from the shortest direction the ball satisfies all inequalities
    e = alter(d, omZ=O, omR=O, om=[]) if n == 3 else alter(d, om=[])
    report(name, 'all om = 0', verdict(e), 'fail')
    # 3. (C): M_00 lowered by a little more / less than the reserve
    lo, hi = reserve_C(d)
    report(name, 'M_00 - 1.01 reserve', verdict(alter(d, M=mat(d['M'], 0, 0, d['M'][0][0] - fmpq(101, 100) * hi)), 'ABC'), 'fail')
    report(name, 'M_00 - 0.9 reserve', verdict(alter(d, M=mat(d['M'], 0, 0, d['M'][0][0] - fmpq(9, 10) * lo)), 'ABC'), 'pass')
    # 4. (E): M_00 raised by more than the smallest value of -W on the diagonal x = y (there a = q = 0 is allowed)
    W, A, B, D, a, b = K.quadratic_part(d)
    m = min(-ev(W, a + b * t, a + b * t) for t in (fmpq(i, 256) for i in range(257)))
    report(name, 'M_00 + 1.01 min(-W)', verdict(alter(d, M=mat(d['M'], 0, 0, d['M'][0][0] + fmpq(101, 100) * m))), 'fail')
    report(name, 'M_00 + 0.2 min(-W)', verdict(alter(d, M=mat(d['M'], 0, 0, d['M'][0][0] + fmpq(1, 5) * m))), 'pass')
    # 5. (A), (B): one negative diagonal entry of M'
    report(name, "M'_TT < 0", verdict(alter(d, M1=mat(d['M1'], 4, 4, -abs(d['M1'][4][4]) - 1)), 'ABC'), 'fail')
    # 6. (B): kappa above the Schur complement of X at t = r = 0
    S = [[d['M1'][i][k] for k in range(1, 5)] for i in range(1, 5)]
    if n == 4:
        S[0][0] -= d['Ft']
    report(name, 'kappa too large', verdict(alter(d, kap=fmpq(101, 100) / inv_corner(S)), 'ABC'), 'fail')
    # 7. (D)
    fs, a, b = K.chart_functions(d)
    fs = dict(fs)
    div = {'C_a': mono(2, 0), 'C_g': mono(2, 2), 'S_1': mono(0, 4), 'S_2': mono(1, 2)} if n == 3 else {
        'C_al': mono(1, 0), 'C_ga': mono(0, 0), 'C_D': mono(3, 2), 'C_E': mono(3, 0), 'S_1': mono(0, 0), 'S_2': mono(1, 2)}
    where = {'C_a': ('phi', 1), 'C_g': ('phi', 1), 'S_1': ('p0', 1), 'S_2': ('q0', 1)} if n == 3 else {
        'C_al': ('ph0', 1), 'C_ga': ('ph0', 1), 'C_D': ('ph1', 2), 'C_E': ('ph1', 2), 'S_1': ('p0', 1), 'S_2': ('q0', 1)}
    for c, (key, fac) in where.items():
        m = grid_min(fs[c], a, b, div[c])
        v = d[key][:]
        v[0] -= fmpq(101, 100) * m / fac
        report(name, '%s - 1.01 min %s' % (key, c), verdict(alter(d, **{key: v}), 'ABCD'), 'fail')
    # 8. (E): the multiplier Psi or f_1 removed / p_1 lowered below -A at a grid point
    m = min(-ev(A, a + b * t, a + b * t * s) for t, s in GRID)
    v = d['p1'][:]
    v[0] += fmpq(101, 100) * m * d['g'] ** 2
    report(name, 'p_1 + 1.01 min(-A)', verdict(alter(d, p1=v)), 'fail')
    print(name + ' | ' + '; '.join(res), flush=True)

# covers
lo, hi, ratio, ex = (fmpq(10, 13), fmpq(997, 1000), fmpq(13, 10), 2) if n == 3 else (1 / fmpq(1412, 1000), fmpq(9954, 10000), fmpq(1412, 1000), 3)
T = tempfile.mkdtemp()


def altered(fn, **kw):
    C = json.load(open(fn))
    for k, v in kw.items():
        C[k] = v(C[k])
    g = os.path.join(T, os.path.basename(fn))
    json.dump(C, open(g, 'w'))
    return g


cnt = [0, 0, 0]
for i, fn in enumerate(files):
    rest = files[:i] + files[i + 1:]
    cnt[0] += not cover_ok(rest, lo, hi, ratio, ex)[0]
    cnt[1] += not cover_ok(rest + [altered(fn, H=lambda v: v - 0.0011)], lo, hi, ratio, ex)[0]
    cnt[2] += not cover_ok(rest + [altered(fn, L2=lambda v: v - 1e-9)], lo, hi, ratio, ex)[0]
N = len(files)
print('cover: one box removed: refused %d of %d; H* of one box - 0.0011: refused %d of %d; L_2 of one box - 1e-9: refused %d of %d' % (cnt[0], N, cnt[1], N, cnt[2], N))
bad += (cnt[0] != N) + (cnt[1] != N) + (cnt[2] != N)
print('NEGATIVE TESTS n = %d: %s' % (n, 'ALL AS EXPECTED' if bad == 0 else '%d UNEXPECTED' % bad))
sys.exit(0 if bad == 0 else 1)
