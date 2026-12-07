"""Theorem 2.6 (general case) check: P^(alpha)_h * |z|^{alpha-m} = (|z|^2+h^2)^{(alpha-m)/2} on R^m, m = 2.

P^(alpha)_h(z) = c_alpha h^alpha (|z|^2+h^2)^{-(m+alpha)/2}, int P = 1, alpha = m - s + 1 in (1, 2].
Also prints the constants J_1/J_0 = rho_m(s) and J_{-1}/J_1 = (m-s)/(m-1) used in the Cauchy-Schwarz step.
"""
import mpmath as mp

mp.mp.dps = 20
m = 2


def check(s, h, x):
    a = m - s + 1
    c = 1 / (mp.pi * mp.beta(mp.mpf(m) / 2, a / 2))       # 1 / int (|z|^2+1)^{-(m+a)/2} dz  (m = 2: sigma_1/2 = pi)
    P = lambda r2: c * h ** a * (r2 + h * h) ** (-(m + a) / 2)

    # polar coordinates centred at x (where the kernel |z|^{a-m} is evaluated relative to the origin):
    # int P(|w|^2) |x - w|^{a-m} dw ; put w = x + rho e^{i th}, so |x - w| = rho
    def inner(rho):
        return mp.quad(lambda th: P((x + rho * mp.cos(th)) ** 2 + (rho * mp.sin(th)) ** 2), [0, mp.pi, 2 * mp.pi])
    val = mp.quad(lambda rho: inner(rho) * rho ** (a - m) * rho, [0, 0.5, 2, 10, mp.inf])
    return val, (x * x + h * h) ** ((a - m) / 2)


for s in (1.25, 1.5, 1.75):
    for (h, x) in ((1, 0), (1, 0.7), (0.5, 2.0)):
        v, w = check(mp.mpf(s), mp.mpf(h), mp.mpf(x))
        print("s=%.2f h=%.1f |x|=%.1f   P*|z|^(a-m) = %s   (|x|^2+h^2)^((a-m)/2) = %s" % (s, h, x, mp.nstr(v, 12), mp.nstr(w, 12)))
    a = m - mp.mpf(s) + 1
    J = lambda k: mp.beta((m + k) / mp.mpf(2), (a - k) / 2)
    rho = mp.gamma((m - s) / mp.mpf(2)) * mp.gamma((m + 1) / mp.mpf(2)) / (mp.gamma(m / mp.mpf(2)) * mp.gamma((m + 1 - s) / mp.mpf(2)))
    print("   J1/J0 = %s  rho_m(s) = %s   J-1/J1 = %s  (m-s)/(m-1) = %s" % (
        mp.nstr(J(1) / J(0), 12), mp.nstr(rho, 12), mp.nstr(J(-1) / J(1), 12), mp.nstr((m - s) / mp.mpf(m - 1), 12)))
