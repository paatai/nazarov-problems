# Curated by Paata Ivanisvili
"""Audit 1.  Numerical check (evidence only) of the optional strengthening of Proposition 1.3(b):
   (i)  |E g|^q + (2/pi)^{q-4} E|Tg|^q <= E|g|^q  for q >= 4;   (ii)  E|f|^p - |E f|^p <= (pi/2)^{4-3p} E|grad f|^p  for 1 < p <= 4/3."""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import sys
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from optimise import setup, starts, rho_p

rng = np.random.default_rng(8)
a = b = 0
for n in (1, 2, 3, 4, 5, 6):
    X, W, sz, D, T = setup(n)
    for g in starts(n, X, W, sz, rng, 600):
        if not np.any(g):
            continue
        for shift in (0.0, rng.normal(), 10.0 ** rng.uniform(-3, 2)):
            u = g + shift * np.abs(g).max()
            r = np.sqrt(((T @ u) ** 2).sum(0))
            for q in (4.0, 4.4, 6.0, 10.0, 30.0):
                a = max(a, (abs(u.mean()) ** q + (2 / np.pi) ** (q - 4) * (r ** q).mean()) / (np.abs(u) ** q).mean())
            G = np.sqrt(((D @ u) ** 2).sum(0))
            if G.max() > 1e-9:
                for p in (1.01, 1.1, 1.2, 1.3, 4 / 3):
                    b = max(b, (2 / np.pi) ** (4 - 3 * p) * ((np.abs(u) ** p).mean() - abs(u.mean()) ** p) / (G ** p).mean())
print("random and structured starts, n <= 6: largest quotients (i) %.9f, (ii) %.9f" % (a, b))
c = 0
for n in (2, 3, 4):
    X, W, sz, D, T = setup(n)
    for p in (1.05, 1.15, 1.25):
        for g in starts(n, X, W, sz, rng, 60):
            if np.any(g) and np.ptp(g) > 1e-9:
                r = minimize(lambda z: tuple(-x for x in rho_p(z, D, p)), g, jac=True, method="L-BFGS-B", options=dict(maxiter=800))
                if np.isfinite(r.fun):
                    c = max(c, (2 / np.pi) ** (4 - 3 * p) * -r.fun)
print("after maximisation of the ratio, n <= 4: largest quotient (ii) %.9f   (all must be <= 1)" % c)
