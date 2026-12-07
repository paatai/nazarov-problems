"""Paper audit 1: independent exact/symbolic checks (sympy), written without reusing code/check_values.py.

Checks: Prop. 6.2 constants; Remark 6.3(i) closed form (Bessel) against direct quadrature;
Example 8.6 rationals and margin; example after Prop. 8.7; bound after Prop. 7.5; Lemma 2.4(a) at kappa = 1/2.
Single-threaded.
"""
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
x, s, y = sp.symbols('x s y', real=True)

print("== Prop. 6.2")
Zmu = 2 * sp.integrate((1 + x) ** -2, (x, 0, sp.oo))
G = 1 - sp.integrate((1 - x) ** -2, (x, -sp.oo, -2)) / Zmu
phiG = 1 / (sp.Rational(1, 2) / G + sp.Rational(1, 2))
val = sp.integrate(sp.sqrt(1 - y ** 2 / 2), (y, 0, 1))
print("Z_mu =", Zmu, " G(-2) =", G, " phi_{-1}(G) =", phiG)
print("value =", sp.nsimplify(sp.simplify(val)), "=", sp.N(val, 25), " target - value =", sp.N(phiG - val, 10))
print("closed form sqrt2(pi+2)/8 equal:", sp.simplify(val - sp.sqrt(2) * (sp.pi + 2) / 8) == 0)

print("\n== Remark 6.3(i): (1/(1+R)) int sqrt(Rs(1+Rs)) e^-s ds  vs  e^{1/(2R)} K_1(1/(2R)) / (2(1+R))")
for R in [2, 3, 5, 1000]:
    R = mp.mpf(R)
    direct = mp.quad(lambda t: mp.sqrt(R * t * (1 + R * t)) * mp.exp(-t), [0, 1, 20, mp.inf]) / (1 + R)
    bess = mp.exp(1 / (2 * R)) * mp.besselk(1, 1 / (2 * R)) / (2 * (1 + R))
    target = R / (R + mp.mpf(1) / 2)
    print("R=%d direct=%s bessel=%s |diff|=%s target R/(R+1/2)=%s value-target=%s" % (
        int(R), mp.nstr(direct, 20), mp.nstr(bess, 20), mp.nstr(abs(direct - bess), 3), mp.nstr(target, 15),
        mp.nstr(bess - target, 6)))
# the model quantities of Remark 6.3(i), symbolic, R symbolic
Rs = sp.symbols('R', positive=True)
sp_ = sp.symbols('s', positive=True)
Zs = sp.integrate(sp.exp(-sp_ * (1 - x)), (x, -sp.oo, 0)) + Rs * sp.exp(-sp_)
print("Z(s) =", sp.simplify(Zs), "; nu_s([0,R)) =", sp.simplify(Rs * sp.exp(-sp_) / Zs),
      "; W density =", sp.simplify(sp_ * Zs / (1 + Rs)))

print("\n== Example 8.6, sympy exact integrals")
d = sp.Rational(1, 100)
b = sp.Rational(1, 100)
Vl = 1 - x
Vr = 1 + x / 100
Z = sp.integrate(Vl ** -2, (x, -sp.oo, 0)) + sp.integrate(Vr ** -2, (x, 0, 10))
Gb = sp.integrate(Vr ** -2, (x, b, 10)) / Z
muJ = (sp.integrate(Vl ** -2, (x, -sp.oo, 0)) + sp.integrate(Vr ** -2, (x, 0, b))) / Z
pb = Vr.subs(x, b) ** -2 / Z
xl = sp.solve(sp.Eq(Vl, Vr.subs(x, b)), x)[0]          # left end of {p > p(b)} in J
I_cap = sp.integrate(Vl ** -2, (x, xl, 0)) + sp.integrate(Vr ** -2, (x, 0, b))
cap = I_cap / Z - (b - xl) * pb
phi = 1 / (d / Gb + 1 - d)
margin = 1 - d * muJ - (1 - d) * cap - phi
print("Z =", Z, " G(b) =", Gb, " mu(J) =", muJ, " G+muJ =", Gb + muJ)
print("left end of cap =", xl, " int V^-2 over cap =", sp.nsimplify(I_cap), " p(b) =", sp.nsimplify(pb),
      " (11/111)(10000/10001)^2 =", sp.Rational(11, 111) * sp.Rational(10000, 10001) ** 2)
print("cap =", sp.nsimplify(cap), " phi =", phi)
print("margin =", sp.nsimplify(margin), "=", sp.N(margin, 15))
print("paper's margin 366739335600/3334370474077037 equal:", sp.nsimplify(margin) == sp.Rational(366739335600, 3334370474077037))

print("\n== Example after Prop. 8.7 (m=1, eps=100, a=1, b=1, delta=1/2)")
th = sp.Rational(100, 101)
v = sp.sqrt(th) / sp.Rational(3, 2)
t = 1 / (1 / th + sp.Rational(1, 2))
print("value =", sp.N(v, 12), " target =", sp.N(t, 12), " target exact =", t)

print("\n== Bound after Prop. 7.5 and Lemma 2.4(a) at kappa=1/2, b=1, delta=1/2")
Gk = (1 - sp.Rational(1, 2)) ** 2
print("S(1) =", Gk, " phi_{1/2}(1/4) =", (sp.Rational(1, 2) * sp.sqrt(Gk) + sp.Rational(1, 2)) ** 2,
      " S(delta b) = S(1/2) =", (1 - sp.Rational(1, 4)) ** 2,
      " bound =", sp.N(sp.Rational(1, 4) + sp.sqrt(sp.Rational(1, 2)) * sp.Rational(1, 2), 10))
