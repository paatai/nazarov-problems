# Curated by Paata Ivanisvili
"""Tests for the pairs of measures of Sections 9.3 and 9.5 (version 1.2).  Evidence only.

A. n = 1 pair of Theorem 9.1: |h(z_I)| >= 2^k/8, P_Q(mu)P_Q(nu) bounded, growth of the norm.
B. n = 2 pair of Theorem 9.1: the same.
C. The weights of Theorem 9.14 with the constants of the paper: (9.5), (9.6), (9.7), (9.8),
   the main term G(z^-)-G(z^+) >= (n/5)H_k and the comparison |U-G| <= C eta H_k,
   U computed from the densities on the cubes B_p (tensor Gauss points).
"""
import functools
import numpy as np

print = functools.partial(print, flush=True)
rng = np.random.default_rng(20261229)

K = 12
I = [np.array([0.0])]
for k in range(K):
    s = 4.0 ** (-k - 1)
    I.append(np.sort(np.concatenate([I[-1], I[-1] + 3 * s])))

# ------------------------------------------------------------------ A
atoms = I[K] + .5 * 4.0 ** -K           # approximation of m by 2^K atoms
wm = 2.0 ** -K


def h(z):
    return np.array([np.sum(wm / (t - atoms)) for t in np.atleast_1d(z)])


Z, M, low, contr = [], [], 9e9, []
for k in range(0, 8):
    s = 4.0 ** (-k - 1)
    zm, zp = I[k] + 1.5 * s, I[k] + 2.5 * s
    hm, hp = h(zm), h(zp)
    z = np.where(abs(hm) >= abs(hp), zm, zp)
    v = np.maximum(abs(hm), abs(hp))
    low = min(low, v.min() / 2 ** k)
    contr.append(np.sum(8.0 ** -k * v ** 2))
    Z.append(z)
    M.append(np.full(len(z), 8.0 ** -k))
print("A. min |h(z_I)|/2^k = %.3f (claim >= 1/8); contributions per generation: %s (claim >= 1/64)" % (low, np.round(contr, 2)))
for k in range(8, 11):
    s = 4.0 ** (-k - 1)
    Z.append(I[k] + 1.5 * s)
    M.append(np.full(len(I[k]), 8.0 ** -k))
Z, M = np.concatenate(Z), np.concatenate(M)


def PQ(x, l, pts, w, n=1):
    return l ** n * np.sum(w / (l + abs(pts - x)) ** (2 * n))


for e in range(2, -8, -1):
    best = 0
    for _ in range(400):
        l = 4.0 ** (e + rng.uniform(-1, 0))
        c = rng.choice(Z[:255]) if rng.random() < .5 else rng.choice(atoms)
        x = c + l * rng.uniform(-3, 3)
        best = max(best, PQ(x, l, atoms, wm) * PQ(x, l, Z, M))
    print("   side about 4^%d: largest P_Q(mu)P_Q(nu) found %.2f" % (e, best))

# ------------------------------------------------------------------ B (n = 2)
g = (np.arange(2 ** 12) + .5) / 2 ** 12        # mu = Lebesgue measure on {0} x [0,1]
Zx, Zy, Zw = [], [], []
for k in range(1, 11):
    Zx.append(np.full(2 ** k, 2.0 ** -k))
    Zy.append((np.arange(2 ** k) + .5) / 2 ** k)
    Zw.append(np.full(2 ** k, 2.0 ** (-3 * k)))
con = []
for k in range(1, 9):
    v = np.array([np.mean(Zx[k - 1][0] / (Zx[k - 1][0] ** 2 + (y - g) ** 2) ** 1.5) for y in Zy[k - 1]])
    con.append(np.sum(Zw[k - 1] * v ** 2))
print("B. contributions per generation to the square of the norm: %s (bounded from below)" % np.round(con, 2))
Zx, Zy, Zw = map(np.concatenate, (Zx, Zy, Zw))
for e in range(3, -9, -1):
    best = 0
    for _ in range(300):
        l = 2.0 ** (e + rng.uniform(-1, 0))
        i = rng.integers(0, 1023)
        cx, cy = (Zx[i], Zy[i]) if rng.random() < .6 else (0, rng.random())
        cx, cy = cx + l * rng.uniform(-2, 2), cy + l * rng.uniform(-2, 2)
        a = l ** 2 * np.mean(1 / (l + np.hypot(cx, cy - g)) ** 4)
        b = l ** 2 * np.sum(Zw / (l + np.hypot(cx - Zx, cy - Zy)) ** 4)
        best = max(best, a * b)
    print("   side about 2^%d: largest P_Q(mu)P_Q(nu) found %.3f" % (e, best))

# ------------------------------------------------------------------ C
KW = 9
for n in (1, 2, 3):
    Y, Zz, gY, gZ, aY, bZ = [], [], [], [], [], []
    for k in range(KW + 1):
        u = 4.0 ** (-k - 1)
        ak = 2.0 ** -k / ((k + 1) * (k + 2))
        bk = (k + 1) * 2.0 ** k * 4.0 ** (-2 * n * k)
        for t in (1.4, 2.6):
            Y.append(I[k] + t * u); gY.append(np.full(len(I[k]), 4.0 ** -k)); aY.append(np.full(len(I[k]), ak))
        for t in (1.8, 2.2):
            Zz.append(I[k] + t * u); gZ.append(np.full(len(I[k]), 4.0 ** -k)); bZ.append(np.full(len(I[k]), bk))
    # the mass of the generations > KW is put at the end points of the intervals of generation KW+1
    rest = 2.0 ** (1 - KW - 1) / (KW + 2)
    Y.append(I[KW + 1]); gY.append(np.full(len(I[KW + 1]), 4.0 ** (-KW - 1))); aY.append(np.full(len(I[KW + 1]), rest))
    Y, gY, aY, Zz, gZ, bZ = map(np.concatenate, (Y, gY, aY, Zz, gZ, bZ))
    oy, oz = np.argsort(Y), np.argsort(Zz)
    Y, gY, aY, Zz, gZ, bZ = Y[oy], gY[oy], aY[oy], Zz[oz], gZ[oz], bZ[oz]
    cY, cZ = np.concatenate([[0], np.cumsum(aY)]), np.concatenate([[0], np.cumsum(bZ)])
    # (9.7)
    r1 = r2 = 0
    for _ in range(20000):
        r = 4.0 ** rng.uniform(-KW + 1, 1.5)
        s = rng.choice(I[KW + 1]) + r * rng.uniform(-1, 1)
        L = 1 + max(0, np.log(1 / r))
        m1 = cY[np.searchsorted(Y, s + r)] - cY[np.searchsorted(Y, s - r)]
        n1 = cZ[np.searchsorted(Zz, s + r)] - cZ[np.searchsorted(Zz, s - r)]
        r1, r2 = max(r1, m1 * L / r ** .5), max(r2, n1 / (r ** (2 * n - .5) * L))
    # (9.8): cubes that meet some B_y and some B_z; J = [lo, lo+l], s = best hole
    P = np.sort(np.concatenate([Y, Zz]))
    res = {}
    for _ in range(3000):
        k = rng.integers(0, 6)
        i = rng.integers(0, len(I[k]))
        u = 4.0 ** (-k - 1)
        y = I[k][i] + rng.choice([1.4, 2.6]) * u
        z = rng.choice(Zz[max(0, np.searchsorted(Zz, y) - 1): np.searchsorted(Zz, y) + 1]) if rng.random() < .6 else rng.choice(Zz)
        l = abs(y - z) * (1 + 4 * rng.random() ** 3)
        lo = min(y, z) - rng.random() * (l - abs(y - z))
        q = P[(P >= lo) & (P <= lo + l)]
        q = np.unique(np.concatenate([[lo], q, [lo + l]]))
        # candidates for s: midpoints; distance to P u E is approximated by the distance to P
        mid = (q[1:] + q[:-1]) / 2
        s = mid[np.argmax(q[1:] - q[:-1])]
        V = np.sum(aY * abs(s - Y) ** (-2.0 * n)) * np.sum(bZ * abs(s - Zz) ** (-2.0 * n)) * l ** (2 * n)
        e = int(np.floor(np.log(l) / np.log(4)))
        res[e] = max(res.get(e, 0), V)
    print("C. n = %d: (9.7) constants found %.2f and %.1f; product in (9.8) by scale 4^e:" % (n, r1, r2),
          {e: float("%.3g" % res[e]) for e in sorted(res)})
    # main term and comparison
    hh = lambda t: np.sign(t) * abs(t) ** (-float(n))
    main, comp = 9e9, {}
    for k in range(0, 6):
        u = 4.0 ** (-k - 1)
        H = 4.0 ** (n * k) * 2.0 ** -k / (k + 1)
        for i in range(min(len(I[k]), 8)):
            zm, zp = I[k][i] + 1.8 * u, I[k][i] + 2.2 * u
            Gm, Gp = np.sum(aY * hh(zm - Y)), np.sum(aY * hh(zp - Y))
            main = min(main, (Gm - Gp) / H)
            for eta in (1 / 40, 1 / 400):
                nodes, wts = np.polynomial.legendre.leggauss(3)
                grid = np.stack(np.meshgrid(*([nodes / 2] * n), indexing='ij'), -1).reshape(-1, n)
                gw = np.prod(np.stack(np.meshgrid(*([wts / 2] * n), indexing='ij'), -1).reshape(-1, n), axis=1)
                for z in (zm, zp):
                    x = np.zeros(n); x[0] = z
                    x = x + eta * 4.0 ** -k * rng.choice([-.5, .5], n)      # a corner of B_z
                    U = 0.0
                    for gg, w in zip(grid, gw):
                        d = [x[0] - (Y + eta * gY * gg[0])] + [x[j] - eta * gY * gg[j] for j in range(1, n)]
                        U += w * np.sum(aY * d[0] / sum(t * t for t in d) ** ((n + 1) / 2))
                    G = Gm if z == zm else Gp
                    comp[eta] = max(comp.get(eta, 0), abs(U - G) / (eta * H))
    print("   min (G(z^-)-G(z^+))/H_k = %.3f (claim >= n/5 = %.1f); max |U-G|/(eta H_k): %s" % (main, n / 5, {("1/%d" % round(1 / e)): round(c, 1) for e, c in comp.items()}))
