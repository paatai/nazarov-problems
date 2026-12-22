# Curated by Paata Ivanisvili
# Quadrilaterals whose angles are multiples of 15 degrees, n odd.  Characters chi = u^3 and u^9 on the directions
# (multiples of 15 degrees) have values in the 8th roots of unity and chi(e^{i60}) = -1.  With a = P - conj(R)
# (nonzero for odd n) a*l is real, and L^2/|l|^2 = (|P|^2-|R|^2)^2/(9|a|^2).  Hence, with K = Q(sqrt2, sqrt3),
#   (E) [Im l : Re l] is a point of P^1(Q(sqrt2)),   (F) A/|l|^2 lies in Q(sqrt2), where L^2 = n*A(sides).
# Sides: s_3 = 1, s_4 = t.  If Im l/Re l is not constant, (E) gives t = x + y*sqrt3 with x, y in Q(sqrt2).
# (E) and (F) for both characters are polynomial equations in x, y over Q(sqrt2); we solve them exactly.
import itertools, sys, math
import sympy as sp

x, y, r2, r3 = sp.symbols('x y r2 r3')
Q2 = sp.QQ.algebraic_field(sp.sqrt(2))
HALF = sp.Rational(1, 2)
COS = {0: 1, 15: (r2 * r3 + r2) / 4, 30: r3 / 2, 45: r2 / 2, 60: HALF, 75: (r2 * r3 - r2) / 4, 90: 0}
INV_SIN = {15: r2 * r3 + r2, 30: sp.Integer(2), 45: r2, 60: 2 * r3 / 3, 75: r2 * r3 - r2, 90: sp.Integer(1)}


def cs(d):
    d %= 360
    if d <= 90:
        return sp.sympify(COS[d]), sp.sympify(COS[90 - d])
    if d <= 180:
        c, s = cs(180 - d)
        return -c, s
    c, s = cs(d - 180)
    return -c, -s


def inv_sin(d):
    d %= 180
    return INV_SIN[d if d <= 90 else 180 - d]


def red(e):
    p = sp.Poly(sp.expand(e), r3)
    p = sp.rem(p, sp.Poly(r3 ** 2 - 3, r3))
    q = sp.expand(p.as_expr())
    q = sp.rem(sp.Poly(q, r2), sp.Poly(r2 ** 2 - 2, r2)).as_expr()
    return sp.expand(q)


def tau(e):
    return sp.expand(e).subs(r3, -r3)


def odd_part(e):
    e = red(e)
    c = sp.Poly(e, r3)
    assert sp.expand(c.coeff_monomial(1)) == 0
    return sp.expand(c.coeff_monomial(r3)).subs(r2, sp.sqrt(2))


def solve_shape(a, verbose=True):
    d = [0]
    for j in range(1, 4):
        d.append(d[-1] + 180 - a[j])
    t = x + y * r3
    C = [cs(q) for q in d]
    s3, s4 = sp.Integer(1), t
    s2 = red(-(C[2][1] * s3 + C[3][1] * s4) * inv_sin(d[1]))
    s1 = red(-(s2 * C[1][0] + s3 * C[2][0] + s4 * C[3][0]))
    s = [s1, s2, s3, s4]
    pts, X, Y = [], sp.Integer(0), sp.Integer(0)
    for sj, (co, si) in zip(s, C):
        pts.append((X, Y))
        X, Y = red(X + sj * co), red(Y + sj * si)
    assert red(X) == 0 and red(Y) == 0
    area2 = sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1] for i in range(4))
    A = red(area2 * 2 * r3 / 3)              # A = 4*area/sqrt3 = (2/sqrt3)*(2*area)
    eqs, info = [], []
    for e in (3, 9):
        re = red(sum(sj * cs(e * q)[0] for sj, q in zip(s, d)))
        im = red(sum(sj * cs(e * q)[1] for sj, q in zip(s, d)))
        E = odd_part(im * tau(re) - tau(im) * re)
        N2 = red(re ** 2 + im ** 2)
        F = odd_part(A * tau(N2) - tau(A) * N2)
        info.append((re, im, N2, E))
        eqs += [E, F]
    polys = [sp.Poly(q, x, y, domain=Q2) for q in eqs]
    zero = [p.is_zero for p in polys]
    nz = [p for p in polys if not p.is_zero]
    return s, A, info, zero, nz


if __name__ == '__main__':
    sets = [(15, 90, 120, 135), (30, 45, 120, 165), (45, 60, 105, 150), (60, 75, 90, 135)]
    for S in sets:
        for perm in ((S[1], S[2], S[3]), (S[1], S[3], S[2]), (S[2], S[1], S[3])):
            a = (S[0],) + perm
            s, A, info, zero, nz = solve_shape(a)
            print(a, 'identically zero equations (E3,F3,E9,F9):', zero, flush=True)
            G = sp.groebner(nz, x, y, domain=Q2, order='lex')
            print('   Groebner basis size', len(G.exprs), 'zero-dimensional', G.is_zero_dimensional, flush=True)
            if G.is_zero_dimensional:
                last = sp.Poly(G.exprs[-1], y, domain=Q2)
                sols = []
                for fac, mult in sp.factor_list(last.as_expr(), y, extension=sp.sqrt(2))[1]:
                    fp = sp.Poly(fac, y, extension=sp.sqrt(2))
                    if fp.degree() == 1:
                        y0 = sp.nsimplify(sp.simplify(-fp.coeff_monomial(1) / fp.coeff_monomial(y)))
                        rest = [sp.Poly(g.subs(y, y0), x, extension=sp.sqrt(2)) for g in G.exprs]
                        rest = [q for q in rest if not q.is_zero]
                        g = rest[0]
                        for q in rest[1:]:
                            g = sp.gcd(g, q)
                        for f2, m2 in sp.factor_list(g.as_expr(), x, extension=sp.sqrt(2))[1]:
                            f2 = sp.Poly(f2, x, extension=sp.sqrt(2))
                            if f2.degree() == 1:
                                x0 = sp.simplify(-f2.coeff_monomial(1) / f2.coeff_monomial(x))
                                sols.append((x0, y0))
                print('   solutions with x, y in Q(sqrt2):', len(sols))
                for x0, y0 in sols:
                    sub = {x: x0, y: y0, r2: sp.sqrt(2), r3: sp.sqrt(3)}
                    vals = [sp.simplify(q.subs(sub)) for q in s]
                    fv = [float(v) for v in vals]
                    pos = all(v > 1e-12 for v in fv)
                    print('     t =', sp.simplify(x0 + y0 * sp.sqrt(3)), 'sides', [round(v, 5) for v in fv], 'admissible' if pos else 'not positive')
                    if pos:
                        for (re, im, N2, E), e in zip(info, (3, 9)):
                            nn = sp.simplify(N2.subs(sub))
                            if sp.simplify(nn) == 0:
                                print('       |l|^2 = 0 for chi = u^%d: impossible' % e)
                                continue
                            print('       chi=u^%d: A/|l|^2 =' % e, sp.nsimplify(sp.radsimp(sp.simplify(A.subs(sub) / nn))))
