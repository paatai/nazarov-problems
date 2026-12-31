# Curated by Paata Ivanisvili
# Independent tests on the circle: Lemma 4.1, formulas (4.5) and (1.11), Theorem 1.4, Corollary 1.6(i).
from mpmath import mp, mpf, mpc, quad, sqrt, sin, cos, pi, cot, tan, expj, coth, acosh, acos
import random

mp.dps = 40
random.seed(11)


def om(z, arcs):
    """harmonic measure of a union of arcs (a,b) (angles), by the integral of the Poisson kernel"""
    r = mpf(0)
    for a, b in arcs:
        r += quad(lambda t: (1 - abs(z) ** 2) / abs(expj(t) - z) ** 2, mp.linspace(a, b, 5)) / (2 * pi)
    return r


class Mfun:
    def __init__(self, arcs, zs):
        self.arcs, self.zs = arcs, zs
        self.meas = sum(b - a for a, b in arcs) / (2 * pi)
        self.om = [om(z, arcs) for z in zs]
        self.s = [sin(pi * o / 2) for o in self.om]
        self.aq = [abs(self.q(z)) for z in zs]

    def q(self, w):
        r = expj(-pi * self.meas)
        for a, b in self.arcs:
            r *= (w - expj(b)) / (w - expj(a))
        return r

    def m_all(self, w):
        qq = self.q(w)
        out = []
        for s, aq in zip(self.s, self.aq):
            z = sqrt(qq / aq)          # principal root; arg q in (0,pi) gives arg in (0,pi/2)
            if z.imag < 0:             # rounding on the boundary
                z = -z if abs(z.real) < mpf(10) ** -12 else z
            eta = (z - 1 / z) / (2j)
            out.append((eta - s) / (eta + s))
        return out

    def M(self, w):
        r = mpc(1)
        for x in self.m_all(w):
            r *= x
        return r


def rat(P, zs):
    def R(w):
        num = mpc(0)
        for c in reversed(P):
            num = num * w + c
        for z in zs:
            num /= (1 - z.conjugate() * w)
        return num
    return R


print("1. arg q(w) = pi omega(w,E), Lemma 4.1 (|m|<1, m(z)=0, bounds on E, |m|=1 outside), number of points with M=1, formula (4.5)")
cases = [
    ([(mpf('0.3'), mpf('1.1'))], [mpc(0), mpc('0.4', '0.3'), mpc('-0.7', '0.1')]),
    ([(mpf('-0.5'), mpf('0.9')), (mpf('2.0'), mpf('2.6'))], [mpc('0.2', '-0.5'), mpc('0.2', '-0.5')]),
    ([(mpf('0.1'), mpf('0.4')), (mpf('1.0'), mpf('3.0')), (mpf('3.5'), mpf('5.9'))], [mpc('0.8', '0.1'), mpc(0), mpc('-0.3', '-0.6'), mpc('0.1', '0.1')]),
    ([(mpf('0.1'), mpf('0.4')), (mpf('1.0'), mpf('3.0'))], [mpc('0.5', '0.6')]),
]
for arcs, zs in cases:
    mf = Mfun(arcs, zs)
    n, N = len(zs), len(arcs)
    err = max(abs(mp.arg(mf.q(w)) - pi * om(w, arcs)) for w in [mpc('0.3', '0.2'), mpc('-0.8', '0.1'), mpc('0.1', '-0.9')])
    inside = max(max(abs(x) for x in mf.m_all(mpf(random.uniform(0, 0.999)) * expj(random.uniform(0, 6.28)))) for _ in range(200))
    zero = max(abs(mf.m_all(z)[j]) for j, z in enumerate(zs))
    # lower bound on E
    kap = [tan(pi * (1 - o) / 4) ** 2 for o in mf.om]
    lo = min(min(mf.m_all(expj(a + (b - a) * mpf(k) / 60))[j].real / kap[j] for k in range(1, 60)) for a, b in arcs for j in range(n))
    imE = max(max(abs(mf.m_all(expj(a + (b - a) * mpf(k) / 60))[j].imag) for k in range(1, 60)) for a, b in arcs for j in range(n))
    # components of the complement
    comps = [(arcs[i][1], arcs[(i + 1) % N][0] + (2 * pi if i == N - 1 else 0)) for i in range(N)]
    pts = []
    out = mpf(0)
    for l, r in comps:
        # unwrap arg M on a fine grid (graded at the ends), then bisection
        G = 1500
        grid = [l + (r - l) * (1 - cos(pi * mpf(k) / G)) / 2 for k in range(1, G)]
        args = []
        prev = None
        acc = mpf(0)
        for t in grid:
            val = mf.M(expj(t))
            out = max(out, abs(abs(val) - 1))
            a = mp.arg(val)
            if prev is None:
                acc = a if a > 0 else a + 2 * pi
            else:
                d = a - prev
                while d < -pi:
                    d += 2 * pi
                while d > pi:
                    d -= 2 * pi
                assert d > 0, "argument not increasing"
                acc += d
            prev = a
            args.append(acc)
        total = args[-1]
        for k in range(1, n):
            i = next(i for i, x in enumerate(args) if x > 2 * pi * k)
            lo_, hi_ = grid[i - 1], grid[i]
            for _ in range(60):
                mid = (lo_ + hi_) / 2
                if mp.arg(mf.M(expj(mid))) < 0:
                    lo_ = mid
                else:
                    hi_ = mid
            pts.append(lo_)
        print("   component (%s,%s): increase of arg M / (2 pi n) = %s" % (mp.nstr(l, 4), mp.nstr(r, 4), mp.nstr(total / (2 * pi * n), 8)))
    P = [mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)]
    R = rat(P, zs)
    left = quad(lambda t: abs(R(expj(t))) ** 2, mp.linspace(0, 2 * pi, 17)) / (2 * pi)
    c = mpf(0)
    for a, b in arcs:
        m_, h = (a + b) / 2, (b - a) / 2
        e = pi / 2 * (1 - mpf(10) ** -13)
        f = lambda t: ((1 + mf.M(expj(m_ + h * sin(t)))) / (1 - mf.M(expj(m_ + h * sin(t))))).real * abs(R(expj(m_ + h * sin(t)))) ** 2 * h * cos(t)
        c += quad(f, mp.linspace(-e, e, 9)) / (2 * pi)
    d = mpf(0)
    for t in pts:
        h = mpf(10) ** -10
        dM = abs(mf.M(expj(t + h)) - mf.M(expj(t - h))) / (2 * h)
        d += abs(R(expj(t))) ** 2 / dM
    gam = [1 - o for o in mf.om]
    bound = (1 + mp.fprod(cot(pi * g / 4) ** 2 for g in gam)) / 2
    print("  N=%d n=%d: |arg q - pi omega|<%s, max|m| in D %s, |m_j(z_j)|<%s, min m/kappa on E %s, |Im m| on E <%s, ||M|-1| outside <%s, points %d = N(n-1)=%d" % (
        N, n, mp.nstr(err, 2), mp.nstr(inside, 8), mp.nstr(zero, 2), mp.nstr(lo, 8), mp.nstr(imE, 2), mp.nstr(out, 2), len(pts), N * (n - 1)))
    print("     (4.5): left=%s right=%s diff=%s" % (mp.nstr(left, 12), mp.nstr(c + d, 12), mp.nstr(left - c - d, 3)))

print("2. formula (1.11) for one arc and the equality case with U_{n-1}")
for n, al in [(1, mpf('0.7')), (2, mpf('1.3')), (5, mpf('2.9')), (8, mpf('0.4'))]:
    P = [mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)]
    th = [2 * acos(cos(al / 2) * cos(pi * k / n)) for k in range(1, n)]
    U = lambda t: abs(mp.chebyu(n - 1, cos(t / 2) / cos(al / 2)))
    for name, absP in [("random P", lambda t: abs(mp.polyval(P, expj(t)))), ("extremal ", U)]:
        left = quad(lambda t: absP(t) ** 2, mp.linspace(0, 2 * pi, 17)) / (2 * pi)
        e = pi / 2 * (1 - mpf(10) ** -13)

        def f(u):
            t = al * sin(u)
            y = acosh(cos(t / 2) / cos(al / 2))
            return coth(n * y) * absP(t) ** 2 * al * cos(u)
        c = quad(f, mp.linspace(-e, e, 9)) / (2 * pi)
        d = sum(cos(al / 2) * sin(pi * k / n) / sin(th[k - 1] / 2) * absP(th[k - 1]) ** 2 for k in range(1, n)) / n
        print("  n=%d alpha=%s %s left=%s right=%s diff=%s  point part=%s" % (n, mp.nstr(al, 3), name, mp.nstr(left, 12), mp.nstr(c + d, 12), mp.nstr(left - c - d, 3), mp.nstr(d, 3)))
