# Curated by Paata Ivanisvili
"""Independent check of Lemmas 5.1-5.4 and of the count of discs in Section 9 (floating point; evidence only).
F is evaluated from (5.4) with the Faddeeva function; all exponents are combined before exponentiation."""
import numpy as np
from scipy.special import wofz

rng = np.random.default_rng(3); r = 2 ** -.1


class Tree:
    def __init__(s, n, G, mu, lam0=.01):
        s.n = n; s.g = [G * 2 ** (j / 10) for j in range(n + 2)]; f = [0, 0]; s.L = []; s.mu = [mu * 2 ** (.3 * j) for j in range(n + 1)]
        for j in range(n + 1): s.L.append(f[j] + s.mu[j]); f.append(f[j] + s.L[j])
        s.f = f[2:]; s.l = [s.L[j] - s.g[j] for j in range(n + 1)]; s.p = [s.L[j] - 2 * s.g[j] for j in range(n + 1)]; s.D = np.cumsum([s.g[j] * s.l[j] + 3 * s.g[j] ** 2 for j in range(n + 1)]); s.E = []; s.lam = []
        def add(j, par, side):
            i = len(s.E); s.E.append((j, par, side)); s.lam.append(rng.uniform(-lam0, lam0) if j else 0)
            if j: add(j - 1, i, 1); add(j - 1, i, -1)
        add(n, -1, 0)

    def coords(s, e, zeta):
        """from zeta_e to the coordinate of the trunk"""
        while s.E[e][1] >= 0: j, q, sd = s.E[e]; zeta = s.L[j + 1] + 1j * sd * zeta; e = q
        return zeta

    def ratio(s, e, zeta):
        """sum over all edges of A_{e'}/A_e^0 at the points zeta (coordinate of e), and the same for each class of edges"""
        z = s.coords(e, zeta); zz = [None] * len(s.E); P = [None] * len(s.E); Q = [None] * len(s.E)
        for i, (j, q, sd) in enumerate(s.E):
            if q < 0: zz[i] = z; P[i] = 0 * z
            else: L, g = s.L[j + 1], s.g[j + 1]; zz[i] = -1j * sd * (zz[q] - L); P[i] = P[q] + sd * s.lam[q] + g * s.l[j + 1] + 3 * g * g - 2j * sd * g * s.g[j] + L * zz[q] - L * L / 2
            Q[i] = P[i] + zz[i] ** 2 / 2 + s.g[j] * zz[i]
        tot = 0; far = -1e300; je = s.E[e][0]; adj = {e, s.E[e][1]} | {i for i, (j, q, sd) in enumerate(s.E) if q == e or (q == s.E[e][1] and q >= 0)}
        base = Q[e]
        for i, (j, q, sd) in enumerate(s.E):
            w = zz[i]; A = s.l[j] - w; B = -3 * s.g[j + 1] - w; x = Q[i] - base
            def ph(u): neg = u.real <= 0; v = np.where(neg, u, -u); return (~neg).astype(float), np.where(neg, 1, -1) * .5 * wofz(-1j * v / np.sqrt(2)), -u * u / 2
            a0, a1, a2 = ph(A); b0, b1, b2 = ph(B)
            with np.errstate(over='ignore', invalid='ignore'):
                t = np.where(a0 != b0, np.exp(np.where((x.real > -700), x, -700)), 0) * (a0 - b0) + a1 * np.exp(np.clip((x + a2).real, -700, 700) + 1j * (x + a2).imag) - b1 * np.exp(np.clip((x + b2).real, -700, 700) + 1j * (x + b2).imag)
            if q < 0: t = t * w / s.p[s.n]
            if e == 0: t = t / (zeta / s.p[s.n])
            tot = tot + t
            if i not in adj: far = np.maximum(far, np.maximum(np.where(a0 != b0, x.real, -1e300), np.maximum((x + a2).real, (x + b2).real)))      # logarithm of the size
        return tot, far


print(" n   G      mu   sup|h|/(e^{-gx}+e^{-g(p-x)/2})   sup|eta|*g_j^2   log of the largest distant edge, divided by mu_j^2")
for n, G, mu in ((2, 8, 150), (3, 12, 220), (4, 20, 400), (3, 12, 2e5), (5, 12, 2e5), (7, 12, 2e5), (4, 25, 2e5)):      # the last four nearly satisfy (5.1), and there the last column must be <= -0.01
    mh = me = 0; far = -9e9
    for rep in range(3 if n < 7 else 1):
        T = Tree(n, G, mu); idx = [i for i, (j, q, sd) in enumerate(T.E) if j >= 1 and sd >= 0]
        for e in (idx if len(idx) < 25 else [0] + list(rng.choice(idx, 24, replace=False))):
            j = T.E[e][0]; g = T.g[j]; gp = T.g[j + 1]; l, p = T.l[j], T.p[j]; m = 400
            if e == 0: x = np.concatenate([1 / g + (p - 2 / g) * rng.random(m), 1 / g + rng.exponential(1, m) / g]); x = np.minimum(x, p - 1 / g); y = rng.uniform(-5, 5, 2 * m) / g
            else:
                x1 = 1 / gp + (l / 2) * rng.random(m) ** 3; y1 = rng.uniform(-2, 2 * gp + .5 / gp, m); x2 = np.concatenate([l / 2 + (p - 1 / g - l / 2) * rng.random(m // 2), p - 1 / g - rng.exponential(1, m // 2)]); y2 = rng.uniform(-2, 2, m) / g; x = np.concatenate([x1, x2]); y = np.concatenate([y1, y2])
            tot, fr = T.ratio(e, x + 1j * y); h = tot - 1; mh = max(mh, (abs(h) / (np.exp(-g * x) + np.exp(-g * (p - x) / 2) + 1e-7)).max()); far = max(far, (fr / T.mu[j] ** 2).max())
            om = rng.uniform(-4, 2.5, 300) + 1j * rng.uniform(-3, 3, 300); tot, fr = T.ratio(e, p + om / g); lam = T.lam[e]
            M = np.exp(om) * (1 + 2 * np.exp(3 * om) * np.cos(r * om + 1j * lam)); eta = tot * np.exp(om) * ((1 + om / g / p) if e == 0 else 1) - M; me = max(me, (abs(eta) / np.exp(4 * np.maximum(om.real, om.real / 4) + r * abs(om.imag)) * g * g).max())
    print("%2d  %3d  %6d   %8.3f   %26.2f   %18.4f" % (n, G, mu, mh, me, far))

# brute force for Lemma 5.2 and the number of discs of Section 9 (ii): exponents
def dist(a, b, c, d):
    """distance of two axis-parallel segments"""
    lo1, hi1 = sorted([a.real, b.real]); lo2, hi2 = sorted([c.real, d.real]); u1, v1 = sorted([a.imag, b.imag]); u2, v2 = sorted([c.imag, d.imag]); return np.hypot(max(0, lo2 - hi1, lo1 - hi2), max(0, u2 - v1, u1 - v2))
T = Tree(7, 3, 1000); seg = [(T.coords(i, -3 * T.g[j + 1] + 0j), T.coords(i, T.l[j] + 0j)) for i, (j, q, sd) in enumerate(T.E)]; anc = []
for i, (j, q, sd) in enumerate(T.E): anc.append([i] + (anc[q] if q >= 0 else []))
wr = 9.; cnt = {}
for i in range(len(T.E)):
    for k in range(len(T.E)):
        if i == k or T.E[i][1] == k or T.E[k][1] == i or (T.E[i][1] == T.E[k][1]): continue
        if k in anc[i]: M = T.E[k][0]
        elif i in anc[k]: M = T.E[i][0]
        else: M = T.E[next(a for a in anc[i] if a in anc[k])][0] - 1
        wr = min(wr, dist(*seg[i], *seg[k]) / T.mu[M]); cnt[(i, M)] = cnt.get((i, M), 0) + 1
print("Lemma 5.2, n = 7: min dist/mu_M = %.4f (>= 1/2), max count/2^(M+2) = %.3f (<= 1)" % (wr, max(v / 2 ** (M + 2) for (i, M), v in cnt.items())))
for n in (20, 40, 80, 160):
    T = type('t', (), {})(); g = [2 ** (j / 10) for j in range(n + 2)]; f = [0, 0]; L = []
    for j in range(n + 1): L.append(f[j] + 2 ** (.3 * j)); f.append(f[j] + L[j])
    D = np.cumsum([g[j] * L[j] for j in range(n + 1)]); E1 = sum(L[j] / g[j] for j in range(1, n + 1)); S = 2. ** n * E1 + sum(2. ** (n - j) * L[j] * D[j] ** 1.5 for j in range(1, n + 1)); print("n=%3d: log_2(cost)/n = %.4f, cost/N^{7/5} = %.2f" % (n, np.log2(S) / n, S / 2 ** (1.4 * n)))
