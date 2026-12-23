# Core routines for squeeze.py and props.py. Normalized explicit bounds for large r:  lower and upper bound for
#    log P{ +-(n(r)-r^2) > d r^a } / (d^3 r^{3a-2}) ;  both must tend to -2/3 for 1<a<2.
# Everything is computed relative to e^{R}, R=r^2, with k restricted to |k-R|<=W (the rest is negligible, <e^{-60}).
import sys
import numpy as np
from scipy.special import gammaln
from scipy.optimize import brentq, minimize_scalar


def rel_logb2(R, W):
    """k and log b_k^2 - R for k in [max(0,R-W), R+W], R integer, via cumulative sums (no cancellation)."""
    lo = max(0, R - W)
    j = np.arange(1, W + 1, dtype=np.float64)
    right = -np.cumsum(np.log1p(j / R))
    j = np.arange(0, R - lo, dtype=np.float64)
    left = np.cumsum(np.log1p(-j / R))[::-1]
    base = -0.5 * np.log(2 * np.pi * R) - 1 / (12 * R)
    return np.arange(lo, R + W + 1), base + np.concatenate([left, [0.0], right])


def ub(R, N, lb):
    x = (N - R) / R
    psi = (1 + x) * np.log1p(x) - x if N > 0 else 1.0
    X = abs(N - R)
    best = np.inf
    need = max(10.0, 3 * X**3 / R)  # P{U(sqrt N) >= N/2+B} <= e*exp(-need), negligible
    B = 0.5 * np.log(2 * need)
    u = -R * psi / 2 + B
    m0 = int((lb > 2 * u).sum())  # window {k : b_k^2 > e^{2u}} of the proof (up to B)
    for m in {max(1, m0), int(1.03 * m0) + 1, int(2.0 * X), int(1.8 * X)}:
        A = np.concatenate([lb, np.full((-len(lb)) % m, -np.inf)]).reshape(-1, m)
        top = A.max(axis=0)
        ll = top + np.log(np.exp(A - top).sum(axis=0)) + np.log(m)  # log eigenvalues, no underflow
        s, M = ll.sum(), ll.max()
        f = lambda t: (2 - np.exp(t)) * m * u - s + m * (np.exp(t) / 2 * M + gammaln(np.exp(t) / 2))
        o = minimize_scalar(f, bounds=(-25, np.log(2.0)), method="bounded")
        best = min(best, np.logaddexp(o.fun, 1 - need))
    return best


def lbd(R, N, k, lb):
    """max of -t + sum log(1-exp(-y_k^2)), sum_{k!=N} c_k y_k <= sqrt t, c_k=b_k/b_N; Lagrange: y/(exp(y^2)-1)=mu c_k.
    Log domain; for log(mu c_k)=L>7 one has y=exp(-L)(1+O(exp(-2L)))."""
    i0 = int(N - k[0])
    lc = np.delete(0.5 * (lb - lb[i0]), i0)
    lc = lc[lc > -60]

    def logy_of(lm):
        L = lm + lc
        ly = -L.copy()
        s = L <= 7
        lo, hi = np.full(s.sum(), 5e-4), np.full(s.sum(), 14.0)
        for _ in range(45):
            mid = (lo + hi) / 2
            big = np.log(mid) - np.log(np.expm1(mid**2)) > L[s]
            lo, hi = np.where(big, mid, lo), np.where(big, hi, mid)
        ly[s] = np.log((lo + hi) / 2)
        return ly

    X = abs(N - R)
    best = -np.inf
    for t in [0.5 * X, 1.0 * X]:
        f = lambda lm: np.log(np.sum(np.exp(lc + logy_of(lm)))) - 0.5 * np.log(t)
        ly = logy_of(brentq(f, -60, 60, xtol=1e-3)) - 2e-3
        y2 = np.exp(2 * ly)
        best = max(best, -t + np.sum(np.where(ly < -8, 2 * ly - y2, np.log(-np.expm1(-np.maximum(y2, 1e-30))))))
    return best
