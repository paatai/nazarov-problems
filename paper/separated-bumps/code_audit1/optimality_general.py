"""Curated by Paata Ivanisvili

Optional statement of AUDIT_paper_1.md, Section 5 (O1): the optimality theorem for all growth
functions with Phi(0) = 0, without the hypothesis that Phi(t)/t^theta is nondecreasing.

u = 1_[0,a)/a,  v(x) = (a*Phinv(max(1, x/(2a))))^(p-1) on [0,1),  a = 2^-m.
Checks: sup_I ||u||_{Phi,I}^{p-1} <v>_I <= 1,  sup_I <u>_I ||v||_{L^infty(I)}^{p'-1} <= 1,
and int_{2a}^1 x^{-p} v dx >= c int_{t>=1, Phi(t)<=N} (t/Phi)^{p-1} dt/t  with 1/(2a) >= 2N.
Also the normalization paragraph of Section 5 of the paper (printed version).
Evidence only; one process.
"""
import math
import random

import numpy as np

random.seed(5)
rng = np.random.default_rng(5)


def random_growth(T=2.0 ** 30, plateaus=True):
    """Step function: values w[i] on [b[i], b[i+1]); Phi(t) >= t for t >= 1; Phi(0) = 0."""
    n = rng.integers(5, 60)
    b = np.sort(np.concatenate([[2.0 ** -6], 2.0 ** rng.uniform(-6, 30, n)]))
    b = np.concatenate([[0.0], b, [T]])
    w = np.zeros(len(b) - 1)
    for i in range(1, len(w)):
        low = b[i + 1] if b[i + 1] >= 1 else 0.0
        extra = low * 2.0 ** (rng.exponential(1.0) if rng.random() < 0.6 else 0.0)
        w[i] = max(w[i - 1], extra, 2.0 ** rng.uniform(-8, 0) if b[i] < 1 else 0.0)
    w[0] = 0.0 if rng.random() < 0.7 else min(w[1], 2.0 ** rng.uniform(-8, 3))
    return b, w


def Phi(b, w, t):
    if t == 0:
        return 0.0
    i = np.searchsorted(b, t, side='right') - 1
    return w[min(i, len(w) - 1)]


def Phinv(b, w, y):
    """sup{t : Phi(t) <= y}"""
    ok = np.nonzero(w <= y)[0]
    return 0.0 if len(ok) == 0 else b[ok[-1] + 1]


def integral(b, w, p, N):
    s = 0.0
    for i in range(len(w)):
        lo, hi = max(b[i], 1.0), b[i + 1]
        if hi > lo and w[i] <= N and w[i] > 0:
            s += (hi ** (p - 1) - lo ** (p - 1)) / (p - 1) / w[i] ** (p - 1)
    return s


worst1 = worst2 = 0.0
ratio = math.inf
ratio1 = math.inf
for trial in range(400):
    b, w = random_growth()
    p = random.choice([1.3, 2.0, 3.5])
    m = random.choice([4, 8, 14])
    a = 2.0 ** -m
    N = 1 / (4 * a)
    vf = lambda x: (a * Phinv(b, w, max(1.0, x / (2 * a)))) ** (p - 1) if 0 <= x < 1 else 0.0
    grid = np.concatenate([np.linspace(0, 1, 401), a * np.linspace(0, 4, 81)])
    grid = np.unique(grid)
    vg = np.array([vf(x) for x in grid])
    # random intervals that meet [0,a); v is nondecreasing on [0,1), so <v>_I <= sup v
    for _ in range(60):
        left = random.uniform(-2, a) if random.random() < 0.5 else a * random.uniform(-3, 1)
        right = left + 2.0 ** random.uniform(-m - 3, 1.5)
        inter = min(right, a) - max(left, 0.0)
        if inter <= 0:
            continue
        y = (right - left) / inter
        Pi = Phinv(b, w, y)
        xs = np.linspace(max(left, 0), min(right, 1), 400, endpoint=False)
        mean_v = sum(vf(x) for x in xs[::8]) / len(xs[::8]) * max(0.0, min(right, 1) - max(left, 0)) / (right - left)
        sup_v = max(vf(x) for x in (xs[-1], xs[0]))
        if Pi == 0:
            assert sup_v == 0
            continue
        worst1 = max(worst1, (1 / (a * Pi)) ** (p - 1) * mean_v)
        worst2 = max(worst2, 1 / (a * y) * sup_v ** (1 / (p - 1)))
    # lower bound: int_1^{1/(2a)} y^{-p} Phinv(y)^{p-1} dy, exactly for step functions
    ys = np.unique(np.concatenate([[1.0], w[(w > 1) & (w < 1 / (2 * a))], [1 / (2 * a)]]))
    low = sum(Phinv(b, w, ys[i]) ** (p - 1) * (ys[i] ** (1 - p) - ys[i + 1] ** (1 - p)) / (p - 1) for i in range(len(ys) - 1))
    I = integral(b, w, p, N)
    if I > 0:
        ratio = min(ratio, low / ((1 - 2 ** (1 - p)) * I))
print('sup ||u||^{p-1}<v>        ', round(worst1, 4), '(claim: <= 1)')
print('sup <u> ||v||_inf^{p\'-1}  ', round(worst2, 4), '(claim: <= 1)')
print('lower bound / claimed     ', round(ratio, 4), '(claim: >= 1)')

# printed normalization: ||u||_Phi <= c^{-1} Phi(c)^{1/theta} ||u||_{Phi*}, Phi* = max(Phi(ct)/Phi(c), t)
worst = 0.0
for trial in range(3000):
    th = random.choice([0.2, 0.5, 1.0])
    kn = np.sort(2.0 ** rng.uniform(-4, 14, 12))
    inc = rng.exponential(0.5, 12)

    def F(t, kn=kn, inc=inc, th=th):  # Phi(t)/t^theta = exp(sum of jumps) nondecreasing, Phi(t) >= t for t >= 1
        t = np.asarray(t, dtype=float)
        g = np.exp((inc * (t[..., None] >= kn)).sum(-1)) * t ** th
        return np.where(t > 0, np.maximum(g, np.where(t >= 1, t, 0.0)), 0.0)
    # max(g, t 1_{t>=1}) / t^theta is nondecreasing as well
    c = 2.0 ** random.uniform(0, 6)
    A = float(F(c))
    Fs = lambda t: np.maximum(F(c * np.asarray(t)) / A, t)
    vals = 2.0 ** rng.uniform(-10, 10, 6) * (rng.random(6) < 0.8)
    wt = rng.dirichlet(np.ones(6))

    def norm(G):
        lo, hi = -60.0, 60.0
        for _ in range(80):
            mid = (lo + hi) / 2
            if (wt * G(vals / 2.0 ** mid)).sum() <= 1:
                hi = mid
            else:
                lo = mid
        return 2.0 ** hi
    if vals.max() == 0:
        continue
    worst = max(worst, norm(F) / (norm(Fs) * A ** (1 / th) / c))
print('normalization: quotient   ', round(worst, 4), '(claim: <= 1)')
