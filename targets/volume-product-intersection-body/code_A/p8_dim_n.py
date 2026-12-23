# Curated by Paata Ivanisvili
"""Dimensions n >= 4: the two sides of the analogue of Theorem B,  log V - ((n-1)/n) log E rho^n  against
J = log E A^(n+1) - ((n+1)/n) log E A^n, for some symmetric polytopes in isotropic position (Monte Carlo, about two digits)."""
import sys
import numpy as np
from scipy.spatial import ConvexHull


def sphere(rng, m, n):
    X = rng.normal(size=(m, n))
    return X/np.linalg.norm(X, axis=1)[:, None]


def sides(V, rng, mu=1500, mc=1500, mw=60000):
    n = V.shape[1]
    H = ConvexHull(V)
    N = H.equations[:, :n]/-H.equations[:, n][:, None]
    N = N[np.unique(np.round(N, 9), axis=0, return_index=True)[1]]
    for _ in range(2):                                     # isotropic position from E rho^(n+2) w w^T
        W = sphere(rng, mw, n)
        rho = 1/np.abs(W @ N.T).max(1)
        S = (W*(rho**(n + 2))[:, None]).T @ W/np.sum(rho**n)
        w, Q = np.linalg.eigh(S)
        T = Q @ np.diag(w**.5) @ Q.T                       # K -> T^{-1} K, gauge normals N -> N T
        N = N @ T
    W = sphere(rng, mw, n)
    g = np.abs(W @ N.T)
    j = g.argmax(1)
    rho = 1/g.max(1)
    sec = rho*np.linalg.norm(N[j], axis=1)
    Vv = np.mean(rho**(n - 1)*sec)
    U = sphere(rng, mu, n)
    Z = rng.normal(size=(mc, n))
    A = np.empty(mu)
    for i, u in enumerate(U):
        P = Z - np.outer(Z @ u, u)
        P /= np.linalg.norm(P, axis=1)[:, None]
        A[i] = np.mean((1/np.abs(P @ N.T).max(1))**(n - 1))
    iso = np.log(Vv) - (n - 1)/n*np.log(np.mean(rho**n))
    J = np.log(np.mean(A**(n + 1))) - (n + 1)/n*np.log(np.mean(A**n))
    return iso, J


if __name__ == '__main__':
    rng = np.random.default_rng(0)
    for n in (4, 5, 6):
        cube = np.array(np.meshgrid(*[[-1., 1.]]*n)).reshape(n, -1).T
        cross = np.vstack([np.eye(n), -np.eye(n)])
        L = [('cube', cube), ('cross-polytope', cross)]
        for m in (n + 2, 2*n, 4*n):
            X = sphere(rng, m, n)
            L.append(('random %d points' % (2*m), np.vstack([X, -X])))
        for nam, V in L:
            iso, J = sides(V, rng)
            print('n %d  %-18s left side %.4f  J %.4f  quotient %.1f' % (n, nam, iso, J, iso/J), flush=True)
