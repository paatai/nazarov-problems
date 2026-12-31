# Curated by Paata Ivanisvili
# Tests on the circle: the exact formula (4.5) with random poles and random
# unions of arcs, the number N(n-1) of points, and the formula (1.11).
# The functions m_j are computed from their definition (4.2), but omega(z,E)
# is computed independently, by integrating the Poisson kernel.
from mpmath import (mp, mpf, mpc, pi, exp, sqrt, sin, cos, tan, cot, quad, arg,
                    acosh, coth, linspace, nstr, chebyu)
import random

mp.dps = 25


def poisson(z, th):
    return (1 - abs(z) ** 2) / abs(exp(1j * th) - z) ** 2 / (2 * pi)


class Conf:
    def __init__(self, arcs, zs):
        self.arcs = [(mpf(a), mpf(b)) for a, b in arcs]
        self.zs = zs
        self.E = sum(b - a for a, b in self.arcs) / (2 * pi)
        self.om = [sum(quad(lambda t: poisson(z, t), linspace(a, b, 7)) for a, b in self.arcs) for z in zs]
        self.absq = [abs(self.q(z)) for z in zs]
        # check of (4.1) at the points z_j
        self.argerr = max(abs(arg(self.q(z)) - pi * o) for z, o in zip(zs, self.om))
        self.s = [sin(pi * o / 2) for o in self.om]

    def q(self, w):
        r = exp(-1j * pi * self.E)
        for a, b in self.arcs:
            r *= (w - exp(1j * b)) / (w - exp(1j * a))
        return r

    def qreal(self, th):
        # q on the circle is real
        r = mpf(1)
        for a, b in self.arcs:
            r *= sin((th - b) / 2) / sin((th - a) / 2)
        return r

    def M_on_E(self, th):
        q = abs(self.qreal(th))
        r = mpf(1)
        for aq, s in zip(self.absq, self.s):
            y = sqrt(q / aq)
            eta = (y + 1 / y) / 2
            r *= (eta - s) / (eta + s)
        return r

    def phase(self, th):
        # outside E: zeta = x > 0, eta = (x-1/x)/(2i) = -i (x-1/x)/2 = -i t,
        # m = (-it - s)/(-it + s); returns the continuous phase sum_j arg m_j,
        # each increasing from 0 to 2 pi on a component of the complement
        q = self.qreal(th)
        tot = mpf(0)
        for aq, s in zip(self.absq, self.s):
            x = sqrt(q / aq)
            t = (x - 1 / x) / 2
            # m = (s+it)/(it-s)... write m = -(s+it)/(s-it) = -exp(2 i atan(t/s))
            from mpmath import atan
            tot += pi + 2 * atan(t / s)
        return tot


def random_R(zs, rnd):
    n = len(zs)
    c = [mpc(rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(n)]

    def R(w):
        p = mpc(0)
        for ck in reversed(c):
            p = p * w + ck
        for z in zs:
            p /= (1 - z.conjugate() * w)
        return p
    return R


def test45(arcs, zs, seed):
    rnd = random.Random(seed)
    C = Conf(arcs, zs)
    R = random_R(C.zs, rnd)
    R2 = lambda th: abs(R(exp(1j * th))) ** 2 / (2 * pi)
    n = len(zs)
    left = quad(R2, linspace(-pi, pi, 41))
    cont = mpf(0)
    for a, b in C.arcs:
        mid, h = (a + b) / 2, (b - a) / 2
        def g(t):
            th = mid + h * sin(t)
            if th <= a or th >= b:
                return mpf(0)
            M = C.M_on_E(th)
            if M == 1:
                return mpf(0)
            return R2(th) * (1 + M) / (1 - M) * h * cos(t)
        cont += quad(g, linspace(-pi / 2, pi / 2, 13))
    pts = 0
    disc = mpf(0)
    N = len(C.arcs)
    counts = []
    for j in range(N):
        t0 = C.arcs[j][1]
        t1 = C.arcs[(j + 1) % N][0] + (2 * pi if j == N - 1 else 0)
        # total increase of the phase on the component, checked numerically
        e = (t1 - t0) * mpf(10) ** (-18)
        inc = C.phase(t1 - e) - C.phase(t0 + e)
        cnt = 0
        for k in range(1, n + 1):
            f = lambda th: C.phase(th) - 2 * pi * k
            if f(t1 - e) <= 0:
                continue
            lo, hi = t0 + e, t1 - e
            for _ in range(90):
                m_ = (lo + hi) / 2
                if f(m_) > 0:
                    hi = m_
                else:
                    lo = m_
            th = (lo + hi) / 2
            if th - t0 < 1e-9 or t1 - th < 1e-9:
                continue
            dM = mp.diff(C.phase, th)
            disc += R2(th) * 2 * pi / dM
            cnt += 1
        counts.append((cnt, nstr(inc / (2 * pi), 8)))
        pts += cnt
    # kappa of (4.4) and the inequality (1.9)
    kappa = mpf(1)
    for o in C.om:
        kappa *= tan(pi * (1 - o) / 4) ** 2
    Mmin = min(C.M_on_E(a + (b - a) * mpf(i) / 400) for a, b in C.arcs for i in range(1, 400))
    print("N =", N, " n =", n, " |E| =", nstr(C.E, 6), " error of (4.1):", nstr(C.argerr, 3))
    print("   points per component / increase of arg M in units of 2 pi:", counts, " total", pts, " N(n-1) =", N * (n - 1))
    print("   left", nstr(left, 16), " right", nstr(cont + disc, 16), " rel. error", nstr(abs(left - cont - disc) / left, 4),
          " min M/kappa on a grid", nstr(Mmin / kappa, 8), flush=True)
    return abs(left - cont - disc) / left


def test111(n, alpha, seed):
    rnd = random.Random(seed)
    alpha = mpf(alpha)
    c = [mpc(rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(n)]
    P2 = lambda th: abs(sum(ck * exp(1j * k * th) for k, ck in enumerate(c))) ** 2
    left = sum(abs(ck) ** 2 for ck in c)

    def g(t):
        th = alpha * sin(t)
        y = acosh(cos(th / 2) / cos(alpha / 2))
        if not (abs(th) < alpha) or y == 0 or mp.im(y) != 0:
            return mpf(0)
        return coth(n * y) * P2(th) * alpha * cos(t) / (2 * pi)
    cont = quad(g, linspace(-pi / 2, pi / 2, 13))
    disc = mpf(0)
    for k in range(1, n):
        thk = 2 * mp.acos(cos(alpha / 2) * cos(pi * k / n))
        assert alpha < thk < 2 * pi - alpha
        disc += cos(alpha / 2) * sin(pi * k / n) / sin(thk / 2) * P2(thk) / n
    err = abs(left - cont - disc) / left
    # extremal polynomial: sum must vanish and the weighted integral = whole norm
    U2 = lambda th: chebyu(n - 1, cos(th / 2) / cos(alpha / 2)) ** 2
    lU = quad(U2, linspace(0, 2 * pi, 2 * n + 9)) / (2 * pi)
    def gU(t):
        th = alpha * sin(t)
        y = acosh(cos(th / 2) / cos(alpha / 2))
        if not (abs(th) < alpha) or y == 0 or mp.im(y) != 0:
            return mpf(0)
        return coth(n * y) * U2(th) * alpha * cos(t) / (2 * pi)
    cU = quad(gU, linspace(-pi / 2, pi / 2, 13))
    print("(1.11) n =", n, " alpha =", nstr(alpha, 6), " rel. error", nstr(err, 4), "   equality for U_{n-1}: ratio", nstr(cU / lU, 16), flush=True)


if __name__ == "__main__":
    rnd = random.Random(5)
    for n, al in [(1, 0.7), (2, 0.4), (3, 1.0), (5, 2.0), (8, 0.3), (8, 2.9), (13, 1.3)]:
        test111(n, al, 17 + n)

    def rp(rmax):
        r = rmax * rnd.random() ** 0.5
        t = 2 * 3.141592653589793 * rnd.random()
        return mpc(r) * exp(1j * mpf(t))
    test45([(-0.6, 0.9)], [rp(0.8) for _ in range(1)], 1)
    test45([(-0.6, 0.9)], [rp(0.8) for _ in range(4)], 2)
    test45([(-2.6, -1.9), (0.2, 1.1)], [rp(0.8) for _ in range(1)], 3)
    test45([(-2.6, -1.9), (0.2, 1.1)], [rp(0.8) for _ in range(3)], 4)
    test45([(-2.6, -1.9), (0.2, 1.1)], [mpc(0)] * 4, 5)
    test45([(-2.6, -1.9), (-0.4, 0.3), (1.0, 2.7)], [rp(0.85) for _ in range(4)], 6)
    test45([(-3.0, -1.9), (-1.8, 0.3), (0.35, 2.7)], [rp(0.9) for _ in range(5)], 7)
    z = rp(0.8)
    test45([(-1.0, -0.2), (0.5, 0.8), (1.5, 2.2)], [z, z, z, rp(0.5)], 8)
