"""Curated by Paata Ivanisvili

Proof of Proposition 4.4 of the paper (dimension four) in interval arithmetic.
Usage:  python3 dimension_four.py        (needs mpmath; about 15 seconds)

Notation of Section 4 for n = 4.  For a cell [t0, t1] let r0 = (t0/2)^(1/2), R1 = (5 t1/2)^(1/2), I = [r0, R1],
    b_p = 6 / ((p+1)(p+2)(p+3) e_p),   e_p = p! / (2^p (p/2)! (p/2+1)!)        (p even),
    "p+" :  H_p(x) = x^4 ((x/R1)^p - b_p),        "2-" :  H_*(x) = x^4 (b_2 t0/t1 - (x/R1)^2).
The file dimension_four.json contains for every cell the numbers c, k, c1 = c', k1 = k' and, for each function f in the
list below, a certificate (m0; m1; eta).  By (4.2) it proves E f(rho) <= m0, if eta >= 0 and
    m0 + m1 (x^3 - 1) + sum eta H(x) - f(x) > 0        for all x in I.                                               (1)
    "v":  f = x^4 - 1,    "U":  f = U,    "omega":  f = -omega,    "F":  f = -F  (here m0 = -m < 0).
    "empty":  f = 0 and m0 = -1, that is, there is no isotropic body with t0 <= tau <= t1.
The first cell contains tau = 1.  There F_1(x) >= delta (x-1)^2 is proved instead of (1) for f = -F.

Every inequality g > 0 on I is proved by bisection.  On a small interval X with the midpoint z the program uses the
enclosures g(X) and g(z) + g'(X)(X - z).  Derivatives are computed together with the values (class Jet).
All numbers of the file are read as exact decimal numbers.  C_* and T are rounded up and c_* is rounded down, as Section 4.3 allows.
"""
import json
import os
from fractions import Fraction
from math import factorial

from mpmath import iv, mp, mpf

iv.prec = mp.prec = 64
ZERO, ONE = iv.mpf(0), iv.mpf(1)
NAMES = ("2-", "2+", "6+", "8+", "12+", "20+", "40+")
COUNT = [0, 0]


def num(t):
    """an interval that contains the rational number t"""
    f = Fraction(t)
    return iv.mpf(f.numerator)/iv.mpf(f.denominator)


class Jet:
    """value, first and second derivative with respect to x; numbers are written on the right (jet*number)"""
    __slots__ = "a", "b", "c"

    def __init__(s, a, b=ZERO, c=ZERO):
        s.a, s.b, s.c = a, b, c

    def __add__(s, o):
        return Jet(s.a+o.a, s.b+o.b, s.c+o.c) if isinstance(o, Jet) else Jet(s.a+o, s.b, s.c)

    def __neg__(s):
        return Jet(-s.a, -s.b, -s.c)

    def __sub__(s, o):
        return s+(-o)

    def __mul__(s, o):
        if isinstance(o, Jet):
            return Jet(s.a*o.a, s.a*o.b+s.b*o.a, s.a*o.c+2*s.b*o.b+s.c*o.a)
        return Jet(s.a*o, s.b*o, s.c*o)


def power(X, k):
    """the function x^k on an interval X of positive numbers"""
    if k == 1:
        return Jet(X, ONE)
    p = X**(k-2) if k > 2 else ONE
    return Jet(p*X*X, p*X*k, p*(k*(k-1)))


def b(p):
    e = Fraction(factorial(p), 2**p*factorial(p//2)*factorial(p//2+1))
    return Fraction(6, (p+1)*(p+2)*(p+3))/e


def positive(g, u, v, convex=False):
    """proves g > 0 on [u, v]; with convex=True it proves g'' > 0 on [u, v]"""
    COUNT[1] += 1
    todo = [(mpf(u), mpf(v))]
    while todo:
        u, v = todo.pop()
        COUNT[0] += 1
        X, z = iv.mpf([u, v]), (u+v)/2
        j = g(X)
        if convex:
            if j.c.a > 0:
                continue
        elif j.a.a > 0 or (g(iv.mpf(z)).a+j.b*(X-z)).a > 0:
            continue
        if v-u < mpf(2)**-26:
            return False
        todo += [(u, z), (z, v)]
    return True


class Cell:
    def __init__(s, t0, t1):
        s.t0, s.t1 = Fraction(t0), Fraction(t1)
        s.r0, R1 = iv.sqrt(num(s.t0)/2), iv.sqrt(5*num(s.t1)/2)
        s.lo, s.hi = s.r0.a, R1.b
        s.omega1 = s.omega0(ONE)
        s.coef = {}
        for name in NAMES:
            p = int(name[:-1])
            scale = (2/(5*s.t1))**(p//2)                                   # R1^(-p); rational, since p is even
            s.coef[name] = p, num(scale), num(b(2)*s.t0/s.t1 if name == "2-" else b(p))

    def omega0(s, X):
        """the increasing primitive of (r0 x/(r0+x))^(1/2) in Section 4.4"""
        f = lambda x: iv.sqrt(s.r0)*(iv.sqrt(x*(x+s.r0))-s.r0*iv.log(iv.sqrt(x)+iv.sqrt(x+s.r0)))
        return iv.mpf([f(iv.mpf(X.a)).a, f(iv.mpf(X.b)).b])

    def omega(s, X):
        d = iv.sqrt(s.r0*X/(s.r0+X))
        return Jet(s.omega0(X)-s.omega1, d, d*s.r0/(2*X*(s.r0+X)))

    def H(s, name, X):
        p, q, bp = s.coef[name]
        h = power(X, 4+p)*q-power(X, 4)*bp
        return -h if name == "2-" else h

    def certificate(s, f, m0, cert):
        """proves (1); then E f(rho) <= m0"""
        m1, eta = num(cert["m1"]), [(k, num(e)) for k, e in cert["eta"].items()]
        assert all(k in NAMES and Fraction(e) >= 0 for k, e in cert["eta"].items())

        def g(X):
            r = (power(X, 3)+(-1))*m1+num(m0)
            for k, e in eta:
                r = r+s.H(k, X)*e
            return r-f(X)
        return positive(g, s.lo, s.hi)


def check(q):
    """verifies all inequalities for one cell and returns a line for the output"""
    s = Cell(*q["tau"])
    head = "[%.5f, %.5f]: " % (s.t0, s.t1)
    if "empty" in q:
        assert s.certificate(lambda X: Jet(ZERO), "-1", q["empty"])
        return head+"no isotropic body"
    c, k, c1, k1 = [num(q[x]) for x in ("c", "k", "c1", "k1")]
    y = lambda X: power(X, 3)+(-1)
    Q = lambda X: power(X, 6)+(-1)

    def U(X):
        z = y(X)-Q(X)*c1+(-k1)
        return y(X)*y(X)*num("1/25")+z*z*num("16/225")                    # lambda_4^2 = 1/25, lambda_2^2 - lambda_4^2 = 16/225
    assert s.certificate(lambda X: power(X, 4)+(-1), q["v"]["m0"], q["v"])
    assert s.certificate(U, q["U"]["m0"], q["U"])
    assert s.certificate(lambda X: -s.omega(X), q["omega"]["m0"], q["omega"])
    N, us, Bw = 1+num(q["v"]["m0"]), num(q["U"]["m0"]), num(q["omega"]["m0"])
    M4 = 3*iv.pi/(2*iv.sqrt(iv.mpf(10)))
    a = iv.mpf(min((M4*N/iv.sqrt(num(s.t0))).b, M4.b))                     # a_*, C_* and T are rounded up, c_* is rounded down
    Cs = iv.mpf(((1+2*a+3*a**2+4*a**3)/4).b)
    T = iv.mpf((3*iv.log(N)/4+Cs*us).b)
    cs = iv.mpf((T/(iv.exp(T)-1)).a)
    first = "delta" in q
    slope = iv.sqrt(s.r0/(s.r0+1))/3                                      # omega'(1)/3

    def F(X):
        w = s.omega(X)
        z = w-Q(X)*c+(-k)
        l = w-y(X)*slope if first else w
        return ((w*w+l*Bw)*24-z*z*16)*cs-U(X)*Cs-(power(X, 4)+(-1))*num("3/4")+y(X)
    if first:
        assert s.t0 == 1 and Fraction(q["k"]) == 0 == Fraction(q["k1"]) and Fraction(q["delta"]) > 0
        g = lambda X: F(X)-(power(X, 1)+(-1))*(power(X, 1)+(-1))*num(q["delta"])
        lo, hi = mpf("0.96"), mpf("1.04")                                  # g(1) = g'(1) = 0, and g is convex on [lo, hi]
        assert 0 in g(ONE).a and 0 in g(ONE).b and s.lo < lo < 1 < hi < s.hi
        assert positive(g, lo, hi, convex=True) and positive(g, s.lo, lo) and positive(g, hi, s.hi)
        tail = "F_1(x) >= %s (x-1)^2" % q["delta"]
    else:
        assert Fraction(q["F"]["m0"]) < 0
        assert s.certificate(lambda X: -F(X), q["F"]["m0"], q["F"])
        tail = "E F >= %.5f" % (-Fraction(q["F"]["m0"]))
    return head+"N = %.4f, u_* = %.5f, B_* = %.5f, C_* = %.3f, c_* = %.3f, %s" % (float(N.b), float(us.b), float(Bw.b), float(Cs.b), float(cs.a), tail)


if __name__ == "__main__":
    cells = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dimension_four.json")))["cells"]
    ends = [[Fraction(t) for t in q["tau"]] for q in cells]
    assert ends[0][0] == 1 and ends[-1][1] == 2 and all(e[0] < e[1] for e in ends) and all(e[1] == f[0] for e, f in zip(ends, ends[1:]))
    for i, q in enumerate(cells, 1):
        print("%2d  %s" % (i, check(q)), flush=True)
    print("%d cells cover [1, 2]; all inequalities are proved (%d inequalities, %d small intervals)" % (len(cells), COUNT[1]-2, COUNT[0]))
