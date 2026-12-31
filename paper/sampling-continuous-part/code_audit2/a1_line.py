# Curated by Paata Ivanisvili
# Independent test of formulas (1.3), (1.4) and of the example in Section 6(a).
# F(x) = sum_j c_j * sinc-type functions with spectrum in [-b/2, b/2]:
#   F(x) = sum_j c_j K(x - t_j),  K(x) = sin(pi b x)/(pi x),
# so int_R |F|^2 = sum_{i,j} c_i conj(c_j) K(t_i - t_j)  (reproducing kernel).
# The right side of (1.3) is computed from the definition of q, v, phi only.
from mpmath import mp, mpf, mpc, quad, sqrt, sin, pi, coth, findroot, sinpi, inf, zeta, nsum
import random

mp.dps = 25


def K(b, x):
    return b if x == 0 else sin(pi * b * x) / (pi * x)


def make_F(b, cs, ts):
    return lambda x: sum(c * K(b, x - t) for c, t in zip(cs, ts))


def norm2(b, cs, ts):
    return sum((ci * cj.conjugate()).real * K(b, ti - tj)
               for ci, ti in zip(cs, ts) for cj, tj in zip(cs, ts))


def q(x, I):
    r = mpf(1)
    for a, bb in I:
        r *= (x - bb) / (x - a)
    return r


def v(x, I, L):
    s = sqrt(abs(q(x, I)))
    return L * s / (1 + s * s)


def phi(x, I, L):
    s = q(x, I)
    return L * sqrt(s) / (1 - s)


def dphi(x, I, L):
    s = q(x, I)
    dq = s * sum((bb - a) / ((x - a) * (x - bb)) for a, bb in I)
    return L * (1 + s) / (2 * sqrt(s) * (1 - s) ** 2) * dq


def cont_part(b, F, I, L):
    tot = mpf(0)
    for a, bb in I:
        m, h = (a + bb) / 2, (bb - a) / 2
        # x = m + h sin t removes the inverse square root at the end points
        g = lambda t: coth(pi * b * v(m + h * mp.sin(t), I, L)) * abs(F(m + h * mp.sin(t))) ** 2 * h * mp.cos(t)
        e = pi / 2 * (1 - mpf(10) ** (-14))
        tot += quad(g, mp.linspace(-e, e, 9))
    return tot


def bis(f, lo, hi, n=90):
    # f increasing, f(lo) < 0 < f(hi)
    for _ in range(n):
        m = (lo + hi) / 2
        if f(m) < 0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def disc_part(b, F, I, L, kmax, kpole):
    """sum over Lambda; unbounded components up to |k|=kmax, bounded ones up to |k|=kpole on both sides of the pole."""
    N = len(I)
    tot = mpf(0)
    npts = 0
    # right unbounded component: phi from 0 to +inf
    lo0 = I[-1][1]
    for k in range(1, kmax + 1):
        x = bis(lambda x: b * phi(x, I, L) - k, lo0, lo0 + k / b + 10 * L + 10)
        tot += abs(F(x)) ** 2 / (b * dphi(x, I, L)); npts += 1
    hi0 = I[0][0]
    for k in range(1, kmax + 1):
        x = bis(lambda x: b * phi(x, I, L) + k, hi0 - k / b - 10 * L - 10, hi0)
        tot += abs(F(x)) ** 2 / (b * dphi(x, I, L)); npts += 1
    for j in range(N - 1):
        l, r = I[j][1], I[j + 1][0]
        p = bis(lambda x: q(x, I) - 1, l, r)
        for k in range(1, kpole + 1):
            x = bis(lambda x: b * phi(x, I, L) - k, l, p)
            tot += abs(F(x)) ** 2 / (b * dphi(x, I, L)); npts += 1
            x = bis(lambda x: b * phi(x, I, L) + k, p, r)
            tot += abs(F(x)) ** 2 / (b * dphi(x, I, L)); npts += 1
    return tot, npts


def richardson(f, n):
    """tail of the sum is c1/n + c2/n^2+...: two steps with n, 2n, 4n"""
    a1, a2, a4 = f(n), f(2 * n), f(4 * n)
    b1, b2 = 2 * a2 - a1, 2 * a4 - a2
    return (4 * b2 - b1) / 3, a4


random.seed(7)
print("1. formula (1.3): left side = int |F|^2, right side by (1.3); no input from the proof")
tests = [
    (mpf(1), [(mpf('-0.6'), mpf('0.6'))]),
    (mpf('1.7'), [(mpf('-0.5'), mpf('-0.1')), (mpf('0.05'), mpf('0.8'))]),
    (mpf('0.8'), [(mpf(-2), mpf('-1.2')), (mpf('-0.3'), mpf('0.1')), (mpf('0.9'), mpf('1.1'))]),
    (mpf('2.3'), [(mpf('-0.01'), mpf('0.0')), (mpf('0.02'), mpf('1.0'))]),
]
for b, I in tests:
    L = sum(bb - a for a, bb in I)
    # combination with F = O(x^-2): two conditions sum c_j e^{+-i pi b t_j} = 0, then the tail is O(k^-3)
    ts = [mpf(random.uniform(-1.5, 1.5)) for _ in range(5)]
    cs = [mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(3)]
    A = mp.matrix([[mp.expjpi(b * ts[3]), mp.expjpi(b * ts[4])], [mp.expjpi(-b * ts[3]), mp.expjpi(-b * ts[4])]])
    rhs = mp.matrix([-sum(c * mp.expjpi(b * t) for c, t in zip(cs, ts)), -sum(c * mp.expjpi(-b * t) for c, t in zip(cs, ts))])
    s = mp.lu_solve(A, rhs)
    cs = cs + [s[0], s[1]]
    F = make_F(b, cs, ts)
    left = norm2(b, cs, ts)
    c = cont_part(b, F, I, L)
    kk = 40
    d = [disc_part(b, F, I, L, n, n)[0] for n in (kk, 2 * kk, 4 * kk)]
    # the tail near a pole p is sum r/k^2 ~ 1/n - 1/(2 n^2)+..., in the unbounded components O(n^-3)
    b1, b2 = 2 * d[1] - d[0], 2 * d[2] - d[1]
    dd = (4 * b2 - b1) / 3
    print("  N=%d b=%s |E|=%s  left=%s  right=%s  diff=%s  (continuous part %s)" % (
        len(I), mp.nstr(b, 4), mp.nstr(L, 4), mp.nstr(left, 12), mp.nstr(c + dd, 12), mp.nstr(left - c - dd, 3), mp.nstr(c, 6)))

print("2. formula (1.4), general F (only square integrable, c_j random, no extra decay)")
for b, a in [(mpf(1), mpf(1)), (mpf(3), mpf('0.25')), (mpf('0.5'), mpf('0.3'))]:
    ts = [mpf(random.uniform(-1.5, 1.5)) for _ in range(3)]
    cs = [mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(3)]
    F = make_F(b, cs, ts)
    left = norm2(b, cs, ts)
    c = cont_part(b, F, [(-a, a)], 2 * a)

    def S(n):
        tot = mpf(0)
        for k in range(1, n + 1):
            x = sqrt(a * a + k * k / b ** 2)
            tot += k / sqrt(k * k + a * a * b * b) * (abs(F(x)) ** 2 + abs(F(-x)) ** 2)
        return tot / b
    n = 400
    a1, a2, a4 = S(n), S(2 * n), S(4 * n)
    b1, b2 = 2 * a2 - a1, 2 * a4 - a2
    dd = (4 * b2 - b1) / 3
    print("  b=%s a=%s left=%s right=%s diff=%s" % (mp.nstr(b, 4), mp.nstr(a, 4), mp.nstr(left, 12), mp.nstr(c + dd, 12), mp.nstr(left - c - dd, 3)))

print("3. equality case (1.6): S(x)=sin(pi b sqrt(x^2-a^2))/sqrt(x^2-a^2), and the formula with I_0")
for b, a in [(mpf(1), mpf(1)), (mpf('2.5'), mpf('0.7'))]:
    def S(x):
        d = x * x - a * a
        if abs(d) < mpf(10) ** -20:
            return pi * b
        w = mp.sqrt(mpc(d))
        return (mp.sin(pi * b * w) / w).real
    I0 = lambda xi: mp.besseli(0, 2 * pi * a * sqrt(b * b / 4 - xi * xi))
    n2 = quad(lambda xi: I0(xi) ** 2, mp.linspace(-b / 2, b / 2, 5))  # = int |S/pi|^2 by Plancherel
    c = cont_part(b, lambda x: S(x) / pi, [(-a, a)], 2 * a)
    x0 = mpf('0.37')
    ft = quad(lambda xi: I0(xi) * mp.cos(2 * pi * x0 * xi), mp.linspace(-b / 2, b / 2, 5))
    print("  b=%s a=%s  int|S/pi|^2=%s  int coth |S/pi|^2=%s  diff=%s;  transform at 0.37: %s = %s" % (
        mp.nstr(b, 3), mp.nstr(a, 3), mp.nstr(n2, 14), mp.nstr(c, 14), mp.nstr(n2 - c, 3), mp.nstr(ft, 12), mp.nstr(S(x0) / pi, 12)))

print("4. sign in x S(x) for x -> -inf: x S(x) - sin(pi b x) and x S(x) + sin(pi b x) at x = -1000.3, b=1, a=1")
b, a = mpf(1), mpf(1)
x = mpf('-1000.3')
val = x * mp.sin(pi * b * sqrt(x * x - a * a)) / sqrt(x * x - a * a)
print("  ", mp.nstr(val - sin(pi * b * x), 5), mp.nstr(val + sin(pi * b * x), 5))
