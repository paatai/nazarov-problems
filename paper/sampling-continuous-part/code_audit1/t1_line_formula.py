# Curated by Paata Ivanisvili
# Test of the exact formula (1.3) for 1, 2 and 3 intervals and of (1.4).
# The function F is a finite combination of products of sinc functions, so that
# F decays quickly and int |F|^2 can be computed independently by quadrature
# on the whole line.
from mpmath import mp, mpf, mpc, sqrt, pi, coth, quad, sin, exp, findroot, linspace, diff
import random

mp.dps = 30


def make_F(b, seed, m=4, terms=3):
    """F(x) = sum c_j e^{2 pi i s_j x} (sin(pi B_j (x-t_j)/m)/(pi B_j (x-t_j)/m))^m,
    with spectrum in [s_j - B_j/2, s_j + B_j/2] inside [-b/2, b/2]."""
    rnd = random.Random(seed)
    par = []
    for _ in range(terms):
        B = mpf(b) * mpf(rnd.uniform(0.5, 1.0))
        smax = (mpf(b) - B) / 2
        s = smax * mpf(rnd.uniform(-1, 1))
        t = mpf(rnd.uniform(-1.5, 1.5))
        c = mpc(rnd.gauss(0, 1), rnd.gauss(0, 1))
        par.append((B, s, t, c))

    def F(x):
        tot = mpc(0)
        for B, s, t, c in par:
            u = pi * B * (x - t) / m
            val = mpf(1) if u == 0 else sin(u) / u
            tot += c * exp(2j * pi * s * x) * val ** m
        return tot
    return F


def formula(E, b, F, K=40, X=60):
    """Return (left side, right side, parts) of (1.3)."""
    E = [(mpf(a), mpf(c)) for a, c in E]
    L = sum(c - a for a, c in E)

    def q(x):
        r = mpf(1)
        for a, c in E:
            r *= (x - c) / (x - a)
        return r

    def v(x):
        s = sqrt(abs(q(x)))
        return L * s / (1 + s * s)

    def phi(x):
        s = sqrt(q(x))
        return L * s / (1 - s * s)

    def dphi(x):
        # phi = L s/(1-s^2), s = sqrt q ; dphi = L (1+s^2)/(1-s^2)^2 * s' ; s' = s q'/(2q)
        s = sqrt(q(x))
        lq = sum((c - a) / ((x - a) * (x - c)) for a, c in E)
        return L * (1 + s * s) / (1 - s * s) ** 2 * s * lq / 2

    F2 = lambda x: abs(F(x)) ** 2

    # left side: quadrature over the whole line
    edges = []
    for a, c in E:
        edges += [a, c]
    lo, hi = edges[0], edges[-1]
    pts = sorted(set([mpf(-X) + i for i in range(0, 2 * X + 1)] + edges))
    left = quad(F2, pts)
    # tails of the left side (|x|>X)
    tail = quad(F2, [X + 20 * i for i in range(0, 30)]) + quad(F2, [-X - 20 * i for i in range(0, 30)][::-1])
    left += tail

    cont = mpf(0)
    for a, c in E:
        mid = (a + c) / 2
        # substitution x = mid + h sin t removes the end point singularities
        h = (c - a) / 2
        from mpmath import cos
        # near the end points use v = |E| s/(1+s^2) with the exact distance to the end point
        def g(t):
            x = mid + h * sin(t)
            if x <= a or x >= c:
                return mpf(0)
            return F2(x) * coth(pi * b * v(x)) * h * cos(t)
        cont += quad(g, linspace(-pi / 2, pi / 2, 9))

    # point part: components of the complement
    total = mpf(0)
    npts = 0

    def solve(k, x0, x1, inc=True):
        # phi increasing from -inf/0 to +inf/0 on (x0,x1): bisection then secant
        f = lambda x: b * phi(x) - k
        lo_, hi_ = x0, x1
        for _ in range(110):
            m_ = (lo_ + hi_) / 2
            if f(m_) > 0:
                hi_ = m_
            else:
                lo_ = m_
        return (lo_ + hi_) / 2

    # Euler-Maclaurin tail: sum_{k>=K} g(k), g(k)=|F(x(k))|^2 x'(k)
    def tail_em(xK, end, sgn):
        # sum over k = K, K+1, ... towards 'end' ; sgn = +1 if k increases with x
        gK = F2(xK) / (b * dphi(xK))
        # derivative of g with respect to k (direction of growing |k|)
        gf = lambda x: F2(x) / (b * dphi(x))
        d1 = lambda x: diff(gf, x, h=mpf(10) ** (-10)) / (b * dphi(x)) * sgn
        d2 = lambda x: diff(d1, x, h=mpf(10) ** (-7)) / (b * dphi(x)) * sgn
        d3 = lambda x: diff(d2, x, h=mpf(10) ** (-5)) / (b * dphi(x)) * sgn
        integral = quad(F2, [xK, (xK + end) / 2, end]) * sgn
        return integral + gK / 2 - d1(xK) / 12 + d3(xK) / 720

    # unbounded components: phi from 0 to infinity on (b_N, inf): k>=1, and k<=-1 on (-inf,a_1)
    Kinf = int(b * X)
    for k in range(1, Kinf):
        x = solve(k, hi, mpf(10) * X)
        total += F2(x) / (b * dphi(x)); npts += 1
        x = solve(-k, -mpf(10) * X, lo)
        total += F2(x) / (b * dphi(x)); npts += 1
    # tails at infinity: F decays like x^{-4}, |F|^2 like x^{-8}; use Euler-Maclaurin main term
    x = solve(Kinf, hi, mpf(10) * X)
    total += quad(F2, [x + 20 * i for i in range(0, 30)]) + F2(x) / (b * dphi(x)) / 2
    x = solve(-Kinf, -mpf(10) * X, lo)
    total += quad(F2, [x - 20 * i for i in range(0, 30)][::-1]) + F2(x) / (b * dphi(x)) / 2

    # bounded components
    for j in range(len(E) - 1):
        x0, x1 = E[j][1], E[j + 1][0]
        # point p with q=1
        lo_, hi_ = x0, x1
        for _ in range(110):
            m_ = (lo_ + hi_) / 2
            if q(m_) > 1:
                hi_ = m_
            else:
                lo_ = m_
        p = (lo_ + hi_) / 2
        for k in range(1, K):
            x = solve(k, x0, p)
            total += F2(x) / (b * dphi(x)); npts += 1
            x = solve(-k, p, x1)
            total += F2(x) / (b * dphi(x)); npts += 1
        total += tail_em(solve(K, x0, p), p, 1)
        total += tail_em(solve(-K, p, x1), p, -1)
    return left, cont + total, cont, total, npts


if __name__ == "__main__":
    tests = [
        ([(-0.7, 0.7)], 1.0),
        ([(-0.3, 0.9)], 2.3),
        ([(-0.9, -0.2), (0.1, 0.8)], 1.0),
        ([(-0.54, -0.04), (0.04, 0.54)], 1.0),
        ([(-1.2, -0.5), (0.0, 0.15), (0.6, 1.4)], 1.0),
        ([(-1.2, -0.5), (0.0, 0.15), (0.6, 1.4)], 1.7),
        ([(-2.0, -1.9), (-0.3, 0.45), (1.0, 1.2)], 2.6),
    ]
    for i, (E, b) in enumerate(tests):
        F = make_F(b, 100 + i)
        l, r, c, t, n = formula(E, mpf(b), F)
        print("E =", E, " b =", b)
        print("  int |F|^2          =", mp.nstr(l, 18))
        print("  right side of (1.3)=", mp.nstr(r, 18), " continuous part", mp.nstr(c, 10), " point part", mp.nstr(t, 10), " points used", n)
        print("  relative error     =", mp.nstr(abs(l - r) / l, 5), flush=True)
