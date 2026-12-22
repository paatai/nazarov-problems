# Curated by Paata Ivanisvili
"""Check of the explicit proof on the sheet N181 (one scalar parabolic equation on the circle, heat kernel at a complex point).

b(x) = 1/(1+i kappa sin x),  y(x) = x + i kappa (1-cos x) (|x| <= pi),  a = pi^2/kappa,
W(tau,y) = tau^{-1/2} exp((y+i a)^2/(4 tau)),   w(t,x) = W(t_*-t, y(x)),   U = zeta w,   U#(t,x) = conj(U(t,x-pi)),   u = U + U#,
F = U_t - (b d_x)^2 U = -((b d_x)^2 zeta) w - 2 b zeta' W_y(tau,y(x)),   F#(t,x) = conj(F(t,x-pi)),
c = F/u on S = {2pi/3 <= |x| <= 5pi/6},  c = F#/u on S+pi = {pi/6 <= |x| <= pi/3},  c = 0 elsewhere.
Claim: u_t = (b d_x)^2 u + c u for t < t_*, everything is flat at t_*, u(t,0) != 0 for t < t_*.
(1) W_tau = -W_yy (symbolic);
(2) Re g = pi(2|x|-pi) + 4 kappa(kappa+a) cos x <= -4 pi^2/3 on S, g = (y(x)+ia)^2 - conj((y(x0)+ia)^2), x0 = x - pi sgn x;
    |1-b^2| <= 2 kappa, |b b'| <= kappa;
(3) the equation, u differentiated in t and x by finite differences only, 60 digits;
(4) the operator equation (Ae)' = -(I-P(t))e in H^1(T), e = e^{-t}u, P(t) from its definition; norm of P(t) against 3 kappa + sup|c|;
(5) sup|c| -> 0, and (|d_t^m c|/(m!)^2)^{1/m} (Cauchy integrals over small circles in tau).
"""
import mpmath as mp
import numpy as np
import sympy as sp

T_, Y_, A_ = sp.symbols("tau y a", positive=True)
Ws = T_ ** sp.Rational(-1, 2) * sp.exp((Y_ + sp.I * A_) ** 2 / (4 * T_))
print("(1) simplify(W_tau + W_yy) =", sp.simplify(sp.diff(Ws, T_) + sp.diff(Ws, Y_, 2)))

mp.mp.dps = 60
J = mp.mpc(0, 1)
pi = mp.pi


class Ex:
    def __init__(self, kappa):
        self.k = mp.mpf(kappa)
        self.a = pi ** 2 / self.k
        self.ref = mp.mpf(0)                        # W is divided by exp(ref); irrelevant for the linear equation

    def b(self, x):
        return 1 / (1 + J * self.k * mp.sin(x))

    def db(self, x):
        return -J * self.k * mp.cos(x) * self.b(x) ** 2

    def y(self, x):
        return x + J * self.k * (1 - mp.cos(x))

    def W(self, tau, yy):
        return mp.exp((yy + J * self.a) ** 2 / (4 * tau) - self.ref) / mp.sqrt(tau)

    def U(self, tau, x):
        x = wrap(x)
        z = zeta(x)
        return z * self.W(tau, self.y(x)) if z != 0 else mp.mpc(0)

    def u(self, tau, x):
        return self.U(tau, x) + mp.conj(self.U(tau, x - pi))

    def F(self, tau, x):
        x = wrap(x)
        z1, z2 = zeta_d(x)
        if z1 == 0 and z2 == 0:
            return mp.mpc(0)
        bb = self.b(x)
        w = self.W(tau, self.y(x))
        return -(bb * (bb * z2 + self.db(x) * z1)) * w - 2 * bb * z1 * (self.y(x) + J * self.a) / (2 * tau) * w

    def c(self, tau, x):
        f = self.F(tau, x) + mp.conj(self.F(tau, x - pi))
        return f / self.u(tau, x) if f != 0 else mp.mpc(0)

    def c_formula(self, tau, x):
        """closed form on S, holomorphic in tau"""
        z1, z2 = zeta_d(x)
        bb = self.b(x)
        x0 = x - pi * mp.sign(x)
        g = (self.y(x) + J * self.a) ** 2 - mp.conj((self.y(x0) + J * self.a) ** 2)
        E = mp.exp(g / (4 * tau))
        return -(bb * (bb * z2 + self.db(x) * z1) + bb * z1 * (self.y(x) + J * self.a) / tau) * E / (1 + zeta(x) * E)


def g0(x):
    return mp.exp(-1 / x) if x > 0 else mp.mpf(0)


def zeta(x):
    s = (5 * pi / 6 - abs(x)) / (pi / 6)
    if s <= 0:
        return mp.mpf(0)
    if s >= 1:
        return mp.mpf(1)
    return g0(s) / (g0(s) + g0(1 - s))


def zeta_d(x):
    """zeta', zeta'' exactly"""
    s = (5 * pi / 6 - abs(x)) / (pi / 6)
    if s <= 0 or s >= 1:
        return mp.mpf(0), mp.mpf(0)
    A, B = g0(s), g0(1 - s)
    A1, B1 = A / s ** 2, -B / (1 - s) ** 2
    A2, B2 = A * (1 / s ** 4 - 2 / s ** 3), B * (1 / (1 - s) ** 4 - 2 / (1 - s) ** 3)
    D, D1, D2 = A + B, A1 + B1, A2 + B2
    f1 = (A1 * D - A * D1) / D ** 2
    f2 = (A2 * D - A * D2) / D ** 2 - 2 * D1 * (A1 * D - A * D1) / D ** 3
    ds = -mp.sign(x) / (pi / 6)
    return f1 * ds, f2 * ds ** 2


def wrap(x):
    return x - 2 * pi * mp.floor((x + pi) / (2 * pi))


def d1(f, x, h):
    c = [mp.mpf(4) / 5, -mp.mpf(1) / 5, mp.mpf(4) / 105, -mp.mpf(1) / 280]
    return sum(c[k - 1] * (f(x + k * h) - f(x - k * h)) for k in range(1, 5)) / h


def d2(f, x, h):
    c = [mp.mpf(8) / 5, -mp.mpf(1) / 5, mp.mpf(8) / 315, -mp.mpf(1) / 560]
    return (-mp.mpf(205) / 72 * f(x) + sum(c[k - 1] * (f(x + k * h) + f(x - k * h)) for k in range(1, 5))) / h ** 2


for ks in ("0.01", "0.1", "0.3", "0.7", "0.99"):
    X = Ex(ks)
    mg, dg, m1, m2 = -mp.inf, 0, 0, 0
    for i in range(201):
        x = 2 * pi / 3 + (pi / 6) * i / 200
        for s in (1, -1):
            xx, x0 = s * x, s * x - s * pi
            g = (X.y(xx) + J * X.a) ** 2 - mp.conj((X.y(x0) + J * X.a) ** 2)
            mg = max(mg, mp.re(g))
            dg = max(dg, abs(mp.re(g) - (pi * (2 * x - pi) + 4 * X.k * (X.k + X.a) * mp.cos(xx))))
        z = 2 * pi * i / 200
        m1 = max(m1, abs(1 - X.b(z) ** 2) / (2 * X.k))
        m2 = max(m2, abs(X.b(z) * X.db(z)) / X.k)
    print("(2) kappa=%s: max Re g on S = %s (<= -4 pi^2/3 = %s), formula error %s; max|1-b^2|/(2 kappa)=%s, max|b b'|/kappa=%s" % (
        ks, mp.nstr(mg, 6), mp.nstr(-4 * pi ** 2 / 3, 6), mp.nstr(dg, 2), mp.nstr(m1, 4), mp.nstr(m2, 4)))
    assert mg <= -4 * pi ** 2 / 3 and m1 <= 1 and m2 <= 1

worst = mp.mpf(0)
for ks in ("0.3", "0.8"):
    X = Ex(ks)
    for tau in (mp.mpf("1.5"), mp.mpf("0.6"), mp.mpf("0.25")):
        X.ref = mp.re((J * X.a) ** 2 / (4 * tau))
        for xs in ("0", "0.3", "0.7", "0.95", "-0.6", "-0.8", "1.5", "2.2", "2.3", "2.5", "-2.15", "-2.4", "2.9", "3.1", "-3.0", "-1.7"):
            x = mp.mpf(xs)
            h, ht = mp.mpf(10) ** (-6), mp.mpf(10) ** (-7)
            ut = -d1(lambda s: X.u(s, x), tau, ht)
            pr = X.b(x) ** 2 * d2(lambda s: X.u(tau, s), x, h) + X.b(x) * X.db(x) * d1(lambda s: X.u(tau, s), x, h)
            cp = X.c(tau, x) * X.u(tau, x)
            r = abs(ut - pr - cp) / (abs(ut) + abs(pr) + abs(cp))
            worst = max(worst, r)
            if abs(cp) > 0 and ks == "0.3":
                fo = abs(X.c(tau, x) - X.c_formula(tau, x)) / abs(X.c(tau, x)) if abs(x) > pi / 2 else None
                print("(3) kappa=%s tau=%s x=%s: residual %s, |c u|/|(b d)^2 u| = %s%s" % (ks, mp.nstr(tau, 3), xs, mp.nstr(r, 2), mp.nstr(abs(cp) / abs(pr), 3), "" if fo is None else ", closed form of c: rel. error " + mp.nstr(fo, 2)))
print("(3) worst relative residual over both kappa, all points: %s" % mp.nstr(worst, 3))

X = Ex("0.3")
M = 1024
xs = [2 * pi * j / M - pi for j in range(M)]
for tau in (mp.mpf("1.5"), mp.mpf("0.6")):
    X.ref = mp.re((J * X.a) ** 2 / (4 * tau))
    h, tstar = mp.mpf(10) ** (-5), mp.mpf(2)
    vec = lambda tt: np.array([complex(mp.exp(-(tstar - tt)) * X.u(tt, x)) for x in xs])
    cc = [4 / 5, -1 / 5, 4 / 105, -1 / 280]
    e0 = vec(tau)
    de = 0
    for k in range(1, 5):
        de = de - cc[k - 1] * (vec(tau + k * h) - vec(tau - k * h)) / float(h)
    n = np.fft.fftfreq(M, 1 / M)
    Xg = np.array([float(x) for x in xs])
    kf = float(X.k)
    B = 1 / (1 + 1j * kf * np.sin(Xg))
    dB = -1j * kf * np.cos(Xg) * B ** 2
    C = np.array([complex(X.c(tau, x)) for x in xs])
    D = lambda f: np.fft.ifft(1j * n * np.fft.fft(f))
    # <Pw,phi> = int( al * conj(phi)_x + be * conj(phi) )  =>  Pw = (1-d^2)^{-1}( be - al' )
    R = lambda al, be: np.fft.ifft((np.fft.fft(be) - 1j * n * np.fft.fft(al)) / (1 + n ** 2))
    Pe = R((1 - B ** 2) * D(e0), -B * dB * D(e0) + C * e0)
    nrm = lambda f: np.sqrt(np.sum(abs(f) ** 2 + abs(D(f)) ** 2))
    res = nrm(R(0 * e0, de) + e0 - Pe) / nrm(e0)
    N = 80
    idx = np.arange(-N, N + 1)
    fac = 1 / np.sqrt(1 + idx.astype(float) ** 2)

    def coef(f):
        fh = np.array([np.mean(f * np.exp(-1j * k * Xg)) for k in range(-2 * N, 2 * N + 1)])
        return np.array([[fh[(nn - mm) + 2 * N] for mm in idx] for nn in idx])
    G = coef(1 - B ** 2) * np.outer(idx, idx) + coef(-B * dB) * (1j * idx)[None, :] + coef(C)
    PM = fac[:, None] * G * fac[None, :]
    print("(4) tau=%s: ||(Ae)'+(I-P)e||/||e|| = %.1e ; ||P(t)|| (modes <= %d) = %.4f <= 3 kappa + sup|c| = %.4f" % (
        mp.nstr(tau, 3), res, N, np.linalg.norm(PM, 2), 3 * kf + np.max(abs(C))))

pts = [2 * pi / 3 + (pi / 6) * i / 40 for i in range(1, 40)]
for ks in ("0.3", "0.05"):
    X = Ex(ks)
    print("(5) kappa=%s sup|c|: %s" % (ks, "  ".join("tau=%s: %s" % (mp.nstr(t, 2), mp.nstr(max(abs(X.c_formula(t, x)) for x in pts), 3)) for t in (mp.mpf(1), mp.mpf("0.5"), mp.mpf("0.25"), mp.mpf("0.1")))))
X = Ex("0.3")
for tau in (mp.mpf("0.5"), mp.mpf("0.25"), mp.mpf("0.1")):
    out = []
    K, Rr = 48, tau / 50
    vals = {x: [X.c_formula(tau + Rr * mp.expjpi(mp.mpf(2) * k / K), x) for k in range(K)] for x in pts[::4]}
    for m in (1, 2, 4, 8, 12, 16, 20):
        s = max(abs(sum(vs[k] * mp.expjpi(-mp.mpf(2) * k * m / K) for k in range(K))) / K / Rr ** m / mp.factorial(m) for vs in vals.values())
        out.append("%d: %s" % (m, mp.nstr(s ** (mp.mpf(1) / m), 3)))
    print("(5) tau=%s (|d_t^m c|/(m!)^2)^{1/m}: %s" % (mp.nstr(tau, 3), "  ".join(out)))
