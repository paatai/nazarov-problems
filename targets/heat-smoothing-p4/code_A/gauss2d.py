# Curated by Paata Ivanisvili
# p = 4, two Gaussian variables: minimize R(f) = E f^3 Lf / (d E f^4) over Hermite degrees [d, D] (total degree).
# Starts: the one-variable minimizer (as a ridge, unperturbed and perturbed), random functions.
# usage: python3 gauss2d.py d D nrandom
import sys
import numpy as np
from scipy.optimize import minimize
import gauss1d as g1

rng = np.random.default_rng(1)
d, D, nrandom = (int(t) for t in sys.argv[1:4])

r1, y1, s1, deg1, xb, md = g1.solve(d, D, g1.exp_and_random(d))
print("1D: d=%d D=%d inf R = %.6f" % (d, D, r1), flush=True)

x, V1, deg, s = g1.setup(d, D)       # V1 columns are degrees d..D (scaled); rebuild full 0..D
from scipy.special import roots_hermitenorm
Q = 2 * D + 2
x, w = roots_hermitenorm(Q)
w = w / w.sum()
V = np.zeros((Q, D + 1))
V[:, 0] = np.exp(np.log(np.maximum(w, 1e-320)) / 4)
V[:, 1] = x * V[:, 0]
for a in range(1, D):
    V[:, a + 1] = (x * V[:, a] - np.sqrt(a) * V[:, a - 1]) / np.sqrt(a + 1)
A = np.arange(D + 1)
total = A[:, None] + A[None, :]
mask = (total >= d) & (total <= D)
S = np.where(mask, 3.0 ** (-(total - d) / 2.0), 0.0)
T = total.astype(float)


def fun(y):
    C = np.zeros(total.shape)
    C[mask] = y
    C = C * S
    f = V @ C @ V.T
    g = V @ (C * T) @ V.T
    f3 = f ** 3
    Aq, Bq = (f3 * g).sum(), (f3 * f).sum()
    gA = 3 * (V.T @ (f * f * g) @ V) + T * (V.T @ f3 @ V)
    gB = 4 * (V.T @ f3 @ V)
    r = Aq / (d * Bq)
    G = (gA / Aq - gB / Bq) * r * S
    return r, G[mask]


ridge = np.zeros(total.shape)
ridge[d:, 0] = y1 * s1 / np.where(S[d:, 0] > 0, S[d:, 0], 1)
starts = [("ridge", ridge[mask])]
for eps in (1e-2, 1e-1, 0.5):
    noise = rng.standard_normal(total.shape) * np.exp(-0.3 * (total - d))
    starts.append(("ridge+%.0e" % eps, (ridge + eps * np.abs(ridge).max() * noise)[mask]))
for k in range(nrandom):
    starts.append(("random%d" % k, (rng.standard_normal(total.shape) * np.exp(-rng.uniform(0.1, 0.8) * (total - d)))[mask]))
best = None
for name, y0 in starts:
    C = np.zeros(total.shape)
    C[mask] = y0
    y0 = y0 / np.abs(V @ (C * S) @ V.T).max()
    res = minimize(fun, y0, jac=True, method="L-BFGS-B",
                   options={"maxiter": 3000, "maxfun": 5000, "maxcor": 30, "ftol": 1e-14, "gtol": 1e-10})
    print("   start %-12s -> R = %.6f (nit %d)" % (name, res.fun, res.nit), flush=True)
    if best is None or res.fun < best[0]:
        best = (res.fun, name, res.x)
C = np.zeros(total.shape)
C[mask] = best[2]
C = C * S
E2 = C ** 2 / (C ** 2).sum()
marg = [(E2[A == a, :].sum()) for a in range(D + 1)]
# how far from a ridge: fraction of L2 mass captured by the best single direction (via the degree-1 rotation test)
print("2D: d=%d D=%d inf R = %.6f (start %s); 1D value %.6f; ratio %.4f" % (d, D, best[0], best[1], r1, best[0] / r1))
np.save("/tmp/g2d_%d_%d.npy" % (d, D), C)
