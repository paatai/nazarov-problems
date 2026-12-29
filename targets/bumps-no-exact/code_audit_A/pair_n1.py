# Curated by Paata Ivanisvili
"""Hostile audit A, N019: the explicit pair for n = 1 (Cantor measure in base 4, digits 0 and 3; atoms in the gaps).

Checks: (1) mass, distances and |h(z_I)| >= 2^k/8; (2) growth of ||H 1||^2 in L^2(nu) and of the operator norm with the
number of generations; (3) sup of P_Q(mu)P_Q(nu) over many intervals of all sizes; (4) growth conditions of Lemma 2;
(5) porosity of the union of the supports; (6) the constant in Lemma 1, that is |Q| int |a-y|^{-2} dsigma / P_Q(sigma).
"""
import numpy as np

rng = np.random.default_rng(1)


def left_ends(k):
    a = np.array([0.0])
    for j in range(k):
        a = np.sort(np.concatenate([a, a + 0.75 * 4.0 ** (-j)]))
    return a


def nodes(k):
    """centres of the intervals of C_k; the measure is symmetric on each of them, so the error is of second order"""
    return left_ends(k) + 0.5 * 4.0 ** (-k)


def h(z, level):
    t = nodes(level)
    out = np.empty(len(z))
    for i in range(0, len(z), 64):
        out[i:i + 64] = (1.0 / (z[i:i + 64, None] - t[None, :])).mean(axis=1)
    return out


print("(1),(2) generation k, min |h(z_I)|/2^k, contribution of generation k to ||H1||^2, partial sum, (K+1)/64")
zs, gen = [], []
tot = 0.0
for k in range(0, 11):
    a = left_ends(k)
    zm, zp = a + 1.5 * 4.0 ** (-k - 1), a + 2.5 * 4.0 ** (-k - 1)
    lev = min(k + 6, 15)
    hm, hp = h(zm, lev), h(zp, lev)
    pick = np.where(np.abs(hm) >= np.abs(hp), zm, zp)
    hv = np.maximum(np.abs(hm), np.abs(hp))
    assert np.all(hm - hp >= 2.0 ** k / 4 * (1 - 1e-9))
    c = np.sum(8.0 ** (-k) * hv ** 2)
    tot += c
    print("  k=%2d  %.4f  %.4f  %.4f  %.4f" % (k, (hv / 2.0 ** k).min(), c, tot, (k + 1) / 64))
    zs.append(pick)
    gen.append(np.full(len(pick), k))
Z = np.concatenate(zs)
G = np.concatenate(gen)
W = 8.0 ** (-G.astype(float))
o = np.argsort(Z)
Z, G, W = Z[o], G[o], W[o]
print("  nu(R) =", W.sum(), " (4/3 in the limit)")

print("(2) norm of the matrix of H from L^2(mu) to L^2(nu), atoms of the generations 0..K, and norm^2/(K+1)")
for K in range(1, 10):
    s = G <= K
    t = nodes(min(K + 3, 11))
    A = np.sqrt(W[s])[:, None] / (Z[s][:, None] - t[None, :]) / np.sqrt(len(t))
    nrm = np.sqrt(np.linalg.eigvalsh(A @ A.T)[-1])
    print("  K=%d  %.4f  %.4f" % (K, nrm, nrm ** 2 / (K + 1)))

T = nodes(12)
MT = np.full(len(T), 1.0 / len(T))


def P(c, l, x, m):
    out = np.empty(len(c))
    for i in range(0, len(c), 256):
        out[i:i + 256] = l[i:i + 256] * ((l[i:i + 256, None] + np.abs(x[None, :] - c[i:i + 256, None])) ** (-2.0) @ m)
    return out


print("(3) largest P_Q(mu)P_Q(nu) found, by range of the length (4^-u)")
best = 0.0
for lo, hi in [(-6, -3), (-3, 0), (0, 2), (2, 4), (4, 6), (6, 8)]:
    N = 24000
    l = 4.0 ** (-rng.uniform(lo, hi, N))
    c = np.where(rng.random(N) < 0.4, rng.uniform(-1, 2, N),
                 np.where(rng.random(N) < 0.5, rng.choice(T, N), rng.choice(Z[G <= 8], N)) + l * rng.normal(size=N))
    v = P(c, l, T, MT) * P(c, l, Z, W)
    j = np.argsort(v)[-20:]
    cc, ll, vv = c[j], l[j], v[j]
    for it in range(60):
        c2 = cc + ll * rng.normal(size=20) * 0.3 * 0.93 ** it
        l2 = np.maximum(ll * np.exp(rng.normal(size=20) * 0.3 * 0.93 ** it), 4.0 ** (-8.5))
        w2 = P(c2, l2, T, MT) * P(c2, l2, Z, W)
        b = w2 > vv
        cc, ll, vv = np.where(b, c2, cc), np.where(b, l2, ll), np.where(b, w2, vv)
    print("  u in [%d,%d]: random %.4f, after local search %.4f at c=%.6f, l=%.3e; median %.4f" % (lo, hi, v.max(), vv.max(), cc[vv.argmax()], ll[vv.argmax()], np.median(v)))
    best = max(best, vv.max())
print("  largest value", best)

print("(4) growth conditions of Lemma 2 (s = 1/2): sup mu(B)/rho^(1/2), sup nu(B)/rho^(3/2) for rho >= dist(x,C)/2")
Lk = left_ends(12)
Rk = Lk + 4.0 ** (-12)


def dist_C(x):
    i = np.searchsorted(Lk, x, side="right") - 1
    d = np.where(i >= 0, np.maximum(x - Rk[np.maximum(i, 0)], 0), np.inf)
    j = np.minimum(i + 1, len(Lk) - 1)
    return np.minimum(d, np.where(i + 1 < len(Lk), Lk[j] - x, np.inf))


N = 200000
rho = 4.0 ** (-rng.uniform(-3, 8, N))
x = np.where(rng.random(N) < 0.3, rng.uniform(-1, 2, N), np.where(rng.random(N) < 0.5, rng.choice(T, N), rng.choice(Z, N)) + rho * rng.normal(size=N))
cs = np.concatenate([[0.0], np.cumsum(W)])
nuB = cs[np.searchsorted(Z, x + rho, side="right")] - cs[np.searchsorted(Z, x - rho, side="left")]
muB = (np.searchsorted(T, x + rho, side="right") - np.searchsorted(T, x - rho, side="left")) / len(T)
ok = rho >= 0.5 * dist_C(x)
print("  %.4f  %.4f   (all balls, without the restriction on rho: %.3e)" % ((muB / rho ** 0.5).max(), (nuB / rho ** 1.5)[ok].max(), (nuB / rho ** 1.5).max()))

print("(5) porosity: min over Q of max_{a in Q} dist(a,F)/l(Q); the proof gives 1/256 = %.5f" % (1 / 256))
comp_l = np.concatenate([Lk, Z])
comp_r = np.concatenate([Rk, Z])
o = np.argsort(comp_l)
comp_l, comp_r = comp_l[o], comp_r[o]
gl = np.concatenate([[-np.inf], comp_r])   # free gaps (gl[i], gr[i])
gr = np.concatenate([comp_l, [np.inf]])


def best_point(c, l):
    a, b = c - l / 2, c + l / 2
    i0 = np.searchsorted(gr, a, side="right")
    i1 = np.searchsorted(gl, b, side="left")
    p, q = gl[i0:i1], gr[i0:i1]
    lo, hi = np.maximum(p, a), np.minimum(q, b)
    mid = np.where(np.isinf(p) & np.isinf(q), c, np.where(np.isinf(p), lo, np.where(np.isinf(q), hi, 0.5 * (p + q))))
    y = np.clip(mid, lo, hi)
    d = np.minimum(y - p, q - y)
    j = d.argmax()
    return y[j], d[j]


worst = (1.0, None)
rat_mu = rat_nu = 0.0
for it in range(30000):
    l = 4.0 ** (-rng.uniform(-2, 8))
    u = rng.random()
    c = rng.uniform(-0.5, 1.5) if u < 0.3 else (rng.choice(T) if u < 0.65 else rng.choice(Z)) + l * rng.normal() * 0.6
    a, d = best_point(c, l)
    if d / l < worst[0]:
        worst = (d / l, (c, l))
    if it % 10 == 0 and l > 4.0 ** (-7):
        pm = np.sum(MT / (l + np.abs(T - c)) ** 2)
        pn = np.sum(W / (l + np.abs(Z - c)) ** 2)
        rat_mu = max(rat_mu, np.sum(MT / (T - a) ** 2) / pm)
        rat_nu = max(rat_nu, np.sum(W / (Z - a) ** 2) / pn)
c, l = worst[1]
for it in range(20000):
    c2, l2 = c + l * rng.normal() * 0.05, max(l * np.exp(0.05 * rng.normal()), 4.0 ** (-8.5))
    a, d = best_point(c2, l2)
    if d / l2 < worst[0]:
        worst = (d / l2, (c2, l2))
        c, l = c2, l2
print("  smallest value found %.5f at c=%.6f, l=%.3e" % (worst[0], worst[1][0], worst[1][1]))
print("(6) largest |Q| int |a-y|^-2 dsigma / P_Q(sigma): sigma = mu %.1f, sigma = nu %.1f (bound in the proof: (3/kappa)^2 = %.0f)" % (rat_mu, rat_nu, (3 * 256) ** 2))
