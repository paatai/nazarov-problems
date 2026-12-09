"""R3 illustration (floating point, evidence only): numerical inf of R_p over ALL f on {-1,1}^n,
small n, several p.  R3 predicts kappa_{p,n} = 1 (inf R_p = 1, attained at dictators) for p near 2."""
import itertools
import numpy as np
from scipy.optimize import minimize


def cube(n):
    X = np.array(list(itertools.product([-1, 1], repeat=n)))
    idx = {tuple(x): i for i, x in enumerate(X)}
    nb = np.array([[idx[tuple(np.where(np.arange(n) == j, -x, x))] for j in range(n)] for x in X])
    return X, nb


def logR(f, nb, p):
    g = np.sqrt(np.sum(((f[:, None] - f[nb]) / 2) ** 2, axis=1))
    den = np.mean(np.abs(f) ** p) - abs(np.mean(f)) ** p
    if den <= 1e-14:
        return 10.0
    return np.log(np.mean(g ** p) / den)


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    for n in [2, 3, 4]:
        X, nb = cube(n)
        for p in [1.05, 1.2, 1.4, 1.6, 1.8, 1.95]:
            best = np.inf
            for t in range(60):
                f0 = rng.normal(size=2 ** n) + rng.normal() * 2
                res = minimize(logR, f0, args=(nb, p), method="Nelder-Mead",
                               options={"maxiter": 20000, "xatol": 1e-10, "fatol": 1e-13})
                best = min(best, res.fun)
            print(f"n={n} p={p:.2f}: numerical inf R_p ~ {np.exp(best):.6f}", flush=True)
