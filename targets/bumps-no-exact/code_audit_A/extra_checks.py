# Curated by Paata Ivanisvili
"""Hostile audit A, N019: further checks.

(1) P_Q(mu)P_Q(nu) for cubes centred at an atom of generation k with side s 4^-k (n = 1) or s 2^-k (n = 2): the values must
    not depend on k when k grows, also for s -> 0 (they tend to the mass of the atom times int |z-y|^{-2n} dmu).
(2) The version for weights (Section "Additions" of the audit), n = 1: u_K = 2^K 1_{C_K}, v_K = atoms spread over intervals of
    radius 4^-k/64: sup P_Q(u_K)P_Q(v_K) stays bounded, ||H u_K||^2 in L^2(v_K) grows like K.
(3) "Testability" of u_K and v_K: for every Q with positive mass one of the two test measures works with a constant
    independent of K: a small interval in the hole of Q, or dx/|Q| on Q.
"""
import numpy as np

rng = np.random.default_rng(4)


def left_ends(k):
    a = np.array([0.0])
    for j in range(k):
        a = np.sort(np.concatenate([a, a + 0.75 * 4.0 ** (-j)]))
    return a


print("(1) n = 1: rows s = 4^2, 4^1, ..., 4^-6; columns k = 0, 2, 4, 6 (leftmost atom of the generation)")
M = 13
T = left_ends(M) + 0.5 * 4.0 ** (-M)
Z, W, G = [], [], []
for k in range(0, 11):
    a = left_ends(k)
    zm, zp = a + 1.5 * 4.0 ** (-k - 1), a + 2.5 * 4.0 ** (-k - 1)
    t = left_ends(min(k + 5, 13)) + 0.5 * 4.0 ** (-min(k + 5, 13))
    f = lambda z: np.array([(1 / (z0 - t)).mean() for z0 in z])
    Z.append(np.where(np.abs(f(zm)) >= np.abs(f(zp)), zm, zp))
    W.append(np.full(len(a), 8.0 ** (-k)))
    G.append(np.full(len(a), k))
Z, W, G = map(np.concatenate, (Z, W, G))
for m in range(2, -7, -1):
    row = []
    for k in (0, 2, 4, 6):
        c, l = Z[G == k][0], 4.0 ** (m - k)
        row.append(l * np.mean((l + np.abs(T - c)) ** (-2.0)) * l * np.sum(W * (l + np.abs(Z - c)) ** (-2.0)))
    print("  s=4^%2d " % m, " ".join("%9.4f" % v for v in row))

print("    n = 2: rows s = 2^3, 2^2, ..., 2^-8; columns k = 1, 3, 5, 7 (atom nearest to x_1 = 1/2)")
pts, ws, gs = [], [], []
for k in range(1, 15):
    g = (np.arange(2 ** k) + 0.5) / 2 ** k
    pts.append(np.stack([g, np.full_like(g, 2.0 ** (-k))], axis=1))
    ws.append(np.full(2 ** k, 8.0 ** (-k)))
    gs.append(np.full(2 ** k, k))
pts, ws, gs = np.vstack(pts), np.concatenate(ws), np.concatenate(gs)
grid = (np.arange(2 ** 15) + 0.5) / 2 ** 15
for m in range(3, -9, -1):
    row = []
    for k in (1, 3, 5, 7):
        c, l = pts[gs == k][2 ** (k - 1)], 2.0 ** (m - k)
        pm = l ** 2 * np.mean((l + np.hypot(grid - c[0], c[1])) ** (-4.0))
        pn = l ** 2 * np.sum(ws * (l + np.hypot(pts[:, 0] - c[0], pts[:, 1] - c[1])) ** (-4.0))
        row.append(pm * pn)
    print("  s=2^%2d " % m, " ".join("%9.4f" % v for v in row))
print("    limit s -> 0 for an atom far from the ends of the segment: pi/2 = %.4f" % (np.pi / 2))


def prim(l, c, a, b):
    """int_a^b (l+|x-c|)^{-2} dx"""
    F = lambda x: np.sign(x - c) * (1 / l - 1 / (l + np.abs(x - c)))
    return F(b) - F(a)


print("(2),(3) weights: K, ||H u_K||^2_{L^2(v_K)}, largest P_Q P_Q found, largest test constant for u_K and for v_K")
rad = 1.0 / 64
for K in range(2, 8):
    a = left_ends(K)
    A, B, hu = a, a + 4.0 ** (-K), np.full(len(a), 2.0 ** K)
    H = lambda x: (2.0 ** K * np.log(np.abs((x[:, None] - A) / (x[:, None] - B)))).sum(axis=1)
    c1, c2, hv = [], [], []
    val = 0.0
    for k in range(K):
        s = left_ends(k)
        zm, zp = s + 1.5 * 4.0 ** (-k - 1), s + 2.5 * 4.0 ** (-k - 1)
        z = np.where(np.abs(H(zm)) >= np.abs(H(zp)), zm, zp)
        r = rad * 4.0 ** (-k)
        c1.append(z - r)
        c2.append(z + r)
        hv.append(np.full(len(z), 8.0 ** (-k) / (2 * r)))
        for q in (np.arange(8) + 0.5) / 8:
            val += np.sum(H(z - r + 2 * r * q) ** 2) * 8.0 ** (-k) / 8
    c1, c2, hv = map(np.concatenate, (c1, c2, hv))
    o = np.argsort(c1)
    c1, c2, hv = c1[o], c2[o], hv[o]

    def PQ(c, l, a, b, w):
        return l * (w * prim(l, c, a, b)).sum()

    best = 0.0
    seeds = []
    for it in range(6000):
        l = 4.0 ** (-rng.uniform(-2, K + 2))
        x = rng.choice(np.concatenate([A, B, c1, c2])) + l * rng.normal() if rng.random() < 0.8 else rng.uniform(-0.5, 1.5)
        v = PQ(x, l, A, B, hu) * PQ(x, l, c1, c2, hv)
        seeds.append((v, x, l))
    seeds.sort(reverse=True)
    for v, x, l in seeds[:5]:
        for it in range(200):
            x2, l2 = x + 0.2 * l * rng.normal(), l * np.exp(0.2 * rng.normal())
            v2 = PQ(x2, l2, A, B, hu) * PQ(x2, l2, c1, c2, hv)
            if v2 > v:
                v, x, l = v2, x2, l2
        best = max(best, v)

    def testconst(a, b, w):
        worst = 0.0
        for it in range(3000):
            l = 4.0 ** (-rng.uniform(-2, K + 3))
            i = rng.integers(len(a))
            x = rng.uniform(a[i], b[i]) + l * (rng.random() - 0.5)
            p, q = x - l / 2, x + l / 2
            if np.maximum(np.minimum(b, q) - np.maximum(a, p), 0).max() <= 0:
                continue
            P = PQ(x, l, a, b, w)
            gl, gr = np.concatenate([[-1e9], b]), np.concatenate([a, [1e9]])
            lo, hi = np.maximum(gl, p), np.minimum(gr, q)
            ok = hi > lo
            y = np.clip(0.5 * (gl[ok] + gr[ok]), lo[ok], hi[ok])
            d = np.minimum(y - gl[ok], gr[ok] - y)
            t1 = np.inf
            if len(d) and d.max() > 0:
                y0, d0 = y[d.argmax()], d.max()
                t1 = 0
                for yy in (y0 - d0 / 2, y0, y0 + d0 / 2):
                    t1 = max(t1, l * (w * np.abs(1 / (a - yy) - 1 / (b - yy))).sum() / P)
            near = (b > p - l) & (a < q + l)
            t2 = w[near].max() / P
            worst = max(worst, min(t1, t2))
        return worst

    print("  K=%d  %8.4f  %8.4f  %8.2f  %8.2f" % (K, val, best, testconst(A, B, hu), testconst(c1, c2, hv)))
