# Curated by Paata Ivanisvili
"""The measure of constructor_A2.md, Section 5, item 3, violates max|v| <= Lambda(M,n).  Check that it is not a maximizer: compare its cost with the
largest cost for the same head and mass (3-periodic lift of a point mass, for which the head {3,6,9,12} acts like {1,2,3,4})."""
import numpy as np
from maxi import solve, cost2, val, E
K = [3, 6, 9, 12]; M = 1.0275; n = 4
x = np.array([0.62066, 0.95487, 0.96006, 0.96457, 0.75003, 0.2908]); w = np.array([0.3513, 0.2839, 0.0185, 0.0429, 0.0106, 0.2929]); m = M * w / w.sum()
g = np.arange(1 << 14) / (1 << 14); e = E(M, n)
for name, t, mm in (('counterexample to max|v| <= Lambda', x, m), ('3-periodic lift of a point mass', np.arange(3) / 3, np.full(3, M / 3))):
    v = solve(t, mm, K); a = np.abs(val(v, g)); at = np.abs(val(v, t))
    print('%-36s cost %.5f (D(M,4) = %.5f), max|v|/Lambda = %.5f, |v| at the atoms / max|v|: %s' % (name, np.sqrt(cost2(v)), np.sqrt((e ** 2).sum()), a.max() / e.sum(), np.round(at / a.max(), 4)))
