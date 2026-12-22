# Curated by Paata Ivanisvili
# constructor_A4.md, Section 5, Remark 3 [numerical, no proof depends on it].
# Linear programme in the class (K1), (K2) of riesz-null-forms-integer/constructor_A.md, all dimensions at once
# (conditions on the coefficients m_n of the powers of C), for kernels with vertex sum c*p_s, c real and free:
#   (I)  m_n >= margin for all n != 1;   (II) m_n >= 0 for even n, m_n >= margin for odd n >= 3.   No condition for n = 1.
# Columns are orthonormalized on the grid (320 bits) and bounded by 1; margin > 0 means feasible on the grid, 0 means: only the zero kernel.
# Uses the search scripts of that folder (read only).  usage: python3 lp_weaker.py H:K ...   (s = 2H-1)
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../riesz-null-forms-integer/code_A/search'))
sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
from lpfull import matrix, orth, nullspace_forms, arb
from scipy.optimize import linprog

es = sorted(set([0.0] + [round(10**k, 8) for k in np.arange(-2, 6.01, .3)] + [0.5*j for j in range(1, 14)]))
ns = [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 17, 20, 25, 32, 45, 70, 120, 300, 2000]
P = [(n, Fr(e).limit_denominator(10**8)) for n in ns for e in es]

for spec in sys.argv[1:]:
    H, K = map(int, spec.split(':')); t0 = time.time()
    F = nullspace_forms(H, K)
    rows = matrix(H, None, K, P, F); N = len(rows)
    Q, _ = orth([[arb(0)] + r for r in rows]); m = len(Q)
    A = np.array([[float(q[i].mid()) for q in Q] for i in range(N)])*np.sqrt(N)
    for name, w in (("(I)  all n != 1 ", np.ones(N)), ("(II) odd n >= 3", np.array([float(p[0] % 2) for p in P]))):
        r = linprog(np.r_[np.zeros(m), -1.0], A_ub=np.c_[-A, w], b_ub=np.zeros(N), bounds=[(-1, 1)]*m + [(None, None)],
                    method='highs-ds', options={'time_limit': 300})
        print(f"s={2*H-1} K={K} forms={len(F)}  {name}: margin {-r.fun if r.x is not None else None:.2e}  ({time.time()-t0:.0f}s)", flush=True)
