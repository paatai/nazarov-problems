# Curated by Paata Ivanisvili
# Audit 1, test 1: Lemma 2.1, Lemma 2.2 for general (N,p), from the geometry (no use of (2.3)),
# and the conjugacy (3.6) and the identity Gamma_s(t) = -Gamma_{-s}(-t) behind (3.8) for random data.  Evidence only.
import math, random, cmath
from scipy.optimize import brentq

random.seed(11)
cases = [(4, 1), (6, 1), (8, 1), (8, 3), (10, 1), (10, 3), (12, 5), (14, 3), (16, 7), (30, 7)]


def makeR(N, beta, size):
    """random function of period 4*pi/N close to tan(beta)"""
    w = N // 2                                    # basic frequency 2*pi/(4*pi/N)
    co = [(k * w, random.uniform(-1, 1), random.uniform(-1, 1)) for k in (1, 2, 3)]
    s = sum(k * k * (abs(a) + abs(b)) for k, a, b in co)
    co = [(k, size * a / s, size * b / s) for k, a, b in co]
    t = math.tan(beta)
    R = lambda u: t + sum(a * math.cos(k * u) + b * math.sin(k * u) for k, a, b in co)
    R1 = lambda u: sum(-a * k * math.sin(k * u) + b * k * math.cos(k * u) for k, a, b in co)
    R2 = lambda u: sum(-a * k * k * math.cos(k * u) - b * k * k * math.sin(k * u) for k, a, b in co)
    return R, R1, R2


def chord(R, v):
    """length of K cut with L_v, from the intersections of the curve with the line (Re(x e^{-iv}) = 1)"""
    F = lambda u: ((1 + 1j * R(u)) * cmath.exp(1j * (u - v))).real - 1
    n = 4000
    roots = []
    us = [v - math.pi + 1e-3 + 2 * math.pi * i / n for i in range(n + 1)]
    f = [F(u) for u in us]
    for i in range(n):
        if f[i] == 0 or f[i] * f[i + 1] < 0:
            roots.append(brentq(F, us[i], us[i + 1], xtol=1e-15, rtol=1e-15))
    assert len(roots) == 2, roots
    s = [((1 + 1j * R(u)) * cmath.exp(1j * (u - v))).imag for u in roots]
    return max(s) - min(s), roots


print('Lemma 2.1 / 2.2:  max |identity (2.4)|, max |chord - (R(v)+R(theta))|, min curvature, number of intersections = 2')
for N, p in cases:
    assert math.gcd(N, p) == 1 and p < N / 2
    beta = math.pi * p / N
    per = 2 * math.pi / N
    size = 0.1 * min(1, math.tan(beta)) if N < 16 else 0.03
    R, R1, R2 = makeR(N, beta, size)
    # curvature of the curve
    kmin = 1e9
    for i in range(2000):
        u = 2 * math.pi * i / 2000
        z1 = complex(-R(u), 1 + R1(u))
        om = ((complex(-R1(u), R2(u))) / z1).imag
        kmin = min(kmin, (1 + om) / abs(z1))
    g = lambda S: 2 * math.atan(S) - 2 * beta

    def D(u):
        th = brentq(lambda th: th + g(R(th)) - u, u - 1, u + 1, xtol=1e-15, rtol=1e-15)
        return R(th) - R(u)

    e1 = e2 = 0
    for _ in range(12):
        u = random.uniform(0, 2 * math.pi)
        l1, _r = chord(R, u + 2 * beta)
        l0, _r = chord(R, u)
        e1 = max(e1, abs((l1 - l0) - (D(u) - D(u - 2 * beta))))
        th = brentq(lambda th: th + 2 * math.atan(R(th)) - u, u - math.pi, u, xtol=1e-15, rtol=1e-15)
        e2 = max(e2, abs(l0 - R(u) - R(th)))
    print('N=%2d p=%d  %.1e  %.1e  %.4f' % (N, p, e1, e2, kmin))

print('Section 3: conjugacy (3.6), reversal (3.8) and inverse functions (3.2); worst errors')
for N, p in cases:
    beta = math.pi * p / N
    c2 = 2 * math.cos(beta) ** 2
    Gp = lambda t: c2 * (math.tan(t / 2 + beta) - math.tan(beta))
    Gm = lambda t: -Gp(-t)
    gp = lambda q: 2 * math.atan(math.tan(beta) + q / c2) - 2 * beta
    gm = lambda q: -gp(-q)
    G = {1: Gp, -1: Gm}
    gg = {1: gp, -1: gm}
    a, b = random.uniform(-.03, .03), random.uniform(-.03, .03)
    f = lambda u: a * math.sin(N * u) + b * math.cos(2 * N * u + 1)
    g = lambda S: 2 * math.atan(S) - 2 * beta
    w1 = w2 = 0
    for _ in range(200):
        u, S = random.uniform(-3, 3), math.tan(beta) + random.uniform(-.05, .05)
        S1 = S + f(u)
        u1 = u - g(S1)
        for sg in (1, -1):
            if sg == 1:
                P = lambda u, S: (-u, c2 * (S - math.tan(beta)))
                vp = lambda y: c2 * f(-y)
            else:
                P = lambda u, S: (u, -c2 * (S - math.tan(beta)))
                vp = lambda y: -c2 * f(y)
            y, q = P(u, S)
            q1 = q + vp(y)
            y1 = y + gg[sg](q1)
            Y1, Q1 = P(u1, S1)
            w1 = max(w1, abs(y1 - Y1), abs(q1 - Q1))
        t = random.uniform(-.2, .2)
        for sg in (1, -1):
            w2 = max(w2, abs(G[sg](t) + G[-sg](-t)), abs(G[sg](gg[sg](t / 5)) - t / 5))
    h = 1e-4
    d2 = (Gp(h) - 2 * Gp(0) + Gp(-h)) / h ** 2
    print('N=%2d p=%d  %.1e  %.1e   Gamma_+\'(0)=%.8f  Gamma_+\'\'(0)/tan(beta)=%.6f' % (N, p, w1, w2, (Gp(h) - Gp(-h)) / (2 * h), d2 / math.tan(beta)))
