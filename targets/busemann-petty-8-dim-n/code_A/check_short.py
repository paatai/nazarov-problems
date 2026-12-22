# Curated by Paata Ivanisvili
"""Floating point (Monte Carlo) sanity check of constructor_A.md for polytopes in isotropic position: both sides of Theorem B_n,
the energy bound (4.2), E t^2 <= E U, Lemma 2 and the bound h >= q chi(a s).  Not used in the proofs."""
import sys
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import minimize_scalar


def sphere(rng, k, n):
    X = rng.normal(size=(k, n))
    return X/np.linalg.norm(X, axis=1)[:, None]


def Gam(n, a, x):
    y = 1/a
    for _ in range(50):
        y = np.maximum(y - (a**(n + 1)*(y**(n - 1) + y**(n + 1)) - 2)/(a**(n + 1)*((n - 1)*y**(n - 2) + (n + 1)*y**n)), 1e-3)
    y = np.maximum(y, x)
    return a**(n + 1)*(1/y - y) + (2/n)*(1 - y**(-float(n)))


def test(V, rng, mu=1200, mc=2500, mw=200000):
    n = V.shape[1]
    H = ConvexHull(V)
    N = H.equations[:, :n]/-H.equations[:, n][:, None]
    N = N[np.unique(np.round(N, 9), axis=0, return_index=True)[1]]
    for _ in range(3):
        W = sphere(rng, mw, n)
        rho = 1/np.abs(W @ N.T).max(1)
        S = (W*(rho**(n + 2))[:, None]).T @ W/np.sum(rho**n)
        w, Qm = np.linalg.eigh(S)
        T = Qm @ np.diag(w**.5) @ Qm.T
        N, V = N @ T, V @ np.linalg.inv(T)
    W = sphere(rng, mw, n)
    g = np.abs(W @ N.T)
    j = g.argmax(1)
    rho = 1/g.max(1)
    s = np.mean(rho**(n - 1))**(1/(n - 1))
    rho, N, V = rho/s, N*s, V/s
    sec = rho*np.linalg.norm(N[j], axis=1)
    NN, lam = np.mean(rho**n), np.mean(rho**(n + 2))/np.mean(rho**n)
    V2 = np.mean(rho**(n - 2)*sec**2)
    U = sphere(rng, mu, n)
    Z = rng.normal(size=(mc, n))
    a = np.empty(mu)
    for i, u in enumerate(U):
        P = Z - np.outer(Z @ u, u)
        P /= np.linalg.norm(P, axis=1)[:, None]
        a[i] = np.mean((1/np.abs(P @ N.T).max(1))**(n - 1))
    h = np.abs(U @ V.T).max(1)
    q = np.sqrt(lam/(n + 2))
    left = V2/NN**((n - 2)/n) - 1
    right = np.mean(Gam(n, a, h/NN**(1/n)))
    F = rho**((n - 2)/2)
    en = np.mean(rho**(n - 2)*(sec**2 - 1))
    print('n %d  left %.4f  right %.4f | energy %.3f >= 2n-gap bound %.3f | lambda %.4f N %.4f | E t^2 %.5f | r/min h %.3f, max rho/R %.3f, min h/q %.3f'
          % (n, left, right, en, 4/(n - 2)**2*2*n*np.var(F), lam, NN, np.mean((a - 1)**2), np.sqrt(3)*q/h.min(), rho.max()/np.sqrt((n + 1)*lam/2), h.min()/q))


if __name__ == '__main__':
    rng = np.random.default_rng(0)
    for n in (3, 4, 5):
        cube = np.array(np.meshgrid(*[[-1., 1.]]*n)).reshape(n, -1).T
        cross = np.vstack([np.eye(n), -np.eye(n)])
        L = [cube, cross]
        for k in (n + 1, 2*n, 5*n):
            X = sphere(rng, k, n)
            L.append(np.vstack([X, -X]))
        for V in L:
            test(V, rng)
