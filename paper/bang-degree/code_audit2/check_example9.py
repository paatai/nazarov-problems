# Curated by Paata Ivanisvili
"""Section 9, phi(x) = x + x(1-x)/10: the two weights for R_1 = 1 or 3, J_1 = 2000 and the first part of the next block (floating point)."""
import numpy as np
from math import e, exp, log

for R in (1, 3):
    J = 2000; L1 = 8 * R * J; J2 = 2000 * (L1 + 1); n = J2 // 20
    j = np.arange(1, n + 1, dtype=float)
    A = np.where(j <= J, j / 8, np.where(j <= L1, R * J, j / 8))
    A2 = np.where(j <= J / 20, 1.6 * j, np.where(j <= J, .08 * J, np.where(j <= L1, 1.6 * R * J, 1.6 * j)))
    assert (np.diff(A) >= 0).all() and (np.diff(A2) >= 0).all() and (A >= j / 8 - 1e-9).all()
    E = np.cumsum(np.log(A2 / (1.6 * A)))
    print("R =", R, " min E_j = %.3f (j=%d), E_J = %.1f, 0.033J-3 = %.1f" % (E.min(), E.argmin() + 1, E[J - 1], .033 * J - 3))
    SA = np.concatenate([[0], np.cumsum(1 / A)]); SA2 = np.concatenate([[0], np.cumsum(1 / A2)])
    worst = 0; arg = None; case = {}
    for p in range(0, L1):
        N = np.searchsorted(SA, SA[p] + e, side="left") - 1; N2 = np.searchsorted(SA2, SA2[p] + e, side="left") - 1
        assert N < n and N2 < n, (p, N, N2)
        q = (N2) / (N + 1); c = 1 if p + 1 <= J / 1600 else 2 if p <= .78 * J else 3 if p < J else 4
        case[c] = max(case.get(c, 0), q)
        if q > worst: worst, arg = q, (p, int(N), int(N2))
    print("   largest N'/(N+1) = %.2f at (p, N, N') = %s; by case: %s" % (worst, arg, {k: round(float(v), 2) for k, v in sorted(case.items())}))
print("e^{8e/5} = %.4f; 8 log(1/.78) = %.4f; .22/.08 = %.2f; bracket at 1/20: %.4f, at 1: %.4f; log8 - log(.4*2000/2001) = %.4f"
      % (exp(1.6 * e), 8 * log(1 / .78), .22 / .08, log(8) / 20, .95 + log(.4), log(8) - log(.4 * 2000 / 2001)))
# the bound W_j <= (8/5)^j M_j: coefficient of the generating function
c = [80 / 21 * (5.0 ** (-j - 1) + (-1) ** j * 16.0 ** (-j - 1)) * 5 ** j for j in range(12)]
print("80/21 (5^{-j-1}+(-1)^j 16^{-j-1}) 5^j:", np.round(c, 4))
