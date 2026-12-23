# Curated by Paata Ivanisvili
# Which direction theta has R(f_theta) <= R(f)?  Compare theta maximizing E f_theta^4, E f_theta^2, and the best theta.
# usage: python3 which_direction.py d D trials seed
import sys
import numpy as np
from math import comb
from scipy.special import roots_hermitenorm
d, D, trials, seed = (int(t) for t in sys.argv[1:5])
rng = np.random.default_rng(seed)
Q = 2 * D + 2
x, w = roots_hermitenorm(Q); w = w / w.sum()
V = np.zeros((Q, D + 1)); V[:, 0] = 1; V[:, 1] = x
for a in range(1, D):
    V[:, a + 1] = (x * V[:, a] - np.sqrt(a) * V[:, a - 1]) / np.sqrt(a + 1)
A = np.arange(D + 1); total = A[:, None] + A[None, :]
mask = (total >= d) & (total <= D)
sb = np.array([[np.sqrt(comb(n, a)) if a <= n else 0.0 for a in range(D + 1)] for n in range(D + 1)])
ths = np.linspace(0, np.pi, 721)[:-1]
co, si = np.cos(ths), np.sin(ths)
# matrix: coefficients c_n(theta) for all theta at once
def coeffs_all(C):
    c = np.zeros((len(ths), D + 1))
    for n in range(d, D + 1):
        for a in range(n + 1):
            if C[a, n - a] != 0:
                c[:, n] += C[a, n - a] * sb[n, a] * co**a * si**(n - a)
    return c
W2 = np.outer(w, w)
def R2(C):
    f = V @ C @ V.T; g = V @ (C * total) @ V.T
    return float((W2 * f**3 * g).sum() / (d * (W2 * f**4).sum())), float((W2 * f**4).sum())
stats = {"max E4": 0, "max E2": 0, "best": 0}
worst = {"max E4": -1, "max E2": -1}
near = 0
for t in range(trials):
    if t % 4 == 0:
        # near a random ridge: ridge plus small two-dimensional perturbation
        C = np.zeros(total.shape)
        C[d:, 0] = rng.standard_normal(D + 1 - d) * 3.0 ** (-(np.arange(d, D + 1) - d) / 2)
        C += 10 ** rng.uniform(-3, -0.5) * rng.standard_normal(total.shape) * mask * 3.0 ** (-(total - d) / 2)
        C *= mask
    else:
        C = rng.standard_normal(total.shape) * mask * np.exp(-rng.uniform(0, 1.5) * (total - d)) * 3.0 ** (-(total - d) / 2)
        if t % 4 == 1: C *= rng.random(total.shape) < 0.5
    if not (C != 0).any(): continue
    r2, e4 = R2(C)
    c = coeffs_all(C)
    F = c @ V.T                                   # f_theta on nodes, shape (theta, Q)
    E4 = (w * F**4).sum(1)
    E2 = (c**2).sum(1)
    NN = (w * F**3 * ((c * A) @ V.T)).sum(1)
    with np.errstate(divide='ignore', invalid='ignore'):
        R = np.where(E4 > 1e-14 * E4.max(), NN / (d * E4), np.inf)
    for name, idx in (("max E4", int(np.argmax(E4))), ("max E2", int(np.argmax(E2)))):
        if R[idx] - r2 > 1e-6:
            stats[name] += 1
            worst[name] = max(worst[name], R[idx] - r2)
    if R.min() - r2 > 1e-6:
        stats["best"] += 1
print("d=%d D=%d trials=%d; violations of R(f_theta) <= R(f):" % (d, D, trials))
print("   theta = argmax E f_theta^4: %d (worst excess %.4f)" % (stats["max E4"], worst["max E4"]))
print("   theta = argmax E f_theta^2: %d (worst excess %.4f)" % (stats["max E2"], worst["max E2"]))
print("   best theta on the grid    : %d" % stats["best"])
