"""Certification of the constant c_* = 1 + C_R of Theorem B(ii).

    g(z)  = (z/4) * (1 + sqrt(3 + 2z - 4z^2)) - z^2,      C_R = max_{0<=z<=1} g(z),   c_* = 1 + C_R.

(1) Exact critical-point analysis.  On [0,1], s(z) = 3 + 2z - 4z^2 >= 1 > 0, and
        4 sqrt(s) g'(z) = sqrt(s) (1 - 8z) + 3 + 3z - 8z^2 .
    A critical point satisfies sqrt(s)(8z-1) = 3 + 3z - 8z^2, hence P(z) := s (8z-1)^2 - (3+3z-8z^2)^2 = 0.
    The real roots of P are isolated exactly (sympy, rational isolating intervals).  Exactly one lies in [0,1].
    Since g(0) = 0, g(1) = -1/2 and g(1/3) > 0, the maximum of g on [0,1] is attained at an interior critical
    point, i.e. at that root z_*.  The isolating interval of z_* is refined to width < 1e-40 and g is evaluated
    on it in interval arithmetic (mpmath.iv), which encloses C_R.
(2) Independent check: interval branch and bound for max g on [0,1] (all leftover boxes counted).
(3) Exact certificate for the rounded bound C_R < 0.122 (used in the paper):
        g(z) < c  on [0,1]   <=   p(z) := (z^2 - z/4 + c)^2 - (z^2/16) s(z) > 0 on [0,1],
    because z^2 - z/4 + c > 0 for all z when c > 1/64.  With c = 61/500 we count the real roots of p in [0,1]
    exactly (Sturm sequences, sympy.count_roots) and evaluate p(0) > 0.
(4) Numerical checks of the constants used in the case analysis of single-site windows.

Run:  python3 cstar_certify.py > cstar_certify_output.txt
"""
import sympy as sp
import mpmath as mp
from mpmath import iv

z = sp.symbols('z', real=True)
s = 3 + 2 * z - 4 * z ** 2
g = z / 4 * (1 + sp.sqrt(s)) - z ** 2

# ---------------------------------------------------------------- (1)
print("(1) exact critical-point analysis")
gp_check = sp.simplify(4 * sp.sqrt(s) * sp.diff(g, z) - (sp.sqrt(s) * (1 - 8 * z) + 3 + 3 * z - 8 * z ** 2))
print("    identity 4 sqrt(s) g' = sqrt(s)(1-8z) + 3 + 3z - 8z^2 : residual =", gp_check)
P = sp.expand(s * (8 * z - 1) ** 2 - (3 + 3 * z - 8 * z ** 2) ** 2)
print("    P(z) =", P, "   factored:", sp.factor(P))
roots = sp.Poly(P, z).real_roots()
print("    all real roots of P (exact CRootOf, 20 digits):", [sp.N(r, 20) for r in roots])
in01 = [r for r in roots if (r >= 0) == True and (r <= 1) == True]
print("    number of real roots in [0,1]:", len(in01), "  (count_roots on [0,1]:", sp.Poly(P, z).count_roots(0, 1), ")")
assert len(in01) == 1
zs = in01[0]
print("    g(0) =", sp.nsimplify(g.subs(z, 0)), ", g(1) =", sp.nsimplify(g.subs(z, 1)),
      ", g(1/3) = 1/12 + sqrt(29)/36 - 1/9 =", sp.N(g.subs(z, sp.Rational(1, 3)), 20), "> 0")
assert sp.N(g.subs(z, sp.Rational(1, 3)), 30) > 0
# exact rational isolating intervals of all real roots, refined to width < 1e-40
Pp = sp.Poly(P, z)
ivs = Pp.intervals(eps=sp.Rational(1, 10 ** 40))
print("    isolating intervals (rounded):", [(float(u), float(v)) for (u, v), mult in ivs])
sel = [(u, v) for (u, v), mult in ivs if u >= 0 and v <= 1]
assert len(sel) == 1
a, b = sel[0]
assert sp.sign(Pp.eval(a)) * sp.sign(Pp.eval(b)) <= 0 and b - a < sp.Rational(1, 10 ** 40)
iv.dps = 60
# directed (outward-rounded) enclosure of the rational endpoints at 60 digits
Za = iv.mpf(sp.Rational(a).p) / iv.mpf(sp.Rational(a).q)
Zb = iv.mpf(sp.Rational(b).p) / iv.mpf(sp.Rational(b).q)
Z = iv.mpf([Za.a, Zb.b])
S = 3 + 2 * Z - 4 * Z * Z
G = Z / 4 * (1 + iv.sqrt(S)) - Z * Z
mp.mp.dps = 60
lo, hi = mp.mpf(G.a), mp.mpf(G.b)
print("    z_* in [", mp.nstr(mp.mpf(Z.a), 45), ",", mp.nstr(mp.mpf(Z.b), 45), "]")
print("    C_R = g(z_*) in [", mp.nstr(lo, 40), ",", mp.nstr(hi, 40), "]")
print("    c_* = 1 + C_R in [", mp.nstr(1 + lo, 40), ",", mp.nstr(1 + hi, 40), "]")
# also confirm z_* solves the unsquared equation (it is a genuine critical point)
mp.mp.dps = 50
zr = mp.mpf(sp.N(zs, 50))
print("    unsquared residual at z_*:", mp.nstr(mp.sqrt(3 + 2 * zr - 4 * zr ** 2) * (8 * zr - 1) - (3 + 3 * zr - 8 * zr ** 2), 5))
print("    extremal data: w(z_*) = (1+sqrt(s(z_*)))/2 =", mp.nstr((1 + mp.sqrt(3 + 2 * zr - 4 * zr ** 2)) / 2, 12),
      ", B with 2B^2 - B = z_*:", mp.nstr((1 + mp.sqrt(1 + 8 * zr)) / 4, 12))

# ---------------------------------------------------------------- (2)
print("(2) interval branch and bound for max_{[0,1]} g (leftover boxes counted)")
iv.dps = 30


def g_iv(X):
    q = iv.mpf(13) / 4 - 4 * (X - iv.mpf(1) / 4) ** 2      # = s(X), written to limit dependency
    q = iv.mpf([max(mp.mpf(1), mp.mpf(q.a)), mp.mpf(q.b)])  # s >= 1 on [0,1]
    return X / 4 * (1 + iv.sqrt(q)) - X * X


target = mp.mpf('0.12187061083741510358')
stack = [iv.mpf([0, 1])]
ub = -mp.inf
it = 0
while stack:
    it += 1
    X = stack.pop()
    hi = mp.mpf(g_iv(X).b)
    w = mp.mpf(X.b) - mp.mpf(X.a)
    if hi <= target + mp.mpf('1e-9') or w < mp.mpf('1e-12'):
        ub = max(ub, hi)
        continue
    m = (mp.mpf(X.a) + mp.mpf(X.b)) / 2
    stack += [iv.mpf([X.a, m]), iv.mpf([m, X.b])]
print("    certified: max g <= %s   (boxes processed: %d)" % (mp.nstr(ub, 15), it))
print("    hence c_* <= %s < 1.122" % mp.nstr(1 + ub, 15))
assert 1 + ub < mp.mpf('1.122')

# ---------------------------------------------------------------- (3)
print("(3) exact Sturm certificate for C_R < 61/500 = 0.122")
c = sp.Rational(61, 500)
p = sp.expand((z ** 2 - z / 4 + c) ** 2 - z ** 2 / 16 * s)
print("    p(z) =", p)
print("    discriminant of z^2 - z/4 + c is 1/16 - 4c =", sp.Rational(1, 16) - 4 * c, "< 0, so z^2 - z/4 + c > 0")
nroots = sp.Poly(p, z).count_roots(0, 1)
print("    number of real roots of p in [0,1] (exact):", nroots, ";  p(0) =", p.subs(z, 0))
assert nroots == 0 and p.subs(z, 0) > 0
print("    => p > 0 on [0,1] => g(z) < 0.122 on [0,1] => c_* < 1.122")
mp.mp.dps = 30
print("    (min of p on [0,1] is about", mp.nstr(min(mp.polyval([mp.mpf(sp.N(cf, 30)) for cf in sp.Poly(p, z).all_coeffs()], mp.mpf(k) / 10000) for k in range(10001)), 6), ")")

# ---------------------------------------------------------------- (4)
print("(4) constants of the single-site case and of the corollaries")
mp.mp.dps = 30
wmax = (1 + mp.sqrt(13) / 2) / 2
print("    w_max = (1 + sqrt(13)/2)/2 =", mp.nstr(wmax, 12), ";  w_max/2 =", mp.nstr(wmax / 2, 12), "<= 0.7007")
assert wmax / 2 <= mp.mpf('0.7007')
r = (1 + mp.sqrt(1 + 8 * mp.mpf('0.7007'))) / 4
print("    positive root of 2A^2 - A - 0.7007:", mp.nstr(r, 12), "< 0.893")
print("    max_A (3A - 2.5A^2 - 0.2993), attained at A=0.6:", mp.nstr(3 * 0.6 - 2.5 * 0.36 - mp.mpf('0.2993'), 10))
print("    max_A (A - 2.5A^2 + 0.7007), attained at A=0.2:", mp.nstr(0.2 - 2.5 * 0.04 + mp.mpf('0.7007'), 10))
cst = 1 + mp.mpf(sp.N(g.subs(z, zs), 40))
tc = ((cst - mp.mpf(1) / 2) + mp.sqrt((cst - mp.mpf(1) / 2) ** 2 + 2)) / 2
print("    crossover of 1+t and 3/4+sqrt(9/16+c_* t): t =", mp.nstr(tc, 8))
for t in [5, 10, 100]:
    print("    3/4+sqrt(9/16+1.122 t) at t=%d: %s" % (t, mp.nstr(mp.mpf(3) / 4 + mp.sqrt(mp.mpf(9) / 16 + mp.mpf('1.122') * t), 6)))
# brute-force sanity check of the single-site bound F(A,z) <= 1
best = -1e9
for i in range(0, 801):
    A = 4.0 * i / 800
    for k in range(0, 201):
        zz = k / 200
        w = (1 + (3 + 2 * zz - 4 * zz * zz) ** 0.5) / 2
        F = max(0.0, 2 * A - 1) - A * A / 2 + zz * (A - 2 * A * A) + zz * w / 2
        best = max(best, F)
print("    grid check: max over A in [0,4], z in [0,1] of the single-site bound =", round(best, 6), "(<= 1)")
