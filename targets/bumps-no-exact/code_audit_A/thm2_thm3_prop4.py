# Curated by Paata Ivanisvili
"""Hostile audit A, N019: checks around Theorem 2, Theorem 3 and Proposition 4 (n = 1 unless stated otherwise).

(1) Theorem 2: atoms at the zeros of H(mu) in the gaps of the Cantor set: H stays bounded, the A_2 products do not decay,
    but the sparse form over the construction intervals has norm^2 ~ number of generations.
(2) Theorem 3(a): mu = Cantor measure, v = 1/M mu: products <mu>_Q<v>_Q at points of the Cantor set, and the norm of H from
    L^2(mu) to L^2(v dx) near the support.
(3) Theorem 3(a) at infinity: for EVERY finite measure, also for dx on [0,1], int_{R<|x|<2R} |H1|^2 v dx does not tend to 0.
(4) Proposition 4 and the general form: atoms with averages (a_j,b_j), a_j b_j <= 1, far apart: norm of |x-y|^{-1}.
(5) The Poisson pair (P,P) is necessary: P_Q(mu)P_Q(nu) <= C ||form over the chain 2^j Q||^2.
(6) Geometry of Theorem 3(d): Q in 3G, supp m_inf in 3G lies in G, <m_inf>_{3G} = 3^{-n}2^{kn}, M m_inf(-1,..,-1) finite.
(7) Homogeneous bump <s>_Q psi0(l(Q)), psi0(t) = (1+|log2 t|)^2: packing constant over all dyadic intervals.
"""
import numpy as np

rng = np.random.default_rng(3)


def left_ends(k):
    a = np.array([0.0])
    for j in range(k):
        a = np.sort(np.concatenate([a, a + 0.75 * 4.0 ** (-j)]))
    return a


def nodes(k):
    return left_ends(k) + 0.5 * 4.0 ** (-k)


def h(z, t):
    out = np.empty(len(z))
    for i in range(0, len(z), 64):
        out[i:i + 64] = (1.0 / (z[i:i + 64, None] - t[None, :])).mean(axis=1)
    return out


def norm(A):
    return np.sqrt(np.linalg.eigvalsh(A @ A.T if A.shape[0] <= A.shape[1] else A.T @ A)[-1])


print("(1) K, norm of H (atoms at the zeros of H mu), norm of H (atoms of the target), norm^2 of the sparse form / (K+1), A_2 product at I")
zz, zt, ww, gg, ll = [], [], [], [], []
for k in range(0, 9):
    a = left_ends(k)
    t = nodes(min(k + 5, 13))
    lo, hi = a + 1.0001 * 4.0 ** (-k - 1), a + 2.9999 * 4.0 ** (-k - 1)
    for it in range(45):
        m = 0.5 * (lo + hi)
        v = h(m, t)
        lo, hi = np.where(v > 0, m, lo), np.where(v > 0, hi, m)
    zz.append(0.5 * (lo + hi))
    zm, zp = a + 1.5 * 4.0 ** (-k - 1), a + 2.5 * 4.0 ** (-k - 1)
    zt.append(np.where(np.abs(h(zm, t)) >= np.abs(h(zp, t)), zm, zp))
    ww.append(np.full(len(a), 8.0 ** (-k)))
    gg.append(np.full(len(a), k))
zz, zt, ww, gg = map(np.concatenate, (zz, zt, ww, gg))
for K in range(1, 9):
    s = gg <= K
    t = nodes(min(K + 3, 10))
    sq = np.sqrt(ww[s])[:, None] / np.sqrt(len(t))
    n0 = norm(sq / (zz[s][:, None] - t[None, :]))
    n1 = norm(sq / (zt[s][:, None] - t[None, :]))
    S = np.zeros((s.sum(), len(t)))
    for k in range(K + 1):
        a = left_ends(k)
        i = np.searchsorted(a, zz[s], side="right") - 1
        ins = zz[s] <= a[i] + 4.0 ** (-k)
        j = np.searchsorted(a, t, side="right") - 1
        S += 4.0 ** k * (ins[:, None] & (i[:, None] == j[None, :]))
    ns = norm(sq * S)
    nuI = sum(2.0 ** j * 8.0 ** (-j) for j in range(0, K + 1))
    print("  K=%d  %.4f  %.4f  %.4f  %.3f" % (K, n0, n1, ns ** 2 / (K + 1), nuI))

print("(2) products <mu>_Q <1/M mu>_Q for Q centred at points of the Cantor set, side 4^-k (min and max over 60 random centres)")
M0 = 8
L0, R0 = left_ends(M0), left_ends(M0) + 4.0 ** (-M0)


def maxfun(x, L, R, mass):
    """sup of mass(hull)/length over intervals containing x and unions of consecutive pieces [L_i,R_i] (pieces have equal mass)"""
    N = len(L)
    I, J = np.triu_indices(N)
    m = (J - I + 1) * mass
    out = np.empty(len(x))
    for q, xx in enumerate(x):
        out[q] = (m / (np.maximum(R[J], xx) - np.minimum(L[I], xx))).max()
    return out


tt = nodes(M0)
for k in range(0, 6):
    pr = []
    for x0 in rng.choice(tt, 60):
        l = 4.0 ** (-k)
        y = x0 + l * ((np.arange(48) + rng.random(48)) / 48 - 0.5)
        v = 1 / maxfun(y, L0, R0, 1.0 / len(L0))
        pr.append(np.mean(np.abs(tt - x0) <= l / 2) / l * v.mean())
    print("  k=%d  min %.4f  max %.4f" % (k, min(pr), max(pr)))

print("    norm of H from L^2(mu) to L^2(1_[-1,2] v dx), v restricted to dist(x,C) > 4^-K / 4")
for K in range(1, 7):
    Lk, Rk = left_ends(K), left_ends(K) + 4.0 ** (-K)
    t = nodes(min(K + 2, 8))
    xs, wx = [], []
    for k in range(0, K):
        a = left_ends(k)
        g = (np.arange(24) + 0.5) / 24
        u = 0.5 * (1 - np.cos(np.pi * g))
        du = 0.5 * np.pi * np.sin(np.pi * g) / 24
        d = 0.5 * 4.0 ** (-k)
        xs.append((a[:, None] + 0.25 * 4.0 ** (-k) + d * u[None, :]).ravel())
        wx.append(np.tile(d * du, len(a)))
    xs, wx = np.concatenate(xs), np.concatenate(wx)
    v = 1 / maxfun(xs, Lk, Rk, 1.0 / len(Lk))
    A = np.sqrt(wx * v)[:, None] / (xs[:, None] - t[None, :]) / np.sqrt(len(t))
    nn = norm(A)
    print("    K=%d  norm %.4f   norm^2/K %.4f" % (K, nn, nn ** 2 / K))

print("(3) int_{R<|x|<2R} |H1|^2 / M mu dx, R = 2^j: Cantor measure and dx on [0,1]")
Lc, Rc, tc = left_ends(5), left_ends(5) + 4.0 ** (-5), nodes(8)
Lu, tu = np.arange(32) / 32, (np.arange(4096) + 0.5) / 4096
for j in range(1, 9):
    R = 2.0 ** j
    x = R * (1 + (np.arange(200) + 0.5) / 200)
    row = []
    for L, r, t in [(Lc, Rc, tc), (Lu, Lu + 1 / 32, tu)]:
        s = 0
        for sg in (1, -1):
            s += R * np.mean(h(sg * x, t) ** 2 / maxfun(sg * x, L, r, 1.0 / 32))
        row.append(s)
    print("  j=%d  %.4f  %.4f" % (j, *row))
print("  (limit 2 log 2 = %.4f for both)" % (2 * np.log(2)))

print("(4) norm of |x-y|^{-1} from L^2(mu) to L^2(nu) for J pairs of atoms (Proposition 4), and for random averages a_j b_j <= 1")
for J in (5, 10, 20):
    x = 8.0 ** np.arange(1, J + 1)
    D = np.where(np.eye(J, dtype=bool), 0.5, np.abs(x[:, None] + 0.5 - x[None, :]))
    m, nn = 2.0 ** np.arange(1, J + 1), 2.0 ** -np.arange(1, J + 1.0)
    big = 0
    for it in range(200):
        a = 10.0 ** rng.uniform(-3, 3, J)
        b = rng.random(J) / a
        y = np.cumsum(10.0 ** (8 + 0.0 * a) * np.arange(1, J + 1) ** 2)
        D2 = np.where(np.eye(J, dtype=bool), 0.5, np.abs(y[:, None] - y[None, :]))
        big = max(big, norm(np.sqrt(b)[:, None] / D2 * np.sqrt(a)[None, :]))
    print("  J=%d  %.6f   random: %.4f" % (J, norm(np.sqrt(nn)[:, None] / D * np.sqrt(m)[None, :]), big))

print("(5) largest P_Q(mu)P_Q(nu)/||chain form||^2 for random atomic pairs, Q = [-1/2,1/2)")
best = 0
for it in range(4000):
    N = rng.integers(2, 12)
    x, y = [rng.choice([-1, 1], N) * 2.0 ** rng.uniform(-3, 12, N) for _ in range(2)]
    a, b = 2.0 ** rng.uniform(-12, 24, N), 2.0 ** rng.uniform(-12, 24, N)
    S = np.zeros((N, N))
    for j in range(0, 16):
        S += 2.0 ** (-j) * ((np.abs(y) <= 2.0 ** (j - 1))[:, None] & (np.abs(x) <= 2.0 ** (j - 1))[None, :])
    pp = (a / (1 + np.abs(x)) ** 2).sum() * (b / (1 + np.abs(y)) ** 2).sum()
    best = max(best, pp / norm(np.sqrt(b)[:, None] * S * np.sqrt(a)[None, :]) ** 2)
print("  %.3f" % best)

print("(6) geometry of Theorem 3(d), exact integers, n = 1, 2")


def in_set(i):
    return i >= 0 and all(c in "03" for c in np.base_repr(i, 4))


def mass(a, b, N):
    """m_inf([a,b)) in dimension 1 with a, b multiples of 4^-N: sum over the cells of generation N"""
    return sum(in_set(i) for i in range(a, b)) * 2.0 ** (-N)


bad = 0
for it in range(3000):
    n = rng.integers(1, 3)
    k = int(rng.integers(-2, 2))
    N = k + 2
    unit = 4 ** (N - k)                                  # 4^-k in units of 4^-N
    l = int(rng.integers(unit // 4 + 1, unit + 1))
    a = [int(rng.integers(-l, 40 * unit)) for _ in range(n)]
    ms = [mass(z, z + l, N) for z in a]
    if min(ms) == 0:
        continue
    G = []
    for z in a:
        c = [i for i in range((z - 1) // unit - 1, (z + l) // unit + 2) if in_set(i) and i * unit <= z + l and (i + 1) * unit > z and mass(max(z, i * unit), min(z + l, (i + 1) * unit), N) > 0]
        G.append(c[0])
    for z, i in zip(a, G):
        if not ((i - 1) * unit <= z and z + l <= (i + 2) * unit):
            bad += 1
        if mass((i - 1) * unit, (i + 2) * unit, N) != 2.0 ** (-k):
            bad += 1
print("  violations:", bad)
best = max(mass(0, p, 0) / (p + 1) for p in range(1, 4 ** 6))
print("  M m_inf(-1) for n = 1, cubes up to length 4^6: %.4f" % best)

print("(7) sup over sigma and R of sum_{Q in R} sigma(Q)/psi0(l(Q)) / sigma(R) over all dyadic Q = sum_k 1/psi0(2^k) = %.4f" % sum(1 / (1 + abs(k)) ** 2 for k in range(-10 ** 5, 1)))
