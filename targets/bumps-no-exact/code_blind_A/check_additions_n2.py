# Curated by Paata Ivanisvili
"""Second check of (H3) for n = 2 (cross_check_additions.md).  Evidence only.
u_K = 2^K on [0,1] x [-2^-K,0]; v_K = discs with centres (c_I,2^-k), radius eps0 2^-k, mass 2^-3k, 1<=k<=K.
For every tested square Q with sigma(Q)>0: min(l(Q)/hole, flat ratio); its maximum has to stay bounded in K.
Also sup P_Q(u_K)P_Q(v_K), and the largest P_Q-share of the other balls when Q is small and meets one ball."""
import math
import random

import numpy as np

random.seed(5)
GX, GW = np.polynomial.legendre.leggauss(6)


def graded(lo, hi, c, l):
    pts = [lo, hi]
    for s in [0.0] + [t * l * 2.0 ** j for j in range(-2, 24) for t in (-1, 1)]:
        if lo < c + s < hi:
            pts.append(c + s)
    pts = np.unique(np.array(pts))
    a, b = pts[:-1], pts[1:]
    x = ((a + b) / 2)[:, None] + ((b - a) / 2)[:, None] * GX[None, :]
    w = ((b - a) / 2)[:, None] * GW[None, :]
    return x.ravel(), w.ravel()


def P_slab(K, c, l):
    x, wx = graded(0.0, 1.0, c[0], l)
    y, wy = graded(-2.0 ** -K, 0.0, c[1], l)
    d = np.sqrt((x[:, None] - c[0]) ** 2 + (y[None, :] - c[1]) ** 2)
    return l ** 2 * 2.0 ** K * float(wx @ (l + d) ** -4.0 @ wy)


TH = (np.arange(48) + .5) / 48 * 2 * math.pi
RR = np.sqrt((np.arange(24) + .5) / 24)
DISC = np.stack([(RR[:, None] * np.cos(TH)[None, :]).ravel(), (RR[:, None] * np.sin(TH)[None, :]).ravel()], 1)


def discs(K, eps0):
    z, r, m = [], [], []
    for k in range(1, K + 1):
        ci = (np.arange(2 ** k) + .5) * 2.0 ** -k
        z.append(np.stack([ci, np.full(2 ** k, 2.0 ** -k)], 1)); r.append(np.full(2 ** k, eps0 * 2.0 ** -k)); m.append(np.full(2 ** k, 2.0 ** (-3 * k)))
    return np.concatenate(z), np.concatenate(r), np.concatenate(m)


def P_disc(D, c, l):
    z, r, m = D
    d = np.hypot(z[:, 0] - c[0], z[:, 1] - c[1])
    val = m * (l + d) ** -4.0
    for i in np.nonzero(l + d < 12 * r)[0]:
        # refine around c: average over the disc with two resolutions
        p = z[i] + r[i] * DISC
        if l > r[i] / 6:
            val[i] = m[i] * np.mean((l + np.hypot(p[:, 0] - c[0], p[:, 1] - c[1])) ** -4.0)
        else:
            # near c the density is constant; integrate over the plane in polar coordinates, cut by the disc
            t = np.geomspace(l / 50, 2.5 * r[i], 160); tm = np.sqrt(t[1:] * t[:-1]); dt = np.diff(t)
            q = c[None, None, :] + tm[:, None, None] * np.stack([np.cos(TH), np.sin(TH)], 1)[None, :, :]
            ins = np.mean((np.hypot(q[..., 0] - z[i][0], q[..., 1] - z[i][1]) < r[i]), 1)
            val[i] = m[i] / (math.pi * r[i] ** 2) * float(np.sum((l + tm) ** -4.0 * 2 * math.pi * tm * ins * dt))
    return l ** 2 * float(np.sum(val))


def dist_slab(p, K):
    dx = np.maximum(np.maximum(-p[:, 0], p[:, 0] - 1), 0); dy = np.maximum(np.maximum(-2.0 ** -K - p[:, 1], p[:, 1]), 0)
    return np.hypot(dx, dy)


g = (np.arange(36) + .5) / 36
GRID = np.stack(np.meshgrid(g, g), -1).reshape(-1, 2)
CORN = np.array([[0, 0], [0, 1], [1, 0], [1, 1.0]])
eps0 = 1 / 40
for K in range(2, 8):
    D = discs(K, eps0); z, r, m = D
    dens = m / (math.pi * r ** 2)
    mu = mv = top = 0.0
    for _ in range(1500):
        # u_K
        p = np.array([random.random(), -2.0 ** -K * random.random()]); l = 2.0 ** random.uniform(-K - 6, 6)
        q = p - l * np.array([random.random(), random.random()]); c = q + l / 2
        P = P_slab(K, c, l); h = float(np.max(dist_slab(q + l * CORN, K))) / l
        mu = max(mu, min(1 / max(h, 1e-300), 2.0 ** K / P)); top = max(top, P * P_disc(D, c, l))
        # v_K
        i = random.randrange(len(z)); t, s = random.random() * 2 * math.pi, math.sqrt(random.random())
        p = z[i] + r[i] * s * np.array([math.cos(t), math.sin(t)]); l = 2.0 ** random.uniform(-K - 11, 5)
        q = p - l * np.array([random.random(), random.random()]); c = q + l / 2
        P = P_disc(D, c, l)
        a = q + l * GRID
        dd = np.hypot(a[:, None, 0] - z[None, :, 0], a[:, None, 1] - z[None, :, 1]) - r[None, :]
        h = float(np.max(dd.min(1))) / l
        cl = np.maximum(np.abs(z - c) - 1.5 * l, 0); in3 = np.hypot(cl[:, 0], cl[:, 1]) < r
        fl = float(np.max(dens[in3])) / P
        mv = max(mv, min(1 / h if h > 0 else math.inf, fl)); top = max(top, P * P_slab(K, c, l))
    print(f"K={K}: max of min(l/hole, flat ratio): u {mu:.1f}, v {mv:.1f};  sup P_Q(u_K)P_Q(v_K) = {top:.3f}")
