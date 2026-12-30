# Curated by Paata Ivanisvili
"""Tests of the formulas inside check3.py and check4.py (floating point; protects against a false PASS).
1. The functions C_*, J_1, J_2 that the checkers build from the coefficients of phi, psi (phi_0, phi_1, psi) are put into the integral identity
   <J_1> + <J_2> + sum int C * minor = 0 on the body of chart_identities.py.
2. W + A|a|^2 + B a.q + D|q|^2 of the checkers is compared with Sigma, evaluated term by term from the text at random x, y, a, q (derivatives of f_1, Psi
   by central differences; n = 4: maximum over t).
3. Each single function C_*, S_* is lowered by 1.01 times its smallest value on a grid: positive() has to refuse it; by 0.5 times: has to accept it.
usage: python3 formula_test.py cert_n3/*.json cert_n4/*.json"""
import sys
from math import comb, factorial
import numpy as np
import chart_identities as Bd
import check3
import check4
from common import *

rng = np.random.default_rng(11)
bad = 0


def fl(P):
    return lambda u, v: sum(float(c) * u ** i * v ** k for (i, k), c in P.c.items())


def say(t, ok):
    global bad
    bad += not ok
    print(('OK  ' if ok else 'BAD ') + t)


# 1
R, x, y, S, al, be, m1, m2 = Bd.R, Bd.x, Bd.y, Bd.S, Bd.al, Bd.be, Bd.m1, Bd.m2
for n, K in ((3, check3), (4, check4)):
    s1 = Bd.wq * np.sin(Bd.ph) ** (n - 2)
    s2 = Bd.wq * Bd.dpsi * np.sin(Bd.psi_ang) ** (n - 2) / s1.sum()
    s1 = s1 / s1.sum()
    worst = 0
    for _ in range(4):
        D = 5
        N = (D + 1) * (D + 2) // 2
        r = lambda k: [rat(v) for v in rng.uniform(-1, 1, k)]
        d = {'L1': fmpq(4, 5), 'H': fmpq(5, 4), 'g': fmpq(1, 4), 'D2': D, 'Dc': D, 'c1': O, 'c2': O, 'p0': [O], 'p1': [O], 'q0': [O], 'q1': [O],
             'phi': r(N), 'psi': r(N), 'ph0': r(N), 'ph1': r(N)}
        fs = dict(K.chart_functions(d)[0])
        F = {k: fl(v) for k, v in fs.items()}
        if n == 3:
            tot = (F['S_1'](R, x) / x ** 4 * s1).sum() + (F['S_2'](y, S) / (y * S ** 2) * s2).sum()
            tot += ((F['C_a'](R, x) / R ** 2 * al + F['C_g'](R, x) / (R ** 2 * x ** 2) * be) * s1).sum()
            size = abs(F['S_1'](R, x) / x ** 4 * s1).sum()
        else:
            tot = (F['S_1'](R, x) * s1).sum() + (F['S_2'](y, S) / (y * S ** 2) * s2).sum()
            tot += ((F['C_al'](R, x) / R * al + F['C_ga'](R, x) * 2 * be + F['C_D'](R, x) / (R ** 3 * x ** 2) * be ** 2 + F['C_E'](R, x) / R ** 3 * 2 * al * be) * s1).sum()
            size = abs(F['S_1'](R, x) * s1).sum()
        worst = max(worst, abs(tot) / size)
    say('n = %d: C_*, J_1, J_2 of the checker satisfy the integral identity, relative error %.0e' % (n, worst), worst < 1e-9)


# 2
def cheb(cs, z):
    return np.polynomial.chebyshev.chebval(z, [float(c) for c in cs])


def tri(cs, D, u, v):
    r, n = 0, 0
    for i in range(D + 1):
        for k in range(D + 1 - i):
            r += float(cs[n]) * np.cos(i * np.arccos(u)) * np.cos(k * np.arccos(v))
            n += 1
    return r


def sigma(n, d, x, y, a, q):
    """Sigma from the text, n = 4: maximum over t"""
    L1, H, g = float(d['L1']), float(d['H']), float(d['g'])
    A0, B0 = 1 / H, 1 / L1 - 1 / H
    z = lambda v: 2 * (v - A0) / B0 - 1
    m = n - 1

    def F(x, y):
        X = x ** -m - 1
        return np.array([1, X, x - 1 + X / m, x ** -(n + 2) - 1 - (n + 2) / m * X, 1 / y - 2 + y, y - 1])
    e = 1e-4 * B0
    Fx, Fy = (F(x + e, y) - F(x - e, y)) / (2 * e), (F(x, y + e) - F(x, y - e)) / (2 * e)
    M, M1 = [np.array([[float(v) for v in r] for r in d[k]]) for k in ('M', 'M1')]
    aa, aq, qq = a @ a, a @ q, q @ q
    s = F(x, y) @ M @ F(x, y) + Fx @ M1 @ Fx * aa + 2 * (Fx @ M1 @ Fy) * aq + Fy @ M1 @ Fy * qq
    s += cheb(d['p0'], z(x)) + cheb(d['p1'], z(x)) * aa / g ** 2 + cheb(d['q0'], z(y)) + cheb(d['q1'], z(y)) * qq / g ** 2
    if n == 3:
        def f1(x, y):
            r, k = 0, 0
            u, v, w = (1 / L1 - x) / B0, (x - y) / B0, (y - A0) / B0
            for i in range(d['D1'] + 1):
                for j in range(d['D1'] + 1 - i):
                    l = d['D1'] - i - j
                    r += float(d['f1'][k]) * comb(d['D1'], i) * comb(d['D1'] - i, j) * u ** i * v ** j * w ** l
                    k += 1
            return r
        s += 2 * x * f1(x, y) - (f1(x + e, y) - f1(x - e, y)) / (2 * e) * aa - (f1(x, y + e) - f1(x, y - e)) / (2 * e) * aq
        c1, c2 = float(d['c1']) / g ** 2, float(d['c2']) / g ** 2
        s += c1 * (2 * x * x - 2 * y * y - aa - qq) + c2 * (2 / y ** 2 - 2 / x ** 2 - aa / x ** 4 - qq / y ** 4)
    else:
        P = lambda x, y: tri(d['Psi'], d['Dp'], z(x), z(y)) / g
        c1, c2, Ft = float(d['ca'][0]), float(d['ca'][1]), float(d['Ft'])
        t = P(x, y) / (2 * Ft)
        s += P(x, y) * t - Ft * t * t + (P(x + e, y) - P(x - e, y)) / (2 * e) * aq + (P(x, y + e) - P(x, y - e)) / (2 * e) * qq
        s += c1 * (6 * x * x - 6 * y * y - 2 * aa + 4 * qq) + c2 * (6 / y ** 2 - 6 / x ** 2 - 2 * qq / y ** 4 + 4 * aa / x ** 4)
    return s


worst, single, nf = 0, [0, 0], 0
for fn in sys.argv[1:]:
    n = 3 if 'cert_n3' in fn else 4
    K = check3 if n == 3 else check4
    d = K.load(fn)
    W, A, B, D, a0, b0 = K.quadratic_part(d)
    ev = lambda P, u, v: sum((c * u ** i * v ** k for (i, k), c in P.c.items()), O)
    for _ in range(20):
        t, s = [fmpq(int(v), 100) for v in rng.integers(5, 96, 2)]
        X, Y = a0 + b0 * t, a0 + b0 * t * s                                     # exact evaluation: the power basis cancels strongly
        xx, yy = float(X), float(Y)
        a, q = rng.normal(size=2) * float(b0), rng.normal(size=2) * float(b0)
        v1 = sigma(n, d, xx, yy, a, q)
        parts = [float(ev(P, X, Y)) * v for P, v in ((W, 1), (A, a @ a), (B, a @ q), (D, q @ q))]
        worst = max(worst, abs(sum(parts) - v1) / (1 + sum(map(abs, parts))))
    # 3
    fs, a, b = K.chart_functions(d)
    div = {'C_a': mono(2, 0), 'C_g': mono(2, 2), 'S_1': mono(0, 4), 'S_2': mono(1, 2)} if n == 3 else {
        'C_al': mono(1, 0), 'C_ga': mono(0, 0), 'C_D': mono(3, 2), 'C_E': mono(3, 0), 'S_1': mono(0, 0), 'S_2': mono(1, 2)}
    for name, P in fs:
        g = [(a + b * fmpq(i, 12), a + b * fmpq(i, 12) * fmpq(k, 12)) for i in range(13) for k in range(13)]
        m = min(ev(P, u, v) / ev(div[name], u, v) for u, v in g)
        nf += 1
        single[0] += check3.positive(P - div[name] * (fmpq(101, 100) * m), a, b) is None
        single[1] += check3.positive(P - div[name] * (fmpq(1, 2) * m), a, b) is not None
say('Sigma of the checkers = Sigma of the text, %d certificates, 20 random points each, largest relative difference %.0e' % (len(sys.argv) - 1, worst), worst < 1e-5)
say('single functions C_*, S_*: %d; lowered by 1.01 min: %d refused; lowered by 0.5 min: %d accepted' % (nf, single[0], single[1]), single[0] == nf == single[1])
sys.exit(1 if bad else 0)
