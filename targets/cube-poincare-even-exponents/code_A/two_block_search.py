# Curated by Paata Ivanisvili
"""Evidence only.  Large cubes: the ratio  (|m|^q + E|Tg|^q)/E|g|^q  for functions of (weight of block 1, ..., weight of block r) on
{-1,1}^{n_1+...+n_r}; for large blocks this is the central limit regime with r Gaussian variables.  Gradient ascent from random starts.
Reported: the largest value at functions g with standard deviation > 0.3 ||g||_2 (constants have ratio 1), and the largest value at
functions that are in addition not close to a function of one block only (share of the variance explained by a single block < 0.9)."""
import numpy as np
from scipy.special import gammaln
from scipy.optimize import minimize

rng = np.random.default_rng(12)
print("Curated by Paata Ivanisvili\nOutput of two_block_search.py")


def run(ns, q, starts, maxit=400):
    r = len(ns)
    ks = [np.arange(n + 1) for n in ns]
    ps = [np.exp(gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) - n * np.log(2)) for n, k in zip(ns, ks)]
    # one-block Laplacian  (k(U_k-U_{k-1}) + (n-k)(U_k-U_{k+1}))/2 , symmetrised by sqrt(p)
    ev, V = [], []
    for n, k in zip(ns, ks):
        L = np.diag(np.full(n + 1, n / 2.0))
        off = -0.5 * np.sqrt((n - k[:-1]) * (k[:-1] + 1.0))
        L += np.diag(off, 1) + np.diag(off, -1)
        w, v = np.linalg.eigh(L)
        ev.append(np.round(w))
        V.append(v)
    P = ps[0]
    lam = ev[0]
    for i in range(1, r):
        P = np.multiply.outer(P, ps[i])
        lam = np.add.outer(lam, ev[i])
    sP = np.sqrt(P)
    inv = np.where(lam > .5, 1 / np.maximum(lam, .5), 0)

    def tr(T, t):
        for i in range(r):
            M = V[i].T if t else V[i]
            T = np.moveaxis(np.tensordot(M, T, axes=(1, i)), 0, i)
        return T

    def solve(h):                                   # Delta^{-1} on mean-zero functions, self-adjoint in L^2(P)
        return tr(tr(h * sP, True) * inv, False) / sP
    sh = [[1] * r for _ in range(r)]
    for i in range(r):
        sh[i][i] = -1
    kk = [k.reshape(s) for k, s in zip(ks, sh)]
    nk = [(n - k).reshape(s) for n, k, s in zip(ns, ks, sh)]

    def fun(z):
        g = z.reshape(P.shape)
        m = (P * g).sum()
        U = solve(g - m)
        r2 = np.zeros_like(P)
        d = [np.diff(U, axis=i) for i in range(r)]
        sl = lambda i, a, b: tuple(slice(a, b) if j == i else slice(None) for j in range(r))
        for i in range(r):
            e = d[i] ** 2 / 4
            r2[sl(i, 1, None)] += (kk[i][sl(i, 1, None)] if True else 0) * e
            r2[sl(i, None, -1)] += nk[i][sl(i, None, -1)] * e
        A = (P * r2 ** (q / 2)).sum() + abs(m) ** q
        B = (P * np.abs(g) ** q).sum()
        w = P * (q / 2) * r2 ** (q / 2 - 1)
        G = np.zeros_like(P)
        for i in range(r):
            c = (w[sl(i, 1, None)] * kk[i][sl(i, 1, None)] + w[sl(i, None, -1)] * nk[i][sl(i, None, -1)]) * d[i] / 2
            G[sl(i, 1, None)] += c
            G[sl(i, None, -1)] -= c
        h = G / P
        h = h - (P * h).sum()
        gA = P * solve(h) + q * abs(m) ** (q - 1) * np.sign(m) * P
        gB = P * q * np.abs(g) ** (q - 1) * np.sign(g)
        return -A / B, -(gA / B - A * gB / B ** 2).ravel()
    X = [(2 * k - n) / np.sqrt(n) for n, k in zip(ns, ks)]
    X = np.meshgrid(*X, indexing="ij")
    best = [0.0, 0.0]
    for s in range(starts):
        g = sum(rng.standard_normal() * np.tanh(sum(rng.standard_normal() * x for x in X) * rng.uniform(.5, 3) + (s % 2) * rng.standard_normal()) for _ in range(3))
        if s % 4 == 3:
            g = np.tanh(2 * X[0]) * np.cos(X[-1] * rng.uniform(.3, 2)) + .3 * rng.standard_normal() * np.sin(X[-1])
        res = minimize(fun, g.ravel(), jac=True, method="L-BFGS-B", options={"maxiter": maxit})
        g = res.x.reshape(P.shape)
        m = (P * g).sum()
        var = (P * (g - m) ** 2).sum()
        if not np.isfinite(res.fun) or var < .09 * (P * g ** 2).sum():
            continue
        one = max((ps[i] * ((P * (g - m)).sum(axis=tuple(j for j in range(r) if j != i)) / ps[i]) ** 2).sum() for i in range(r)) / var
        best[0] = max(best[0], -res.fun)
        if one < .9:
            best[1] = max(best[1], -res.fun)
    print(f"blocks {ns} q={q}: largest {best[0]:.4f}, genuinely several blocks {best[1]:.4f}", flush=True)


for ns, q, st in (((60,), 6, 20), ((60,), 8, 20), ((20, 20), 6, 24), ((20, 20), 8, 24), ((1, 30), 6, 20), ((1, 30), 8, 20), ((10, 10, 10), 6, 10), ((1, 12, 12), 8, 10)):
    run(ns, q, st)
