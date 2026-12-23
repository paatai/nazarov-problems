"""The coefficient beta of exact_order4.py for general n: w6, w8 are taken as the maximizing values, w2 = 0.
Exact rational arithmetic (fractions) for each listed n; the third order is asserted to cancel."""
from fractions import Fraction as Fr
from math import factorial
O = 4


def padd(a, b):
    r = [Fr(0)] * max(len(a), len(b))
    for i, x in enumerate(a): r[i] += x
    for i, x in enumerate(b): r[i] += x
    return r


def pmul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1) if a and b else []
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] += x * y
    return r


psc = lambda a, c: [x * c for x in a]
pdiff = lambda a: [k * a[k] for k in range(1, len(a))]
Z2 = [Fr(1), Fr(0), Fr(-1)]
sm = lambda A, B: [padd(x, y) for x, y in zip(A, B)]


def ser(*c): return (list(c) + [[]] * (O + 1))[:O + 1]


def smul(A, B):
    r = [[] for _ in range(O + 1)]
    for i, x in enumerate(A):
        if any(x):
            for j in range(O + 1 - i):
                if any(B[j]): r[i + j] = padd(r[i + j], pmul(x, B[j]))
    return r


sc = lambda A, c: [psc(x, c) for x in A]


def sexp(X):
    r, p = ser([Fr(1)]), ser([Fr(1)])
    for k in range(1, O + 1): p = smul(p, X); r = sm(r, sc(p, Fr(1, factorial(k))))
    return r


def slog1(X):
    r, p = ser(), ser([Fr(1)])
    for k in range(1, O + 1): p = smul(p, X); r = sm(r, sc(p, Fr((-1) ** (k + 1), k)))
    return r


def coeffs(n, w6, w8):
    def mom(k, m):
        r = Fr(1)
        for i in range(k): r *= Fr(2 * i + 1, m + 2 * i)
        return r
    E = lambda p: sum((c * mom(k // 2, n) for k, c in enumerate(p) if c), Fr(0))

    def R(p):
        r, q = [], [Fr(1)]
        for k in range(0, len(p), 2):
            r = padd(r, psc(q, p[k] * mom(k // 2, n - 1))); q = pmul(q, Z2)
        return r
    P = [[Fr(1)], [Fr(0), Fr(1)]]
    for k in range(1, 8): P.append(padd(psc([Fr(0)] + P[k], Fr(2 * k + n - 2, k + n - 2)), psc(P[k - 1], Fr(-k, k + n - 2))))
    phi = ser([], P[4], padd(psc(P[6], w6), psc(P[8], w8)))

    def deficit(f):
        d = [pdiff(x) for x in f]; d2 = [pdiff(x) for x in d]
        q = [padd(pmul(x, Z2), psc([Fr(0)] + y, Fr(-1))) for x, y in zip(d2, d)]
        dd = smul(d, d); p2 = [pmul(x, Z2) for x in dd]
        p3r = [pmul(x, pmul(Z2, Z2)) for x in smul([pdiff(x) for x in q], smul(dd, d))]
        h = Fr(1, 2); p2q = smul(p2, q)
        psi = f
        for A, c in ((p2, h), (p2q, h), (smul(p2q, q), h), (p3r, Fr(1, 6)), (smul(p2, p2), Fr(-1, 12))): psi = sm(psi, sc(A, c))
        def lm(X):
            e = [[E(x)] for x in sexp(X)]; e[0] = []
            return slog1(e)
        D = sm(lm(sc(f, Fr(n))), lm(sc(psi, Fr(-n))))
        return [-(x[0] if x else Fr(0)) for x in D]
    e = [R(x) for x in sexp(sc(phi, Fr(n - 1)))]; e[0] = []
    DK, DI = deficit(phi), deficit(slog1(e)); m2 = Fr(9, (n + 1) ** 2)
    assert DI[2] == m2 * DK[2] and DI[3] == m2 * DK[3]
    return (DI[4] - m2 * DK[4]) / DK[2]


def betamax(n):
    """beta is quadratic in (w6,w8): exact maximum from six values"""
    f = lambda a, b: coeffs(n, Fr(a), Fr(b))
    c0 = f(0, 0); a1, a2 = f(1, 0), f(-1, 0); b1, b2 = f(0, 1), f(0, -1); ab = f(1, 1)
    A, a = (a1 + a2) / 2 - c0, (a1 - a2) / 2; B, b = (b1 + b2) / 2 - c0, (b1 - b2) / 2; C = ab - c0 - A - a - B - b
    assert A < 0 and B < 0 and 4 * A * B > C * C
    det = 4 * A * B - C * C; w6 = (-2 * B * a + C * b) / det; w8 = (-2 * A * b + C * a) / det
    return c0 + (a * w6 + b * w8) / 2, w6, w8


if __name__ == "__main__":
    for n in list(range(3, 41)) + [50, 75, 100, 150, 200, 400, 1000]:
        b, w6, w8 = betamax(n)
        print(f"n={n:4d} beta_max = {float(b):.6e}  beta_max*n^2 = {float(b)*n*n:.4f}  positive: {b > 0}   w6 = {float(w6):.4f}, w8 = {float(w8):.4f}")
