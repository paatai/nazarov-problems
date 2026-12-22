# Curated by Paata Ivanisvili
"""Check of the explicit proof on the sheet N181 (heat kernel at a complex point).

b = 1/(1+i kappa sin x), y(x) = x + i kappa (1-cos x), a = pi^2/kappa,
W(tau,y) = tau^{-1/2} exp((y+i a)^2/(4 tau)),  u = zeta(x) W(t_*-t, y(x)),  v(t,x) = u(t,x-pi),
q = -( b zeta' (y+i a)/tau + (b d_x)^2 zeta ) exp(g/(4 tau)),  g = (y(x)+ia)^2 - (y(x0)+ia)^2,  x0 = x - pi sgn x.
(1) W_tau = -W_yy (symbolic);
(2) Re g = pi(2|x|-pi) + 4 kappa(kappa+a) cos x <= -4 pi^2/3 on 2pi/3 <= |x| <= 5pi/6;  |1-b^2| <= 2 kappa, |b b'| <= kappa;
(3) both equations of the system, u and v differentiated in t and x by finite differences, 60 digits;
(4) the operator equation (Ae)' = -(I-P(t))e in the orthonormal basis e^{inx}/sqrt(2 pi (1+n^2)) of H^1(T), e = e^{-t}(u,v),
    with the matrix of P(t) computed from its definition, and the norm of P(t) against 3 kappa + sup|q|;
(5) sup|q| and the bounds |d_t^m q| <= C^{m+1} (m!)^2 (Taylor coefficients in t).
"""
import mpmath as mp
import numpy as np
import sympy as sp

# (1)
T_, Y_, A_ = sp.symbols("tau y a", positive=True)
Ws = T_ ** sp.Rational(-1, 2) * sp.exp((Y_ + sp.I * A_) ** 2 / (4 * T_))
print("(1) simplify(W_tau + W_yy) =", sp.simplify(sp.diff(Ws, T_) + sp.diff(Ws, Y_, 2)))

mp.mp.dps = 60
J = mp.mpc(0, 1)
pi = mp.pi


def setup(kappa):
    kappa = mp.mpf(kappa)
    a = pi ** 2 / kappa
    b = lambda x: 1 / (1 + J * kappa * mp.sin(x))
    y = lambda x: x + J * kappa * (1 - mp.cos(x))
    return kappa, a, b, y


# (2)
for ks in ("0.01", "0.1", "0.3", "0.7", "0.99"):
    kappa, a, b, y = setup(ks)
    worst_g, d_g, m1, m2 = -mp.inf, 0, 0, 0
    for i in range(201):
        x = 2 * pi / 3 + (pi / 6) * i / 200
        for s in (1, -1):
            xx = s * x
            x0 = xx - pi * s
            g = (y(xx) + J * a) ** 2 - (y(x0) + J * a) ** 2
            worst_g = max(worst_g, mp.re(g))
            d_g = max(d_g, abs(mp.re(g) - (pi * (2 * x - pi) + 4 * kappa * (kappa + a) * mp.cos(xx))))
        z = 2 * pi * i / 200
        bp = -J * kappa * mp.cos(z) * b(z) ** 2
        m1 = max(m1, abs(1 - b(z) ** 2) / (2 * kappa))
        m2 = max(m2, abs(b(z) * bp) / kappa)
    print("(2) kappa=%s: max Re g = %s (<= -4pi^2/3 = %s), formula error %s; max|1-b^2|/(2k)=%s, max|bb'|/k=%s" % (
        ks, mp.nstr(worst_g, 6), mp.nstr(-4 * pi ** 2 / 3, 6), mp.nstr(d_g, 2), mp.nstr(m1, 4), mp.nstr(m2, 4)))
    assert worst_g <= -4 * pi ** 2 / 3 and m1 <= 1 and m2 <= 1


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


kappa, a, b, y = setup("0.3")
REF = [mp.mpf(0)]


def W(tau, yy):
    return mp.exp((yy + J * a) ** 2 / (4 * tau) - REF[0]) / mp.sqrt(tau)


def u(tau, x):
    x = wrap(x)
    z = zeta(x)
    return z * W(tau, y(x)) if z != 0 else mp.mpf(0)


def v(tau, x):
    return u(tau, x - pi)


def q(tau, x):
    x = wrap(x)
    if not (2 * pi / 3 < abs(x) < 5 * pi / 6):
        return mp.mpf(0)
    z1, z2 = zeta_d(x)
    bb = b(x)
    b1 = -J * kappa * mp.cos(x) * bb ** 2
    x0 = x - pi * mp.sign(x)
    g = (y(x) + J * a) ** 2 - (y(x0) + J * a) ** 2
    return -(bb * z1 * (y(x) + J * a) / tau + bb * (bb * z2 + b1 * z1)) * mp.exp(g / (4 * tau))


def d1(f, x, h):
    c = [mp.mpf(4) / 5, -mp.mpf(1) / 5, mp.mpf(4) / 105, -mp.mpf(1) / 280]
    return sum(c[k - 1] * (f(x + k * h) - f(x - k * h)) for k in range(1, 5)) / h


def d2(f, x, h):
    c = [mp.mpf(8) / 5, -mp.mpf(1) / 5, mp.mpf(8) / 315, -mp.mpf(1) / 560]
    return (-mp.mpf(205) / 72 * f(x) + sum(c[k - 1] * (f(x + k * h) + f(x - k * h)) for k in range(1, 5))) / h ** 2


# (3)
worst = mp.mpf(0)
for tau in (mp.mpf("1.5"), mp.mpf("0.6"), mp.mpf("0.25")):
    REF[0] = mp.re((J * a) ** 2 / (4 * tau))
    for xs in ("0", "0.5", "1.9", "2.2", "2.3", "2.5", "-2.15", "-2.4", "2.9", "-0.8", "3.1"):
        x = mp.mpf(xs)
        h, ht = mp.mpf(10) ** (-6), mp.mpf(10) ** (-7)
        for name, f, bbf, cpl in (("u", u, b, q(tau, x) * v(tau, x)), ("v", v, lambda s: b(s - pi), q(tau, x - pi) * u(tau, x))):
            ft = -d1(lambda s: f(s, x), tau, ht)
            db = d1(bbf, x, h)
            pr = bbf(x) ** 2 * d2(lambda s: f(tau, s), x, h) + bbf(x) * db * d1(lambda s: f(tau, s), x, h)
            sc = abs(ft) + abs(pr) + abs(cpl)
            if sc == 0:
                continue
            r = abs(ft - pr - cpl) / sc
            worst = max(worst, r)
            if abs(cpl) > 0:
                print("(3) tau=%s x=%s %s-equation: residual %s, |coupling|/|principal| = %s" % (mp.nstr(tau, 3), xs, name, mp.nstr(r, 2), mp.nstr(abs(cpl) / abs(pr), 3)))
print("(3) worst relative residual: %s" % mp.nstr(worst, 3))

# (4) operator equation; everything normalized by the size of u at time t (REF), so double precision suffices after sampling
M = 1024
xs = [2 * pi * j / M - pi for j in range(M)]
for tau in (mp.mpf("1.5"), mp.mpf("0.6")):
    REF[0] = mp.re((J * a) ** 2 / (4 * tau))
    h = mp.mpf(10) ** (-5)
    tstar = mp.mpf(2)                               # t = tstar - tau
    def vec(tt):
        e_ = mp.exp(-(tstar - tt))
        U = np.array([complex(e_ * u(tt, x)) for x in xs])
        return U, np.roll(U, M // 2)                # v(x) = u(x-pi)
    c = [4 / 5, -1 / 5, 4 / 105, -1 / 280]
    U0, V0 = vec(tau)
    dU, dV = 0, 0
    for k in range(1, 5):
        Up, Vp = vec(tau + k * h)
        Um, Vm = vec(tau - k * h)
        dU = dU - c[k - 1] * (Up - Um) / float(h)   # d/dt = -d/dtau
        dV = dV - c[k - 1] * (Vp - Vm) / float(h)
    n = np.fft.fftfreq(M, 1 / M)
    X = np.array([float(x) for x in xs])
    kf = float(kappa)
    B1 = 1 / (1 + 1j * kf * np.sin(X)); B2 = 1 / (1 - 1j * kf * np.sin(X))
    dB1, dB2 = -1j * kf * np.cos(X) * B1 ** 2, 1j * kf * np.cos(X) * B2 ** 2
    Q = np.array([complex(q(tau, x)) for x in xs])
    Qs = np.roll(Q, M // 2)
    D = lambda F: np.fft.ifft(1j * n * np.fft.fft(F))
    # Riesz representative in H^1: <Pw,phi>_V = int( alpha phi_x' + beta phi') -> Pw = (1-d^2)^{-1}( -d alpha + beta )
    R = lambda al, be: np.fft.ifft((np.fft.fft(be) - 1j * n * np.fft.fft(al)) / (1 + n ** 2))
    P1 = R((1 - B1 ** 2) * D(U0), -B1 * dB1 * D(U0) + Q * V0)
    P2 = R((1 - B2 ** 2) * D(V0), -B2 * dB2 * D(V0) + Qs * U0)
    AeU, AeV = R(0 * U0, dU), R(0 * V0, dV)
    nrm = lambda F, G: np.sqrt(np.sum(abs(F) ** 2 + abs(D(F)) ** 2 + abs(G) ** 2 + abs(D(G)) ** 2))
    res = nrm(AeU + U0 - P1, AeV + V0 - P2) / nrm(U0, V0)
    # norm of P(t) on modes |n| <= 60
    N = 60
    idx = np.arange(-N, N + 1)
    fac = 1 / np.sqrt(1 + idx.astype(float) ** 2)
    E = np.exp(1j * np.outer(idx, X))
    def block(alpha, beta, gamma_):                 # <Pw,phi> for w=e_m, phi=e_n : int(alpha w_x phi_x' + beta w_x phi' + gamma w phi')/2pi
        def four(F):
            return np.fft.fft(F) / M
        def coef(F):
            Fh = np.array([np.mean(F * np.exp(-1j * k * X)) for k in range(-2 * N, 2 * N + 1)])
            return np.array([[Fh[(nn - mm) + 2 * N] for mm in idx] for nn in idx])
        G = coef(alpha) * np.outer(idx, idx) + coef(beta) * (1j * idx)[None, :] + coef(gamma_)
        return fac[:, None] * G * fac[None, :]
    Z = 0 * X
    PM = np.block([[block(1 - B1 ** 2, -B1 * dB1, Z), block(Z, Z, Q)], [block(Z, Z, Qs), block(1 - B2 ** 2, -B2 * dB2, Z)]])
    print("(4) tau=%s: ||(Ae)'+(I-P)e||/||e|| = %.1e ; ||P(t)|| (modes <= %d) = %.4f <= 3 kappa + sup|q| = %.4f" % (
        mp.nstr(tau, 3), res, N, np.linalg.norm(PM, 2), 3 * kf + np.max(abs(Q))))

# (5)
for ks in ("0.3", "0.05"):
    kappa, a, b, y = setup(ks)
    for tau in (mp.mpf(2), mp.mpf(1), mp.mpf("0.5"), mp.mpf("0.2")):
        s = max(abs(q(tau, 2 * pi / 3 + (pi / 6) * i / 60)) for i in range(1, 60))
        print("(5) kappa=%s tau=%s sup|q| = %s" % (ks, mp.nstr(tau, 3), mp.nstr(s, 4)))
kappa, a, b, y = setup("0.3")
for tau in (mp.mpf("0.5"), mp.mpf("0.2"), mp.mpf("0.1")):
    out = []
    for m in (1, 2, 5, 10, 15, 20):
        s = 0
        for i in range(1, 12):
            x = 2 * pi / 3 + (pi / 6) * i / 12
            R_ = tau / 4
            K = 64
            cm = sum(q(tau + R_ * mp.expjpi(mp.mpf(2) * k / K), x) * mp.expjpi(-mp.mpf(2) * k * m / K) for k in range(K)) / K / R_ ** m
            s = max(s, abs(cm) / mp.factorial(m))
        out.append("%d: %s" % (m, mp.nstr(s ** (mp.mpf(1) / m), 4)))
    print("(5) tau=%s (|d_t^m q|/(m!)^2)^{1/m}: %s" % (mp.nstr(tau, 3), "  ".join(out)))
