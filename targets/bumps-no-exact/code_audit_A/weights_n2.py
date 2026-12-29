# Curated by Paata Ivanisvili
"""Hostile audit A, N019: check of the addition (H3) for n = 2.

u_K = 2^K on [0,1] x [-2^-K,0], v_K = sum over 1 <= k <= K and dyadic I of side 2^-k of 8^-k times the normalized indicator
function of the disc with centre (c_I,2^-k) and radius 2^-k/16. For K = 2,...,7: ||R_2 u_K||^2 in L^2(v_K) (closed form for
R_2 u_K, 6-point cubature of degree 3 on the discs) and the largest P_Q(u_K)P_Q(v_K) found (cubes with side >= 2^-K/4; a disc of
radius r is replaced by 61 points, a cube is not placed closer than its side to such a disc unless its side is >= r/2).
"""
import numpy as np

rng = np.random.default_rng(5)
EPS = 1 / 16
ring = [(0.0, 0.0)]
for i, m in enumerate((6, 12, 18, 24), 1):
    q = np.sqrt(3 * i * i / 61.0)          # nearly uniform distribution of 61 points in the unit disc
    ring += [(q * np.cos(2 * np.pi * j / m), q * np.sin(2 * np.pi * j / m)) for j in range(m)]
ring = np.array(ring)

for K in range(2, 8):
    h = 2.0 ** (-K)

    def R2(x, y):
        """int_{[0,1] x [-h,0]} 2^K (y-t)/((x-s)^2+(y-t)^2)^{3/2} ds dt = 2^K int_0^1 [r(y)^-1 - r(y+h)^-1] ds, r(z)^2 = (x-s)^2+z^2"""
        A = lambda z: np.arcsinh((1 - x) / z) + np.arcsinh(x / z)
        return 2.0 ** K * (A(y) - A(y + h))

    val, pts, w, rad = 0.0, [], [], []
    for k in range(1, K + 1):
        c = (np.arange(2 ** k) + 0.5) / 2 ** k
        r = EPS * 2.0 ** (-k)
        q = np.sqrt(0.5) * r
        for a in range(6):
            val += np.sum(R2(c + q * np.cos(np.pi * a / 3), 2.0 ** (-k) + q * np.sin(np.pi * a / 3)) ** 2) * 8.0 ** (-k) / 6
        P = np.stack([np.repeat(c, len(ring)) + r * np.tile(ring[:, 0], len(c)), 2.0 ** (-k) + r * np.tile(ring[:, 1], len(c))], axis=1)
        pts.append(P)
        w.append(np.full(len(P), 8.0 ** (-k) / len(ring)))
        rad.append(np.full(len(P), r))
    pts, w, rad = np.vstack(pts), np.concatenate(w), np.concatenate(rad)
    gx = (np.arange(2 ** (K + 4)) + 0.5) / 2 ** (K + 4)
    gy = -h * (np.arange(6) + 0.5) / 6
    X, Y = np.meshgrid(gx, gy)
    U = np.stack([X.ravel(), Y.ravel()], axis=1)

    def PP(c, l):
        d = np.hypot(U[:, 0] - c[0], U[:, 1] - c[1])
        e = np.hypot(pts[:, 0] - c[0], pts[:, 1] - c[1])
        if np.any((e < l) & (l < rad / 2)):
            return 0.0
        return l ** 4 * np.mean((l + d) ** (-4.0)) * np.sum(w * (l + e) ** (-4.0))

    best = []
    for it in range(5000):
        l = 2.0 ** (-rng.uniform(-3, K + 2))
        b = pts[rng.integers(len(pts))] if rng.random() < 0.6 else np.array([rng.random(), rng.uniform(-h, 0.5)])
        c = b + l * rng.normal(size=2) * rng.random()
        best.append((PP(c, l), c[0], c[1], l))
    best.sort(reverse=True)
    top = 0.0
    for v, a, b, l in best[:4]:
        c = np.array([a, b])
        for it in range(300):
            c2, l2 = c + 0.2 * l * rng.normal(size=2), max(l * np.exp(0.2 * rng.normal()), h / 4)
            v2 = PP(c2, l2)
            if v2 > v:
                v, c, l = v2, c2, l2
        top = max(top, v)
    print("K=%d  ||R u_K||^2_{L^2(v_K)} = %8.4f   largest P_Q P_Q found = %.4f" % (K, val, top))
