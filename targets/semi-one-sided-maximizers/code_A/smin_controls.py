# Curated by Paata Ivanisvili
"""Controls for (S-min): the measures that refute the average inequality (S) and the sup inequality max|v| <= Lambda (constructor_A2.md of
semi-one-sided-5, Section 5), recomputed with 200 bits.  Printed: min over the atoms and average of |v|^2, divided by Psi_n(|v|^2)."""
import numpy as np, mpmath as mp
from smin_climb import exact, quotients
from maxi import solve, val, cost2
for name, K, M, x, w in (('(S) counterexample', [6], 11.934, [.3556, .9791, .5985], [.167, .673, .16]),
                         ('sup counterexample', [3, 6, 9, 12], 1.0275, [.62066, .95487, .96006, .96457, .75003, .2908], [.3513, .2839, .0185, .0429, .0106, .2929])):
    x = np.array(x); m = M * np.array(w) / sum(w); q = quotients(x, m, K)
    print('%-20s K=%s M=%s: min-quotient %.6f (200 bits %s), average quotient %.6f' % (name, K, M, q[0], mp.nstr(exact(x, m, K), 8), q[1]))
