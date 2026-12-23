# Curated by Paata Ivanisvili
"""Tests for Section 3 (floating point; evidence only).
(a) Lemma 3.1: the extremal solution of the recursion (equality in (3.1), v_N as large as allowed, v_j <= 1) against e^{-k}.
(b) Theorem 1.1: real-rooted and random polynomials; the weight is the smallest logarithmically convex majorant of c^j||f^(j)||."""
import numpy as np
from numpy.polynomial import polynomial as Pl

rng = np.random.default_rng(12)
E = np.e


def recursion(A, v0, vN_rate, grid=4000):
    """A[1..N] (A[0] unused), v0[j]=v_j(0), returns h_i and v_0 at the points h_i. Piecewise linear integration (upper sums)."""
    N = len(A) - 1
    h = np.array([sum(1 / A[j] for j in range(i + 1, N + 1)) / E for i in range(N + 1)])
    s = np.unique(np.concatenate([np.linspace(0, h[0], grid), h]))
    v = np.minimum(1, v0[N] + vN_rate * s) if vN_rate is not None else np.ones_like(s)
    for j in range(N - 1, -1, -1):
        inc = np.diff(s) * (v[1:] + v[:-1]) / 2          # v_{j+1} is concave or piecewise smooth: trapezoid
        v = np.minimum(1, v0[j] + A[j + 1] * np.concatenate([[0], np.cumsum(inc)]))
    return h, np.interp(h, s, v)


worst1 = worst2 = 0
for _ in range(400):
    N = int(rng.integers(1, 13))
    ratios = np.exp(rng.exponential(rng.choice([0, .05, .5, 2]), N)) if rng.random() < .8 else np.ones(N)
    A = np.concatenate([[0], np.cumprod(ratios) * np.exp(rng.normal())])
    h, v = recursion(A, np.zeros(N + 1), None)
    worst1 = max(worst1, max(v[k - 1] * np.exp(k) for k in range(1, N + 1)))
    L = max([1.0] + [A[j + 1] / A[j] for j in range(1, N)]) * np.exp(rng.exponential(.3))
    d = np.array([np.exp(j - N) / (6 * L) for j in range(N + 1)])
    h, v = recursion(A, d, L * A[N])
    worst2 = max(worst2, max(v[k - 1] * np.exp(k) for k in range(1, N + 1)))
print("(a) max of v_0(h_{k-1}) e^k: part (1) %.6f, part (2) %.6f (both must be <= 1)" % (worst1, worst2))


def logconvex_majorant(logm):
    """smallest weight sequence: M_0=1, increments nondecreasing, M_j >= given values; greedy from the left is not minimal,
    so use any admissible choice: increments d_j = max(d_{j-1}, max_{i>=j} ... ) computed from the concave-convex hull."""
    n = len(logm)
    M = np.array(logm, float); M[0] = 0
    d = np.zeros(n); cur = 0.0; prev = -np.inf
    for j in range(1, n):
        need = max((M[i] - cur) / (i - j + 1) for i in range(j, n) if np.isfinite(M[i])) if np.isfinite(M[j:]).any() else prev
        first = M[j] - cur
        d[j] = max(prev, first if first >= need - 1e-12 else max(first, prev))
        cur += d[j]; prev = d[j]
    return np.exp(d[1:])


def bang(A, l, extra):
    """largest N with sum_{l<j<=N} 1/A(j) < e, A continued by its last value"""
    s = 0.0; N = int(np.floor(l + 1e-12))
    while True:
        a = A[N] if N < len(A) else A[-1] * extra ** (N + 1 - len(A))
        s += 1 / a
        if s >= E: return N
        N += 1
        if N > 10 ** 6: return N


x = np.linspace(0, 1, 4001); best = 0; cnt = 0; tight = None
for _ in range(1500):
    d = int(rng.integers(2, 11))
    kind = rng.integers(3)
    if kind == 0: r = rng.random(d)
    elif kind == 1: r = np.sort((1 - np.cos(np.pi * (np.arange(d) + .5) / d)) / 2) * rng.uniform(.6, 1) + rng.uniform(0, .0)
    else: r = np.concatenate([rng.random(d // 2) * .3, 1 - rng.random(d - d // 2) * .3])
    c = Pl.polyfromroots(r); f = c / abs(Pl.polyval(x, c)).max()
    norms = []; g = f.copy()
    for j in range(d + 1):
        norms.append(abs(Pl.polyval(x, g)).max()); g = Pl.polyder(g) if len(g) > 1 else np.array([0.])
    l = rng.choice([0, rng.uniform(0, 1), rng.uniform(0, 6)])
    A = logconvex_majorant(np.log(np.array(norms)) - l)
    M = np.concatenate([[1], np.cumprod(A)])
    assert (np.array(norms) * np.exp(-l) <= M * (1 + 1e-9)).all()
    n = bang(A, l, 1.0); cnt += 1
    if d > n: print("COUNTEREXAMPLE", d, n, l, A)
    if d / max(n, 1) > best: best = d / max(n, 1); tight = (d, n, round(float(l), 3))
print("(b) Theorem 1.1: %d polynomials with all zeros in [0,1]; largest zeros/degree = %.3f at (zeros, n_f, l) = %s" % (cnt, best, tight))
