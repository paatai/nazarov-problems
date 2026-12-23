"""Evidence (not proof) for the order (log N)^{-(n-1)} in claim P3, n = 3.

Axisymmetric harmonic polynomials P = sum_{k<=N} a_k r^k P_k(cos theta) in R^3.  For a tube T_w = {x_1 > -w, |x'| < w} we look for P
with P(0) = 1 and P <= -1 on B_1 \\ T_w.  By the maximum principle it is enough to impose this on the boundary of B_1 \\ T_w.
Such a P has its positivity set in B_1 inside T_w, of volume <= C w^2.  We bisect for the smallest such w = w(N).

The linear programs are solved in double precision by a cutting plane iteration: the boundary grid is graded towards the
circle where the tube leaves the ball (P is steep there), and violated points of a finer grid are added until the violation is
<= 0.01.  The polynomial printed is the one for the tube of half-width 1.03 w(N); it is re-evaluated with 60 digits on a third grid
(column "max off tube": should be <= -0.98).
Columns: w(N), w(N) log N, max |a_k|, max of P off the tube, volume v of {P > 0} in the ball, v (log N)^2.
"""
import sys
import numpy as np
from mpmath import mp, mpf
from scipy.optimize import linprog
from numpy.polynomial.legendre import legvander

mp.dps = 60


def boundary_points(w, m, shift=0.0):
    u = (np.arange(m) + shift) / m
    r1, th0 = np.sqrt(1.0 - w * w), np.arcsin(w)
    dist = np.concatenate([10.0 ** (-9 + 9 * u), u, [0.0]])
    lateral = np.column_stack([r1 - dist * (r1 + w), np.full(dist.size, w)])
    cap = np.column_stack([np.full(m, -w), w * u])
    th = th0 + dist * (np.pi - th0)
    sphere = np.column_stack([np.cos(th), np.sin(th)])
    return np.vstack([lateral, cap, sphere])


def matrix(pts, N):
    r = np.hypot(pts[:, 0], pts[:, 1])
    return legvander(pts[:, 0] / np.maximum(r, 1e-300), N) * r[:, None] ** np.arange(N + 1)


def solve(N, w):
    """Coefficients of P with P(0) = 1 that maximises t <= 3 subject to P <= -t off the tube (t >= 1 required), or None."""
    m = max(80, 5 * N)
    A = matrix(boundary_points(w, m), N)
    fine = matrix(boundary_points(w, 8 * m, 0.37), N)
    for _ in range(25):
        lhs = np.hstack([A[:, 1:], np.ones((len(A), 1))])
        res = linprog(np.r_[np.zeros(N), -1.0], A_ub=lhs, b_ub=-np.ones(len(A)), bounds=[(None, None)] * N + [(None, 3.0)], method="highs")
        if res.status != 0 or res.x[-1] < 1.0:
            return None
        a = np.concatenate([[1.0], res.x[:-1]])
        val = fine @ a
        bad = np.where(val > -res.x[-1] + 0.01)[0]
        if bad.size == 0:
            return a
        bad = bad[np.argsort(-val[bad])][:400]
        A = np.vstack([A, fine[bad]])
    return None


def smallest(N):
    lo, hi, best = 0.02, 0.8, None
    for _ in range(10):
        mid = 0.5 * (lo + hi)
        a = solve(N, mid)
        if a is None:
            lo = mid
        else:
            hi, best = mid, a
    return hi, best


def eval_mp(a, x, rho):
    x, r2 = mpf(float(x)), mpf(float(x)) ** 2 + mpf(float(rho)) ** 2
    s0, s1 = mpf(1), x
    tot = mpf(float(a[0])) + mpf(float(a[1])) * s1
    for k in range(1, len(a) - 1):
        s0, s1 = s1, ((2 * k + 1) * x * s1 - k * r2 * s0) / (k + 1)
        tot += mpf(float(a[k + 1])) * s1
    return tot


def volume(a, nr=400, nt=1200):
    r = (np.arange(nr) + 0.5) / nr
    th = np.pi * ((np.arange(nt) + 0.5) / nt) ** 2
    wt = np.sin(th) * 2 * np.pi * (np.arange(nt) + 0.5) / nt ** 2
    V = legvander(np.cos(th), len(a) - 1)
    return sum(2 * np.pi * s * s * np.sum(wt * (V @ (a * s ** np.arange(len(a))) > 0)) / nr for s in r)


if __name__ == "__main__":
    print("   N     w(N)  w*log N  max|a_k|  max off tube    vol v   v*(log N)^2")
    for N in [int(s) for s in sys.argv[1:]] or [4, 6, 8, 12, 16, 24, 32]:
        w, a = smallest(N)
        if a is None:
            print(f"{N:4d}  no admissible tube with w <= 0.8")
            continue
        a = solve(N, 1.03 * w)
        worst = max(float(eval_mp(a, p[0], p[1])) for p in boundary_points(1.03 * w, 300, 0.11))
        v = volume(a)
        print(f"{N:4d} {w:8.4f} {w*np.log(N):8.3f} {np.abs(a).max():9.1e} {worst:12.4f} {v:10.4f} {v*np.log(N)**2:10.3f}", flush=True)
