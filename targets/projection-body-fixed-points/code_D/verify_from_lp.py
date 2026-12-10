"""Rationalize the sparse LP certificate (/tmp/lp_sparse_deg2_all.json) and verify it EXACTLY.
Writes cert_raw.json (multipliers as strings) if Q = sum lambda_r P_r has all coefficients >= 0."""
import json
import sys
from fractions import Fraction
import sympy as sp
from sysd import I3, ORDERED, K_VARS, Cres, Kres, Lres, Dres
from polyd import from_sympy

src = sys.argv[1] if len(sys.argv) > 1 else '/tmp/lp_sparse_deg2_all.json'
d = json.load(open(src))
u = [v for n, m, v in d['mult'] if n == 'D0' and m == '1'][0] / 8
gens = K_VARS
names = ['C01', 'C02'] + [f'K{i}' for i in I3] + [f'L{i}{j}' for (i, j) in ORDERED] + [f'D{i}' for i in I3]
eqs = [Cres(0, 1), Cres(0, 2)] + [Kres(i) for i in I3] + [Lres(i, j) for (i, j) in ORDERED] + [Dres(i) for i in I3]
gmap = {str(g): g for g in gens}
lam = {n: 0 for n in names}
for n, m, v in d['mult']:
    cf = Fraction(v / u).limit_denominator(64)
    mon = sp.Integer(1)
    if m != '1':
        for f in m.split('*'):
            if '^' in f:
                b, e = f.split('^')
                mon *= gmap[b] ** int(e)
            else:
                mon *= gmap[f]
    lam[n] += sp.Rational(cf.numerator, cf.denominator) * mon
Q = sp.expand(sum(lam[n] * e for n, e in zip(names, eqs)))
P = sp.Poly(Q, *gens)
coeffs = P.coeffs()
neg = [(m, c) for m, c in zip(P.monoms(), coeffs) if c < 0]
print('Q terms', len(coeffs), 'negative', len(neg), 'total degree', P.total_degree())
if neg:
    print('negative terms (first 20):', neg[:20])
else:
    print('ALL COEFFICIENTS OF Q ARE >= 0; Q(1,...,1) =', Q.subs({g: 1 for g in gens}))
    json.dump({n: str(sp.factor_terms(lam[n])) for n in names}, open('cert_raw.json', 'w'), indent=1)
    print('Q =', sp.factor_terms(Q))
