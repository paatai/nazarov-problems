# Curated by Paata Ivanisvili
# p = 4, two Gaussian variables: for f with Hermite degrees in [d, D] compare R(f) with the smallest
# R(f_theta) over directions theta, where f_theta(t) = E[f | <X, theta> = t] = sum_n c_n(theta) h_n(t),
# c_n(theta) = sum_{a+b=n} f_ab binom(n,a)^{1/2} cos^a sin^b.   (f_theta is again a tail function.)
# usage: python3 projection_test.py d D trials
import sys
import numpy as np
from math import comb
from scipy.special import roots_hermitenorm

d, D, trials = (int(t) for t in sys.argv[1:4])
rng = np.random.default_rng(7)
Q = 2 * D + 2
x, w = roots_hermitenorm(Q)
w = w / w.sum()
V = np.zeros((Q, D + 1))
V[:, 0] = 1
V[:, 1] = x
for a in range(1, D):
    V[:, a + 1] = (x * V[:, a] - np.sqrt(a) * V[:, a - 1]) / np.sqrt(a + 1)
W2 = np.outer(w, w)
A = np.arange(D + 1)
total = A[:, None] + A[None, :]
mask = (total >= d) & (total <= D)
S = 3.0 ** (-(total - d) / 2.0)


def R1(c):
    f = V @ c
    B = (w * f ** 4).sum()
    if B < 1e-300:
        return np.inf
    return float((w * f ** 3 * (V @ (A * c))).sum() / (d * B))


def R2(C):
    f = V @ C @ V.T
    g = V @ (C * total) @ V.T
    return float((W2 * f ** 3 * g).sum() / (d * (W2 * f ** 4).sum()))


thetas = np.linspace(0, np.pi, 181)[:-1]
worst = 0.0
count = 0
hist = []
for t in range(trials):
    C = rng.standard_normal(total.shape) * mask * S * np.exp(-rng.uniform(0, 0.8) * (total - d))
    if t % 3 == 0:
        # a few ridge-like and product-like examples
        C = C * (rng.random(total.shape) < 0.3)
        if not C.any():
            continue
    r2 = R2(C)
    best = np.inf
    for th in thetas:
        c = np.zeros(D + 1)
        for n in range(d, D + 1):
            for a in range(n + 1):
                b = n - a
                if C[a, b] != 0:
                    c[n] += C[a, b] * np.sqrt(comb(n, a)) * np.cos(th) ** a * np.sin(th) ** b
        best = min(best, R1(c))
    gap = best - r2
    hist.append(gap)
    if gap > 1e-9:
        count += 1
        worst = max(worst, gap)
hist = np.array(hist)
print("d=%d D=%d: %d trials, min_theta R(f_theta) > R(f) in %d cases, largest excess %.4f; median gap %.4f"
      % (d, D, len(hist), count, worst, np.median(hist)))
