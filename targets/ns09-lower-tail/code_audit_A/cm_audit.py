"""Hostile-audit numerics for condition (CM) and Proposition 2 of constructor_A.md (evidence only).

(CM): sum_k sup_{k+[0,1]^m} |h|^2 <= C_CM ||h||_H^2 for h in the Cameron-Martin space H.

Part 1 (Bargmann-Fock, m = 1 and m = 2, K(x) = exp(-|x|^2/2), q = (2/pi)^{m/4} exp(-|x|^2)).
  Lower bounds for the optimal C_CM on a finite window of unit cubes:
    lam_c  : top eigenvalue of the Gram (Toeplitz) matrix K(i - j) at integer points;
    phi_a  : value after a monotone ascent P <- grad Phi / ||grad Phi|| (sup over a sub-grid of each cube).
  Upper bound of Proposition 2(a): ||q||_1 ||q^#_{2 sqrt m}||_1 (computed by quadrature).
Part 2 (Proposition 2(d), m = 1): p = 1_E, E = E+ u (-E+), E+ = union of L intervals of radius r = 0.05/L
  centred at c + v (c = 10 L^2, v = 0..L-1); g = 1_E gives h(x) = 2 Re(e^{icx} D_L(x) b(x)), ||h||_H^2 = |E| = 4Lr.
  The ratio sum_k sup_{[k,k+1]} |h|^2 / ||h||^2 (sup over a fine grid, |k| <= 1/r) is a lower bound for C_CM
  of this single block; the proof of Proposition 2(d) predicts growth ~ L.

Usage: nice -n 10 python3 cm_audit.py
"""
import math
import numpy as np


def ascent(kern, fine, cell, ncell, c, Y, iters=30):
    hist = []
    for _ in range(iters):
        vals = kern(fine, Y) @ c
        nrm2 = c @ kern(Y, Y) @ c
        a = np.abs(vals)
        best = np.full(ncell, -1.0)
        arg = np.zeros(ncell, dtype=int)
        order = np.argsort(a)
        best[cell[order]] = a[order]
        arg[cell[order]] = order
        hist.append(float(np.sum(best ** 2) / nrm2))
        Y, c = fine[arg], vals[arg]
    return hist


def bf_kern(X, Y):
    d2 = ((X[:, None, :] - Y[None, :, :]) ** 2).sum(-1)
    return np.exp(-d2 / 2)


def bf_part(m, W, sub):
    ks = np.array(np.meshgrid(*[np.arange(-W, W)] * m, indexing="ij")).reshape(m, -1).T.astype(float)
    ncell = len(ks)
    offs = (np.arange(sub) + 0.5) / sub
    off = np.array(np.meshgrid(*[offs] * m, indexing="ij")).reshape(m, -1).T
    fine = (ks[:, None, :] + off[None, :, :]).reshape(-1, m)
    cell = np.repeat(np.arange(ncell), len(off))
    G = bf_kern(ks, ks)
    w, V = np.linalg.eigh(G)
    hist = ascent(bf_kern, fine, cell, ncell, V[:, -1], ks, iters=25)
    # Proposition 2(a) bound, by radial quadrature: ||q||_1 * ||q^#_{2 sqrt m}||_1
    a = (2 / math.pi) ** (m / 4)
    s = np.linspace(0, 40, 400001)
    ds = s[1] - s[0]
    area = 2 * math.pi ** (m / 2) / math.gamma(m / 2)  # |S^{m-1}|
    q1 = a * area * np.sum(np.exp(-s ** 2) * s ** (m - 1)) * ds
    R0 = 2 * math.sqrt(m)
    qs = a * area * np.sum(np.exp(-np.maximum(s - R0, 0) ** 2) * s ** (m - 1)) * ds
    toeplitz_limit = sum(math.exp(-j * j / 2) for j in range(-50, 51)) ** m
    return w[-1], hist, q1 * qs, toeplitz_limit


def prop2d_ratio(L, r_fac=0.05, pts_per_period=8):
    r = r_fac / L
    c = 10 * L * L
    X = int(math.ceil(1 / r))
    h_step = 1.0 / (pts_per_period * (c + L))
    total = 0.0
    for k in range(-X, X):
        x = k + np.arange(0, 1, h_step)
        den = np.exp(1j * x) - 1
        small = np.abs(den) < 1e-9
        D = np.where(small, L, (np.exp(1j * L * x) - 1) / np.where(small, 1, den))
        b = np.where(np.abs(x) > 1e-12, 2 * np.sin(r * x) / np.where(np.abs(x) > 1e-12, x, 1), 2 * r)
        h = 2 * np.real(np.exp(1j * c * x) * D * b)
        total += np.max(np.abs(h)) ** 2
    return total / (4 * L * r)


if __name__ == "__main__":
    print("Part 1: Bargmann-Fock, window of (2W)^m unit cubes")
    for m, W, sub in [(1, 60, 32), (2, 12, 6)]:
        lam, hist, bound, tl = bf_part(m, W, sub)
        print("m=%d W=%d sub=%d: lam_c=%.4f (Toeplitz limit sum_k K(k) = %.4f), ascent %.4f -> %.4f, "
              "Prop 2(a) bound = %.3f" % (m, W, sub, lam, tl, hist[0], hist[-1], bound))
    print()
    print("Part 2: Proposition 2(d) block, m = 1 (ratio is a lower bound for C_CM of the block)")
    for L in [1, 2, 4, 8, 16, 32, 64]:
        rat = prop2d_ratio(L)
        print("L=%3d  ratio=%9.4f  ratio/L=%.4f" % (L, rat, rat / L))
