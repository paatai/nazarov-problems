"""Evidence (not proof) for the order (log N)^{-(n-1)} in claim P3, n = 3.

Axisymmetric harmonic polynomials P = sum_{k<=N} a_k r^k P_k(cos theta) in R^3.
For a tube T_w = {x_1 > -w, |x'| < w} we maximise P(0) = a_0 subject to P <= -1 on B_1 \\ T_w
(by the maximum principle it is enough to impose this on the boundary of B_1 \\ T_w).
If the optimum is >= 1, there is a harmonic polynomial of degree N with P(0) > 0 whose positivity set in B_1
lies in T_w, so its volume is at most C w^2.  We bisect for the smallest such w = w(N) and print w(N) * log N.
"""
import sys
import numpy as np
from scipy.optimize import linprog
from numpy.polynomial.legendre import legvander


def boundary_points(w, m):
    r1 = np.sqrt(1.0 - w * w)
    s = 0.5 * (1 - np.cos(np.pi * np.arange(m + 1) / m))
    lateral = np.column_stack([-w + s * (r1 + w), np.full(m + 1, w)])
    cap = np.column_stack([np.full(m // 2 + 1, -w), w * np.arange(m // 2 + 1) / (m // 2)])
    th0 = np.arcsin(w)
    th = th0 + s * (np.pi - th0)
    sphere = np.column_stack([np.cos(th), np.sin(th)])
    return np.vstack([lateral, cap, sphere])


def value(N, w, m):
    pts = boundary_points(w, m)
    r = np.hypot(pts[:, 0], pts[:, 1])
    c = pts[:, 0] / np.maximum(r, 1e-300)
    A = legvander(c, N) * r[:, None] ** np.arange(N + 1)
    cost = np.zeros(N + 1)
    cost[0] = -1.0
    bounds = [(None, 1.0)] + [(None, None)] * N
    res = linprog(cost, A_ub=A, b_ub=-np.ones(len(pts)), bounds=bounds, method="highs")
    if res.status != 0:
        return None
    return -res.fun


def smallest_w(N, m):
    lo, hi = 0.01, 0.7
    for _ in range(12):
        mid = 0.5 * (lo + hi)
        v = value(N, mid, m)
        if v is not None and v >= 1.0 - 1e-7:
            hi = mid
        else:
            lo = mid
    return hi


if __name__ == "__main__":
    Ns = [int(a) for a in sys.argv[1:]] or [2, 4, 8, 16, 32, 64]
    print("   N      w(N)   w(N)*log N   w(N)*log(2+N)")
    for N in Ns:
        w = smallest_w(N, max(200, 12 * N))
        print(f"{N:4d}  {w:8.4f}   {w*np.log(N):8.4f}   {w*np.log(2+N):8.4f}", flush=True)
