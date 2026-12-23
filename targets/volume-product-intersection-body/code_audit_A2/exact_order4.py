"""Exact expansion (rational arithmetic) of D(K_t) and D(IK_t) to the order t^4 for bodies of revolution in R^n with
log rho = t P_4 + t^2 (w2 P_2 + w6 P_6 + w8 P_8), z = cos(angle to the axis).
psi = phi + p^2/2 + p^2 q/2 + (p^2 q^2/2 + p^3 r/6 - p^4/12) + O(t^5), p, q, r = first three derivatives of phi in the angle.
Result: D(IK_t)/D(K_t) = (3/(n+1))^2 + beta t^2 + O(t^3), beta a quadratic polynomial in w.  Own code of the audit."""
import sympy as sp
import sys
z, w2, w6, w8 = sp.symbols('z w2 w6 w8')
Z2 = sp.Poly(1 - z ** 2, z, domain=sp.QQ[w2, w6, w8])
one = sp.Poly(1, z, domain=sp.QQ[w2, w6, w8]); zz = sp.Poly(z, z, domain=sp.QQ[w2, w6, w8])
O = 4


class S:                                            # truncated power series in t with polynomial coefficients
    def __init__(s, c): s.c = (c + [one * 0] * (O + 1))[:O + 1]
    def __add__(a, b): return S([x + y for x, y in zip(a.c, b.c)])
    def __mul__(a, b):
        if not isinstance(b, S): return S([x * b for x in a.c])
        r = [one * 0] * (O + 1)
        for i, x in enumerate(a.c):
            if not x.is_zero:
                for j in range(O + 1 - i):
                    if not b.c[j].is_zero: r[i + j] = r[i + j] + x * b.c[j]
        return S(r)
    def map(s, f): return S([f(x) for x in s.c])


def exp(X):                                         # X without constant term
    r, p = S([one]), S([one])
    for k in range(1, O + 1):
        p = p * X; r = r + p * sp.Rational(1, sp.factorial(k))
    return r


def log1(X):                                        # log(1+X)
    r, p = S([]), S([one])
    for k in range(1, O + 1):
        p = p * X; r = r + p * sp.Rational((-1) ** (k + 1), k)
    return r


def even(p, f):                                     # sum c_{2k} z^{2k} -> sum c_{2k} f(k)
    r = 0
    for (k,), c in p.terms():
        assert k % 2 == 0 or c == 0
        r = r + f(k // 2) * c
    return r


def run(n):
    df = lambda k, m: sp.Rational(sp.prod([2 * i - 1 for i in range(1, k + 1)]), sp.prod([m + 2 * i for i in range(k)]))
    E = lambda p: even(p, lambda k: df(k, n))                                     # mean over S^{n-1}
    R = lambda p: sum((Z2 ** (kk[0] // 2) * (df(kk[0] // 2, n - 1) * c) for kk, c in p.terms()), one * 0)   # mean over the subsphere
    P = [one, zz]
    for k in range(1, 8): P.append((zz * P[k] * (2 * k + n - 2) - P[k - 1] * k) * sp.Rational(1, k + n - 2))
    phi = S([one * 0, P[4], P[2] * w2 + P[6] * w6 + P[8] * w8])

    def deficit(f):
        d = f.map(lambda x: x.diff(z)); d2 = d.map(lambda x: x.diff(z))
        q = d2 * Z2 + d * (-zz)
        p2 = d * d * Z2
        p3r = q.map(lambda x: x.diff(z)) * d * d * d * (Z2 * Z2)
        h = sp.Rational(1, 2)
        psi = f + p2 * h + p2 * q * h + p2 * q * q * h + p3r * sp.Rational(1, 6) + p2 * p2 * sp.Rational(-1, 12)
        def logmean(X):                             # log E e^X as a series with constant coefficients
            e = exp(X).map(lambda x: sp.Poly(E(x), z, domain=sp.QQ[w2, w6, w8])); e.c[0] = one * 0
            return log1(e)
        D = logmean(f * n) + logmean(psi * (-n))
        return [sp.expand(-x.as_expr()) for x in D.c]
    e = exp(phi * (n - 1)).map(R); e.c[0] = one * 0
    a = log1(e)
    DK, DI = deficit(phi), deficit(a)
    m2 = sp.Rational(9, (n + 1) ** 2)
    assert DK[0] == DK[1] == DI[0] == DI[1] == 0 and sp.simplify(DI[2] - m2 * DK[2]) == 0
    assert sp.expand(DI[3] - m2 * DK[3]) == 0       # the third order cancels
    beta = sp.expand((DI[4] - m2 * DK[4]) / DK[2])
    sol = sp.solve([sp.diff(beta, v) for v in (w6, w8)], [w6, w8], dict=True)[0]
    bm = sp.factor(sp.expand(beta.subs(sol)))
    print(f"n={n}: D(K_t) = {DK[2]} t^2 + ..., third order of D(IK_t) - (3/(n+1))^2 D(K_t) is 0")
    print(f"   beta(w=0) = {beta.subs({w2:0,w6:0,w8:0})} = {float(beta.subs({w2:0,w6:0,w8:0})):.5f};  best w6 = {sp.nsimplify(sol[w6].subs(w2,0))}, w8 = {sp.nsimplify(sol[w8].subs(w2,0))};  max beta = {bm} = {float(bm.subs(w2,0)):.5f}")


for n in (3, 4, 5, 6, 7, 8, 10):
    run(n); sys.stdout.flush()
