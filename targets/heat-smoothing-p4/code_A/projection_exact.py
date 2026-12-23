# Curated by Paata Ivanisvili
# Exact certificates: functions f on R^2 (finite Hermite sums with integer coefficients) for which EVERY one-dimensional
# projection f_theta = E[f | <X, theta>] has a larger ratio than f, for p = 2 and p = 4.
#   R_p(f) = E |f|^{p-2} f Lf / E |f|^p.
# With integer Hermite polynomials He_a: E[He_a(X) He_b(Y) | X cos + Y sin = t] = cos^a sin^b He_{a+b}(t), so for
# f = sum c_ab He_a(x) He_b(y), f_theta = sum_n s_n(C, S) He_n, s_n = sum_{a+b=n} c_ab C^a S^b, C = cos, S = sin.
# Search in floating point over small integer coefficients, then certify with exact integers and Sturm's theorem.
import sys
import itertools
from fractions import Fraction
import numpy as np
import sympy as sp
from scipy.special import roots_hermitenorm

p = int(sys.argv[1])
ntrial = int(sys.argv[2])
seed = int(sys.argv[3])
rng = np.random.default_rng(seed)
MAXN = 6 if p == 2 else 5

# exact moments E He_{n1} ... He_{nk} of one variable
u = sp.symbols('u')
He = [sp.Integer(1), u]
for n in range(1, MAXN + 1):
    He.append(sp.expand(u * He[n] - n * He[n - 1]))
dfact = [1]
for j in range(1, 4 * MAXN + 2):
    dfact.append(dfact[-1] * (2 * j - 1))


def gauss_int(poly):
    P = sp.Poly(poly, u)
    s = 0
    for (k,), c in P.terms():
        if k % 2 == 0:
            s += int(c) * dfact[k // 2]
    return s


mom = {}


def moment(*ns):
    key = tuple(sorted(ns))
    if key not in mom:
        mom[key] = gauss_int(sp.expand(sp.prod([He[n] for n in key])))
    return mom[key]


# integer basis elements of level n (Wick-ordered harmonic / radial polynomials), as dicts {(a, b): c}
def wick(poly_xy):
    # Hermite coefficients of the Wick ordering of a homogeneous polynomial: x^a y^b -> He_a(x) He_b(y)
    x, y = sp.symbols('x y')
    return {(int(a), int(b)): int(c) for (a, b), c in sp.Poly(sp.expand(poly_xy), x, y).terms()}


x, y = sp.symbols('x y')
z = x + sp.I * y
BASIS = {}
for n in range(1, MAXN + 1):
    BASIS[n] = []
    for k in range(n % 2, n + 1, 2):
        q = sp.expand((z ** k) * (x ** 2 + y ** 2) ** ((n - k) // 2))
        re, im = sp.expand(sp.re(q.subs({x: sp.Symbol('X', real=True), y: sp.Symbol('Y', real=True)}))), None
        X, Y = sp.Symbol('X', real=True), sp.Symbol('Y', real=True)
        re = sp.expand(sp.re(sp.expand(((X + sp.I * Y) ** k) * (X ** 2 + Y ** 2) ** ((n - k) // 2))))
        im = sp.expand(sp.im(sp.expand(((X + sp.I * Y) ** k) * (X ** 2 + Y ** 2) ** ((n - k) // 2))))
        BASIS[n].append(wick(re.subs({X: x, Y: y})))
        if k > 0:
            BASIS[n].append(wick(im.subs({X: x, Y: y})))


def combine(coeffs):
    c = {}
    for (n, i), v in coeffs.items():
        if v:
            for ab, w in BASIS[n][i].items():
                c[ab] = c.get(ab, 0) + v * w
    return {k: v for k, v in c.items() if v}


# floating point evaluation
Q = 2 * MAXN * (p // 2) + 1
gx, gw = roots_hermitenorm(Q)
gw = gw / gw.sum()
Hv = np.zeros((Q, MAXN + 1)); Hv[:, 0] = 1; Hv[:, 1] = gx
for a in range(1, MAXN):
    Hv[:, a + 1] = gx * Hv[:, a] - a * Hv[:, a - 1]
W = np.outer(gw, gw)
ths = np.linspace(0, np.pi, 361)[:-1]
Cs, Ss = np.cos(ths), np.sin(ths)


def fl(c):
    f = np.zeros((Q, Q)); g = np.zeros((Q, Q)); s = np.zeros((len(ths), MAXN + 1))
    for (a, b), v in c.items():
        t = v * np.outer(Hv[:, a], Hv[:, b]); f += t; g += (a + b) * t
        s[:, a + b] += v * Cs ** a * Ss ** b
    R = (W * f ** (p - 1) * g).sum() / (W * f ** p).sum()
    F = s @ Hv.T; G = (s * np.arange(MAXN + 1)) @ Hv.T
    num = (gw * F ** (p - 1) * G).sum(1); den = (gw * F ** p).sum(1)
    ok = den > 1e-9 * den.max()
    return R, (num[ok] / den[ok]).min()


# exact certificate
def exact(c):
    keys = list(c)
    if p == 2:
        D = sum(v * v * sp.factorial(a) * sp.factorial(b) for (a, b), v in c.items())
        Nn = sum((a + b) * v * v * sp.factorial(a) * sp.factorial(b) for (a, b), v in c.items())
    else:
        D = Nn = 0
        for q in itertools.product(keys, repeat=4):
            m = moment(*[k[0] for k in q]) * moment(*[k[1] for k in q])
            if m:
                v = c[q[0]] * c[q[1]] * c[q[2]] * c[q[3]] * m
                D += v
                Nn += (q[3][0] + q[3][1]) * v
    r = Fraction(int(Nn), int(D))
    C, S = sp.symbols('C S')
    top = max(a + b for a, b in keys)
    s = {}
    for (a, b), v in c.items():
        s[a + b] = s.get(a + b, 0) + v * C ** a * S ** b
    lev = sorted(s)
    G = 0
    if p == 2:
        for n in lev:
            G += (n - sp.Rational(r.numerator, r.denominator)) * sp.factorial(n) * s[n] ** 2 * (C ** 2 + S ** 2) ** (top - n)
    else:
        for q in itertools.product(lev, repeat=4):
            m = moment(*q)
            if m:
                G += (sp.Rational(sum(q), 4) - sp.Rational(r.numerator, r.denominator)) * m * s[q[0]] * s[q[1]] * s[q[2]] * s[q[3]] * (C ** 2 + S ** 2) ** (2 * top - sum(q) // 2)
    G = sp.expand(G)
    g1 = sp.Poly(G.subs(S, 1), C)
    lead = sp.Poly(G, C, S).coeff_monomial(C ** g1.degree()) if False else sp.simplify(G.subs({C: 1, S: 0}))
    roots = sp.Poly(g1, C).count_roots()
    pos = g1.eval(0) > 0 and lead > 0 and roots == 0
    return r, bool(pos), roots, sp.simplify(g1.eval(0)), lead


found = []
levels = list(range(1, MAXN + 1))
for t in range(ntrial):
    chosen = sorted(rng.choice(levels, size=rng.integers(2, 4), replace=False))
    coeffs = {}
    for n in chosen:
        for i in range(len(BASIS[n])):
            if rng.random() < 0.5:
                coeffs[(n, i)] = int(rng.integers(-4, 5))
    c = combine(coeffs)
    if len({a + b for a, b in c}) < 2:
        continue
    R, m = fl(c)
    if m > R * (1 + 1e-3):
        size = sum(abs(v) for v in c.values()) + 3 * len(c)
        found.append((size, m / R, dict(c), coeffs))
found.sort(key=lambda t: t[0])
print("p=%d: %d float candidates among %d" % (p, len(found), ntrial))
for size, ratio, c, coeffs in found[:3]:
    r, ok, roots, at0, lead = exact(c)
    print("candidate: f = " + " + ".join("%d He_%d(x)He_%d(y)" % (v, a, b) for (a, b), v in sorted(c.items())))
    print("   exact R_%d(f) = %s = %.6f; float min over directions / R = %.6f" % (p, r, float(r), ratio))
    print("   certificate: sum(level - R) positive for every direction: %s (real roots %d, value at S=1,C=0: %s, C=1,S=0: %s)" % (ok, roots, at0 if len(str(at0)) < 60 else 'positive' if at0 > 0 else at0, lead if len(str(lead)) < 60 else 'positive' if lead > 0 else lead))
