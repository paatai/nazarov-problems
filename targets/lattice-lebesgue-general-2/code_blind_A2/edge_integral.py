"""Numerical check (evidence only) of the matched-edge bound used in Theorem Y'(a) and Proposition J(b).

Windows as in version 3.2 of paper/lattice-lebesgue (Section 'Multiscale localization'):
  beta_hat(x) = (sin(pi x/8)/(pi x/8))^2,  w(k) = beta_hat(k1/L1) beta_hat(k2/L2),
  D = S_a x S_d,  S_a = {s: 2^{-a-1} <= ||s|| < 2^{-a}},  L1 = 2^a, L2 = 2^d.
Edge set (v = 0):  S = {k in Z^2 : k2 >= y0 + alpha*k1},  m = alpha*L1/L2 in [5/6, 6/5] (either sign).
Computes  I = int_D | sum_{k in S} w(k) e(k.t) | dt  by Gauss-Legendre quadrature in t,
and the quadrant value T = int_D | sum_{k1,k2>=0} w(k) e(k.t) | dt  (Lemma Q: T >= 0.0174).
Usage: nice -n 10 python3 edge_integral.py
"""
import numpy as np

def bh(x):
    x = np.asarray(x, float)
    y = np.pi * x / 8
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out

gx, gw = np.polynomial.legendre.leggauss(40)

def nodes(L):
    """nodes/weights for t in S_L = {1/(2L) <= |t| < 1/L}, both signs"""
    t = (gx + 1) / 2 * (1 / (2 * L)) + 1 / (2 * L)
    w = gw / 2 * (1 / (2 * L))
    return np.concatenate([t, -t]), np.concatenate([w, w])

def edge_integral(L1, L2, alpha, y0, K=24):
    t1, w1 = nodes(L1)
    t2, w2 = nodes(L2)
    k2 = np.arange(-K * L2, K * L2 + 1)
    b2 = bh(k2 / L2)
    # cumulative sums C[j](t2) = sum_{k2 <= k2[j]} b2 e(k2 t2); tail G(c) = total - C(c-1)
    E2 = np.exp(2j * np.pi * np.outer(k2, t2)) * b2[:, None]
    C = np.cumsum(E2, axis=0)
    total = C[-1]
    k1 = np.arange(-K * L1, K * L1 + 1)
    c = np.ceil(y0 + alpha * k1).astype(np.int64)
    idx = np.clip(c - 1 - k2[0], -1, len(k2) - 1)          # index of k2 = c-1
    G = np.where((idx >= 0)[:, None], total[None, :] - C[np.maximum(idx, 0)], total[None, :])
    G[c - 1 >= k2[-1]] = 0.0                                 # c beyond the truncation: empty sum
    b1 = bh(k1 / L1)
    E1 = np.exp(2j * np.pi * np.outer(t1, k1)) * b1[None, :]
    F = E1 @ G                                               # F[t1, t2]
    return float(np.sum(np.abs(F) * w1[:, None] * w2[None, :]))

def quadrant(L1, L2, K=24):
    return edge_integral_quadrant(L1, L2, K)

def edge_integral_quadrant(L1, L2, K):
    t1, w1 = nodes(L1)
    t2, w2 = nodes(L2)
    k1 = np.arange(0, K * L1 + 1)
    k2 = np.arange(0, K * L2 + 1)
    g1 = (np.exp(2j * np.pi * np.outer(t1, k1)) * bh(k1 / L1)).sum(1)
    g2 = (np.exp(2j * np.pi * np.outer(t2, k2)) * bh(k2 / L2)).sum(1)
    return float(np.sum(np.abs(np.outer(g1, g2)) * w1[:, None] * w2[None, :]))

if __name__ == "__main__":
    print("quadrant (Lemma Q bound 0.0174):")
    for L in (16, 64, 256):
        print("  L1=L2=%d: T = %.5f" % (L, quadrant(L, L)))
    print("matched edges, m = alpha*L1/L2:")
    worst = 1.0
    for (L1, L2) in ((16, 16), (64, 64), (256, 256), (64, 256), (256, 64), (128, 512)):
        for m in (5 / 6, 1.0, 6 / 5, -5 / 6, -1.0, -6 / 5):
            for y0 in (-1.0, -0.5, 0.0, 0.37, 1.0):
                I = edge_integral(L1, L2, m * L2 / L1, y0)
                worst = min(worst, I)
        print("  L1=%4d L2=%4d: smallest edge integral so far %.5f" % (L1, L2, worst), flush=True)
    for K in (12, 24, 48):
        print("  truncation check K=%d (L=64, m=1, y0=0.37): %.6f" % (K, edge_integral(64, 64, 1.0, 0.37, K=K)))
