"""N3b (evidence only): dual testing ratio of §6.6 on self-similar families of intervals near the endpoint 1.

I = [1 - lam 3^{-m}, 1 + 1e-12]; atoms of levels < m + 7 at the zeros of H omega.  Uniform boundedness predicts
ratios that stabilise in m (and in the number of levels).
"""
import numpy as np
from scipy.optimize import brentq
from n2_cantor_pair import H_omega, gaps
from n3_testing_check import pieces, H_piecewise


def ratio(p, q, zer, s):
    pcs = pieces(p, q)
    om = sum(ms for (_, _, ms) in pcs)
    inside = (zer >= p) & (zer <= q)
    vals = np.array([H_piecewise(z, pcs) for z in zer[inside]])
    return np.sum(s[inside] * vals ** 2) / om


NA = 15
g = gaps(NA)
lev = np.array([k for (k, l, r) in g])
zer = np.array([brentq(H_omega, l + (r - l) * 1e-9, r - (r - l) * 1e-9, xtol=1e-15 * (r - l)) for (k, l, r) in g])
s = (2.0 / 9.0) ** lev
print("rows: lam; columns: m = 2..8 (atoms of levels < m+7)")
for lam in (1.05, 1.3, 1.6, 2.0, 2.4, 2.8, 2.95):
    row = []
    for m in range(2, 9):
        sel = lev < m + 7
        row.append(ratio(1 - lam * 3.0 ** -m, 1 + 1e-12, zer[sel], s[sel]))
    print(f"{lam:5.2f} " + " ".join(f"{x:8.4f}" for x in row))
