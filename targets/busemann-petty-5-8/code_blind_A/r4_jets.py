"""Jet recursion for (BP5) bodies of revolution in R^4 (R3, R4).

Meridian near the equator:  x = X(y) = R + sum_{k>=1} a_k y^{2k},   a_1 = -1/(2 r_e)
Meridian near the pole:     y = Y(x) = Z + sum_{k>=1} b_k x^{2k},   b_1 = -1/(2 r_p)
(BP5) in R^4  <=>  G(s) H(s) = Z R^3 s on [0,1],  G(s) = int_0^s g,  g(z) = rho(arccos z)^3,  H(s) = h(arcsin s).
Relation (i)  (s -> 0):  (G(s)/s) * H(s) = Z R^3          [G/s from the equator jet, H from the pole jet]
Relation (ii) (s = cos(beta) -> 1):  (Z R^2 - int_0^beta rho(psi)^3 sin(psi) dpsi) * h(pi/2 - beta) = Z R^3 cos(beta)
                                                         [rho near the pole from the pole jet, h near the equatorial normal from
                                                          the equator jet]
Part A (structure, all unknowns symbolic, low order): which unknowns enter each Taylor coefficient of (i), (ii), and the pivot
        derivative.  Part B (sequential exact solve, higher order): solve in the order r_e, r_p, a_2, b_2, a_3, ... and compare with
        the ellipse jets.
"""
import sys
import random
import sympy as sp

z, b, s, al, ps, yv, xv = sp.symbols('z beta s alpha psi y x')


def trunc(expr, var, M):
    p = sp.Poly(sp.expand(expr), var)
    return sum((c * var ** d for (d,), c in p.terms() if d <= M), sp.Integer(0))


_ser_cache = {}


def ser(f, var, M):
    key = (f, var, M)
    if key not in _ser_cache:
        _ser_cache[key] = sp.series(f, var, 0, M + 1).removeO()
    return _ser_cache[key]


def relations(R, Z, a, bb, M):
    """a[1..], bb[1..] coefficient lists (a[0], bb[0] unused); returns Poly objects of relations (i) in s and (ii) in beta,
    both valid up to order M (even)."""
    Na, Nb = len(a) - 1, len(bb) - 1
    X = lambda y: R + sum(a[k] * y ** (2 * k) for k in range(1, Na + 1))
    Xp = lambda y: sum(2 * k * a[k] * y ** (2 * k - 1) for k in range(1, Na + 1))
    Y = lambda x: Z + sum(bb[k] * x ** (2 * k) for k in range(1, Nb + 1))
    Yp = lambda x: sum(2 * k * bb[k] * x ** (2 * k - 1) for k in range(1, Nb + 1))
    re = -1 / (2 * a[1])
    rp = -1 / (2 * bb[1])
    it = M // 2 + 2
    # (E1) rho near the equator as a function of z: X(rho z) = rho sqrt(1 - z^2)
    inv = ser(1 / sp.sqrt(1 - z ** 2), z, M)
    rho = sp.Integer(1) * R
    for _ in range(it):
        rho = trunc(trunc(X(rho * z), z, M) * inv, z, M)
    g = sp.Poly(trunc(rho ** 3, z, M), z)
    Phi = sum(g.coeff_monomial(z ** j) / (j + 1) * s ** j for j in range(M + 1))          # G(s)/s
    # (E2) h(pi/2 - beta): X'(y) cos(beta) + sin(beta) = 0
    tb, cb, sb = ser(sp.tan(b), b, M), ser(sp.cos(b), b, M), ser(sp.sin(b), b, M)
    y = re * tb
    for _ in range(it):
        y = trunc(re * (tb + Xp(y) + y / re), b, M)       # solves X'(y) = -tan b, using 2 a_1 = -1/r_e
    he = trunc(X(y) * cb + y * sb, b, M)
    # (P1) rho near the pole: rho cos psi = Y(rho sin psi)
    sp_ = ser(sp.sin(ps), ps, M)
    secp = ser(1 / sp.cos(ps), ps, M)
    rq = sp.Integer(1) * Z
    for _ in range(it):
        rq = trunc(trunc(Y(trunc(rq * sp_, ps, M)), ps, M) * secp, ps, M)
    J = trunc(sp.integrate(trunc(trunc(rq ** 3, ps, M) * sp_, ps, M), (ps, 0, b)), b, M)
    # (P2) h(alpha) near alpha = 0: Y'(x) cos(alpha) + sin(alpha) = 0
    ta, ca, sa = ser(sp.tan(al), al, M), ser(sp.cos(al), al, M), ser(sp.sin(al), al, M)
    x = rp * ta
    for _ in range(it):
        x = trunc(rp * (ta + Yp(x) + x / rp), al, M)
    hp = trunc(x * sa + Y(x) * ca, al, M)
    H = trunc(hp.subs(al, ser(sp.asin(s), s, M)), s, M)
    eq1 = sp.Poly(trunc(Phi * H, s, M) - Z * R ** 3, s)
    eq2 = sp.Poly(trunc((Z * R ** 2 - J) * he, b, M) - Z * R ** 3 * cb, b)
    return eq1, eq2


def ellipse_jets(R, Z, N):
    Xe = sp.Poly(ser(R * sp.sqrt(1 - yv ** 2 / Z ** 2), yv, 2 * N), yv)
    Ye = sp.Poly(ser(Z * sp.sqrt(1 - xv ** 2 / R ** 2), xv, 2 * N), xv)
    return ([None] + [Xe.coeff_monomial(yv ** (2 * k)) for k in range(1, N + 1)],
            [None] + [Ye.coeff_monomial(xv ** (2 * k)) for k in range(1, N + 1)])


def part_A(R, Z, N):
    print(f"--- Part A: structure, R={R}, Z={Z}, all unknowns symbolic, N={N}")
    A = [None] + list(sp.symbols('a1:%d' % (N + 2)))
    B = [None] + list(sp.symbols('b1:%d' % (N + 2)))
    eq1, eq2 = relations(R, Z, A, B, 2 * N)
    ae, be = ellipse_jets(R, Z, N + 1)
    ell = {A[k]: ae[k] for k in range(1, N + 2)}
    ell.update({B[k]: be[k] for k in range(1, N + 2)})
    re, rp = Z ** 2 / R, R ** 2 / Z
    for k in range(1, N + 1):
        c2 = eq2.coeff_monomial(b ** (2 * k))
        fs = sorted(c2.free_symbols, key=str)
        piv = sp.simplify(sp.diff(c2, A[k]).subs(ell))
        pred = Z * R ** 2 * re ** (2 * k) if k > 1 else None
        print(f"  (ii) beta^{2*k}: symbols {fs}; d/da{k} at ellipse = {piv}"
              + (f" ; predicted Z R^2 r_e^{2*k} = {pred}" if pred is not None else "")
              + f" ; value at ellipse = {sp.simplify(c2.subs(ell))}")
        c1 = eq1.coeff_monomial(s ** (2 * k))
        fs = sorted(c1.free_symbols, key=str)
        piv = sp.simplify(sp.diff(c1, B[k]).subs(ell))
        pred = R ** 3 * rp ** (2 * k) if k > 1 else None
        print(f"  (i)  s^{2*k}:    symbols {fs}; d/db{k} at ellipse = {piv}"
              + (f" ; predicted R^3 r_p^{2*k} = {pred}" if pred is not None else "")
              + f" ; value at ellipse = {sp.simplify(c1.subs(ell))}")
    sys.stdout.flush()


def part_B(R, Z, N, seed=0):
    print(f"--- Part B: sequential exact solve, R={R}, Z={Z}, N={N}")
    rnd = random.Random(seed)
    ae, be = ellipse_jets(R, Z, N + 1)
    known_a, known_b = [None], [None]
    u = sp.Symbol('u')
    for k in range(1, N + 1):
        # relation (ii) at beta^{2k}: unknown a_k; higher unknowns set to random rationals (must not matter)
        for trial in range(2):
            junk_a = [sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 9)) for _ in range(2)]
            junk_b = [sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 9)) for _ in range(2)]
            aa = known_a + [u] + junk_a
            bl = known_b + ([sp.Rational(-1, 2)] if k == 1 else []) + junk_b if k == 1 else known_b + junk_b
            if k == 1:
                bl = [None, sp.Rational(-1, 7)] + junk_b      # b_1 arbitrary: must not enter (ii) at beta^2
            eq1, eq2 = relations(R, Z, aa, bl, 2 * k)
            num = sp.numer(sp.together(eq2.coeff_monomial(b ** (2 * k))))
            roots = [r for r in sp.solve(num, u) if r.is_real and (k > 1 or r < 0)]
            if trial == 0:
                r0 = roots
            else:
                assert roots == r0, ("higher unknowns matter?", roots, r0)
        assert len(r0) == 1, r0
        known_a.append(r0[0])
        print(f"  a_{k} = {r0[0]}   (ellipse {ae[k]}, equal {sp.simplify(r0[0] - ae[k]) == 0}; "
              f"deg in a_{k}: {sp.degree(num, u)})")
        # relation (i) at s^{2k}: unknown b_k
        for trial in range(2):
            junk_a = [sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 9)) for _ in range(2)]
            junk_b = [sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 9)) for _ in range(2)]
            aa = known_a + junk_a
            bl = known_b + [u] + junk_b
            eq1, eq2 = relations(R, Z, aa, bl, 2 * k)
            num = sp.numer(sp.together(eq1.coeff_monomial(s ** (2 * k))))
            roots = [r for r in sp.solve(num, u) if r.is_real and (k > 1 or r < 0)]
            if trial == 0:
                r0 = roots
            else:
                assert roots == r0, ("higher unknowns matter?", roots, r0)
        assert len(r0) == 1, r0
        known_b.append(r0[0])
        print(f"  b_{k} = {r0[0]}   (ellipse {be[k]}, equal {sp.simplify(r0[0] - be[k]) == 0}; "
              f"deg in b_{k}: {sp.degree(num, u)})")
        sys.stdout.flush()


if __name__ == "__main__":
    part_A(sp.Integer(2), sp.Integer(3), 3)
    part_B(sp.Integer(2), sp.Integer(3), 6)
    part_B(sp.Integer(5), sp.Integer(2), 5, seed=1)
