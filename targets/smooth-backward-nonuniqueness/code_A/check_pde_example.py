# Curated by Paata Ivanisvili
"""Numerical check of the explicit parabolic system of constructor_A2.md, Part VI.

W(tau,y) = (1/(2 pi i)) int_{Re lambda = sigma} exp(lambda tau + i sqrt(lambda) y - lambda^theta) d lambda,
y(x) = x + i kappa (1-cos x),  b = 1/y',  u(t,x) = zeta(x) W(t_*-t, y(x)),  v(t,x) = u(t,x-pi),
u_t = (b d_x)^2 u + q v,   q = -(2 b zeta' W_y(y(x)) + ((b d_x)^2 zeta) W(y(x))) / W(y(x-+pi)).
Checks: (1) W_tau = -W_yy and W = 0 for tau<0;  (2) two-sided bound log|W| = -(1-th) r^th - sqrt(r) Im y + O(r^{1-th});
(3) u_t - (b d_x)^2 u - q v = 0 by finite differences;  (4) size of q as tau -> 0.
"""
import mpmath as mp
mp.mp.dps = 40
theta = mp.mpf(3) / 4
kappa = mp.mpf(3) / 10


def W(tau, y, deriv=0, tauderiv=0):
    """integral on the vertical line through the saddle for y=0 (tau>0) or on Re lambda=sigma (tau<=0)"""
    y = mp.mpmathify(y)
    if tau > 0:
        r = (theta / tau) ** (1 / (1 - theta))
    else:
        r = mp.mpf(50)
    N = r ** theta

    def g(s):
        m = mp.mpc(1, s)
        lam = r * m
        return mp.exp(lam * tau + mp.mpc(0, 1) * mp.sqrt(lam) * y - lam ** theta) * (mp.mpc(0, 1) * mp.sqrt(lam)) ** deriv * lam ** tauderiv
    w = 1 / mp.sqrt(N)
    pts = [0, 2 * w, 5 * w, 10 * w, 20 * w, 50 * w, 200 * w, 1000 * w, 10000 * w]
    I = mp.quad(g, pts) + mp.quad(lambda s: g(-s), pts)
    return r * I / (2 * mp.pi)


print("(1) heat equation and vanishing for tau<0")
for tau, y in [(mp.mpf("0.2"), mp.mpc("0.7", "0.3")), (mp.mpf("0.1"), mp.mpc("-1.5", "0.5"))]:
    a, bb = W(tau, y, 0, 1), W(tau, y, 2, 0)
    print("   tau=%s y=%s  |W_tau+W_yy|/|W_yy| = %s" % (tau, mp.nstr(y, 4), mp.nstr(abs(a + bb) / abs(bb), 3)))
for tau in (mp.mpf(0), mp.mpf("-0.05")):
    print("   tau=%s: |W(tau,1)| = %s" % (tau, mp.nstr(abs(W(tau, 1)), 3)))

print("(2) log|W| + (1-th) r^th + sqrt(r) Im y, divided by r^{1-th}")
for tau in (mp.mpf("0.2"), mp.mpf("0.12"), mp.mpf("0.08"), mp.mpf("0.05")):
    r = (theta / tau) ** (1 / (1 - theta))
    row = []
    for y in (0, mp.mpc(2, "0.4"), mp.mpc("-3", "0.6"), mp.mpc("0.5", "0.05")):
        val = mp.log(abs(W(tau, y))) + (1 - theta) * r ** theta + mp.sqrt(r) * mp.im(y)
        row.append(mp.nstr(val / r ** (1 - theta), 4))
    print("   tau=%s r=%s : %s" % (tau, mp.nstr(r, 5), row))


def step(x):
    if x <= 0:
        return mp.mpf(0)
    if x >= 1:
        return mp.mpf(1)
    a, b_ = mp.exp(-1 / x), mp.exp(-1 / (1 - x))
    return a / (a + b_)


def zeta(x):     # 1 on |x|<=2pi/3, 0 for |x|>=5pi/6, x in [-pi,pi]
    return step((5 * mp.pi / 6 - abs(x)) / (mp.pi / 6))


def yy(x):
    return x + mp.mpc(0, 1) * kappa * (1 - mp.cos(x))


def b(x):
    return 1 / (1 + mp.mpc(0, 1) * kappa * mp.sin(x))


def wrap(x):
    return x - 2 * mp.pi * mp.floor((x + mp.pi) / (2 * mp.pi))


def u(tau, x):
    x = wrap(x)
    z = zeta(x)
    return z * W(tau, yy(x)) if z != 0 else mp.mpf(0)


def d1(f, x, h):
    return (mp.mpf(3) / 4 * (f(x + h) - f(x - h)) - mp.mpf(3) / 20 * (f(x + 2 * h) - f(x - 2 * h)) + (f(x + 3 * h) - f(x - 3 * h)) / 60) / h


def Lop(f, x, h):
    g = lambda s: b(s) * d1(f, s, h)
    return b(x) * d1(g, x, h)


def q(tau, x):
    x = wrap(x)
    if not (2 * mp.pi / 3 < abs(x) < 5 * mp.pi / 6):
        return mp.mpf(0)
    h = mp.mpf(10) ** (-7)
    F = -(2 * b(x) * d1(zeta, x, h) * W(tau, yy(x), 1) + Lop(zeta, x, h) * W(tau, yy(x)))
    return F / W(tau, yy(wrap(x - mp.pi)))


print("(3) residual of u_t=(b d_x)^2 u + q v, relative to |(b d_x)^2 u|+|q v|")
tau = mp.mpf("0.15")
for x in (mp.mpf("0.3"), mp.mpf("2.3"), mp.mpf("-2.45"), mp.mpf("2.55")):
    h = mp.mpf(10) ** (-5)
    ut = -d1(lambda s: u(s, x), tau, h * tau)
    Lu = Lop(lambda s: u(tau, s), x, h)
    qv = q(tau, x) * u(tau, x - mp.pi)
    print("   x=%s: %s   (|q v|/|Lu|=%s)" % (x, mp.nstr(abs(ut - Lu - qv) / (abs(Lu) + abs(qv)), 3), mp.nstr(abs(qv) / abs(Lu), 3)))

print("(4) max over x of |q(tau,x)|")
for tau in (mp.mpf("0.15"), mp.mpf("0.10"), mp.mpf("0.07"), mp.mpf("0.05"), mp.mpf("0.04")):
    r = (theta / tau) ** (1 / (1 - theta))
    m = max(abs(q(tau, 2 * mp.pi / 3 + (mp.pi / 6) * mp.mpf(i) / 12)) for i in range(1, 12))
    print("   tau=%s sqrt(r)=%s max|q|=%s   log(max|q|)/sqrt(r)=%s (limit <= -kappa=%s)" % (tau, mp.nstr(mp.sqrt(r), 5), mp.nstr(m, 4), mp.nstr(mp.log(m) / mp.sqrt(r), 4), -kappa))
