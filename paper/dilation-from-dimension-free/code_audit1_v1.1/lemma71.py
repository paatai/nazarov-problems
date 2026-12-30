# Curated by Paata Ivanisvili
# N104, paper audit 1 of version 1.1: attempts to refute Lemma 7.1 and Remark 7.4 (no proof).
# For random affine l, n, delta and a random closed set D (union of intervals and points) the largest mass of a density
# 0 <= beta <= 1 outside D with |beta on [x,y]| <= delta |x-y| (x in D) is computed by linear programs, gap by gap.
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(71)


def gap(p, q, n, a, b, left, right, d, N=220):
    x = np.linspace(a, b, N + 1); h = (b - a) / N
    F = lambda t: (p + (q - p) * t)
    c = np.mean([F(x[:-1] + s * h) ** (n - 1) for s in (np.arange(6) + .5) / 6], axis=0) * h
    T = np.tril(np.ones((N, N))) * h
    A = ([T] if left else []) + ([T.T] if right else [])
    r = ([d * (x[1:] - a)] if left else []) + ([d * (b - x[:-1])] if right else [])
    s = linprog(-c, A_ub=np.vstack(A), b_ub=np.concatenate(r), bounds=(0, 1), method='highs')
    assert s.status == 0
    return -s.fun


def mass(p, q, n, a, b):
    if abs(p - q) < 1e-12:
        return p ** (n - 1) * (b - a)
    F = lambda t: (p + (q - p) * t) ** n / (n * (q - p))
    return F(b) - F(a)


worst = 9
for it in range(260):
    n = int(rng.integers(1, 7)); d = rng.uniform(.05, .95)
    p, q = rng.uniform(0, 1, 2)
    if it % 4 == 0: p, q = 1.0, 0.0
    if it % 4 == 1: p, q = 0.0, 1.0
    k = int(rng.integers(1, 4)); t = np.sort(rng.uniform(0, 1, 2 * k))
    D = [(t[2 * i], t[2 * i + 1]) for i in range(k)]
    if k > 1 and rng.random() < .4: D[0] = (D[0][0], D[0][0])          # an isolated point
    tot = mass(p, q, n, 0, 1)
    VD = sum(mass(p, q, n, a, b) for a, b in D) / tot
    e = [(0, D[0][0], False, True)] + [(D[i][1], D[i + 1][0], True, True) for i in range(k - 1)] + [(D[-1][1], 1, True, False)]
    out = sum(gap(p, q, n, a, b, l, r, d) for a, b, l, r in e if b - a > 1e-3) / tot
    worst = min(worst, (1 - out) - (d * VD ** (1 / n) + 1 - d) ** n)
print("Lemma 7.1: 260 cases, smallest V(A) - (delta V(D)^(1/n) + 1 - delta)^n = %.2e" % worst)
t = np.linspace(1e-6, 1, 200001)
print("Remark 7.4: min of (1-t)^d - (1 - d t - (1-d) t^2):", ["%.1e" % np.min((1 - t) ** d - (1 - d * t - (1 - d) * t * t)) for d in (.05, .3, .5, .7, .95)])
