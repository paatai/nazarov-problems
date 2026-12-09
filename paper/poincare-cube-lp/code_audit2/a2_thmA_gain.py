"""Paper audit 2: numerical stress test of Theorem A with the new quantitative gain.

Claim: for 1<p<2, E[x_1 g]=0, |g|<=1/3, |grad g|<=1/3:  Phi_p(x_1+g) >= (2-p)/8 * E g^2.
(1) the analytic constant: (1-eta)^delta (W1-W2) >= delta((1-log2)/2 - 1/48) at eta=1/3, and W1-W2 >= delta/8,
    on a fine grid of p (the proof is analytic; this only re-evaluates it);
(2) random admissible g on Omega_n, n=1..6 (exact scaling onto the constraint set), many p;
(3) adversarial local search (Nelder-Mead on the scale-free ratio, g projected onto the constraint set).
Not a proof; floating point.
"""
import itertools
import math
import random

import numpy as np
from scipy.optimize import minimize


def cube(n):
    return np.array(list(itertools.product([1, -1], repeat=n)), dtype=float)


def flip_index(n):
    X = cube(n)
    idx = {tuple(x): i for i, x in enumerate(X.astype(int))}
    F = np.zeros((len(X), n), dtype=int)
    for i, x in enumerate(X.astype(int)):
        for j in range(n):
            y = x.copy(); y[j] = -y[j]
            F[i, j] = idx[tuple(y)]
    return X, F


def grad_norm(f, F):
    D = (f[:, None] - f[F]) / 2
    return np.sqrt((D ** 2).sum(axis=1))


def Phi(f, F, p):
    return (grad_norm(f, F) ** p).mean() - (np.abs(f) ** p).mean() + abs(f.mean()) ** p


def project(g, X, F, eta=1 / 3):
    g = g - (X[:, 0] * g).mean() * X[:, 0]
    s = max(np.abs(g).max(), grad_norm(g, F).max()) / eta
    return g / s if s > 0 else g


def W_margin(p, eta=1 / 3):
    d = 2 - p
    W1 = p / 2 * (1 + eta) ** (-d)
    W2 = (1 - eta) ** (-d) * (p * (p - 1) / 2 + d * eta ** 2 / (6 * (1 - eta ** 2)))
    return W1 - W2


if __name__ == '__main__':
    const = (1 - math.log(2)) / 2 - 1 / 48
    print(f'(1) (1-log 2)/2 - 1/48 = {const:.9f}  (paper: > 0.1325)')
    ps = [1 + i / 20000 for i in range(1, 20000)]
    worst = min((W_margin(p) / (2 - p), p) for p in ps)
    worst2 = min(((1 - 1 / 3) ** (2 - p) * W_margin(p) / (2 - p) - const, p) for p in ps)
    print(f'    min over grid of (W1-W2)/delta = {worst[0]:.6f} at p={worst[1]:.5f}  (must be > 1/8 = 0.125)')
    print(f'    min over grid of (1-eta)^delta(W1-W2)/delta - const = {worst2[0]:.3e}  (must be >= 0)')

    rng = np.random.default_rng(1)
    pvals = [1.0001, 1.01, 1.1, 1.3, 1.5, 1.7, 1.9, 1.99, 1.999, 1.9999]
    print('(2) random admissible g:  min over samples of [Phi_p(x1+g) - (2-p)/8 E g^2] / E g^2 '
          '(must be >= 0), and min of Phi/(delta E g^2) (must be >= 1/8)')
    for n in range(1, 7):
        X, F = flip_index(n)
        res = []
        for p in pvals:
            d = 2 - p
            mn, mr = np.inf, np.inf
            for t in range(1500 if n <= 4 else 400):
                kind = t % 4
                if kind == 0:
                    g = rng.standard_normal(len(X))
                elif kind == 1:
                    g = rng.standard_normal(len(X)) * 0.0 + rng.standard_normal() * X[:, min(1, n - 1)]
                    if n == 1:
                        g = np.full(len(X), rng.standard_normal())
                elif kind == 2:
                    g = np.full(len(X), rng.standard_normal()) + rng.standard_normal(len(X)) * 1e-2
                else:
                    g = rng.standard_normal(len(X)) * (rng.random(len(X)) < 0.3)
                g = project(g, X, F) * rng.choice([1.0, 1.0, rng.random()])
                Eg2 = (g ** 2).mean()
                if Eg2 < 1e-14:
                    continue
                val = Phi(X[:, 0] + g, F, p)
                mn = min(mn, (val - d / 8 * Eg2) / Eg2)
                mr = min(mr, val / (d * Eg2))
            res.append(f'p={p}: {mn:+.3e} / {mr:.4f}')
        print(f'   n={n}: ' + ' | '.join(res))

    print('(3) adversarial local search (Nelder-Mead from 30 starts) of min Phi_p(x1+g)/(delta E g^2) over the constraint set')
    for n in (2, 3, 4):
        X, F = flip_index(n)
        for p in (1.05, 1.5, 1.9, 1.99, 1.999):
            d = 2 - p
            best = np.inf
            for s in range(30):
                def obj(v):
                    g = project(v, X, F) * (1.0 if s % 2 == 0 else 0.3)
                    Eg2 = (g ** 2).mean()
                    if Eg2 < 1e-16:
                        return 1e6
                    return Phi(X[:, 0] + g, F, p) / (d * Eg2)
                v0 = rng.standard_normal(len(X))
                r = minimize(obj, v0, method='Nelder-Mead', options={'maxiter': 4000, 'xatol': 1e-10, 'fatol': 1e-12})
                best = min(best, r.fun)
            print(f'   n={n} p={p}: min ratio = {best:.6f}  (theorem: >= 1/8; second variation in direction x_2: p/2 = {p/2:.4f})')
