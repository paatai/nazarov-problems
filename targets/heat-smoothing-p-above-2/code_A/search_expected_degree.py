# Curated by Paata Ivanisvili
# Searches (floating point, evidence only) for the open inequality (ED) of constructor_A.md:  D_s(R) <= C E R N R .
#  (a) R^2 = 1 - eta + eta prod_i (1 + beta x_i) on {-1,1}^n, n <= 40, s = 1/2: largest ratio D_s(R)/E R N R
#      (R is symmetric, so polynomials of degree <= j reduce to polynomials of degree <= j in the number m of minus signs)
#  (b) all R > 0 on {-1,1}^n, n <= 4: largest value of (d/ds D_s(R)) / D_s(R), by the formula
#      d/ds D_s(R) = -2 sum_j < log R . P_j R , (1-P_j) R >,  P_j = projection onto R^s P_{<=j}
#  (c) the same expression when the weight R^{2s} is replaced by an arbitrary weight w (then the sign is not preserved)
import itertools
from math import lgamma, log
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(3)
print("Curated by Paata Ivanisvili")

def ratio_mixture(n, leta, beta, s):
    m = np.arange(n + 1); lp = np.array([lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1) - n * log(2) for i in m])
    lr = np.logaddexp(np.log1p(-np.exp(leta)), leta + (n - m) * np.log1p(beta) + m * np.log1p(-beta))   # log R^2
    v = np.exp((lr + lp) / 2); sw = np.exp((s * lr + lp) / 2); t = (n - 2 * m) / n
    q = sw / np.linalg.norm(sw); Q = [q]; res = v - q * (q @ v); D = res @ res
    for j in range(1, n):
        q = t * Q[-1]; A = np.array(Q)
        for _ in range(3): q = q - A.T @ (A @ q)
        q /= np.linalg.norm(q); Q.append(q); res = res - q * (q @ res); D += res @ res
    H = np.exp(lr / 2)
    return D / (0.5 * np.sum(np.exp(lp[:-1]) * (n - m[:-1]) * (H[:-1] - H[1:]) ** 2))

for n in (5, 10, 20, 30, 40):
    best = max(((ratio_mixture(n, a, b, 0.5), a, b) for a in np.linspace(-0.5 * n, -0.5, 40) for b in (.6, .8, .9, .95, .98, .99)))
    r = minimize(lambda z: -ratio_mixture(n, z[0], 1 - np.exp(z[1]), 0.5), [best[1], np.log(1 - best[2])], method="Nelder-Mead", options=dict(maxiter=300))
    print(f"(a) n={n}: largest ratio {-r.fun:.4f} at log eta = {r.x[0]:.2f}, beta = {1 - np.exp(r.x[1]):.4f}", flush=True)

def basis(n):
    X = np.array(list(itertools.product([1, -1], repeat=n))).reshape(2 ** n, n)
    S = sorted(range(2 ** n), key=lambda i: (bin(i).count("1"), i)); lev = np.array([bin(i).count("1") for i in S])
    M = np.ones((2 ** n, 2 ** n))
    for c, k in enumerate(S):
        for i in range(n):
            if k >> i & 1: M[:, c] *= X[:, i]
    return M, lev

def quotient(logV, logw, phi, M, lev):
    """sum_j <phi P_jV,(1-P_j)V>_w / sum_j |(1-P_j)V|_w^2 , weighted projections"""
    sw = np.exp((logw - logw.max()) / 2); v = sw * np.exp(logV - logV.max()); Q, _ = np.linalg.qr(sw[:, None] * M)
    a = Q.T @ v; g = np.zeros(len(v)); num = den = 0.0
    for j in range(lev.max()):
        i = lev == j; g = g + Q[:, i] @ a[i]; e = v - g; num += np.sum(phi * g * e); den += e @ e
    return num / den if den > 1e-10 * (v @ v) else np.nan

def minimum(fun, dim, starts):
    best = np.inf
    for _ in range(starts):
        f = lambda z: (lambda q: q if np.isfinite(q) else 1e3)(fun(z))
        r = minimize(f, rng.normal(size=dim) * rng.uniform(.3, 2), method="L-BFGS-B", bounds=[(-6, 6)] * dim, options=dict(maxiter=200))
        best = min(best, r.fun)
    return best

for n in (2, 3, 4):
    M, lev = basis(n); row = []
    for s in (0.0, 0.25, 0.5, 0.75):
        row.append(-2 * minimum(lambda x: quotient((1 - s) * x, 2 * s * x, x, M, lev), 2 ** n, 10 if n < 4 else 6))
    print(f"(b) n={n}: largest D'/D found at s=0, .25, .5, .75: " + " ".join(f"{c:.3f}" for c in row), flush=True)
for n in (2, 3):
    M, lev = basis(n); N = 2 ** n
    print(f"(c) n={n}, arbitrary weight: smallest sum_j <log V P_jV,(1-P_j)V>_w / D found: {minimum(lambda z: quotient(z[:N], z[N:], z[:N], M, lev), 2 * N, 12):.4f}", flush=True)
