# Curated by Paata Ivanisvili
# Independent checks for multiples15.py:
# (1) at random real t, the exact expressions for the sides, l_chi and A agree with floating-point geometry;
# (2) every Groebner basis of size 1 is {1} (no solutions at all);
# (3) every reported solution satisfies all equations exactly, and the list of solutions is complete
#     (all roots y of the eliminant in Q(sqrt2), then all common roots x).
import itertools, random, cmath, math
import sympy as sp
from multiples15 import solve_shape, x, y, r2, r3, Q2

SETS = [(15, 90, 120, 135), (30, 45, 120, 165), (45, 60, 105, 150), (60, 75, 90, 135)]
random.seed(1)
for S in SETS:
    for perm in ((S[1], S[2], S[3]), (S[1], S[3], S[2]), (S[2], S[1], S[3])):
        a = (S[0],) + perm
        s, A, info, zero, nz = solve_shape(a)
        d = [0]
        for j in range(1, 4):
            d.append(d[-1] + 180 - a[j])
        worst = 0
        for k in range(3):
            xv, yv = random.uniform(-2, 2), random.uniform(-2, 2)
            sub = {x: xv, y: yv, r2: math.sqrt(2), r3: math.sqrt(3)}
            sv = [float(q.subs(sub)) for q in s]
            z = sum(q * cmath.exp(1j * math.radians(e)) for q, e in zip(sv, d))
            P, ar = 0, 0
            for q, e in zip(sv, d):
                N = P + q * cmath.exp(1j * math.radians(e))
                ar += (P.conjugate() * N).imag / 2 if isinstance(P, complex) else (complex(P).conjugate() * N).imag / 2
                P = N
            worst = max(worst, abs(z), abs(4 * ar / math.sqrt(3) - float(A.subs(sub))))
            for (re, im, N2, E), e in zip(info, (3, 9)):
                l = sum(q * cmath.exp(1j * math.radians(e * f)) for q, f in zip(sv, d))
                worst = max(worst, abs(l - complex(float(re.subs(sub)), float(im.subs(sub)))))
        G = sp.groebner(nz, x, y, domain=Q2, order='lex')
        ex = [sp.simplify(g) for g in G.exprs]
        msg = f'{a}: max numerical error {worst:.1e}; '
        if len(ex) == 1:
            msg += 'basis {1}: no solutions' if ex[0].is_number and ex[0] != 0 else f'basis {ex}: POSITIVE-DIMENSIONAL'
        else:
            last = sp.Poly(ex[-1], y, extension=sp.sqrt(2))
            facs = sp.factor_list(last.as_expr(), y, extension=sp.sqrt(2))[1]
            lin = [f for f, m in facs if sp.Poly(f, y, extension=sp.sqrt(2)).degree() == 1]
            msg += f'eliminant factors (degrees) {[sp.Poly(f, y, extension=sp.sqrt(2)).degree() for f, m in facs]}; '
            sols = []
            for f in lin:
                fp = sp.Poly(f, y, extension=sp.sqrt(2))
                y0 = sp.radsimp(-fp.coeff_monomial(1) / fp.coeff_monomial(y))
                gs = [sp.Poly(sp.expand(g.subs(y, y0)), x, extension=sp.sqrt(2)) for g in ex]
                gs = [g for g in gs if not g.is_zero]
                assert gs, 'free x'
                h = gs[0]
                for g in gs[1:]:
                    h = sp.gcd(h, g)
                for f2, m2 in sp.factor_list(h.as_expr(), x, extension=sp.sqrt(2))[1]:
                    q2 = sp.Poly(f2, x, extension=sp.sqrt(2))
                    if q2.degree() == 1:
                        sols.append((sp.radsimp(-q2.coeff_monomial(1) / q2.coeff_monomial(x)), y0))
                    elif q2.degree() > 1:
                        msg += f'(x of degree {q2.degree()} for y={y0}) '
            for x0, y0 in sols:
                vals = [sp.simplify(q.subs({x: x0, y: y0})) for q in nz]
                assert all(sp.simplify(v.as_expr() if isinstance(v, sp.Poly) else v) == 0 for v in vals)
                sv = [float(q.subs({x: x0, y: y0, r2: sp.sqrt(2), r3: sp.sqrt(3)})) for q in s]
                msg += f' solution t={sp.nsimplify(x0 + y0 * sp.sqrt(3))}, sides {[round(v, 4) for v in sv]}, positive: {all(v > 1e-9 for v in sv)};'
        print(msg, flush=True)
