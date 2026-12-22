"""
Audit 2, part 1: conventions of Sections 2-4, 9.2(a) and 10 for general (N,p), independent code.
 A. chords computed from the geometry of the curve (1+iR(u))e^{iu}, compared with (2.4) and (2.5);
 B. the conjugacy (3.6) and formulas (3.2)-(3.4);
 C. the series Y_sigma from (4.3): functional equation (4.1), coefficient (4.2), drift (Lemma 4.2);
 D. invariance and direction of motion: (3.9), (3.10), Lemma 9.2(a), (10.3) with b=0; gluing at u=0 and u=varpi.
Also pairs with p odd but NOT coprime to N, e.g. (12,3): only the oddness of p is used.
"""
import mpmath as mp
import random

mp.mp.dps = 40
random.seed(7)
PAIRS = [(4, 1), (6, 1), (8, 1), (8, 3), (10, 3), (12, 5), (12, 3)]


class Par:
    def __init__(s, N, p, delta, K=34):
        s.N, s.p = N, p
        s.beta = mp.pi * p / N
        s.per = 2 * mp.pi / N
        s.tb = mp.tan(s.beta)
        s.c2 = 2 * mp.cos(s.beta) ** 2
        s.d = mp.mpf(delta)
        s.kap = 2 * mp.asinh(s.d)
        s.lam = mp.exp(-s.kap)
        s.K = K
        s.coef = {}

    # g, Gamma, gamma, phi0 -------------------------------------------------------
    def g(s, S): return 2 * mp.atan(S) - 2 * s.beta
    def Gp(s, t): return s.c2 * (mp.tan(t / 2 + s.beta) - s.tb)
    def Gam(s, sg, t): return s.Gp(t) if sg > 0 else -s.Gp(-t)
    def gp(s, q): return 2 * mp.atan(s.tb + q / s.c2) - 2 * s.beta
    def gam(s, sg, q): return s.gp(q) if sg > 0 else -s.gp(-q)
    def phi0(s, y): return 4 * s.d ** 2 / s.N * mp.sin(s.N * y)
    def f0(s, u): return -s.phi0(u) / s.c2

    # Koenigs series from (4.3) ---------------------------------------------------
    def series(s, sg):
        if sg in s.coef: return s.coef[sg]
        K = s.K
        tay = mp.taylor(lambda t: s.Gam(sg, t), 0, K)
        G0 = [mp.mpf(0), mp.mpf(0)] + [mp.mpf(x) for x in tay[2:]]                        # Gamma(t)-t
        P0 = [mp.mpf(0)] * (K + 1)
        for j in range(3, K + 1, 2):
            P0[j] = 4 * s.d ** 2 / s.N * mp.mpf(-1) ** ((j - 1) // 2) * mp.mpf(s.N) ** j / mp.factorial(j)

        def mul(a, b, n):
            r = [mp.mpf(0)] * (n + 1)
            for i in range(1, n + 1):
                if a[i]:
                    for j in range(0, n + 1 - i): r[i + j] += a[i] * b[j]
            return r

        def comp(F, a, n):                      # coefficient n of F(a(z)), a(0)=0
            tot = mp.mpf(0); pw = [mp.mpf(0)] * (n + 1); pw[0] = mp.mpf(1)
            for j in range(1, n + 1):
                pw = mul(a, pw, n)
                if F[j]: tot += F[j] * pw[n]
            return tot

        c = [mp.mpf(0)] * (K + 1); c[1] = mp.mpf(1)
        l = s.lam
        for k in range(2, K + 1):
            D1 = [-l ** i * (1 - l ** i) * c[i] for i in range(k + 1)]
            D0 = [-(1 - l ** i) * c[i] for i in range(k + 1)]
            Yl = [l ** i * c[i] for i in range(k + 1)]
            rhs = -(comp(G0, D1, k) - comp(G0, D0, k)) + comp(P0, Yl, k)
            c[k] = rhs / ((1 - l ** (k - 1)) * (1 - l ** (k + 1)))
        s.coef[sg] = c
        return c

    def Yz(s, sg, z):
        return mp.polyval(s.series(sg)[::-1], z)

    def dYz(s, sg, z):
        c = s.series(sg)
        return mp.polyval([k * c[k] for k in range(s.K, 0, -1)], z)

    def Zinv(s, sg, y):
        z = mp.mpf(y)
        for _ in range(60):
            dz = (s.Yz(sg, z) - y) / s.dYz(sg, z)
            z -= dz
            if abs(dz) < mp.mpf(10) ** (-mp.mp.dps + 4) * abs(z): break
        return z

    def m(s, sg, y): return s.Yz(sg, s.lam * s.Zinv(sg, y))
    def minv(s, sg, y): return s.Yz(sg, s.Zinv(sg, y) / s.lam)
    def w0(s, sg, y): return s.Gam(sg, y - s.minv(sg, y))
    def F(s, sg, y, q, phi=None):
        q2 = q + (phi or s.phi0)(y)
        return y + s.gam(sg, q2), q2


def test_A():
    print("A. chords from the geometry; max errors of (2.4) and (2.5)")
    for N, p in PAIRS:
        P = Par(N, p, 0.1)
        fr = [N // 2, N, 3 * N // 2]                      # frequencies: period 2 varpi = 4 pi/N
        co = [(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in fr]
        amp = mp.mpf(0.02) * min(1, P.tb)
        R = lambda u: P.tb + amp * sum(a * mp.cos(k * u) + b * mp.sin(k * u) for k, (a, b) in zip(fr, co)) / N
        x = lambda u: (1 + 1j * R(u)) * mp.expj(u)

        def chord(v):
            f = lambda u: mp.re(x(u) * mp.expj(-v)) - 1
            u2 = mp.findroot(f, v - 2 * P.beta)           # second intersection with the line L_v
            s1 = mp.im(x(v) * mp.expj(-v)); s2 = mp.im(x(u2) * mp.expj(-v))
            assert abs(u2 - v) > 0.1 and s1 > 0 > s2
            return s1 - s2, u2

        def D(u):
            th = mp.findroot(lambda t: t + P.g(R(t)) - u, u)
            return R(th) - R(u)
        e1 = e2 = mp.mpf(0)
        for _ in range(12):
            u = mp.mpf(random.uniform(0, 6.3))
            L1, th = chord(u + 2 * P.beta); L0, _ = chord(u)
            e1 = max(e1, abs(L1 - (R(u + 2 * P.beta) + R(th))), abs(th + 2 * mp.atan(R(th)) - u - 2 * P.beta))
            e2 = max(e2, abs(L1 - L0 - (D(u) - D(u - 2 * P.beta))))
        print(f"   N={N:2d} p={p}: {mp.nstr(e1, 3)}  {mp.nstr(e2, 3)}")


def test_B():
    print("B. conjugacy (3.6), (3.2), (3.4)")
    for N, p in PAIRS:
        P = Par(N, p, 0.17)
        a, b = random.uniform(-.1, .1), random.uniform(-.1, .1)
        f = lambda u: a * mp.sin(N * u) + b * mp.cos(2 * N * u)
        err = mp.mpf(0)
        for _ in range(20):
            u = mp.mpf(random.uniform(-1, 1)); S = P.tb + mp.mpf(random.uniform(-.1, .1))
            S1 = S + f(u); u1 = u - P.g(S1)
            y1, q1 = P.F(1, -u, P.c2 * (S - P.tb), lambda y: P.c2 * f(-y))
            err = max(err, abs(y1 + u1), abs(q1 - P.c2 * (S1 - P.tb)))
            y1, q1 = P.F(-1, u, -P.c2 * (S - P.tb), lambda y: -P.c2 * f(y))
            err = max(err, abs(y1 - u1), abs(q1 + P.c2 * (S1 - P.tb)))
            q = mp.mpf(random.uniform(-.2, .2)); err = max(err, abs(P.g(P.tb + q / P.c2) - P.gp(q)))
            y = mp.mpf(random.uniform(0, 1)); err = max(err, abs(P.phi0(P.per - y) + P.phi0(y)))
        d2 = mp.diff(P.Gp, 0, 2)
        print(f"   N={N:2d} p={p}: max error {mp.nstr(err, 3)};  Gamma_+''(0)-tan(beta) = {mp.nstr(d2 - P.tb, 3)}")


def test_C(delta=0.05):
    print(f"C. series Y_sigma (delta={delta}): residual of (4.1), error of (4.2), a(0+)/(2/3 sigma tan beta), |Y_+ - Y_-|/(kappa zeta^2)")
    for N, p in PAIRS:
        P = Par(N, p, delta)
        z = mp.mpf('0.02') * min(1, 1 / P.tb) * 4 / N
        for sg in (1, -1):
            Y = lambda t: P.Yz(sg, t)
            l = P.lam
            res = P.Gam(sg, Y(l * l * z) - Y(l * z)) - P.Gam(sg, Y(l * z) - Y(z)) - P.phi0(Y(l * z))
            c2 = sg * P.tb * (1 - l) * (1 + l) / (2 * (1 + l + l * l))
            zz = mp.mpf(10) ** -8
            th = lambda t: -mp.log(P.Zinv(-sg, P.Yz(sg, t)) / t) / P.kap                   # vartheta
            al = th(l * zz) - th(zz)
            print(f"   N={N:2d} p={p} sigma={sg:+d}: {mp.nstr(res, 3):>10s}  {mp.nstr(P.series(sg)[2] - c2, 3):>10s}  "
                  f"{mp.nstr(al / ((1 - l) * zz) / (mp.mpf(2) / 3 * sg * P.tb), 8)}  {mp.nstr(abs(P.Yz(1, z) - P.Yz(-1, z)) / (P.kap * z * z), 5)}")


def test_D(delta=0.05):
    print("D. invariant curves of F_{sigma,phi0}: errors of (3.9), (3.10), Lemma 9.2(a), and of the gluing at u=0, varpi")
    for N, p in PAIRS:
        P = Par(N, p, delta)
        v = mp.mpf('0.02') * min(1, 1 / P.tb) * 4 / N
        out = []
        for sg in (1, -1):
            y1, q1 = P.F(sg, v, P.w0(sg, v))                                              # type sigma arrives
            e1 = max(abs(y1 - P.m(sg, v)), abs(q1 - P.w0(sg, y1))); assert 0 < y1 < v and q1 < 0
            leave = lambda y: -P.w0(-sg, y) - P.phi0(y)                                     # (3.10), type -sigma leaves
            y1, q1 = P.F(sg, v, leave(v))
            e2 = max(abs(y1 - P.minv(-sg, v)), abs(q1 - leave(y1))); assert y1 > v and q1 > 0
            win = lambda y: P.Gam(sg, P.m(sg, P.per - y) - (P.per - y))                     # Lemma 9.2(a), near varpi
            y0 = P.per - v
            y1, q1 = P.F(sg, y0, win(y0))
            e3 = max(abs((P.per - y1) - P.minv(sg, v)), abs(q1 - win(y1))); assert y1 < y0 and q1 < 0
            e3 = max(e3, abs(win(y0) - (P.w0(sg, v) + P.phi0(v))))                          # (10.3) with b=0
            out += [e1, e2, e3]
        # gluing: -w0_-(u) = w0_+(-u) and (w0_+ + phi0)(-v) = -(w0_- + phi0)(v) as analytic functions
        g0 = abs(-P.w0(-1, v) - P.w0(1, -v)); g1 = abs(P.w0(1, -v) + P.phi0(-v) + P.w0(-1, v) + P.phi0(v))
        # F_f0 itself: graph S = tan b + w0_+(-u)/c2 through u=0 is invariant, both sides move towards u=0
        e4 = mp.mpf(0)
        for u in (v, -v):
            S = P.tb + P.w0(1, -u) / P.c2; S1 = S + P.f0(u); u1 = u - P.g(S1)
            e4 = max(e4, abs(S1 - P.tb - P.w0(1, -u1) / P.c2)); assert abs(u1) < abs(u) and u1 * u > 0
        print(f"   N={N:2d} p={p}: " + " ".join(mp.nstr(e, 2) for e in out) + f" | {mp.nstr(g0, 2)} {mp.nstr(g1, 2)} | {mp.nstr(e4, 2)}")


if __name__ == "__main__":
    test_A(); test_B(); test_C(); test_D()
