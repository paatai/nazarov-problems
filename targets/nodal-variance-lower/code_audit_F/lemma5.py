# Curated by Paata Ivanisvili
"""Lemmas 5.1 and 5.2 of constructor_A6.md on random point sets, d = 2 and d = 3.

Spectral density: the uniform density on a union of small balls (far from the origin, or one ball around it),
so k(y) = (mean of cos(xi.y) over the support).  The point sets are random with minimal distance `mind`; small
values of `mind` produce matrices Gamma with eigenvalues outside [1/2, 3/2] (the case P != 1).
Checked (all with the constants of the file, or with the explicit constants that its proof gives):
  |G|_op <= sqrt 3, |G|_HS^2 <= 3 n, b(x)^2 <= 6 sum k(x-q)^2, b(x)^2 <= 3,
  b_p(x)^2 <= 12 sum_{q != p} k(x-q)^2 + 2 <Gamma w_p, w_p>,  sum <Gamma w_p, w_p> <= 18 E,  tr((1-P)Gamma) <= 6 E,
  second moment of the density of the law of (1+tau G)g  <=  exp(5 tau^2 |G|_HS^2)   for tau |G|_op <= 1/8.
Each printed number is the maximum of (left side)/(right side); all must be <= 1.
"""
import numpy as np
from scipy.special import j1

rng = np.random.default_rng(20261222)


def ball_ft(r, d, rad):
    """Fourier transform of the uniform probability density on a ball of radius rad."""
    s = np.maximum(rad * r, 1e-2)
    v = 2 * j1(s) / s if d == 2 else 3 * (np.sin(s) - s * np.cos(s)) / s ** 3
    t = (rad * r) ** 2
    small = 1 - t / 8 + t ** 2 / 192 if d == 2 else 1 - t / 10 + t ** 2 / 280
    return np.where(rad * r < 1e-2, small, v)


def kernel(x, y, d, centres, rad):
    z = x[:, None, :] - y[None, :, :]
    r = np.linalg.norm(z, axis=2)
    c = np.zeros_like(r)
    for xi in centres:
        c += np.cos(z @ xi)
    return ball_ft(r, d, rad) * c / len(centres)


def points(n, d, L, mind):
    p = []
    while len(p) < n:
        x = rng.uniform(0, L, d)
        if all(np.linalg.norm(x - y) >= mind for y in p):
            p.append(x)
    return np.array(p)


cases = [("d=2 ball around 0", 2, [np.zeros(2)], 2.0), ("d=2 far balls", 2, [np.array([9.0, 0.0]), np.array([0.0, 9.5])], 0.7),
         ("d=2 one far ball", 2, [np.array([30.0, 4.0])], 0.3), ("d=3 ball around 0", 3, [np.zeros(3)], 2.0),
         ("d=3 far ball", 3, [np.array([5.0, 5.0, 1.0])], 0.6)]
for name, d, centres, rad in cases:
    m = dict(op=0, HS=0, b6=0, b3=0, bp=0, w=0, tr=0, chi=0)
    outside = 0
    trials = 60
    for _ in range(trials):
        n = int(rng.integers(2, 60))
        mind = rng.choice([1.0, 1.0, 2.0, 0.3])
        L = (n ** (1 / d)) * mind * rng.uniform(1.8, 5)
        p = points(n, d, L, mind)
        Gam = kernel(p, p, d, centres, rad)
        lam, V = np.linalg.eigh(Gam)
        ok = (lam >= 0.5) & (lam <= 1.5)
        outside += int((~ok).any())
        P = V[:, ok] @ V[:, ok].T
        GPi = (V[:, ok] / lam[ok]) @ V[:, ok].T
        D = np.diag(rng.choice([-1.0, 1.0], size=n))
        E = np.sum(Gam ** 2) - n
        # matrix of G in the orthonormal basis Gamma^{-1/2} ev of span{k_p}
        root = (V * np.sqrt(np.maximum(lam, 0))) @ V.T
        G = root @ GPi @ P @ D @ P @ root
        sv = np.linalg.svd(G, compute_uv=False)
        m["op"] = max(m["op"], sv[0] / np.sqrt(3))
        m["HS"] = max(m["HS"], np.sum(sv ** 2) / (3 * n))
        tau = rng.uniform(0.02, 1) / (8 * max(sv[0], 1e-12))
        S = tau * (G + G.T) + tau ** 2 * G @ G.T
        sig = np.linalg.eigvalsh(S)
        chi = np.exp(-0.5 * np.sum(np.log1p(-sig ** 2)) - 5 * tau ** 2 * np.sum(sv ** 2))
        m["chi"] = max(m["chi"], chi)
        W = P @ D @ P @ GPi - D
        gw = np.einsum("ip,ij,jp->p", W, Gam, W)
        m["w"] = max(m["w"], gw.sum() / (18 * E))
        m["tr"] = max(m["tr"], np.trace((np.eye(n) - P) @ Gam) / (6 * E))
        x = np.vstack([rng.uniform(0, L, (60, d)), p + rng.normal(size=p.shape) * 0.2])
        Kx = kernel(p, x, d, centres, rad)
        v = P @ D @ P @ GPi @ Kx
        b2 = np.einsum("ix,ij,jx->x", v, Gam, v)
        m["b6"] = max(m["b6"], np.max(b2 / (6 * np.sum(Kx ** 2, axis=0))))
        m["b3"] = max(m["b3"], np.max(b2) / 3)
        for q in range(n):
            u = v.copy()
            u[q] -= D[q, q] * Kx[q]
            bp = np.einsum("ix,ij,jx->x", u, Gam, u)
            m["bp"] = max(m["bp"], np.max(bp / (12 * (np.sum(Kx ** 2, axis=0) - Kx[q] ** 2) + 2 * gw[q] + 1e-300)))
    print("%-18s sets %d (P != 1 in %d): " % (name, trials, outside) + "  ".join("%s %.3f" % (a, b) for a, b in m.items()))
