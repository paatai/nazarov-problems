"""Curated by Paata Ivanisvili.
Sanity checks (evidence only, not part of any proof) for targets/natural-upper-tail-tube/constructor_A.md.

(1) Lemma 3.1 for m=2, q(x)=(1+|x|^2)^(-3/2): hat q(xi)=2 pi exp(-|xi|), K(x)=4 pi (4+|x|^2)^(-3/2); b=4, alpha=pi/8.
    Inequality tested:  log det Cov(F, grad F at x_1..x_n) + 6 n log C_g + 12 sum_{i<j} L(x_i,x_j) >= 0,  L=-log tanh(alpha|x-y|).
(2) Lemma 5.1 for d=2: for several point sets, a feasible function G with the "half of the points" property is built greedily with
    small average; the two ratios kappa^(1/2)/avg G and kappa^(1/2) avg_{x!=y} log(rho_0/|x-y|)/avg G must stay bounded.
"""
import math
import random

import mpmath as mp
import numpy as np

mp.mp.dps = 120
random.seed(1)
rng = np.random.default_rng(1)

B_WIDTH = 4.0
ALPHA = math.pi / (2 * B_WIDTH)
I_B = 1 / (8 * math.pi)
C_W = math.exp(B_WIDTH**2 / 4) * ((1 + B_WIDTH) * math.pi + math.pi**1.5 / 2)
C_G = max(1.0, (2 * math.pi) ** (-1) * math.sqrt(I_B) * C_W)


def cov_matrix(pts):
    n = len(pts)
    M = mp.matrix(3 * n, 3 * n)
    c = 4 * mp.pi
    for i in range(n):
        for j in range(n):
            x = pts[i][0] - pts[j][0]
            y = pts[i][1] - pts[j][1]
            s = 4 + x * x + y * y
            k = c * s ** (-mp.mpf(3) / 2)
            g = -3 * c * s ** (-mp.mpf(5) / 2)  # dK/dx = g*x
            h = 15 * c * s ** (-mp.mpf(7) / 2)  # d2K/dxdy = h*x*y + g*delta
            M[3 * i, 3 * j] = k
            M[3 * i, 3 * j + 1] = -g * x
            M[3 * i, 3 * j + 2] = -g * y
            M[3 * i + 1, 3 * j] = g * x
            M[3 * i + 2, 3 * j] = g * y
            M[3 * i + 1, 3 * j + 1] = -(h * x * x + g)
            M[3 * i + 1, 3 * j + 2] = -(h * x * y)
            M[3 * i + 2, 3 * j + 1] = -(h * x * y)
            M[3 * i + 2, 3 * j + 2] = -(h * y * y + g)
    return M


def slack(pts):
    pts = [(mp.mpf(p[0]), mp.mpf(p[1])) for p in pts]
    n = len(pts)
    L = mp.mpf(0)
    for i in range(n):
        for j in range(i):
            r = mp.sqrt((pts[i][0] - pts[j][0]) ** 2 + (pts[i][1] - pts[j][1]) ** 2)
            L += -mp.log(mp.tanh(ALPHA * r))
    logdet = 2 * sum(mp.log(abs(d)) for d in [mp.cholesky(cov_matrix(pts))[i, i] for i in range(3 * n)])
    return float(logdet / n), float(12 * L / n), float((logdet + 6 * n * math.log(C_G) + 12 * L) / n)


def part1():
    print("PART 1: C_g = %.3f, 6 log C_g = %.3f" % (C_G, 6 * math.log(C_G)))
    print("%-34s %4s %14s %14s %14s" % ("configuration", "n", "logdet/n", "12 sum L/n", "slack/n (>=0)"))
    configs = []
    for eps in ("1", "0.1", "1e-3", "1e-6"):
        for n in (2, 4, 8):
            e = float(eps)
            configs.append(("random cluster, scale " + eps, [(e * random.random(), e * random.random()) for _ in range(n)]))
    for h in (0.1, 0.5, 2.0):
        configs.append(("4x4 grid, step %g" % h, [(h * i, h * j) for i in range(4) for j in range(4)]))
    for h in (0.01, 0.3):
        configs.append(("collinear, step %g" % h, [(h * i, 0.0) for i in range(10)]))
    configs.append(("geometric, 2^-i", [(2.0**-i, 0.0) for i in range(12)]))
    configs.append(("two far clusters", [(0.01 * random.random() + 20 * (i % 2), 0.01 * random.random()) for i in range(10)]))
    worst = float("inf")
    for name, pts in configs:
        a, b, c = slack(pts)
        worst = min(worst, c)
        print("%-34s %4d %14.3f %14.3f %14.3f" % (name, len(pts), a, b, c))
    print("minimal slack/n: %.3f" % worst)


R0 = 1.0
RHO0 = R0 / 16


def greedy_G(Y):
    """small feasible G: thresholds v = n^(1/2) log(R0/rho) processed in decreasing order (c_H=1)"""
    n = len(Y)
    D = np.sqrt(((Y[:, None, :] - Y[None, :, :]) ** 2).sum(-1))
    pos = D[D > 0].min()
    cons = []
    t = 0
    while RHO0 * 2.0**-t >= pos / 2:
        rho = RHO0 * 2.0**-t
        for x in range(n):
            ball = np.nonzero(D[x] <= rho)[0]
            if len(ball) >= 2:
                cons.append((math.sqrt(len(ball)) * math.log(R0 / rho), x, tuple(ball)))
        t += 1
    cons.sort(key=lambda c: -c[0])
    G = np.zeros(n)
    cover = np.zeros(n)
    for v, _, ball in cons:
        for y in ball:
            cover[y] += 1
    for v, _, ball in cons:
        b = np.array(ball)
        have = (G[b] >= v - 1e-12).sum()
        need = math.ceil(len(b) / 2) - have
        if need > 0:
            free = b[G[b] < v - 1e-12]
            order = free[np.argsort(-cover[free])]
            G[order[:need]] = np.maximum(G[order[:need]], v)
    return G, D


def part2():
    print("\nPART 2 (d=2, c_H=1): ratios r1 = kappa^(1/2)/avg G, r2 = kappa^(1/2) avg log(rho_0/|x-y|)/avg G")
    print("%-40s %6s %10s %10s %10s" % ("set", "kappa", "avg G", "r1", "r2"))
    side = RHO0 / math.sqrt(2)
    sets = []
    for n in (50, 200, 800):
        sets.append(("uniform", rng.random((n, 2)) * side))
        sets.append(("one cluster 1e-6", rng.random((n, 2)) * side * 1e-6))
        for frac in (0.1, 0.3):
            k = max(2, int(frac * n))
            sets.append(("uniform + cluster 1e-9, frac %.1f" % frac, np.vstack([rng.random((n - k, 2)) * side, side / 2 + rng.random((k, 2)) * side * 1e-9])))
        r = np.exp(-rng.random(n) * 30)
        th = rng.random(n) * 2 * math.pi
        sets.append(("log-uniform radii", side / 2 + side / 2 * np.stack([r * np.cos(th), r * np.sin(th)], 1)))
        r = np.exp(-rng.exponential(1.0, n) * 3)
        sets.append(("power-law radii", side / 2 + side / 2 * np.stack([r * np.cos(th), r * np.sin(th)], 1)))
        for q in (0.25, 0.02):
            pts = np.zeros((n, 2))
            scale = side
            for _ in range(8):
                pts += scale * (rng.integers(0, 2, (n, 2))) * (1 - q)
                scale *= q
            pts += scale * rng.random((n, 2))
            sets.append(("Cantor dust ratio %g" % q, pts))
        m = max(2, int(math.sqrt(n)))
        cent = rng.random((n // m + 1, 2)) * side
        pts = np.vstack([c + rng.random((m, 2)) * side * 1e-7 for c in cent])[:n]
        sets.append(("sqrt(n) clusters of sqrt(n)", pts))
    w1 = w2 = 0
    for name, Y in sets:
        G, D = greedy_G(Y)
        n = len(Y)
        av = G.mean()
        off = D[~np.eye(n, dtype=bool)]
        lav = np.log(RHO0 / off).mean()
        r1, r2 = math.sqrt(n) / av, math.sqrt(n) * lav / av
        w1, w2 = max(w1, r1), max(w2, r2)
        print("%-40s %6d %10.3f %10.3f %10.3f" % (name, n, av, r1, r2))
    print("maxima: r1 = %.3f, r2 = %.3f" % (w1, w2))


if __name__ == "__main__":
    part1()
    part2()
