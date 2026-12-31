# Curated by Paata Ivanisvili
# Direct checks of printed formulas: (1.4) with the printed weights, equality in (1.5) for
# the function (1.6), the formula with I_0 after Corollary 1.2, the sign in "x S(x)",
# the limit a -> 0, the two forms of (1.7), the identities in Section 1.3 (iii), (iv),
# the sup-norm bounds in Corollary 1.6, and the asymptotics of Slepian in the discrete case.
from mpmath import mp, mpf, mpc, sqrt, pi, sin, cos, coth, quad, exp, besseli, linspace, nstr, tanh, cot, tan, log, chebyt, inf
import numpy as np

mp.dps = 25


def sq(x, a):
    return mp.sqrt(mpc(x * x - a * a))


def S(x, a, b):
    r = sq(x, a)
    if abs(r) < mpf(10) ** (-20):
        return pi * b
    return (sin(pi * b * r) / r).real


print("== (1.4) as printed, F = sum of shifted 4th powers of sinc")
def F4(b, par):
    def F(x):
        t = mpc(0)
        for c, s in par:
            u = pi * b * (x - s) / 4
            t += c * (mpf(1) if u == 0 else (sin(u) / u) ** 4)
        return t
    return F
for a, b in ((mpf('0.7'), mpf(1)), (mpf('1.3'), mpf('0.8')), (mpf('0.05'), mpf(2))):
    F = F4(b, [(mpc(1, 0.3), mpf('0.2')), (mpc(-0.4, 1.1), mpf('-0.9')), (mpc(0.8, -0.2), mpf('1.4'))])
    F2 = lambda x: abs(F(x)) ** 2
    X = 60 / b
    left = quad(F2, linspace(-X, X, 161)) + quad(F2, linspace(X, 9 * X, 40)) + quad(F2, linspace(-9 * X, -X, 40))
    g = lambda t: F2(a * sin(t)) * coth(pi * b * a * cos(t)) * a * cos(t) if cos(t) > mpf(10) ** (-20) else F2(a * sin(t)) / (pi * b)
    cont = quad(g, linspace(-pi / 2, pi / 2, 9))
    s = mpf(0)
    for k in range(1, 541):
        xk = sqrt(a * a + mpf(k * k) / b ** 2)
        s += mpf(k) / sqrt(k * k + a * a * b * b) * (F2(xk) + F2(-xk)) / b
    print("   a, b =", nstr(a, 4), nstr(b, 4), " left", nstr(left, 15), " right", nstr(cont + s, 15), " rel. error", nstr(abs(left - cont - s) / left, 3))

print("== equality in (1.5) for the function (1.6); norm by Plancherel with the I_0 window")
for a, b in ((mpf('0.5'), mpf(1)), (mpf('1.2'), mpf('1.5'))):
    W = lambda xi: besseli(0, 2 * pi * a * sqrt(b * b / 4 - xi * xi))
    for x in (mpf(0), mpf('0.3'), mpf('2.7')):
        ft = quad(lambda xi: W(xi) * cos(2 * pi * x * xi), linspace(-b / 2, b / 2, 9))
        assert abs(ft - S(x, a, b) / pi) < mpf(10) ** (-15), (ft, S(x, a, b) / pi)
    norm = pi ** 2 * quad(lambda xi: W(xi) ** 2, linspace(-b / 2, b / 2, 9))
    wt = quad(lambda t: S(a * sin(t), a, b) ** 2 * coth(pi * b * a * cos(t)) * a * cos(t) if cos(t) > mpf(10) ** (-20) else S(a, a, b) ** 2 / (pi * b), linspace(-pi / 2, pi / 2, 9))
    print("   a, b =", nstr(a, 4), nstr(b, 4), " int_E coth |S|^2 =", nstr(wt, 16), "  int_R |S|^2 =", nstr(norm, 16), " (I_0 formula verified at 3 points)")

print("== sign: x S(x) - sin(pi b x), times |x|, at x = +-(large)")
a, b = mpf('0.7'), mpf(1)
for x in (mpf('50.3'), mpf('-50.3'), mpf('500.3'), mpf('-500.3')):
    print("   x =", nstr(x, 6), "  |x|*(xS - sin(pi b x)) =", nstr(abs(x) * (x * S(x, a, b) - sin(pi * b * x)), 6), "  |x|*(xS + sin(pi b x)) =", nstr(abs(x) * (x * S(x, a, b) + sin(pi * b * x)), 6))

print("== limit a -> 0 of the integral of the weight over (-a,a), b = 1.7 (must be 1/b =", nstr(1 / mpf('1.7'), 8), ")")
for a in (mpf('0.1'), mpf('0.01'), mpf('0.001')):
    b = mpf('1.7')
    print("   a =", nstr(a, 3), nstr(quad(lambda t: coth(pi * b * a * cos(t)) * a * cos(t) if cos(t) > 1e-20 else 1 / (pi * b), linspace(-pi / 2, pi / 2, 5)), 10))

print("== identities: 1/(1-tanh(x/2)) = (1+e^x)/2 ; T_N(1/sin 2x) ; 2 log cot(pi(1-d)/4) = pi d + O(d^3)")
x = mpf('1.234')
print("  ", nstr(1 / (1 - tanh(x / 2)) - (1 + exp(x)) / 2, 3), nstr(chebyt(7, 1 / sin(2 * mpf('0.3'))) - (cot(mpf('0.3')) ** 7 + tan(mpf('0.3')) ** 7) / 2, 3))
for d in (mpf('0.1'), mpf('0.01')):
    print("   d =", nstr(d, 3), " (2 log cot - pi d)/d^3 =", nstr((2 * log(cot(pi * (1 - d) / 4)) - pi * d) / d ** 3, 8))

print("== discrete case: (1-lambda_0(n,W)) * cot^{2n}(pi gamma/4) / sqrt n should tend to a constant; Slepian (58)")
mp.dps = 110
def one_minus_lam_disc(n, W):
    # smallest eigenvalue of the Toeplitz matrix of the complement of |f|<W
    T = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            k = i - j
            T[i, j] = (1 - 2 * W) if k == 0 else -sin(2 * pi * W * k) / (pi * k)
    v = mp.matrix([1] * n)
    for _ in range(12):
        v = mp.lu_solve(T, v); v /= mp.norm(v)
    return (v.T * T * v)[0]
for W in (mpf('0.1'), mpf('0.25'), mpf('0.4')):
    al = 1 - cos(2 * pi * W); gam = log(1 + 2 * sqrt(al) / (sqrt(2) - sqrt(al)))
    gamma = 1 - 2 * W
    print("   W =", nstr(W, 3), " gamma_Slepian - 2 log cot(pi*(1-2W)/4) =", nstr(gam - 2 * log(cot(pi * gamma / 4)), 3))
    for n in (5, 10, 20, 40):
        d = one_minus_lam_disc(n, W)
        sl = sqrt(pi) * mpf(2) ** (mpf(9) / 4) * al ** mpf('0.25') / sqrt(2 - al) * sqrt(n) * exp(-gam * n)
        bd = 2 / (1 + cot(pi * gamma / 4) ** (2 * n))
        print("      n =", n, " 1-lambda_0 =", nstr(d, 8), " / Slepian (58) =", nstr(d / sl, 6), " / bound (1.10) =", nstr(d / bd, 6))
mp.dps = 25

print("== Corollary 1.6: sup norms")
rng = np.random.default_rng(0)
# (ii): |F(x)| <= e^{pi b v(x)} sup_{R\E}|F| ; test with the function (1.6) and with random sums of sinc functions
def test_sup(E, b, trials=200):
    L = sum(c - a_ for a_, c in E)
    xs = np.concatenate([np.linspace(a_, c, 401)[1:-1] for a_, c in E])
    q = np.ones_like(xs)
    for a_, c in E:
        q *= (xs - c) / (xs - a_)
    s = np.sqrt(np.abs(q)); v = L * s / (1 + s * s)
    X = np.linspace(-60, 60, 48001)
    out = np.ones_like(X, bool)
    for a_, c in E:
        out &= ~((X > a_) & (X < c))
    X = X[out]
    worst = 0
    for t in range(trials):
        m = rng.integers(1, 9)
        t0 = rng.uniform(E[0][0], E[-1][1], m); c = rng.normal(size=m) + 1j * rng.normal(size=m)
        f = lambda x: (np.sinc(b * (x[:, None] - t0[None, :])) @ c)
        # make F small outside E: least squares with a prolate-type choice
        G = np.sinc(b * (t0[:, None] - t0[None, :]))
        worst = max(worst, np.max(np.abs(f(xs)) * np.exp(-np.pi * b * v)) / np.max(np.abs(f(X))))
    # nearly extremal functions: lowest eigenvector of the energy outside E in the span of many shifts
    m = 24
    t0 = np.linspace(E[0][0] - 3 / b, E[-1][1] + 3 / b, m)
    V = np.sinc(b * (X[:, None] - t0[None, :])); Gout = V.T @ V * (X[1] - X[0])
    Gall = np.sinc(b * (t0[:, None] - t0[None, :])) / b
    from scipy.linalg import eigh
    w, U = eigh(Gout, Gall + 1e-12 * np.eye(m))
    for j in range(4):
        fx = np.sinc(b * (xs[:, None] - t0[None, :])) @ U[:, j]; fX = V @ U[:, j]
        worst = max(worst, np.max(np.abs(fx) * np.exp(-np.pi * b * v)) / np.max(np.abs(fX)))
    return worst
for E, b in (([(-0.7, 0.7)], 1.0), ([(-0.7, 0.7)], 2.0), ([(-0.54, -0.04), (0.04, 0.54)], 1.0), ([(-1.0, -0.4), (-0.1, 0.2), (0.5, 1.1)], 1.6)):
    print("   E =", E, " b =", b, "  max |F| e^{-pi b v} / sup_{outside}|F| =", "%.4f" % test_sup(E, b), "(must be <= 1)")
