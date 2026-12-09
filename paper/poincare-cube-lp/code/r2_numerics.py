"""R2 sanity checks (floating point, evidence only).
Search for g on {-1,1}^n with E[x_1 g]=0, ||g||_inf <= eta, max|grad g| <= eta and
Phi_p(x_1+g) = E|grad f|^p - E|f|^p + |E f|^p < 0   (i.e. R_p(x_1+g) < 1).
Also evaluates the 1-D constant condition (C) used in the written proof."""
import itertools
import sys
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(1)


def cube(n):
    X = np.array(list(itertools.product([-1, 1], repeat=n)), dtype=float)
    idx = {tuple(x): i for i, x in enumerate(X.astype(int))}
    nb = np.zeros((len(X), n), dtype=int)
    for i, x in enumerate(X.astype(int)):
        for j in range(n):
            y = x.copy(); y[j] = -y[j]
            nb[i, j] = idx[tuple(y)]
    return X, nb


def gradnorm(f, nb):
    return np.sqrt(np.sum(((f[:, None] - f[nb]) / 2) ** 2, axis=1))


def Phi(f, nb, p):
    return np.mean(gradnorm(f, nb) ** p) - np.mean(np.abs(f) ** p) + abs(np.mean(f)) ** p


def admissible(v, X, nb, eta):
    g = v - np.mean(X[:, 0] * v) * X[:, 0]
    sz = max(np.max(np.abs(g)), np.max(gradnorm(g, nb)))
    return g, sz


def search(n, p, eta, trials=200, seed=0):
    X, nb = cube(n)
    best = (np.inf, None)
    r = np.random.default_rng(seed)

    def make_g(z):
        v, s = z[:-1], 0.02 + 0.98 / (1 + np.exp(-np.clip(z[-1], -50, 50)))
        g, sz = admissible(v, X, nb, eta)
        if sz < 1e-12:
            return None
        return g * (eta * s / sz)

    def obj(z):
        g = make_g(z)
        if g is None:
            return 1.0
        return Phi(X[:, 0] + g, nb, p) / np.mean(g ** 2)

    for t in range(trials):
        z0 = np.concatenate([r.normal(size=2 ** n), [r.normal() * 2]])
        res = minimize(obj, z0, method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-9, "fatol": 1e-12})
        if res.fun < best[0]:
            best = (res.fun, make_g(res.x))
    if best[0] < 0:  # re-check in high precision
        import mpmath as mp
        mp.mp.dps = 50
        g = best[1]
        f = [mp.mpf(1) * X[i, 0] + mp.mpf(g[i]) for i in range(len(g))]
        gn = [mp.sqrt(sum(((f[i] - f[nb[i, j]]) / 2) ** 2 for j in range(n))) for i in range(len(g))]
        P = mp.mpf(p)
        val = (sum(x ** P for x in gn) - sum(abs(x) ** P for x in f)) / len(g) + abs(sum(f) / len(g)) ** P
        print(f"    high-precision recheck of candidate: Phi = {mp.nstr(val, 12)}")
    return best[0]


def condC(p, eta):
    d = 2 - p
    return p / 2 * ((1 - eta) / (1 + eta)) ** d - p * (p - 1) / 2 - d * eta ** 2 / (6 * (1 - eta ** 2))


if __name__ == "__main__":
    print("condition (C) margin  [p/2((1-eta)/(1+eta))^d - p(p-1)/2 - d eta^2/(6(1-eta^2))]:")
    for eta in [1 / 3, 0.5]:
        row = [f"{condC(p, eta):+.4f}" for p in [1.0, 1.2, 1.4, 1.5, 1.6, 1.65, 1.7, 1.8, 1.9, 1.99]]
        print(f"  eta={eta:.4f}: p=1,1.2,1.4,1.5,1.6,1.65,1.7,1.8,1.9,1.99 -> {row}")
    print()
    print("min over searched g of Phi_p(x1+g)/E g^2 (negative would be a counterexample):")
    for n in [2, 3, 4]:
        for eta in [1 / 3, 0.5]:
            for p in [1.1, 1.3, 1.5, 1.7, 1.9, 1.97]:
                v = search(n, p, eta, trials=40 if n < 4 else 15, seed=n)
                print(f"  n={n} eta={eta:.3f} p={p:.2f}: {v:+.5f}", flush=True)
