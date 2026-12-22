# Curated by Paata Ivanisvili
# Lower bound for the number n of pieces for an angle set (degrees).  If w in Q^k satisfies w.m >= [t = 60]
# for every vertex type m (m.alpha = t, t in {60,180,360}), then 3 <= sum over vertices of w.m = n*sum(w),
# because exactly three vertices have t = 60.  So n >= 3/sum(w).  The best w comes from a linear programme;
# the inequalities are then checked exactly.
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
from vertex_counts import SETS, rels

for k, sets in SETS.items():
    for a in sets:
        G = rels(a)
        A = np.array([m for m, t in G], float)
        b = np.array([1.0 if t == 60 else 0.0 for m, t in G])
        r = linprog(np.ones(k), A_ub=-A, b_ub=-b, bounds=[(None, None)] * k, method='highs')
        assert r.status == 0
        w = [Fr(float(x)).limit_denominator(1000) for x in r.x]
        ok = all(sum(wi * mi for wi, mi in zip(w, m)) >= (1 if t == 60 else 0) for m, t in G)
        S = sum(w)
        print(k, a, 'w =', [str(x) for x in w], 'exact check', ok, 'n >=', str(Fr(3) / S), '=', float(Fr(3) / S))
