# Curated by Paata Ivanisvili
# p = 4 on the cube {-1,1}^n: minimize R(f) = E f^3 Nf / (d E f^4) over all f with no terms of degree < d (n <= 10).
# usage: python3 cube_small.py n d nstarts seed
import sys
import numpy as np
from scipy.optimize import minimize

n, d, nstarts, seed = (int(t) for t in sys.argv[1:5])
rng = np.random.default_rng(seed)
N = 1 << n
pop = np.array([bin(i).count("1") for i in range(N)])
mask = pop >= d


def wht(a):
    a = a.copy()
    h = 1
    while h < N:
        a = a.reshape(-1, 2 * h)
        u, v = a[:, :h].copy(), a[:, h:].copy()
        a[:, :h], a[:, h:] = u + v, u - v
        a = a.reshape(-1)
        h *= 2
    return a


def fun(y):
    c = np.zeros(N)
    c[mask] = y
    f = wht(c)                     # values f(x) = sum_S c_S w_S(x)
    g = wht(c * pop)
    f3 = f ** 3
    A, B = (f3 * g).mean(), (f3 * f).mean()
    gA = 3 * wht(f * f * g) / N + pop * wht(f3) / N
    gB = 4 * wht(f3) / N
    r = A / (d * B)
    return r, ((gA / A - gB / B) * r)[mask]


best = None
for s in range(nstarts):
    c = rng.standard_normal(mask.sum()) * np.exp(-rng.uniform(0, 1.0) * (pop[mask] - d))
    if s % 3 == 1:
        # symmetric start: function of sum x_i
        prof = rng.standard_normal(n + 1)
        c = prof[pop[mask]]
    if s % 3 == 2:
        c = c * (rng.random(len(c)) < 0.2) + 1e-3 * rng.standard_normal(len(c))
    r = minimize(fun, c / np.linalg.norm(c), jac=True, method="L-BFGS-B",
                 options={"maxiter": 2000, "maxcor": 20, "ftol": 1e-13, "gtol": 1e-9})
    if best is None or r.fun < best[0]:
        best = (r.fun, r.x, s % 3)
c = np.zeros(N)
c[mask] = best[1]
sym = np.array([np.std(c[pop == j]) / (np.abs(c[pop == j]).max() + 1e-300) for j in range(d, n + 1)])
print("n=%d d=%d: min R = %.6f (start type %d); level-wise asymmetry of coefficients (0 = symmetric): %s"
      % (n, d, best[0], best[2], np.round(sym, 3)))
