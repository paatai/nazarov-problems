# Curated by Paata Ivanisvili
"""Hostile audit A, supplement: Section 7 of blind_reconstruction_A.md (Theorem 1').

Independent implementation of the pair of 7.1 (points y_I^-, z_I^-, z_I^+, y_I^+ at a + (7,9,11,13)/5 u in the gap of I).
The generations 0..J are used exactly. The mass of all later generations is placed at the centres of the intervals of
generation J+1, with the exact masses mu_1(I) = 2 2^-k/(k+1) and nu_1(I) = sum_{j>=k} 2^{j-k} 2 b_j.
(A) (7.1), (7.2) in exact arithmetic.            (B) (7.3) with the constants of the text.
(C) (7.4).                                        (D) 7.3 for cubes that meet some B_y and some B_z: g(p) <= 20(|p-s|+l),
    (7.5), g(y) <= 20 l, |s-p0| <= 22 l, the inequalities for rho, and the size of |Q|^2 P_mu(x) P_nu(x).
(E) 7.4: |K(x-x')-kappa(z-p)|, int |z-p|^-n dmu_1 <= c'_n H_k, G(z^-)-G(z^+) >= (n/5)H_k, |U| >= (n/20)H_k on a whole B_z.
"""
from fractions import Fraction as Fr
import numpy as np

rng = np.random.default_rng(11)
J = 11


def lefts(k):
    a = [Fr(0)]
    for j in range(k):
        a = [x + d * Fr(3, 4 ** (j + 1)) for x in a for d in (0, 1)]
    return sorted(a)


# ---------------------------------------------------------------- (A)
print("(A) exact arithmetic, generations 0..7")
pts = []
for k in range(0, 8):
    u = Fr(1, 4 ** (k + 1))
    for a in lefts(k):
        for c in (7, 9, 11, 13):
            pts.append((a + Fr(c, 5) * u, k))
ends = [(x, None) for k in (8,) for a in lefts(k) for x in (a, a + Fr(1, 4 ** k))]
allp = sorted(pts + ends, key=lambda t: t[0])
worst = min((allp[i + 1][0] - allp[i][0]) / max(Fr(1, 4 ** g) for g in (allp[i][1], allp[i + 1][1]) if g is not None)
            for i in range(len(allp) - 1) if not (allp[i][1] is None and allp[i + 1][1] is None))
print("  min |p-q|/max(g(p),g(q)) over neighbours =", worst, " (7.1) requires >= 1/10")
for k in range(0, 5):
    s = sum(Fr(2 ** (j - k) * 2, 2 ** j * (j + 1) * (j + 2)) for j in range(k, 2000))
    assert abs(s - Fr(2, 2 ** k * (k + 1))) < Fr(2, 2 ** k * 1900)
print("  (7.2): partial sums up to j = 2000 agree with 2 2^-k/(k+1)")


# ---------------------------------------------------------------- floating point model
def a_k(k):
    return 2.0 ** (-k) / ((k + 1) * (k + 2))


def b_k(k, n):
    return (k + 1) * 2.0 ** k * 4.0 ** (-2 * n * k)


L = {k: np.array([float(x) for x in lefts(k)]) for k in range(0, J + 2)}
Ypos, Yg, Zpos, Zg = [], [], [], []
for k in range(J + 1):
    u = 4.0 ** (-k - 1)
    Ypos += [L[k] + 1.4 * u, L[k] + 2.6 * u]
    Zpos += [L[k] + 1.8 * u, L[k] + 2.2 * u]
    Yg += [np.full(2 ** k, k)] * 2
    Zg += [np.full(2 ** k, k)] * 2
Ypos, Yg, Zpos, Zg = map(np.concatenate, (Ypos, Yg, Zpos, Zg))
Tpos = L[J + 1] + 0.5 * 4.0 ** (-J - 1)
Tmu = np.full(len(Tpos), 2 * 2.0 ** (-J - 1) / (J + 2))
Ymass = np.array([a_k(k) for k in Yg])


def numass(n):
    tail = sum(2.0 ** (j - J - 1) * 2 * b_k(j, n) for j in range(J + 1, J + 60))
    return np.array([b_k(k, n) for k in Zg]), np.full(len(Tpos), tail)


def rho(r):
    return 1 + np.maximum(0, np.log(1 / r) / np.log(4))


print("  mu_1(R) = %.12f (exact 2); nu_1(R), n=1: %.12f (exact 32/9 = %.12f)" % (Ymass.sum() + Tmu.sum(), sum(m.sum() for m in numass(1)), 32 / 9))

# ---------------------------------------------------------------- (B)
Cpts = np.concatenate([L[J + 1], L[J + 1] + 4.0 ** (-J - 1)])
oy, oz = np.argsort(Ypos), np.argsort(Zpos)
Ys, Yc = Ypos[oy], np.concatenate([[0], np.cumsum(Ymass[oy])])
Tc = np.concatenate([[0], np.cumsum(Tmu)])
print("(B) (7.3): largest mu_1([p-r,p+r]) rho(r)/r^(1/2) (text: 48) and nu_1 .../(r^(2n-1/2) rho(r)) (text: (64/9) 16^(2n-1/2))")
N = 400000
p = rng.choice(Cpts, N)
r = 4.0 ** (-rng.uniform(-3, J - 0.5, N))
edge = rng.random(N) < 0.5                      # radii that just reach a point of Y or Z
q = np.where(rng.random(N) < 0.5, rng.choice(Ypos, N), rng.choice(Zpos, N))
r = np.where(edge, np.maximum(np.abs(q - p) * (1 + 1e-12), 4.0 ** (-J + 0.5)), r)


def cnt(sorted_x, cum, lo, hi):
    return cum[np.searchsorted(sorted_x, hi, side="right")] - cum[np.searchsorted(sorted_x, lo, side="left")]


m1 = cnt(Ys, Yc, p - r, p + r) + cnt(Tpos, Tc, p - r, p + r)
print("  mu: %.3f" % (m1 * rho(r) / r ** 0.5).max())
for n in (1, 2, 3):
    zm, tz = numass(n)
    n1 = cnt(Zpos[oz], np.concatenate([[0], np.cumsum(zm[oz])]), p - r, p + r) + cnt(Tpos, np.concatenate([[0], np.cumsum(tz)]), p - r, p + r)
    print("  nu, n=%d: %.4g  (bound %.4g)" % (n, (n1 / (r ** (2 * n - 0.5) * rho(r))).max(), 64 / 9 * 16 ** (2 * n - 0.5)))

# ---------------------------------------------------------------- (C)
print("(C) (7.4): smallest value of max_{s in J} dist(s,F)/|J| found (text: 1/240 = %.5f)" % (1 / 240))
cl = np.concatenate([L[J + 1], Ypos, Zpos])
cr = np.concatenate([L[J + 1] + 4.0 ** (-J - 1), Ypos, Zpos])
o = np.argsort(cl)
cl, cr = cl[o], cr[o]
gl, gr = np.concatenate([[-np.inf], cr]), np.concatenate([cl, [np.inf]])


def hole(A, l):
    B = A + l
    i0, i1 = np.searchsorted(gr, A, side="right"), np.searchsorted(gl, B, side="left")
    P, Qr = gl[i0:i1], gr[i0:i1]
    lo, hi = np.maximum(P, A), np.minimum(Qr, B)
    mid = np.where(np.isinf(P), lo, np.where(np.isinf(Qr), hi, 0.5 * (P + Qr)))
    if np.isinf(P).any() and np.isinf(Qr).any() and len(P) == 1:
        mid = np.array([A + l / 2])
    y = np.clip(mid, lo, hi)
    d = np.minimum(y - P, Qr - y)
    j = d.argmax()
    return y[j], d[j]


best = 1.0
for it in range(40000):
    l = 4.0 ** (-rng.uniform(-3, J - 1))
    A = rng.choice(cl) - l * rng.random() if rng.random() < 0.8 else rng.uniform(-1, 2)
    best = min(best, hole(A, l)[1] / l)
print("  %.4f" % best)

# ---------------------------------------------------------------- (D)
print("(D) 7.3 for cubes Q (side l) that meet some B_y and some B_z, theta = 1/5000")
theta = 1 / 5000
allpos = np.concatenate([Ypos, Zpos])
allg = 4.0 ** (-np.concatenate([Yg, Zg]).astype(float))
isY = np.concatenate([np.ones(len(Ypos), bool), np.zeros(len(Zpos), bool)])
srt = np.argsort(allpos)
stat = {"g/(|p-s|+l)": 0, "theta g/|p-s|": 0, "g(y)/l": 0, "|s-p0|/l": 0, "rho": 0}
res = {n: [] for n in (1, 2, 3)}
Cs = np.sort(Cpts)
nus = {n: numass(n) for n in (1, 2, 3)}
for it in range(9000):
    # choose y and z: neighbours in one gap (half of the cases), or any two points at a random scale
    if it % 2 == 0:
        i = rng.integers(len(Ypos))
        y, ky = Ypos[i], Yg[i]
        u = 4.0 ** (-int(ky) - 1)
        z = y + 0.4 * u if np.isclose(np.abs(Zpos - (y + 0.4 * u)).min(), 0, atol=1e-3 * u) else y - 0.4 * u
        kz = ky
    else:
        i = rng.integers(len(srt) - 1)
        i2 = min(len(srt) - 1, i + rng.integers(1, 40))
        a, b = srt[i], srt[i2]
        if isY[a] == isY[b]:
            continue
        a, b = (a, b) if isY[a] else (b, a)
        y, z, ky, kz = allpos[a], allpos[b], np.concatenate([Yg, Zg])[a], np.concatenate([Yg, Zg])[b]
    gy, gz = 4.0 ** (-float(ky)), 4.0 ** (-float(kz))
    dmin = abs(y - z) - theta * (gy + gz) / 2          # smallest side for which Q can meet B_y and B_z
    l = dmin * (1 + 1e-9) if rng.random() < 0.3 else dmin * np.exp(rng.exponential(1.5))
    lo, hi = min(y + theta * gy / 2 * (1 if y < z else -1), z - theta * gz / 2 * (1 if y < z else -1)), max(y + theta * gy / 2 * (1 if y < z else -1), z - theta * gz / 2 * (1 if y < z else -1))
    A = lo - (l - (hi - lo)) * rng.random()
    s, d = hole(A, l)
    if l < 4.0 ** (-J + 1):
        continue
    assert d >= l / 240
    dist = np.abs(allpos - s)
    stat["g/(|p-s|+l)"] = max(stat["g/(|p-s|+l)"], (allg / (dist + l)).max())
    stat["theta g/|p-s|"] = max(stat["theta g/|p-s|"], (theta * allg / dist).max())
    stat["g(y)/l"] = max(stat["g(y)/l"], gy / l)
    stat["|s-p0|/l"] = max(stat["|s-p0|/l"], np.abs(Cs - s).min() / l)
    jj = np.arange(0, 60)
    rj = 2.0 ** jj * l / 240
    Rj = 2 * rj + 22 * l
    assert np.all((l <= Rj) & (Rj <= 5300 * rj) & (Rj <= 2.0 ** (jj + 5) * l) & (rho(Rj) <= rho(l) + 1e-12) & (rho(l) <= (jj + 4) * rho(Rj) + 1e-12))
    for n in (1, 2, 3):
        zm, tz = nus[n]
        Pm = np.sum(Ymass * np.abs(Ypos - s) ** (-2.0 * n)) + np.sum(Tmu * np.abs(Tpos - s) ** (-2.0 * n))
        Pn = np.sum(zm * np.abs(Zpos - s) ** (-2.0 * n)) + np.sum(tz * np.abs(Tpos - s) ** (-2.0 * n))
        res[n].append((l, l ** (2 * n) * Pm * Pn))
print("  largest values: g(p)/(|p-s|+l) = %.3f (text 20), theta g(p)/|p-s| = %.4f (text 1), g(y)/l = %.4f (text 20), dist(s,C)/l = %.3f (text 22)" % tuple(stat[k] for k in list(stat)[:4]))
for n in (1, 2, 3):
    R = np.array(res[n])
    bins = np.floor(-np.log(R[:, 0]) / np.log(4))
    print("  n=%d  max of l^{2n} int|s-p|^{-2n}dmu_1 int|s-p|^{-2n}dnu_1 by scale 4^-i: " % n + "  ".join("%d:%.3g" % (b, R[bins == b, 1].max()) for b in np.unique(bins)))

# ---------------------------------------------------------------- (E)
print("(E) 7.4: k, min (G(z-)-G(z+))/H_k (text n/5), max int|z-p|^-n dmu_1/H_k, max |U(x)-G(z)|/(theta H_k), min over I of max(min_B-|U|,min_B+|U|)/H_k (text n/20)")
kap = lambda t, n: np.sign(t) * np.abs(t) ** (-float(n))
for n in (1, 2, 3):
    c_n = 10 * np.sqrt(n) * (n + 2) * 2 ** (n + 1)
    x0 = 2.0 ** (0.5 - n)
    cp = 48 * np.sqrt(12) * 10 ** (n - 0.5) * (x0 / (1 - x0) ** 2 + 2 / (1 - x0))
    print("  n=%d: constants of the text c_n = %.4g, c'_n = %.4g, so theta(n) = %.2g is sufficient" % (n, c_n, cp, min(1 / 5000, 1 / (20 * np.sqrt(n)), n / (20 * c_n * cp))))
    corners = np.array(np.meshgrid(*[[-0.5, 0.5]] * n, indexing="ij")).reshape(n, -1).T
    for k in range(0, 8):
        u = 4.0 ** (-k - 1)
        Hk = 4.0 ** (n * k) * 2.0 ** (-k) / (k + 1)
        ids = np.arange(2 ** k) if k <= 5 else rng.choice(2 ** k, 32, replace=False)
        mn, mI, mU, mm = 9e9, 0, 0, 9e9
        for i in ids:
            low = []
            Gs = []
            for c in (1.8, 2.2):
                z = L[k][i] + c * u
                G = np.sum(Ymass * kap(z - Ypos, n)) + np.sum(Tmu * kap(z - Tpos, n))
                I = np.sum(Ymass * np.abs(z - Ypos) ** (-float(n))) + np.sum(Tmu * np.abs(z - Tpos) ** (-float(n)))
                Gs.append(G)
                mI = max(mI, I / Hk)
                vals = []
                gp = np.concatenate([4.0 ** (-Yg.astype(float)), np.full(len(Tpos), 4.0 ** (-J - 1))])
                P = np.concatenate([Ypos, Tpos])
                M = np.concatenate([Ymass, Tmu])
                for cc in np.vstack([corners, np.zeros((1, n))]):
                    x = theta * 4.0 ** (-k) * cc
                    x = x + np.eye(n)[n - 1] * z
                    U = 0.0
                    for rep in range(2):
                        xp = theta * gp[:, None] * (rng.random((len(P), n)) - 0.5)
                        if rep == 0:                      # extreme corners of B_p, all in the same direction
                            xp = theta * gp[:, None] * corners[rng.integers(len(corners))][None, :]
                        xp[:, n - 1] += P
                        dv = x[None, :] - xp
                        val = np.sum(M * dv[:, n - 1] * np.sum(dv ** 2, axis=1) ** (-(n + 1) / 2))
                        vals.append(val)
                        mU = max(mU, abs(val - G) / (theta * Hk))
                low.append(np.abs(vals).min())
            mn = min(mn, (Gs[0] - Gs[1]) / Hk)
            mm = min(mm, max(low) / Hk)
        print("    k=%d  %.3f  %.2f  %.2f  %.3f   (n/5 = %.2f, n/20 = %.2f)" % (k, mn, mI, mU, mm, n / 5, n / 20))
