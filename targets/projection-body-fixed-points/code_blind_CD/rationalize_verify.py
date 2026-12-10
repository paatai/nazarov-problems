"""Rationalize an LP certificate and verify it EXACTLY (sympy, rational arithmetic).

Usage: python3 rationalize_verify.py FORM DEG
Reads /tmp/lam_FORM_DEG.npy produced by lp_search.py, scales by the smallest nonzero |lambda|, rounds to rationals,
expands Q = sum lambda_r P_r exactly and checks: all coefficients of Q are >= 0 and Q != 0.
Writes the certificate to cert_FORM_DEG.txt (multipliers) and prints a summary.
"""
import sys
from fractions import Fraction
import numpy as np
import sympy as sp
from system import *
from lp_search import build

form, dg = sys.argv[1], sys.argv[2]
degs = int(dg) if ',' not in dg else [int(t) for t in dg.split(',')]
names, gens, cols, rowidx, M, eqs = build(form, degs)
lam = np.load('/tmp/lam_%s_%s.npy' % (form, dg.replace(',', '_')))
nz = np.abs(lam) > 1e-9 * np.abs(lam).max()
scale = np.abs(lam[nz]).min()
mult = {n: sp.Integer(0) for n in names}
for (r, m), v, keep in zip(cols, lam, nz):
    if not keep:
        continue
    q = Fraction(v / scale).limit_denominator(64)
    mon = sp.Integer(1)
    for g, e in zip(gens, m):
        mon *= g**e
    mult[names[r]] += sp.Rational(q.numerator, q.denominator) * mon
Q = sp.expand(sum(mult[n] * eqs[n] for n in names))
P = sp.Poly(Q, *gens)
coeffs = P.coeffs()
neg = [(mm, cf) for mm, cf in zip(P.monoms(), coeffs) if cf < 0]
print('number of terms of Q:', len(coeffs), '; negative coefficients:', len(neg), '; Q == 0:', Q == 0)
print('min coefficient:', min(coeffs) if coeffs else None, ' max:', max(coeffs) if coeffs else None)
nterms = sum(len(sp.Add.make_args(sp.expand(mult[n]))) for n in names if mult[n] != 0)
print('total multiplier terms:', nterms)
ok = (not neg) and Q != 0
with open('cert_%s_%s.txt' % (form, dg.replace(',', '_')), 'w') as f:
    if ok:
        f.write('# EXACTLY VERIFIED certificate: sum_r lambda_r * P_r = Q, Q has nonnegative coefficients, Q != 0\n')
    else:
        f.write('# NOT A CERTIFICATE (exact verification FAILED: %d negative coefficients in Q)\n' % len(neg))
    f.write('# equations: see system.py (%s form)\n' % form)
    for n in names:
        f.write('lambda[%s] = %s\n' % (n, sp.factor(mult[n]) if mult[n] != 0 else 0))
    f.write('# Q =\n%s\n' % Q)
print('VERIFIED' if ok else 'NOT VERIFIED')
