"""Audit 2 (v3): exact check that the floating-point box of code/constants_c4.py encloses the true ranges:
P in [1 - eta0, 1 + eta0], P1, P2 in [-eta0, eta0], alpha in [arccos C+, pi - arccos C+] with C+ = lam0 (1 + eta0) + eta0."""
import math
from fractions import Fraction as Fr
from mpmath import mp, mpf
mp.dps = 50
for lam0s in ('0.4', '0.5'):
    ETA0, LAM0 = float('0.01'), float(lam0s)
    r_m, r_p = 1 - ETA0, 1 + ETA0
    u0 = LAM0 * r_p
    Cp = u0 + ETA0
    alpha_lo = math.acos(Cp) - 1e-12
    alpha_hi = math.pi - math.acos(Cp) + 1e-12
    eta, lam = Fr(1, 100), Fr(lam0s)
    Cp_true = lam * (1 + eta) + eta
    ok_P = Fr(r_m) <= 1 - eta and Fr(r_p) >= 1 + eta
    ok_E = Fr(ETA0) >= eta
    a_true = mp.acos(mpf(Cp_true.numerator) / Cp_true.denominator)
    ok_a = mpf(alpha_lo) <= a_true and mpf(alpha_hi) >= mp.pi - a_true
    NSUB = 400
    grid = [alpha_lo + (alpha_hi - alpha_lo) * i / NSUB for i in range(NSUB + 1)]
    ok_grid = grid[0] == alpha_lo and mpf(grid[-1]) >= mp.pi - a_true and all(grid[i] < grid[i + 1] for i in range(NSUB))
    print('lambda_0 = %s: P-box encloses [1-eta0, 1+eta0]: %s; [-ETA0, ETA0] encloses [-eta0, eta0]: %s; '
          'alpha range encloses I_alpha: %s (margins %.2e, %.2e); grid covers it: %s'
          % (lam0s, ok_P, ok_E, ok_a, float(a_true - mpf(alpha_lo)), float(mpf(alpha_hi) - (mp.pi - a_true)), ok_grid))
