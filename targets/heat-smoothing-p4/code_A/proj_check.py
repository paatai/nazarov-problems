# Curated by Paata Ivanisvili
# Follow-up of projection_test.py: find violations of "some direction theta has R(f_theta) <= R(f)" with an
# accurate minimization over theta, and print the worst example. usage: python3 proj_check.py d D trials seed
import sys
import numpy as np
from math import comb
from scipy.special import roots_hermitenorm
from scipy.optimize import minimize_scalar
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
def R1c(c):
    f = V @ c; B = (w * f**4).sum()
    return np.inf if B < 1e-300 else float((w * f**3 * (V @ (A * c))).sum() / (d * B))
def coeffs(C, th):
    c = np.zeros(D + 1); co, si = np.cos(th), np.sin(th)
    for n in range(d, D + 1):
        for a in range(n + 1):
            c[n] += C[a, n - a] * sb[n, a] * co**a * si**(n - a)
    return c
def R2(C):
    f = V @ C @ V.T; g = V @ (C * total) @ V.T; W = np.outer(w, w)
    return float((W * f**3 * g).sum() / (d * (W * f**4).sum()))
worst = (-1, None)
viol = 0
for t in range(trials):
    C = rng.standard_normal(total.shape) * mask * np.exp(-rng.uniform(0, 1.5) * (total - d)) * 3.0 ** (-(total - d) / 2)
    if t % 2: C *= rng.random(total.shape) < 0.5
    if not (C != 0).any(): continue
    r2 = R2(C)
    ths = np.linspace(0, np.pi, 73)
    vals = [R1c(coeffs(C, th)) for th in ths]
    j = int(np.argmin(vals))
    res = minimize_scalar(lambda th: R1c(coeffs(C, th)), bounds=(ths[max(j-1,0)], ths[min(j+1,72)]), method="bounded", options={"xatol": 1e-9})
    m = min(res.fun, min(vals))
    if m - r2 > 1e-7:
        viol += 1
        if m - r2 > worst[0]: worst = (m - r2, C.copy(), r2, m)
print("d=%d D=%d: violations %d / %d" % (d, D, viol, trials))
if worst[1] is not None:
    print("worst excess %.5f: R(f) = %.5f, min R(f_theta) = %.5f" % (worst[0], worst[2], worst[3]))
    C = worst[1]
    print("coefficients (a,b):", {(a, b): round(float(C[a, b]), 4) for a in range(D + 1) for b in range(D + 1) if C[a, b] != 0})
