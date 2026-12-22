# Curated by Paata Ivanisvili
"""Second reading of the optional section on R^14 (code_audit1/section_R14.tex): all integrals and expansions in exact arithmetic, own code."""
import sympy as sp
a, b, B1, B2, S, t, T, L, tau, e = sp.symbols('alpha beta b1 b2 S t T ell tau eta', positive=True)
W = a*b*(B1-a)*(B2-b)*(B1+b)*(B2+a)
def I(f):                                            # integrate over beta with v=alpha+beta to keep the poles simple, logs must cancel
    g = sp.apart(sp.together(sp.expand(f*W)), b); r = sp.integrate(g, (b, 0, B2)); r = sp.integrate(sp.expand(sp.expand_log(r, force=True)), (a, 0, B1))
    return sp.simplify(r)
def same(x, y, name):
    d = sp.simplify(sp.expand_log(x-y, force=True))
    if d != 0: d = max(abs(sp.N((x-y).subs({B1: u, B2: v}), 40)) for u, v in ((sp.Rational(3, 7), sp.Rational(9, 5)), (sp.Rational(5, 4), sp.Rational(2, 9))))
    print("ok  " if d == 0 or d < 1e-25 else "FAIL", name)
c = B1*B2
same(I(1), c**3*(B1+2*B2)*(2*B1+B2)/144, "I[1]"); same(I((a+b)**-2), c**3/12, "I[(a+b)^-2]")
same(I((a-b)*(a+b)**-2), c**3*(B1-B2)/36, "I[(a-b)(a+b)^-2]"); same(I(a*b*(a+b)**-2), c**4/72, "I[ab(a+b)^-2]")
u2 = (B2-B1)/3; s4 = B1**4+B2**4; s2 = B1**2+B2**2
i0 = c**3*(10*s4+35*c*s2+49*c**2)/1800; i2 = c**3*(10*s4+35*c*s2+9*c**2)/16200; i4 = c**3*(190*s4-535*c*s2+771*c**2)/48600
same(I((a+b)**2), i0, "I[(a+b)^2]"); same(I((2*u2+a-b)**2), i2, "I[(2u2+a-b)^2]"); same(I((2*u2+a-b)**4*(a+b)**-2), i4, "I[(2u2+a-b)^4(a+b)^-2]")
co = sp.sqrt(1-S**2); sub = {B1: (co-sp.sqrt(3)*S)/sp.sqrt(2), B2: (co+sp.sqrt(3)*S)/sp.sqrt(2)}
Th = 90/(sp.sqrt(2)*(c*(B1+B2))**3)*(i0/2+3*tau**2*i2-sp.Rational(3, 2)*tau**4*i4)
ser = sp.series(sp.simplify(Th.subs(sub)), S, 0, 5).removeO(); co_ = [sp.factor(sp.simplify(ser.coeff(S, j))) for j in (0, 2, 4)]
f = (139+66*tau**2-9*tau**4)/640; f2 = (-7+342*tau**2-483*tau**4)/1280; f4 = (53-1218*tau**2-18743*tau**4)/5120
print([sp.simplify(x-y) == 0 for x, y in zip(co_, (f, f2, f4))], "f, f2, f4")
Lf = lambda w0, w2, w4: w0-sp.Rational(260, 729)*w2+sp.Rational(8, 243)*w4
print("L(Theta) =", sp.simplify(Lf(f, f2, f4)), " l_4 in S:", [Lf(*[sp.expand((4*S**3-3*S)**j).coeff(S, i) for i in (0, 2, 4)]) for j in (0, 2, 4)], "expected [1, -4, 8/3]")
z = sp.symbols('z'); ser3 = lambda g: [sp.series(g*(1-S**2)**sp.Rational(-3, 2), S, 0, 5).removeO().coeff(S, j) for j in (0, 2, 4)]
LA = sp.Rational(3, 32)*(sp.Rational(5, 48)*Lf(*ser3(3-4*S**2))*z**6+Lf(*ser3(1-4*S**2))*e**2*z**5+Lf(*ser3(80*S**4))*e**4*z**4)
print("L(A)-20/729 xi^4 z^4 =", sp.simplify(LA-sp.Rational(20, 729)*(z+3*e**2)**2*z**4))
h, Z, J = sp.symbols('h Z J'); w = [sp.series((2*h**2*Z*S**2+5*J*S**4)*(1-S**2)**sp.Rational(-3, 2), S, 0, 5).removeO().coeff(S, j) for j in (0, 2, 4)]
print("(B):", sp.simplify(-sp.Rational(3, 32)*Lf(*w)-(56*h**2*Z-15*J)/972), " quartic:", sp.expand(16*e**4-(2*e-h)**4-(32*h*e**3-h**2*((h-4*e)**2+8*e**2))))
x = sp.symbols('x', positive=True); r = lambda p: max(sp.N(v) for v in sp.solve(p, x)); print("R2/R0 <=", r(33*x**2-10/sp.sqrt(3)*x-1)**2, "<= 0.08;  R4/R2 <=", r(37*x**2-8/sp.sqrt(3)*x-3)**2, "<= 1/7;  35/3888 < 3/320:", sp.Rational(35, 3888) < sp.Rational(3, 320))
