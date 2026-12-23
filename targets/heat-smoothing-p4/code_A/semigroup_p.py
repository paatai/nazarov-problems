# Curated by Paata Ivanisvili
# p general: maximize  ||e^{-tL} f||_p / ||f||_p  over f with Hermite degrees in [d, D], m = 1, 2 variables.
# Is the two-variable supremum equal to the one-variable one?   usage: python3 semigroup_p.py d D t nrandom p Q
import sys
import numpy as np
from scipy.special import roots_hermitenorm
from scipy.optimize import minimize
d, D = int(sys.argv[1]), int(sys.argv[2]); t = float(sys.argv[3]); nrandom = int(sys.argv[4]); p = float(sys.argv[5]); Q = int(sys.argv[6])
rng = np.random.default_rng(4)
pass
x, w = roots_hermitenorm(Q); w = w / w.sum()
V = np.zeros((Q, D + 1)); V[:, 0] = np.exp(np.log(np.maximum(w, 1e-320)) / p); V[:, 1] = x * V[:, 0]
for a in range(1, D): V[:, a + 1] = (x * V[:, a] - np.sqrt(a) * V[:, a - 1]) / np.sqrt(a + 1)
A = np.arange(D + 1)
def problem(m):
    total = A if m == 1 else A[:, None] + A[None, :]
    mask = (total >= d) & (total <= D)
    S = np.where(mask, max(p-1,1/(p-1))**(-(total - d) / 2.0), 0.0)
    E = np.exp(-t * (total - d))                # e^{-t(L-d)}: ratio of L4 norms relative to e^{-td}
    syn = (lambda C: V @ C) if m == 1 else (lambda C: V @ C @ V.T)
    adj = (lambda F: V.T @ F) if m == 1 else (lambda F: V.T @ F @ V)
    def fun(y):
        C = np.zeros(total.shape); C[mask] = y; C = C * S
        f = syn(C); g = syn(C * E)
        a, b = (np.abs(g)**p).sum(), (np.abs(f)**p).sum()
        gr = p * E * adj(np.sign(g)*np.abs(g)**(p-1)) / a - p * adj(np.sign(f)*np.abs(f)**(p-1)) / b
        return -np.log(a / b) / p, (-gr / p * S)[mask]
    def go(C0):
        y = np.where(S > 0, C0 / np.where(S > 0, S, 1), 0)[mask]
        y = y / np.abs(syn(np.where(mask, C0, 0))).max()
        r = minimize(fun, y, jac=True, method="L-BFGS-B", options={"maxiter": 3000, "maxcor": 30, "ftol": 1e-15, "gtol": 1e-11})
        return -r.fun, r.x
    return total, mask, S, go
total1, mask1, S1, go1 = problem(1)
best1 = -9; y1 = None
la = np.array([0.0] + list(np.cumsum(np.log(np.arange(1, D + 1))) / 2))
for tau in np.sqrt(d) * np.array([0.3, 0.5, 0.8, 1.2]):
    for s in (1, -1):
        c = np.zeros(D + 1); e = A[d:] * np.log(tau) - la[d:]; c[d:] = np.exp(e - e.max()) * float(s)**A[d:]
        r, y = go1(c)
        if r > best1: best1, y1 = r, y
for k in range(4):
    c = np.zeros(D + 1); c[d:] = rng.standard_normal(D + 1 - d) * 3.0 ** (-(A[d:] - d) / 2)
    r, y = go1(c)
    if r > best1: best1, y1 = r, y
c1 = np.zeros(D + 1); c1[mask1] = y1 * S1[mask1]
total2, mask2, S2, go2 = problem(2)
best2 = -9
C = np.zeros((D + 1, D + 1)); C[:, 0] = c1
for eps in (0.0, 0.05, 0.3):
    r, _ = go2(C + eps * np.abs(c1).max() * rng.standard_normal(C.shape) * np.exp(-0.3 * np.maximum(total2 - d, 0)))
    best2 = max(best2, r)
for k in range(nrandom):
    r, _ = go2(rng.standard_normal(C.shape) * np.exp(-rng.uniform(0.1, 0.8) * np.maximum(total2 - d, 0)) * S2)
    best2 = max(best2, r)
print("p=%.4g Q=%d d=%d D=%d t=%.3f: log(||e^{-t(L-d)}f||_p/||f||_p): 1D sup %.8f, 2D sup %.8f, difference %.1e" % (p, Q, d, D, t, best1, best2, best2 - best1))
