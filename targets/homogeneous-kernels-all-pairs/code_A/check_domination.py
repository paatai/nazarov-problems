# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of the pointwise bounds for N' = (Sum_v T_G - Sum_v T_H)_+ (Section 4 of constructor_A.md).

G(c) = 2(sigma-1) c (1-c^2)^(-a), a = (s-sigma)/2;  H = G*chi, chi smooth, = 1 for |c| <= 1-kappa, = 0 for |c| >= 1-kappa/2.
T_F(v) = (product of the two sides at v)^(-s) F(cos of the angle at v).   All values are multiplied by (pq)^s, p = |x-y| <= q = |x-z|.
Expected: (a) N' = 0 if all |cos| <= 1-kappa; (b) comparable sides (p >= q/M), near-collinear: N' = 0 for angle deviation beta <= c*sqrt(kappa),
and (pq)^s N' <= C_M kappa^(-a) otherwise; (c) needles (p < q/M): (pq)^s N' <= C (p/q) sin(th_x)^(-2a) with C independent of kappa and M.
"""
import numpy as np


def bump(u):
    """1 for u<=0, 0 for u>=1, smooth"""
    u = np.clip(u, 0, 1)
    with np.errstate(divide='ignore', over='ignore'):
        a = np.where(u > 0, np.exp(-1 / np.maximum(u, 1e-300)), 0)
        b = np.where(u < 1, np.exp(-1 / np.maximum(1 - u, 1e-300)), 0)
    return b / (a + b)


def make(s, sg, kap):
    a = (s - sg) / 2
    G = lambda c, om: 2 * (sg - 1) * c * om ** (-a)            # om = 1-c^2 computed without cancellation
    H = lambda c, om: G(c, om) * bump((np.abs(c) - (1 - kap)) / (kap / 2))
    return a, G, H


def angles(p, q, th):
    """sides p=|x-y|, q=|x-z|, angle th at x; returns cosines and 1-cos^2 at x,y,z and r"""
    r = np.sqrt((q - p) ** 2 + 4 * p * q * np.sin(th / 2) ** 2)
    A2 = p * q * np.sin(th)
    cx, cy, cz = np.cos(th), (p - q * np.cos(th)) / r, (q - p * np.cos(th)) / r
    return r, (cx, (A2 / (p * q)) ** 2), (cy, (A2 / (p * r)) ** 2), (cz, (A2 / (q * r)) ** 2)


for s, sg in ((5.5, 3.0), (15.5, 3.0), (31.5, 3.0), (7.5, 2.0), (15.5, 2.0)):
    for kap in (1e-2, 1e-3, 1e-4):
        a, G, H = make(s, sg, kap)
        dev = 10.0 ** np.linspace(-4.5, np.log10(np.pi / 2), 4000)
        th = np.concatenate([dev, np.pi - dev[::-1]])
        out = []
        for M in (5, 20, 80):
            worst_c, minsin, worst_n = 0.0, np.inf, 0.0
            for q in np.exp(np.linspace(0, 9, 600)):
                p = np.ones_like(th)
                r, X, Y, Z = angles(p, q, th)
                ok = r >= 1                                           # p = |x-y| = 1 is the shortest side
                T = lambda F: F(*X) + (q / r) ** s * F(*Y) + (p / r) ** s * F(*Z)
                D = np.where(ok, np.maximum(T(G) - T(H), 0), 0)
                comp = ok & (np.maximum(q, r) <= M)
                pos = comp & (D > 1e-10 * kap ** (-a))
                if pos.any():
                    worst_c = max(worst_c, np.max(D[pos]) * kap ** a)
                    minsin = min(minsin, np.min(np.sin(th[pos])))
                nd = ok & ~comp
                if nd.any():
                    worst_n = max(worst_n, np.max(D[nd] * (q / p[nd]) * np.sin(th[nd]) ** (2 * a)))
            out.append(f'M={M}: comparable max N(pq)^s kappa^a={worst_c:.1e}, N>0 only for sin(th_x)>={minsin / np.sqrt(kap):.2f} sqrt(kappa); needles max={worst_n:.1f}')
        print(f's={s} sigma={sg} kappa={kap:.0e}: ' + ' | '.join(out), flush=True)
