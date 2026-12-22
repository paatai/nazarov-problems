# Curated by Paata Ivanisvili
# Pentagon (120,60,60,y,300-y), 120 < y < 180, y != 150, n odd.  Then all vertex types are generic, both characters
# chi_w (w = +-1) exist, and N_w l_w = 3L with odd N_w, |N_w| <= n, l_1 = D - s4, l_-1 = D + s4 (see pentagon_case2.py).
# L = 1: D = (3/2)(1/N_1 + 1/N_-1), s4 = (3/2)(1/N_-1 - 1/N_1) > 0, Q = 3/(N_1 N_-1), nA = 1.
# With S = s1 + s3, b = D - S:  s1 s3 = Q - D S + S^2,  2 s1 s5 = 1/n + Q - 2 D S + 2 S^2,  s2 = b + s5,
# and a side of the triangle uses only sides 1 and 2:  a1 s1 + a2 s2 = 1, a1 + a2 <= n.
# We eliminate s1 by resultants (exact rational polynomials in S), take all real roots with 60 digits, and list
# every solution with positive sides and 120 < y < 180; tiny quantities are reported as 'borderline'.
import sys, itertools, cmath, math
import sympy as sp
from mpmath import mp, mpf, polyroots
mp.dps = 60

S, x = sp.symbols('S x')
EPS = mpf(10) ** -30


def solutions(n):
    out, border, systems = [], [], 0
    R = sp.Rational
    for N1, Nm in itertools.product([v for v in range(-n, n + 1) if v % 2], repeat=2):
        l1, lm = R(3, N1), R(3, Nm)
        if not lm > l1:
            continue
        D, s4 = (l1 + lm) / 2, (lm - l1) / 2
        Q = l1 * lm / 3
        E1 = sp.expand(x ** 2 - S * x + S ** 2 - D * S + Q)
        rhs = R(1, n) + Q - 2 * D * S + 2 * S ** 2
        for a1 in range(n + 1):
            for a2 in range(n + 1 - a1):
                if a1 + a2 == 0:
                    continue
                systems += 1
                cand = []
                if a2 == 0:
                    v = R(1, a1)
                    pol = sp.Poly(E1.subs(x, v), S)
                    roots = polyroots([mpf(c.p) / c.q for c in pol.all_coeffs()], maxsteps=400, extraprec=300)
                    for r in roots:
                        if abs(r.imag) < EPS:
                            cand.append((mpf(v.p) / v.q, r.real))
                else:
                    E2 = sp.expand(2 * x * ((1 - a1 * x) / a2 - D + S) - rhs)
                    res = sp.resultant(sp.Poly(E1, x), sp.Poly(E2, x), x) if sp.Poly(E2, x).degree() > 0 else sp.expand(E2.subs(x, 0))
                    pol = sp.Poly(res, S)
                    if pol.is_zero:
                        border.append(('identically zero resultant', N1, Nm, a1, a2))
                        continue
                    cs = pol.all_coeffs()
                    if len(cs) == 1:
                        continue
                    roots = polyroots([mpf(c.p) / c.q for c in cs], maxsteps=400, extraprec=300)
                    e1 = sp.lambdify((x, S), E1, 'mpmath')
                    e2 = sp.lambdify((x, S), E2, 'mpmath')
                    for r in roots:
                        if abs(r.imag) >= EPS:
                            continue
                        r = r.real
                        # common root x of E1(.,r) and E2(.,r): E1 is quadratic in x
                        disc = r ** 2 - 4 * (r ** 2 - mpf(D.p) / D.q * r + mpf(Q.p) / Q.q)
                        if disc < 0:
                            if disc > -EPS:
                                disc = mpf(0)
                            else:
                                continue
                        for sg in (1, -1):
                            xv = (r + sg * mp.sqrt(disc)) / 2
                            if abs(e2(xv, r)) < mpf(10) ** -20:
                                cand.append((xv, r))
                for s1, T in cand:
                    s3 = T - s1
                    b = mpf(D.p) / D.q - T
                    if abs(s1) < EPS:
                        continue
                    s5 = (mpf(1) / n + mpf(Q.p) / Q.q - 2 * mpf(D.p) / D.q * T + 2 * T ** 2) / (2 * s1)
                    s2 = b + s5
                    if abs(a1 * s1 + a2 * s2 - 1) > mpf(10) ** -15:
                        continue
                    sides = [s1, s2, s3, mpf(s4.p) / s4.q, s5]
                    if any(abs(v) < mpf(10) ** -12 for v in sides):
                        border.append((N1, Nm, a1, a2, [float(v) for v in sides]))
                    if min(sides) <= 0:
                        continue
                    W = mp.expjpi(mpf(2) / 3)
                    V = s1 + b * W + s3 * W ** 2
                    d4 = mp.arg(-V) * 180 / mp.pi
                    y = (60 - d4) % 360
                    assert abs(abs(V) - mpf(s4.p) / s4.q) < mpf(10) ** -20
                    if abs(y - 120) < 1e-10 or abs(y - 180) < 1e-10 or abs(y - 150) < 1e-10:
                        border.append((N1, Nm, a1, a2, 'y', float(y)))
                    if 120 < y < 180:
                        out.append((N1, Nm, a1, a2, [round(float(v), 6) for v in sides], round(float(y), 5)))
    return systems, out, border


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    m, sols, border = solutions(n)
    print('n =', n, 'systems', m, 'solutions with positive sides and 120 < y < 180:', len(sols), 'borderline', border)
    for q in sols:
        print('   ', q)
