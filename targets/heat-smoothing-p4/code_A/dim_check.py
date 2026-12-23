# Curated by Paata Ivanisvili
# p = 4, small windows [d,D], dimension m <= 5: minimize E f^3 Lf / E f^4 by many random starts, using exact 4-fold
# moments (tensor form); compares with the one-variable infimum.   usage: python3 dim_check.py d D m nstarts
import sys, itertools
import numpy as np
from math import factorial, sqrt
from scipy.optimize import minimize
from scipy.special import roots_hermitenorm
d, D, m, ns = (int(t) for t in sys.argv[1:5])
alphas = [al for al in itertools.product(range(D + 1), repeat=m) if d <= sum(al) <= D]
deg = np.array([sum(al) for al in alphas]); N = len(alphas)
Q = 2 * D + 1
x, w = roots_hermitenorm(Q); w = w / w.sum()
H = np.zeros((D + 1, Q)); H[0] = 1; H[1] = x
for a in range(1, D): H[a + 1] = (x * H[a] - sqrt(a) * H[a - 1]) / sqrt(a + 1)
mom1 = np.einsum('q,aq,bq,cq,eq->abce', w, H, H, H, H, optimize=True)
idx = np.array(alphas)
# evaluate by a random quadrature-free formula: values on the tensor grid are too many for m = 5, so use the product
# structure of moments: M_{ijkl} = prod_r mom1[alpha_i[r], alpha_j[r], alpha_k[r], alpha_l[r]]
def quartic(c):
    # compute E f^4 and E f^3 Lf via pairwise contraction over grid of points (tensor Gauss-Hermite with Q nodes)
    f = c; return f
rng = np.random.default_rng(1)
if Q ** m <= 3 * 10**6:
    grid = np.array(list(itertools.product(range(Q), repeat=m)))
    W = np.prod(w[grid], axis=1)
    E = np.ones((N, len(grid)))
    for r in range(m): E *= H[idx[:, r]][:, grid[:, r]]
    def fg(c):
        f = c @ E; g = (c * deg) @ E; f3 = f**3
        A, B = (W * f3 * g).sum(), (W * f3 * f).sum()
        dA = 3 * E @ (W * f * f * g) + deg * (E @ (W * f3)); dB = 4 * E @ (W * f3)
        r = A / B; return r, (dA / A - dB / B) * r
    best = 9; 
    for s in range(ns):
        c0 = rng.standard_normal(N) * 3.0 ** (-(deg - d) / 2)
        if s % 3 == 0:  # near a ridge plus noise
            c0 = np.array([sqrt(factorial(sum(al))) / sqrt(np.prod([factorial(a) for a in al])) * (1/sqrt(m))**sum(al) for al in alphas]) * rng.standard_normal(D + 1)[deg] + 0.3 * c0
        r = minimize(fg, c0 / np.linalg.norm(c0), jac=True, method="L-BFGS-B", options={"maxiter": 3000, "maxcor": 30, "ftol": 1e-15, "gtol": 1e-10})
        best = min(best, r.fun)
    print("m=%d d=%d D=%d: %d variables, best ratio %.8f over %d starts" % (m, d, D, N, best, ns), flush=True)
