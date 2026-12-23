"""Curated by Paata Ivanisvili
Pointwise sign of the three-point dual certificates of constructor_A2.md (riesz-null-forms-integer) on all triangle shapes.
Phi = (PQR)^(-delta/3) * L(P,Q,R), P, Q, R the squared sides; printed: the smallest value of L relative to the sum of the absolute values of its terms.
"""
import os
import json, itertools, numpy as np
from fractions import Fraction as F
C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../riesz-null-forms-integer/code_A2/certificates_dual.json')))
def L(P, Q, R, kap):
    out = np.zeros_like(P)
    for t, k in kap.items():
        idx = tuple(int(v) for v in t.split(',')); n = len(set(idx)); eps = 0.5 if n == 3 else 1.0
        perms = set(itertools.permutations(idx))
        out += float(F(k)) * eps * sum(P**a * Q**b * R**c for a, b, c in perms)
    return out
# shapes: longest side = 1, middle side b, shortest side a, with a+b>=1
u = np.exp(-np.linspace(0, 12, 4001))           # shortest/longest ratio, down to e^-12
for cert in C:
    kap = cert['kappa']; worst = np.inf; arg = None
    for a in u:
        b = np.linspace(max(1 - a, a), 1, 801)
        v = L(np.ones_like(b), b**2, np.full_like(b, a**2), kap)
        w = v / (np.abs(L(np.ones_like(b), b**2, np.full_like(b, a**2), {t: str(abs(F(k))) for t, k in kap.items()})) + 1e-300)
        i = np.argmin(w)
        if w[i] < worst: worst, arg = w[i], (a, b[i], v[i])
    eq = L(np.array([1.]), np.array([1.]), np.array([1.]), kap)[0]
    print(cert['s'], cert['d'], 'min of L / sum|terms| =', worst, 'at (shortest, middle, longest)=', arg[0], arg[1], 1, 'L there', arg[2], '| L at equilateral', eq)
