"""Hostile-audit numerics for Lemma K of constructor_A.md (evidence only).

Lemma K: for Kostlan polynomials P of degree n on S^m and cells C_j of size ~ T/sqrt(n) with
separated centres, sum_j sup_{C_j} |P|^2 <= K ||P||_B^2 with K independent of n.

The optimal constant is
    K_opt(n) = sup_{||P||_B = 1} Phi(P),   Phi(P) = sum_j sup_{C_j} |P|^2.
Lower bounds computed here (all of them are <= K_opt(n) <= K):
  * lam_c : top eigenvalue of the Gram matrix ((x_j . x_k)^n) at the cell centres
            (= sup over ||P||_B = 1 of sum_j |P(x_j)|^2, since (x.y)^n is the reproducing kernel);
  * phi_a : value of Phi after an ascent P <- grad Phi(P) / ||grad Phi(P)|| started at the top
            Gram eigenvector (Phi is convex and 2-homogeneous, so the ascent is monotone);
            sup over a cell is taken over a finite sub-grid of the cell;
  * rnd   : Phi(f_n)/||f_n||_B^2 for random Kostlan polynomials (typical, not worst case).
Also printed: the explicit constant K = e^2 (m+1)! N_0 of Lemma K for the same cells.

Usage: nice -n 10 python3 lemmaK_audit.py
"""
import math
import numpy as np
from scipy.spatial import cKDTree

rng = np.random.default_rng(20261221)


def lemma_K_constant(m, rho, rhop):
    N0 = 2 * (math.pi / 2) ** (m - 1) * ((math.pi * (1 + rho) + rhop) / rhop) ** m
    return math.e ** 2 * math.factorial(m + 1) * N0


def ascent(kern, fine, cell_of_fine, ncell, P0_coef, P0_pts, iters=30):
    """Maximise Phi over the unit Bombieri sphere; P is sum_i c_i kern(., y_i)."""
    c, Y = P0_coef, P0_pts
    hist = []
    for _ in range(iters):
        vals = kern(fine, Y) @ c
        nrm2 = c @ kern(Y, Y) @ c
        a = np.abs(vals)
        best = np.full(ncell, -1.0)
        arg = np.zeros(ncell, dtype=int)
        order = np.argsort(a)
        best[cell_of_fine[order]] = a[order]
        arg[cell_of_fine[order]] = order
        phi = float(np.sum(best ** 2) / nrm2)
        hist.append(phi)
        Y = fine[arg]
        c = vals[arg]
    return hist


def circle(n, T, sub=24, nrand=3):
    N = int(math.floor(2 * math.pi * math.sqrt(n) / T))
    th_c = 2 * math.pi * (np.arange(N) + 0.5) / N
    th_f = 2 * math.pi * (np.arange(N * sub) + 0.5) / (N * sub)
    cell = np.arange(N * sub) // sub
    ctr = np.stack([np.cos(th_c), np.sin(th_c)], 1)
    fine = np.stack([np.cos(th_f), np.sin(th_f)], 1)

    def kern(X, Y):
        return (X @ Y.T) ** n

    G = kern(ctr, ctr)
    w, V = np.linalg.eigh(G)
    lam_c = w[-1]
    hist = ascent(kern, fine, cell, N, V[:, -1], ctr)
    # random Kostlan polynomials: f(t) = sum_j xi_j sqrt(C(n,j)) cos^j t sin^(n-j) t
    logC = np.array([math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) for j in range(n + 1)])
    c_, s_ = np.cos(th_f), np.sin(th_f)
    rnd = []
    for _ in range(nrand):
        xi = rng.standard_normal(n + 1)
        vals = np.zeros_like(th_f)
        for j in range(n + 1):
            vals += xi[j] * np.exp(0.5 * logC[j]) * c_ ** j * s_ ** (n - j)
        best = np.zeros(N)
        np.maximum.at(best, cell, vals ** 2)
        rnd.append(best.sum() / np.sum(xi ** 2))
    # each cell is an arc of radius pi/N about its centre, and the open arcs of radius pi/N are disjoint
    rho = (math.pi / N) * math.sqrt(n)
    return N, lam_c, hist, rnd, lemma_K_constant(1, rho, rho)


def fib(N):
    i = np.arange(N) + 0.5
    phi = np.arccos(1 - 2 * i / N)
    th = math.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], 1)


def sphere(n, T, sub=16):
    N = int(round(4 * math.pi * n / T ** 2))
    ctr = fib(N)
    fine = fib(N * sub)
    d, cell = cKDTree(ctr).query(fine)

    def kern(X, Y):
        return (X @ Y.T) ** n

    G = kern(ctr, ctr)
    w, V = np.linalg.eigh(G)
    lam_c = w[-1]
    hist = ascent(kern, fine, cell, N, V[:, -1], ctr, iters=20)
    # geometry of the cells, in units of 1/sqrt(n) (geodesic)
    rho = float(np.arccos(np.clip(1 - d ** 2 / 2, -1, 1)).max()) * math.sqrt(n)
    dd, _ = cKDTree(ctr).query(ctr, k=2)
    sep = float(np.arccos(np.clip(1 - dd[:, 1] ** 2 / 2, -1, 1)).min()) * math.sqrt(n)
    return N, lam_c, hist, lemma_K_constant(2, rho, sep / 2), rho, sep


if __name__ == "__main__":
    T = 1.0
    print("m=1, cells = N arcs of length 2pi/N, N = floor(2 pi sqrt(n)/T), T = %.1f" % T)
    print("   n     N   lam_c    Phi(ascent: start -> end)   random (3 samples)        K(Lemma K)")
    for n in [16, 64, 256, 1024]:
        N, lam_c, hist, rnd, K = circle(n, T)
        print("%5d %5d %7.3f   %7.3f -> %7.3f          %s   %9.1f" %
              (n, N, lam_c, hist[0], hist[-1], " ".join("%.3f" % r for r in rnd), K))
    for n in [17, 65, 257]:
        N, lam_c, hist, rnd, K = circle(n, T)
        print("%5d %5d %7.3f   %7.3f -> %7.3f          %s   %9.1f   (odd n)" %
              (n, N, lam_c, hist[0], hist[-1], " ".join("%.3f" % r for r in rnd), K))
    print()
    print("m=2, N ~ 4 pi n/T^2 Fibonacci centres, Voronoi cells (sup over 16N sub-points), T = %.1f" % T)
    print("   n     N   lam_c    Phi(ascent: start -> end)   rho*  sep*  K(Lemma K)   [rho*, sep* in units 1/sqrt(n)]")
    for n in [16, 36, 64, 100, 144]:
        N, lam_c, hist, K, rho, sep = sphere(n, T)
        print("%5d %5d %7.3f   %7.3f -> %7.3f            %5.2f %5.2f  %9.1f" %
              (n, N, lam_c, hist[0], hist[-1], rho, sep, K))
