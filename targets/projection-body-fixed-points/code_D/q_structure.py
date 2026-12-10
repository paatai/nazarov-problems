"""Print the structure of Q (cert_F3.json): terms by degree, the full degree-2 part, coefficient range."""
import json
import os
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
cert = json.load(open(os.path.join(HERE, 'cert_F3.json')))
V = sp.symbols(cert['variables'])
by_deg = {}
for m, cf in cert['Q_terms']:
    by_deg.setdefault(sum(m), []).append((m, sp.Rational(cf)))
for dg in sorted(by_deg):
    print('degree', dg, ':', len(by_deg[dg]), 'terms; coefficients in',
          [min(c for _, c in by_deg[dg]), max(c for _, c in by_deg[dg])])
Q2 = sum(cf * sp.Mul(*[v ** e for v, e in zip(V, m)]) for m, cf in by_deg[min(by_deg)])
print('lowest-degree part Q_%d =' % min(by_deg), Q2)
