"""Tests of certificate.py described in Section 5.3 of the paper; they are not part of the proof.
1. Mutations: lowering kappa by 1e-4, D by 1e-3 or beta by 1/20 makes one of the certified statements
   false, so each mutated certificate must fail, while the unmodified one passes.
2. Range bounds: every bound returned by lower(P, box) while certificate.py runs is compared with exact
   values of P at the corners of the box (for k = KL and k = KH) and at random rational points of the box
   (for random rational k in [KL, KH]).
Usage: python3 certificate_tests.py
"""
import contextlib
import io
import os
import random
from fractions import Fraction as Fr

import sympy as sp

SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'certificate.py')).read()
MARK = '# Step 2 (face c = 0)'
assert SRC.count(MARK) == 1


def run(src, hook=None):
    """Run certificate.py from source; hook(namespace) is called just before Step 2."""
    head, tail = src.split(MARK)
    ns = {'__name__': 'certificate'}
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            exec(compile(head, 'certificate.py', 'exec'), ns)
            if hook:
                hook(ns)
            exec(compile(MARK + tail, 'certificate.py', 'exec'), ns)
        except AssertionError as e:
            return False, e.args, ns
    return True, None, ns


MUTATIONS = {
    'kappa - 1e-4': ('KL, KH = kapf(tlo), kapf(thi)',
                     'KL, KH = kapf(tlo) - Fr(1, 10**4), kapf(thi) - Fr(1, 10**4)'),
    'D - 1e-3': ('cD, cD2, cb = coeffs(D),', 'cD, cD2, cb = coeffs(D - sp.Rational(1, 1000)),'),
    'beta - 1/20': ('cbe, cG = coeffs(be), coeffs(12*al - be**2)',
                    'cbe, cG = coeffs(be - sp.Rational(1, 20)), coeffs(12*al - (be - sp.Rational(1, 20))**2)'),
}
assert run(SRC)[0]
print('unmodified certificate: passes')
for name, (old, new) in MUTATIONS.items():
    assert SRC.count(old) == 1
    ok, where, _ = run(SRC.replace(old, new))
    assert not ok and where and isinstance(where[0], tuple)     # failed in the subdivision of Step 2 or 3
    print('mutation %-12s: fails at the box' % name, [round(float(x), 4) for x in where[0]])

calls = []


def record(ns):
    lower = ns['lower']

    def recording_lower(P, box):
        lb = lower(P, box)
        calls.append((id(P), box, lb))
        return lb
    ns['lower'] = recording_lower


ok, _, ns = run(SRC, record)
assert ok
s, t, k, KL, KH = ns['s'], ns['t'], ns['k'], ns['KL'], ns['KH']
polys = {id(ns['cD']): ns['D'], id(ns['cD2']): sp.diff(ns['D'], t, 2), id(ns['cb']): ns['a1'],
         id(ns['cbe']): ns['be'], id(ns['cG']): 12*ns['al'] - ns['be']**2}
terms = {key: [(n, i, j, Fr(int(q.p), int(q.q))) for (n, i, j), q in sp.Poly(sp.expand(e), k, s, t).terms()]
         for key, e in polys.items()}


def value(tm, sv, tv, kv):
    return sum(q*kv**n*sv**i*tv**j for n, i, j, q in tm)


G = 10**60                                                  # random k = integer/G in [KL, KH]
kmin, kmax = -(-KL.numerator*G//KL.denominator), KH.numerator*G//KH.denominator
assert KL <= Fr(kmin, G) < Fr(kmax, G) <= KH
rng = random.Random(2026)


def rnd(a, b):
    return a + (b - a)*Fr(rng.randint(0, 10**6), 10**6)


N, evals, ties = 150, 0, 0
for key, ((s0, s1), (t0, t1)), lb in calls:
    pts = [(sv, tv, kv) for sv in (s0, s1) for tv in (t0, t1) for kv in (KL, KH)]
    pts += [(rnd(s0, s1), rnd(t0, t1), Fr(rng.randint(kmin, kmax), G)) for _ in range(N)]
    for sv, tv, kv in pts:
        gap = value(terms[key], sv, tv, kv) - lb
        assert gap >= 0, (key, sv, tv, kv)
        evals += 1
        ties += gap == 0
print('range bounds: %d calls of lower(), %d exact evaluations, no violation (value = bound in %d cases)'
      % (len(calls), evals, ties))
