"""Numerical checks for the parts of version 4 that are not covered by the tests in targets/quasiperiodic-halos (evidence only).
(1) Lemma 2.2: norms against tree sums for random finite sets in Z^2 and Z^3, and the invariance of the weights in part (2).
(2) Remark 3.2: the tree sum of the cusp in both orders of the coordinates.
(3) Proposition 9.1: places in the tree of an orthant with a window; a free class; the lower bound for the tree sum.
(4) Lemma 4.2: number of lattice points in random sets that satisfy (4.1).
"""
import numpy as np
from math import log, sqrt, exp, floor, ceil, e
rng = np.random.default_rng(1)

def weights(S):
    """dict m -> w(m) for a finite set S of integer tuples"""
    S = sorted(set(map(tuple, S)))
    n = len(S[0]); kids = {}
    for m in S:
        for i in range(n):
            kids.setdefault(m[:i], set()).add(m[i])
    place = {p: {t: j + 1 for j, t in enumerate(sorted(v))} for p, v in kids.items()}
    return {m: np.prod([1.0 / place[m[:i]][m[i]] for i in range(n)]) for m in S}

def norm(S, coef=None, M=None):
    S = np.array(sorted(set(map(tuple, S)))); n = S.shape[1]
    S = S - S.min(0); L = int(S.max()) + 1; M = M or 8 * L
    a = np.zeros((M,) * n, complex)
    for k, m in enumerate(S):
        a[tuple(m)] = 1 if coef is None else coef[k]
    return np.abs(np.fft.fftn(a)).mean()

worst = 9
for _ in range(300):
    n = int(rng.integers(2, 4)); L = 12 if n == 2 else 6
    p = rng.random() ** 2 * 0.9 + 0.05
    S = [m for m in np.ndindex(*(L,) * n) if rng.random() < p]
    if not S: continue
    w = weights(S); worst = min(worst, norm(S) / sum(w.values()))
    t = int(rng.integers(1, L + 1)); S1 = [m for m in S if m[0] < t]
    if S1:
        w1 = weights(S1); assert all(abs(w1[m] - w[m]) < 1e-12 for m in S1)
print("(1) smallest norm / tree sum: %.3f; weights of initial parts agree" % worst)

for N in (10**2, 10**3, 10**4, 10**5):
    k = np.arange(1, N); R = 2 * np.ceil(N * np.exp(-N / k)).astype(np.int64) - 1; R = np.maximum(R, 1)
    H = np.concatenate([[0], np.cumsum(1.0 / np.arange(1, 2 * N + 5))])
    T1 = (H[R] / k).sum(); bound = (1 + log(N)) + (2 + log(log(N))) * (2 + log(2 * N))
    j = np.arange(-int(N / e), int(N / e) + 1); a = np.abs(j) / N
    first = np.where(a > 0, N / np.log(1 / np.where(a > 0, a, .5)), 0.0); cnt = np.ceil(N - 1e-9) - 1 - np.floor(first); cnt = cnt[cnt > 0].astype(np.int64)
    T2 = (H[cnt] / np.arange(1, len(cnt) + 1)).sum()
    print("(2) N=%6d: tree sum from x_1: %.2f = %.2f ln N lnln N (bound %.1f); from x_2: %.2f = %.3f ln^2 N" % (N, T1, T1 / log(N) / log(log(N)), bound, T2, T2 / log(N) ** 2)); assert T1 <= bound

def phi(v, n):   # window for r = 1 in dimension n (Monte Carlo free: exact for n = 1, 2)
    v = np.abs(v)
    if n == 1: return np.maximum(0, 1 - v)
    d = np.minimum(v, 1); return np.where(v < 1, (2 / np.pi) * (np.arccos(d) - d * np.sqrt(1 - d * d)), 0)
assert phi(np.array([.25]), 2)[0] >= (3 / 4) ** 2 and phi(np.array([.25]), 1)[0] >= 3 / 4 - 1e-12
for _ in range(60):
    n = int(rng.integers(1, 3)); mu = rng.uniform(8, 40); b = -rng.random(n) * 5
    rngs = [range(ceil(b[i]), ceil(b[i]) + int(mu) + 2) for i in range(n)]
    S = [m for m in (np.array(np.meshgrid(*rngs, indexing='ij')).reshape(n, -1).T) if np.linalg.norm(m - b) < mu]
    w = weights(S); J = floor(mu / (4 * sqrt(n)))
    for m in S:
        assert abs(w[tuple(m)] - np.prod([1.0 / (m[i] - ceil(b[i]) + 1) for i in range(n)])) < 1e-12
    good = sum(w[tuple(m)] * float(phi(np.array([np.linalg.norm(m - b) / mu]), n)[0]) for m in S)
    if J >= 1: assert good >= (3 / 4) ** n * log(mu / (4 * sqrt(n))) ** n
print("(3) places m_i - ceil(b_i) + 1 and the lower bound for the weighted tree sum: no violation in 60 cases")

worst = 0
for _ in range(40):   # sections of random unions of horns: Y = {y : no ball of radius delta over y}, d = 1, n = 2
    alpha = rng.choice([1.0, 0.5]); c0 = rng.uniform(.2, .6); h = .5; L = 3; ang = rng.uniform(0, 2 * np.pi, L); lam = 200
    pts = rng.uniform(-1, 1, (25, 2)); idx = rng.integers(0, L, 25)
    x1 = np.arange(-1.6, 1.6, 1 / lam); m = 640; g0 = -1.6; dg = 1 / 200.
    V = np.zeros((len(x1), m), bool); g = g0 + dg * np.arange(m)
    for p, l in zip(pts, idx):
        nu = np.array([np.cos(ang[l]), np.sin(ang[l])])
        X, Yg = x1[:, None] - p[0], g[None, :] - p[1]
        for s in np.linspace(.004, h, 60): V |= (X - s * nu[0]) ** 2 + (Yg - s * nu[1]) ** 2 < (c0 * s ** (1 / alpha)) ** 2
    run = np.array([(np.diff(np.flatnonzero(np.concatenate([[1], ~v, [1]]))) - 1).max() * dg / 2 for v in V])
    for delta in (.05, .1, .2): worst = max(worst, (V.any(1) & (run < delta)).sum() / (lam * delta ** alpha))
print("(4) thin sections of unions of 25 horns in the plane: number / (lambda delta^alpha) <= %.2f" % worst)
