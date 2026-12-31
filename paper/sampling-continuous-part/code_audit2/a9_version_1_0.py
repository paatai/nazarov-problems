# Curated by Paata Ivanisvili
# Tests for the new sentences in version 1.0: function of Logan, window of Saramaki, maximum principle with u_E,
# and the periodization in Section 6(c).
import numpy as np
from mpmath import mp, mpf, quad, sqrt, sin, cos, sinh, pi, log, coth, linspace, chebyu, chebyt, exp, expj

mp.dps = 25

print("1. Logan: int_{|x|>a} F(x) sgn S(x)/|x| dx = 2 log coth(pi a b/2) F(0) for F with spectrum in [-b/2,b/2];")
print("   so int_{|x|>a}|F/x| >= 2 log coth(pi a b/2) if F(0)=1, with equality for S/S(0)")
for a, b in [(mpf(1), mpf(1)), (mpf('0.4'), mpf('1.7'))]:
    S = lambda x: sin(pi * b * sqrt(x * x - a * a)) / sqrt(x * x - a * a)
    S0 = sinh(pi * a * b) / a
    x_ = lambda k: sqrt(a * a + (mpf(k) / b) ** 2)
    # even test functions with decay x^-4: F(x) = (K(x-t)+K(x+t))/2 with K = (sin(pi b x/4)/(pi b x/4))^4
    K = lambda x: mpf(1) if x == 0 else (sin(pi * b * x / 4) / (pi * b * x / 4)) ** 4
    N = 260
    for name, F in [("K", K), ("shifted", lambda x: (K(x - mpf('0.9')) + K(x + mpf('0.9'))) / 2 - K(x) / 3)]:
        tot = mpf(0)
        for k in range(N):
            # x^2 = a^2 + s^2, dx/x = s ds/x^2
            tot += (-1) ** k * quad(lambda s: F(sqrt(a * a + s * s)) * s / (a * a + s * s), [mpf(k) / b, mpf(k + 1) / b])
        print("   a=%s b=%s F=%s: %s = %s" % (mp.nstr(a, 2), mp.nstr(b, 2), name, mp.nstr(2 * tot, 12), mp.nstr(2 * log(coth(pi * a * b / 2)) * F(mpf(0)), 12)))
    # for S itself: sum over the arcs with an acceleration (terms c/k^2 + ...)
    def part(N):
        return 2 * sum(quad(lambda s: abs(sin(pi * b * s)) / (a * a + s * s), [mpf(k) / b, mpf(k + 1) / b]) for k in range(N))
    p1, p2, p4 = part(100), part(200), part(400)
    q1, q2 = 2 * p2 - p1, 2 * p4 - p2
    print("   S/S(0): int|S/x|/S(0) = %s, 2 log coth = %s" % (mp.nstr((4 * q2 - q1) / 3 / S0, 9), mp.nstr(2 * log(coth(pi * a * b / 2)), 9)))

print("2. Saramaki: 1 + 2 sum_{k<=m} T_k(g cos t + g - 1) = U_{2m}(cos(t/2)/cos(alpha/2)), g = 1/cos(alpha/2)^2")
err = mpf(0)
for m in (1, 3, 6):
    for al in (mpf('0.5'), mpf('2.1')):
        g = 1 / cos(al / 2) ** 2
        for j in range(1, 12):
            t = mpf(j) * pi / 11
            l = 1 + 2 * sum(chebyt(k, g * cos(t) + g - 1) for k in range(1, m + 1))
            r = chebyu(2 * m, cos(t / 2) / cos(al / 2))
            err = max(err, abs(l - r) / (1 + abs(r)))
print("   largest relative error:", mp.nstr(err, 3))

print("3. |F(x)| <= e^{pi b u_E(x)} sup_{R\\E}|F| for E = (-0.54,-0.04) u (0.04,0.54), spectrum in [-b/2,b/2];")
print("   and the function log|F(z)| - pi b u_E(z) for spectrum in [0,b] is not bounded in the lower half-plane")
al, be = 0.04, 0.54
tt, ww = np.polynomial.legendre.leggauss(80)
mm, hh = (al ** 2 + be ** 2) / 2, (be ** 2 - al ** 2) / 2


def J(f, p0, p1):
    s0, s1 = np.arccos(np.clip((mm - p0 ** 2) / hh, -1, 1)), np.arccos(np.clip((mm - p1 ** 2) / hh, -1, 1))
    s = (s0 + s1) / 2 + (s1 - s0) / 2 * tt
    y = np.sqrt(mm - hh * np.cos(s))
    return np.sum(ww * f(y) / (2 * y)) * (s1 - s0) / 2


c2 = J(lambda t: t * t, al, be) / J(lambda t: np.ones_like(t), al, be)
XE = np.linspace(al, be, 201)
U = np.array([J(lambda t: c2 - t * t, al, y) for y in XE])
rng = np.random.default_rng(4)
XO = np.concatenate([np.linspace(-al, al, 801), np.linspace(be, 40, 40001), -np.linspace(be, 40, 40001)])
best = 0
for trial in range(300):
    b = rng.uniform(0.5, 6)
    n = int(rng.integers(2, 10))
    ts = rng.uniform(-0.8, 0.8, n)
    cs = rng.normal(size=n) + 1j * rng.normal(size=n)
    if trial % 2:  # nearly extremal: largest quotient int_E|F|^2/int|F|^2 in the span of the shifted kernels
        ts = np.linspace(-0.7, 0.7, n)
        x = np.linspace(al, be, 400); x = np.concatenate([-x, x])
        B = b * np.sinc(b * (x[:, None] - ts[None, :]))
        G = b * np.sinc(b * (ts[:, None] - ts[None, :])) + 1e-10 * np.eye(n)
        w, V = np.linalg.eigh(np.linalg.solve(np.linalg.cholesky(G), np.linalg.solve(np.linalg.cholesky(G), (B.T @ B) * 1.25e-3).T))
        cs = np.linalg.solve(np.linalg.cholesky(G).T, V[:, -1]).astype(complex)
    F = lambda x: b * np.sinc(b * (x[:, None] - ts[None, :])) @ cs
    m = np.max(np.abs(F(XO)))
    best = max(best, np.max(np.abs(F(XE)) * np.exp(-np.pi * b * U)) / m, np.max(np.abs(F(-XE)) * np.exp(-np.pi * b * U)) / m)
print("   300 functions F, largest quotient: %.5f (must be <= 1)" % best)
for y in (1, 3, 6):
    # F(x) = e^{pi i b x} sin(pi b x)/(pi x), b = 1, at z = -iy: |F| = e^{pi y} sinh(pi y)/(pi y); u_E(-iy) = y + O(1)
    print("   spectrum [0,1], z=-%di: log|F| - pi|Im z| = %.3f" % (y, np.pi * y + np.log(np.sinh(np.pi * y) / (np.pi * y)) - np.pi * y))

print("4. periodization of Section 6(c): Sigma = (0,0.8) u (1.5,2.1), E = (-0.3,0.2) u (0.7,1.0), T = 7: number of terms and Parseval")
Sig = [(0.0, 0.8), (1.5, 2.1)]
T = 7
mx = max(sum(1 for k in range(-5, 40) for a, b in Sig if a < (k + xi) / T < b) for xi in np.linspace(0, 1, 5001)[:-1])
print("   largest number of terms %d <= T|Sigma| + N = %.1f" % (mx, T * 1.4 + 2))
Fh = lambda s: sum(np.where((s > a) & (s < b), np.sin(np.pi * (s - a) / (b - a)) * (1 + 0.5j * s), 0) for a, b in Sig)
ss = (np.arange(200000) + 0.5) / 200000 * 2.2
F = lambda x: np.array([np.sum(Fh(ss) * np.exp(2j * np.pi * ss * y)) * 2.2 / 200000 for y in x])
xs = np.array([0.13, 2.9])
xis = (np.arange(400) + 0.5) / 400
lhs = np.zeros((2, 400), complex)
for k in range(-2, 20):
    fr = (k + xis) / T
    lhs += Fh(fr)[None, :] * np.exp(2j * np.pi * fr[None, :] * xs[:, None]) / T
js = np.arange(-60, 61)
rhs = np.array([np.sum(np.abs(F(y + js * T)) ** 2) for y in xs])
print("   int over xi of |sum_j F(x+jT)e^{-2 pi i j xi}|^2 and sum_j |F(x+jT)|^2:", np.round(np.mean(np.abs(lhs) ** 2, axis=1), 6), np.round(rhs, 6))
