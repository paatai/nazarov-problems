"""Wedge values of Proposition B3 (d = 3) with adaptive quadrature (breakpoint at the zero of g)."""
import mpmath as mp

mp.mp.dps = 30


def sx(a, tau):
    a, tau = mp.mpf(a), mp.mpf(tau)
    f = lambda th: (1 + (a * mp.cos(th) - tau * mp.sin(th)) / mp.sqrt(1 + (a * mp.cos(th) - tau * mp.sin(th)) ** 2)) / 2
    th0 = mp.atan(a / tau)
    eps = [th0 - mp.mpf(10) ** -k for k in range(1, 12)] + [th0 + mp.mpf(10) ** -k for k in range(11, 0, -1)]
    pts = [mp.mpf(0)] + [p for p in eps if 0 < p < mp.pi / 2] + [mp.pi / 2]
    return 2 / mp.pi * mp.quad(f, pts)


def cx(L, a):
    L, a = mp.mpf(L), mp.mpf(a)
    return (2 * L + a) / (6 * L + 2 * a)


def cbx(L, a, tau):
    L, a, tau = mp.mpf(L), mp.mpf(a), mp.mpf(tau)
    side = 2 * mp.sqrt(1 + tau ** 2) * (2 * L + a)
    side_c = (L / 2 + a / 3) / (L + a / 2)
    front = 2 * mp.sqrt(1 + a * a) * tau
    return (side * side_c + front / 3) / (4 * L * tau + side + front)


if __name__ == "__main__":
    for e in range(1, 7):
        k = mp.mpf(10) ** e
        v1 = sx(k, 1) - cx(k * k, k)
        v2 = sx(k * k, k) - cbx(k ** 3, k * k, k)
        print("k=1e%d: s-c = %s   s-c_b = %s" % (e, mp.nstr(v1, 10), mp.nstr(v2, 10)))


def sx_closed(a, tau):
    """Closed form of the d = 3 wedge Steiner point (arc integral of Phi_3 in closed form)."""
    a, tau = mp.mpf(a), mp.mpf(tau)
    R = mp.sqrt(1 + a * a + tau * tau)
    return mp.mpf(1) / 2 + (mp.asin(a / R) - mp.asin(tau / R)) / mp.pi


if __name__ == "__main__":
    for (L, a, tau, poly) in [(100, 10, 1, 0.92371164), (1000, 100, 10, 0.93639336), (1e4, 100, 1, 0.99231589),
                              (1e6, 1e4, 100, 0.99363386)]:
        print("closed-form s_x(L=%g,a=%g,tau=%g) = %s (polytope code %.8f; quadrature %s)"
              % (L, a, tau, mp.nstr(sx_closed(a, tau), 10), poly, mp.nstr(sx(a, tau), 10)))
