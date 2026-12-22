# Curated by Paata Ivanisvili
"""Audit A of N027, Step 4 (concavity of G for fixed m): independent derivation, exact.

m = 1, S = 2Q, w = S sigma, rho = 1+S|f| = S a, y = 1-lambda.  On a segment with constant sign of f let
e = rho' (nonzero), y' = b e/S with |b| <= 1 (this is |dlambda| <= |df|), y sigma' = g e/rho (g is a free real number).
Claim checked here:
   rho G''/e^2 = 2 a b^2 (3 sigma - a sigma^2 - 1/S) - 4 a b y sigma^2 + 4 g (b (3-2 a sigma) - y sigma) - 2 g^2 - 42,
so that after maximizing over g
   rho G''/e^2 <= Phi - 42,  Phi = 2 a b^2 (3 sigma - a sigma^2 - 1/S) - 4 a b y sigma^2 + 2 (b (3-2 a sigma) - y sigma)^2,
and Phi <= 32 for 0 <= a, sigma <= 1, |b|, |y| <= 1.  So G'' <= -10 e^2/rho (the constant 42 could be 32 in this step).

Part 1  symbolic identity (from the definition of G, by differentiation along the segment)
Part 2  exact proof of Phi <= 32 (convexity in b, y, t = a sigma; vertices)
Part 3  the same by interval arithmetic with rational end points on boxes (no convexity used)
"""
from fractions import Fraction as Fr
import sympy as sp

t = sp.symbols('t', real=True)
S, sig, sp1, y, e, b, a, g, f0, F0, F1, K, sgn = sp.symbols('S sigma sigma1 y e b a g f0 F0 F1 K s', real=True)


def part1():
    # sgn = sign of f; |f| = sgn f;  rho = 1+S sgn f, rho' = e, hence f' = sgn e/S
    f = f0 + sgn * e / S * t
    rho = 1 + S * sgn * f
    w = S * (sig + sp1 * t)
    lam = 1 - (y + b * e / S * t)
    m = 1
    G = K * (F0 + F1 * t) + (1 - lam) ** 2 * (3 * w - rho * w ** 2 / (S ** 2 * m) - m) - 42 * m * rho * sp.log(rho)
    G2 = sp.diff(G, t, 2).subs(t, 0)
    G2 = G2.subs(f0, sgn * (S * a - 1) / S)            # rho(0) = S a
    G2 = sp.expand(sp.simplify(G2).subs(sgn, 1)), sp.expand(sp.simplify(G2.subs(sgn, -1)))
    rho0 = S * a
    # y^2 sigma'^2 = g^2 e^2/rho^2, y sigma' = g e/rho
    claim = 2 * a * b ** 2 * (3 * sig - a * sig ** 2 - 1 / S) - 4 * a * b * y * sig ** 2 \
        + 4 * g * (b * (3 - 2 * a * sig) - y * sig) - 2 * g ** 2 - 42
    for G2s in G2:
        val = sp.simplify(sp.expand((rho0 * G2s / e ** 2).subs(sp1, g * e / (rho0 * y))) - claim)
        print('Part 1: rho G\'\'/e^2 - claimed formula =', val)
        assert val == 0
    h = b * (3 - 2 * a * sig) - y * sig
    assert sp.expand(4 * g * h - 2 * g ** 2 - (2 * h ** 2 - 2 * (g - h) ** 2)) == 0
    print('Part 1: 4gh - 2g^2 = 2h^2 - 2(g-h)^2, so the maximum over g is 2h^2')


def part2():
    invS = sp.symbols('u', positive=True)
    Phi = 2 * a * b ** 2 * (3 * sig - a * sig ** 2 - invS) - 4 * a * b * y * sig ** 2 + 2 * (b * (3 - 2 * a * sig) - y * sig) ** 2
    # coefficient of b^2: 2a(3 sigma - a sigma^2 - 1/S) + 2(3-2a sigma)^2 >= 0 (3 sigma - a sigma^2 >= 2 sigma >= 2/S > 1/S): convex in b
    # coefficient of y^2: 2 sigma^2 >= 0: convex in y.  Phi(b,y) = Phi(-b,-y).  So b = 1, y = +-1.
    T = sp.symbols('T')
    s = sp.symbols('sigma', real=True)
    P = sp.expand(Phi.subs({b: 1, y: -1}) + 2 * a * invS)
    N = sp.expand(Phi.subs({b: 1, y: 1}) + 2 * a * invS)
    Pc = 2 * (3 + s) ** 2 - T * (18 + 4 * s) + 6 * T ** 2
    Nc = 2 * (3 - s) ** 2 - T * (18 - 4 * s) + 6 * T ** 2
    assert sp.expand(P - Pc.subs(T, a * sig)) == 0 and sp.expand(N - Nc.subs(T, a * sig)) == 0
    # convex in T on [0, sigma]: end points
    vals = [sp.expand(Pc.subs(T, 0)), sp.expand(Pc.subs(T, s)), sp.expand(Nc.subs(T, 0)), sp.expand(Nc.subs(T, s))]
    print('Part 2: values at the end points T = 0, sigma:', vals)
    # each is a convex quadratic in sigma on [0,1]
    mx = []
    for v in vals:
        assert sp.Poly(v, s).LC() > 0
        mx.append(max(v.subs(s, 0), v.subs(s, 1)))
    print('Part 2: maxima on 0 <= sigma <= 1:', mx, ' so Phi <= 32 - 2a/S')
    assert max(mx) == 32


def imul(x, z):
    c = (x[0] * z[0], x[0] * z[1], x[1] * z[0], x[1] * z[1])
    return (min(c), max(c))


def iadd(*xs):
    return (sum(x[0] for x in xs), sum(x[1] for x in xs))


def isc(c, x):
    return (c * x[0], c * x[1]) if c >= 0 else (c * x[1], c * x[0])


def isq(x):
    lo = Fr(0) if x[0] <= 0 <= x[1] else min(x[0] ** 2, x[1] ** 2)
    return (lo, max(x[0] ** 2, x[1] ** 2))


def part3(n=20):
    """upper bound of Phi with 1/S replaced by 0 (this only increases Phi), b = 1 (convexity in b is not used for |b|<1: b is a box too)"""
    top = Fr(-100)
    boxes = 0
    pts = [Fr(i, n) for i in range(n + 1)]
    bys = [Fr(i, 5) - 1 for i in range(11)]
    for i in range(n):
        A = (pts[i], pts[i + 1])
        for j in range(n):
            Sg = (pts[j], pts[j + 1])
            T = imul(A, Sg)                              # a sigma
            inner = iadd((Fr(3),) * 2, isc(Fr(-1), T))   # 3 - a sigma
            first = imul(isc(Fr(2), A), imul(Sg, inner))
            h1 = iadd((Fr(3),) * 2, isc(Fr(-2), T))
            for kb in range(10):
                B = (bys[kb], bys[kb + 1])
                for ky in range(10):
                    Y = (bys[ky], bys[ky + 1])
                    v = iadd(imul(isq(B), first), isc(Fr(-4), imul(imul(B, Y), imul(T, Sg))),
                             isc(Fr(2), isq(iadd(imul(B, h1), isc(Fr(-1), imul(Y, Sg))))))
                    top = max(top, v[1])
                    boxes += 1
    print('Part 3: %d boxes, rigorous upper bound of Phi: %s = %.4f  (< 42)' % (boxes, top, float(top)))
    assert top < 42


part1()
part2()
part3()
print('e = 0 (f, hence lambda, constant): G\'\' = -2 rho y^2 sigma\'^2 <= 0 (put e = b = 0 in the formula for G\'\')')
print('ALL CHECKS PASSED')
