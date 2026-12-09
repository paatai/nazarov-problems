"""High-precision re-evaluation of worst-case ratios found by theorem_p_check.py.

The SOCP solver may return inaccurate coefficients when the problem is ill conditioned, but
for any coefficient vector c the ratio sup_I|P| / sup_{I\\E}|P| (E = top-x superlevel set)
is a valid lower bound for the worst ratio.  We recompute it for the c found, with mpmath
(40 digits) on a grid 4 times finer than the one used in the optimization, so that neither
cancellation nor the coarse grid can inflate the reported value.
Usage: python3 verify_ratio.py m s x D
"""
import os
import sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import mpmath as mp
from theorem_p_check import worst_case

mp.mp.dps = 40


def cheb_T(k, y):
    return mp.cos(k * mp.acos(y)) if abs(y) <= 1 else mp.cosh(k * mp.acosh(y)) * (1 if y > 0 or k % 2 == 0 else -1)


def P_mp(c, m, s, D, t):
    y = 2 * t - 1
    T = [mp.mpf(1), y]
    for k in range(2, s):
        T.append(2 * y * T[-1] - T[-2])
    val = mp.mpc(0)
    for j in range(m):
        ph = mp.expj(j * D * t)
        hj = mp.fsum(mp.mpc(c[j * s + k].real, c[j * s + k].imag) * T[k] for k in range(s))
        val += ph * hj
    return val


def main():
    m, s, x, D = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
    Lam = (m - 1) * D
    N = int(max(3000, 2.0 * Lam))
    R, c, E = worst_case([j * D for j in range(m)], [s] * m, x, N)
    Nf = 4 * N
    tf = [mp.mpf(i) / Nf + mp.mpf(1) / (2 * Nf) for i in range(Nf)]
    a = np.array([float(abs(P_mp(c, m, s, D, t))) for t in tf])
    k = int(round(x * Nf))
    order = np.argsort(-a)
    Ef = np.zeros(Nf, bool)
    Ef[order[:k]] = True
    Rf = a[order[0]] / a[~Ef].max()
    print(f"m={m} s={s} x={x} D={D}: R (optimizer grid, double) = {R:.6e}; "
          f"R (4x finer grid, 40 digits, E = top-x set) = {Rf:.6e}; max|c| = {np.abs(c).max():.3e}")


if __name__ == "__main__":
    main()
