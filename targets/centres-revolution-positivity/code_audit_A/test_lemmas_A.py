# Curated by Paata Ivanisvili
# Hostile audit A: tests of the intermediate statements in the proofs of Theorems 1-3 (N121). Light double-precision tests with exact piecewise formulas.
import numpy as np, sys
from scipy.spatial import ConvexHull
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
A = np.arctan


def conc(nmax=6, scale=None):
    """random concave piecewise linear f >= 0 on [0,1]: nodes y, values f"""
    n = rng.integers(1, nmax); y = np.concatenate([[0], np.sort(rng.random(n - 1)), [1]]) if n > 1 else np.array([0., 1.])
    sc = 10 ** rng.uniform(-2.5, 1.5) if scale is None else scale
    sl = np.sort(rng.normal(size=n) * sc + rng.normal() * sc)[::-1]; f = np.concatenate([[0], np.cumsum(sl * np.diff(y))]); f -= min(f[0], f[-1])
    if rng.random() < .4: f += rng.random() * sc
    return y, f, sl


def N3(y, f):                   # N(f) = 2 int (3y-1) f, exact (Simpson is exact for cubic polynomials on every piece)
    h = np.diff(y); g = lambda t, v: 2 * (3 * t - 1) * v
    return (h / 6 * (g(y[:-1], f[:-1]) + 4 * g((y[1:] + y[:-1]) / 2, (f[1:] + f[:-1]) / 2) + g(y[1:], f[1:]))).sum()


print("Theorem 1, d = 2: (i) 3c-1 >= (2/L) int_0^T y l' dy and (ii) A L <= 3 I int Y^2")
w1 = w2 = 9.; I = 0.0760315835369
for _ in range(20000):
    y, f, sl = conc(); L = f.max(); h = np.diff(y); ar = (h * (f[1:] + f[:-1]) / 2).sum()
    if ar <= 0: continue
    lhs = N3(y, f) / 2 / ar; pos = sl > 0; Ty = (pos * sl * (y[1:] ** 2 - y[:-1] ** 2) / 2).sum() * 2 / L; w1 = min(w1, lhs - Ty)
    AA = (pos * h * (A(sl / 2) / np.pi - (np.sqrt(1 + sl ** 2 / 4) - 1) / 6)).sum() - f[0] / 12; w2 = min(w2, 3 * I * Ty * L - AA * L)
print("  min of the differences:", w1, w2)


def sections(P, ys):
    """areas and polygons of sections x_3 = y of conv(P) in R^3"""
    E = [(i, j) for i in range(len(P)) for j in range(i)]; out = []
    for y in ys:
        pts = []
        for i, j in E:
            a, b = P[i], P[j]
            if (a[2] - y) * (b[2] - y) <= 0 and a[2] != b[2]: s = (y - a[2]) / (b[2] - a[2]); pts.append(((1 - s) * a + s * b)[:2])
        out.append(np.array(pts))
    return out


def area(Q):
    try: return ConvexHull(Q).volume
    except Exception: return 0.


print("Theorem 1, d = 3: claim Gamma_omega < c_u - 1/4 for every omega, and (iii), random polytopes")
kk = np.pi / 8; Mf = lambda z: z / 4 * (1 / np.sqrt(1 + z * z / 4) - np.pi / 4 - A(z / 2) / 2)
wc = 9.; w3 = 9.; ratio = 0
for _ in range(400):
    n = rng.integers(4, 9); P = rng.normal(size=(n, 3)); P[:, :2] *= 10 ** rng.uniform(-2, .3, 2)
    if rng.random() < .5: P[:3, 2] = P[:, 2].min() - .5; P[3:, :2] *= 10 ** rng.uniform(-2, 0)          # cone-like bodies with a large base
    P[:, 2] -= P[:, 2].min(); P[:, 2] /= P[:, 2].max(); ys = (np.arange(200) + .5) / 200; ys = np.concatenate([[1e-9], ys]); S = sections(P, ys)
    v = np.array([area(q) for q in S]); cu = (v[1:] * ys[1:]).sum() / v[1:].sum()
    for om in rng.uniform(0, np.pi, 4):
        d = np.array([np.cos(om), np.sin(om)]); W = np.array([np.ptp(q @ d) if len(q) else 0 for q in S]); k = W.argmax()
        G = (Mf(np.diff(W[:k + 1]) / np.diff(ys[:k + 1])) * np.diff(ys[:k + 1])).sum() - kk * W[0]; wc = min(wc, cu - .25 - G); ratio = max(ratio, G / max(cu - .25, 1e-9))
        for __ in range(6):
            i, j = np.sort(rng.integers(0, k + 1, 2))
            if i < j and W[i] > 0 and W[j] / W[i] > 2: w3 = min(w3, 2 * W[i] / W[j] * v[j] / (1 - ys[j]) ** 2 / (v[i] / (1 - ys[i]) ** 2) if v[i] > 1e-12 else 9)
print("  min of (c_u - 1/4 - Gamma):", wc, "; largest Gamma/(c_u-1/4):", ratio, "; min of (n/R1)(v(T')/(1-T')^2)/(v(h)/(1-h)^2) (must be >= 1):", w3)

print("Theorem 2: J(P) >= J(P0) for antipodal pairs and triples with 0 in the convex hull")
C, a0 = 0.194512095399, 0.293771429544; th = np.linspace(-np.pi - a0 / 2, a0 / 2, 4001); wt = np.full(4001, th[1] - th[0]); wt[[0, -1]] /= 2
J = lambda ph: (np.max(np.cos(th[:, None] - np.asarray(ph)), axis=1) * np.abs(np.sin(th) - C) * wt).sum()
J0 = J([0, np.pi]); mn = 9; cnt = 0
while cnt < 4000:
    p = rng.uniform(0, 2 * np.pi, 3) if rng.random() < .5 else np.array([rng.normal() * .1, np.pi + rng.normal() * .1, rng.uniform(0, 2 * np.pi)])
    s = np.sort(p % (2 * np.pi)); g = np.diff(np.append(s, s[0] + 2 * np.pi))
    if g.max() > np.pi: continue
    cnt += 1; mn = min(mn, J(p) - J0)
print("  J(P0) =", J0, " min J - J0 over triples:", mn, "; pairs:", min(J([f, f + np.pi]) - J0 for f in np.linspace(.01, np.pi - .01, 300)))

print("Theorem 3: (1) F_R <= A(M_R) and (2) F_L - g M_L <= chi(m)")
h = lambda V, s: s * A(V / np.maximum(s, 1e-300)); m1 = m2 = 9.
tt = np.linspace(1e-6, 1 - 1e-6, 400)[:, None]; VV = np.concatenate([np.logspace(-4, 2.5, 400)])[None, :]
for _ in range(1500):
    y, f, sl = conc(); m = rng.random() * 10 ** rng.uniform(-3, .45); dy = np.diff(y); M = m + N3(y, f); m1 = min(m1, A(M) - (dy * A(m + sl)).sum())
    if _ % 5 == 0:
        g = rng.uniform(.3558, 4 / 3); c = np.sqrt(max(1 / g - 1, 0)); chi = max(A(c) - g * c, (h(VV, tt) - h(VV + m, 1 - tt) - g * (tt ** 2 * VV - (1 - tt ** 2) * m)).max())
        m2 = min(m2, chi - ((dy * A(-m + sl)).sum() - g * (-m + N3(y, f))))
print("  min of the differences:", m1, m2, "(the second one: up to the grid for chi)")

print("Corner of the last step (m <= 1/64, V <= 3/32): max of S/((pi/3)(sqrt(1+m^2)-1)) and of S for m = 0")
m = 10 ** rng.uniform(-7, np.log10(1 / 64), 400000); V = 10 ** rng.uniform(-8, np.log10(3 / 32), 400000); t = np.where(rng.random(400000) < .5, rng.random(400000), 10 ** rng.uniform(-8, 0, 400000)); t = np.minimum(t, 1 - 1e-9)
z = lambda V, s: s * A(V / s) - V                                                     # h(V,s) - V without cancellation problems at this accuracy
S = z(V, t) - z(V + m, 1 - t) + (A(m) - m) - t * t * (V + m); r = np.pi / 3 * (m * m / (np.sqrt(1 + m * m) + 1)); print("  max S/rhs:", (S / r).max())
S0 = z(V, t) - z(V, 1 - t) - t * t * V; print("  max S/V for m = 0:", (S0 / V).max())
