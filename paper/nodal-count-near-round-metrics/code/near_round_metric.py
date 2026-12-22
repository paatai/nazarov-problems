# Curated by Paata Ivanisvili
"""Numerical illustration (evidence only; nothing in the proofs uses it).

Metric g = exp(2F) g_0 on the unit sphere, F = eps*f + eps1*f1, with
  f  = (8/3)(x3^4 - x1^4), whose mean over great circles is b_2(z) = (z1^2 - z3^2)(1 + z2^2),
  f1 = a fixed random combination of all spherical harmonics of degree 1,...,5, normalized by max|f1| = 1.
So g has no symmetry.  The eigenvalue equation -Delta_g u = lam u is  -Delta_0 u = lam exp(2F) u; it is solved by the
Galerkin method with all spherical harmonics of degree <= L.  For the eigenvalues with |sqrt(lam) - n| < w the program prints
  (1) D/(lam Area/4pi), D the number of nodal domains (sign changes on a grid with ppw points per wavelength; on a cell whose
      corners have alternating signs the sign of the bilinear interpolant at its saddle decides);
  (2) the eigenvalues that lie in close pairs (tori T and -T), the splitting of the pairs and the distance between pairs;
  (3) the same count for Gaussian random spherical harmonics of degree n.
usage: near_round_metric.py eps eps1 n L w ppw seed samples
"""
import sys
import numpy as np
from scipy.linalg import eigh
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def legendre(L, x):
    """normalized associated Legendre functions P[l, m](x), 0 <= m <= l <= L"""
    s, P = np.sqrt(1 - x*x), {}
    diag = np.full_like(x, np.sqrt(0.5))
    for m in range(L + 1):
        if m:
            diag = diag*s*np.sqrt((2*m + 1)/(2*m))
        P[m, m] = diag
        if m < L:
            P[m + 1, m] = x*np.sqrt(2*m + 3)*diag
        for l in range(m + 2, L + 1):
            a = np.sqrt((4*l*l - 1)/(l*l - m*m))
            b = np.sqrt(((l - 1)**2 - m*m)/(4*(l - 1)**2 - 1))
            P[l, m] = a*(x*P[l - 1, m] - b*P[l - 2, m])
    return P


def trig(L, ph):
    M = np.arange(L + 1)[:, None]*ph[None, :]
    C, S = np.cos(M)/np.sqrt(np.pi), np.sin(M)/np.sqrt(np.pi)
    C[0] /= np.sqrt(2)
    return C, S


class Sphere:
    """real spherical harmonics (l, m) with polar axis e2 and longitude ph from x3 towards x1; m > 0: cos(m ph), m < 0: sin(|m| ph)"""

    def __init__(self, L):
        self.L = L
        self.idx = [(l, m) for l in range(L + 1) for m in range(-l, l + 1)]
        self.pos = {lm: i for i, lm in enumerate(self.idx)}

    def set_grid(self, Nt, Np):
        L = self.L
        P = legendre(L, np.cos((np.arange(Nt) + .5)*np.pi/Nt))
        self.C, self.S = trig(L, (np.arange(Np) + .5)*2*np.pi/Np)
        self.P = [np.array([P[l, m] for l in range(m, L + 1)]) for m in range(L + 1)]
        self.ic = [np.array([self.pos[l, m] for l in range(m, L + 1)]) for m in range(L + 1)]
        self.is_ = [np.array([self.pos[l, -m] for l in range(m, L + 1)]) for m in range(L + 1)]

    def values(self, v):
        rc = np.array([v[self.ic[m]]@self.P[m] for m in range(self.L + 1)])
        rs = np.array([v[self.is_[m]]@self.P[m] for m in range(self.L + 1)])
        return rc.T@self.C + rs.T@self.S


def nodal_domains(u):
    """number of nodal domains of a function on the sphere given on a (colatitude, longitude) grid"""
    p, M = u > 0, np.abs(u).max()
    a, ka = ndimage.label(p)
    b, kb = ndimage.label(~p)
    lab, K, E = np.where(p, a, b + ka) - 1, ka + kb, []
    s = p[:, 0] == p[:, -1]
    E.append(np.stack([lab[s, 0], lab[s, -1]]))
    U, Q, G = [np.concatenate([z, z[:, :1]], 1) for z in (u, p, lab)]
    i, j = np.nonzero((Q[:-1, :-1] == Q[1:, 1:]) & (Q[:-1, 1:] == Q[1:, :-1]) & (Q[:-1, :-1] != Q[:-1, 1:]))
    k = U[i, j]*U[i + 1, j + 1] - U[i, j + 1]*U[i + 1, j] > 0
    E += [np.stack([G[i, j][k], G[i + 1, j + 1][k]]), np.stack([G[i, j + 1][~k], G[i + 1, j][~k]])]
    for row in (0, -1):
        if (p[row] == p[row][0]).all():
            z = np.unique(lab[row])
            E.append(np.stack([np.full(len(z), z[0]), z]))
    E = np.concatenate(E, 1)
    _, comp = connected_components(coo_matrix((np.ones(E.shape[1]), (E[0], E[1])), shape=(K, K)), directed=False)
    big = np.bincount(lab[np.abs(u) > 1e-9*M].ravel(), minlength=K) > 0
    return len(np.unique(comp[big]))


def main():
    eps, eps1 = float(sys.argv[1]), float(sys.argv[2])
    n, L, hw = int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
    ppw, seed, samples = int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])
    rng = np.random.default_rng(seed)
    c1 = {(l, m): rng.normal()/(1 + l) for l in range(1, 6) for m in range(-l, l + 1)}

    def f_and_f1(x2, ph):
        s = np.sqrt(1 - x2*x2)[:, None]
        x3, x1 = s*np.cos(ph)[None, :], s*np.sin(ph)[None, :]
        P5 = legendre(5, x2)
        f1 = sum(c*P5[l, abs(m)][:, None]*(np.cos(m*ph) if m >= 0 else np.sin(-m*ph))[None, :] for (l, m), c in c1.items())
        return 8/3*(x3**4 - x1**4), f1

    top = np.abs(f_and_f1(np.linspace(-1, 1, 401), np.arange(800)*2*np.pi/800)[1]).max()
    S = Sphere(L)
    nt, npn = L + 14, 2*L + 28
    x, w = np.polynomial.legendre.leggauss(nt)
    ph = np.arange(npn)*2*np.pi/npn
    P = legendre(L, x)
    Cq, Sq = trig(L, ph)
    f, f1 = f_and_f1(x, ph)
    W = np.exp(2*(eps*f + eps1*f1/top))
    q = (w[:, None]*np.ones(npn)[None, :]*2*np.pi/npn)
    area = (q*W).sum()
    Y = np.empty((nt*npn, len(S.idx)))
    for i, (l, m) in enumerate(S.idx):
        Y[:, i] = (P[l, abs(m)][:, None]*(Cq[m] if m >= 0 else Sq[-m])[None, :]).ravel()
    B = Y.T@(Y*(q*W).ravel()[:, None])
    B = (B + B.T)/2
    A = np.diag([l*(l + 1.) for l, m in S.idx])
    lam, V = eigh(A, B, subset_by_value=((n - hw)**2, (n + hw)**2))
    r = np.sqrt(lam)
    print("eps = %g, eps1 = %g, n = %d, L = %d: %d eigenvalues with |sqrt(lam) - n| < %g (Weyl: %.1f), Area/4pi = %.4f, eps*n = %.1f"
          % (eps, eps1, n, L, len(lam), hw, 4*n*hw*area/(4*np.pi), area/(4*np.pi), eps*n), flush=True)
    S.set_grid(n*ppw//2, n*ppw)
    D = np.array([nodal_domains(S.values(V[:, k])) for k in range(len(lam))])
    d = D/(lam*area/(4*np.pi))
    print("  D/(lam Area/4pi): mean %.4f, median %.4f, max %.4f;  D/sqrt(lam): mean %.2f" % (d.mean(), np.median(d), d.max(), (D/r).mean()), flush=True)
    # pairs: the closest neighbours first
    used, pairs = np.zeros(len(r), bool), []
    for i in np.argsort(np.diff(r)):
        if not used[i] and not used[i + 1]:
            used[i] = used[i + 1] = True
            pairs.append(i)
    pairs = np.array(sorted(pairs))
    split, c = r[pairs + 1] - r[pairs], (r[pairs + 1] + r[pairs])/2
    dist = np.array([np.min(np.abs(np.delete(c, j) - c[j])) for j in range(len(c))])
    close = split < 1e-2*dist
    print("  pairs of neighbours: %d; in %d of them the splitting of sqrt(lam) is less than 1/100 of the distance to the next pair" % (len(pairs), close.sum()))
    print("  splitting: median %.1e;  distance to the next pair: median %.1e" % (np.median(split), np.median(dist)), flush=True)
    H = [S.pos[n, m] for m in range(-n, n + 1)]
    e = []
    for _ in range(samples):
        v = np.zeros(len(S.idx))
        v[H] = rng.normal(size=2*n + 1)
        e.append(nodal_domains(S.values(v))/n**2)
    if samples:
        print("  random spherical harmonics of degree %d, %d samples: D/n^2 mean %.4f, min %.4f, max %.4f" % (n, samples, np.mean(e), np.min(e), np.max(e)))


main()
