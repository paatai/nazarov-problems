# Curated by Paata Ivanisvili
# p = 4 or 6, m = 1, 2 or 3 Gaussian variables: minimize R(f) = E |f|^{p-2} f Lf / (d E |f|^p)
# over Hermite degrees [d, D] (total degree). Exact quadrature: Q = pD/2 + 1 nodes per variable.
# usage: python3 gauss_nd.py p m d D nrandom
import sys
import numpy as np
from scipy.special import roots_hermitenorm
from scipy.optimize import minimize

p, m, d, D, nrandom = (int(t) for t in sys.argv[1:6])
assert p % 2 == 0
rng = np.random.default_rng(3)
Q = p * D // 2 + 1
x, w = roots_hermitenorm(Q)
w = w / w.sum()
V = np.zeros((Q, D + 1))
V[:, 0] = np.exp(np.log(np.maximum(w, 1e-320)) / p)
V[:, 1] = x * V[:, 0]
for a in range(1, D):
    V[:, a + 1] = (x * V[:, a] - np.sqrt(a) * V[:, a - 1]) / np.sqrt(a + 1)
A = np.arange(D + 1)
total = sum(np.meshgrid(*([A] * m), indexing="ij")) if m > 1 else A
mask = (total >= d) & (total <= D)
S = np.where(mask, float(p - 1) ** (-(total - d) / 2.0), 0.0)
T = total.astype(float)


def synth(C):
    f = C
    for _ in range(m):
        f = np.tensordot(f, V, axes=(0, 1))
    return f


def adj(F):
    c = F
    for _ in range(m):
        c = np.tensordot(c, V, axes=(0, 0))
    return c


def fun(y):
    C = np.zeros(total.shape)
    C[mask] = y
    C = C * S
    f = synth(C)
    g = synth(C * T)
    fp1 = f ** (p - 1)
    Aq, Bq = float((fp1 * g).sum()), float((fp1 * f).sum())
    a1 = adj(fp1)
    gA = (p - 1) * adj(f ** (p - 2) * g) + T * a1
    gB = p * a1
    r = Aq / (d * Bq)
    G = (gA / Aq - gB / Bq) * r * S
    return r, G[mask]


def run(name, y0):
    C = np.zeros(total.shape)
    C[mask] = y0
    y0 = y0 / np.abs(synth(C * S)).max()
    res = minimize(fun, y0, jac=True, method="L-BFGS-B",
                   options={"maxiter": 3000, "maxfun": 4000, "maxcor": 30, "ftol": 1e-14, "gtol": 1e-10})
    print("   %-10s R = %.6f (nit %d)" % (name, res.fun, res.nit), flush=True)
    return res.fun, res.x


def one_dim_best():
    la = np.array([0.0] + list(np.cumsum(np.log(np.arange(1, D + 1))) / 2))
    best = None
    for tau in np.sqrt(d) * np.array([0.4, 0.6, 0.8, 1.0, 1.3]):
        for sgn in (1, -1):
            c = np.zeros(total.shape)
            idx = (slice(d, D + 1),) + (0,) * (m - 1)
            e = A[d:] * np.log(tau) - la[d:]
            c[idx] = np.exp(e - e.max()) * (float(sgn) ** A[d:])
            y0 = np.where(S > 0, c / np.where(S > 0, S, 1), 0)[mask]
            r, y = run("ridge", y0)
            if best is None or r < best[0]:
                best = (r, y)
    return best


r1, y1 = one_dim_best()
best = (r1, "ridge", y1)
for eps in (1e-1, 0.5):
    noise = rng.standard_normal(total.shape) * np.exp(-0.3 * (total - d))
    C = np.zeros(total.shape)
    C[mask] = y1
    r, y = run("ridge+%.1g" % eps, (C + eps * np.abs(C).max() * noise)[mask])
    if r < best[0]:
        best = (r, "pert", y)
for k in range(nrandom):
    r, y = run("random%d" % k, (rng.standard_normal(total.shape) * np.exp(-rng.uniform(0.1, 0.8) * (total - d)))[mask])
    if r < best[0]:
        best = (r, "random", y)
print("p=%d m=%d d=%d D=%d: ridge value %.6f, best %.6f (%s), ratio %.6f" % (p, m, d, D, r1, best[0], best[1], best[0] / r1))
