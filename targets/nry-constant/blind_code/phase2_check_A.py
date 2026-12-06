"""Phase 2: independent recomputation of constructor A's explicit examples and
of their pentagon-face formula / critical polynomial, with my own code."""
from fractions import Fraction as Fr
from flint import arb, fmpq, ctx
import sympy as sp

ctx.prec = 200


def q(f):
    return arb(fmpq(f.numerator, f.denominator))


def F_poly(V):
    L = arb(0); Lx = arb(0); A2 = arb(0); M6 = arb(0)
    n = len(V)
    for i in range(n):
        (x0, y0), (x1, y1) = V[i], V[(i + 1) % n]
        dx, dy = q(x1 - x0), q(y1 - y0)
        le = (dx * dx + dy * dy).sqrt()
        L += le; Lx += le * q((x0 + x1) / 2)
        cr = q(x0 * y1 - x1 * y0); A2 += cr; M6 += q(x0 + x1) * cr
    return Lx / L - M6 / (3 * A2), M6 / (3 * A2)


ex1 = [(Fr(-1), Fr(10)), (Fr(-99, 100), Fr(0)), (Fr(-1, 5), Fr(0)), (Fr(0), Fr(20)),
       (Fr(0), Fr(120)), (Fr(-99, 100), Fr(21))]
v, ca = F_poly(ex1)
print("A-Example 1: c_p-c_a =", v.str(22), "  c_a =", ca.str(15), " vs -79301/203700 =", float(Fr(-79301, 203700)))
ex1p = [(Fr(-1), Fr(10)), (Fr(-99, 100), Fr(0)), (Fr(-1, 5), Fr(1, 10)), (Fr(0), Fr(20)),
        (Fr(0), Fr(120)), (Fr(-99, 100), Fr(21))]
print("A-Example 1':", F_poly(ex1p)[0].str(22))
ex2 = [(Fr(-1), Fr(181, 2)), (Fr(-999, 1000), Fr(0)), (Fr(-11, 50), Fr(0)), (Fr(0), Fr(231)),
       (Fr(0), Fr(1231)), (Fr(-999, 1000), Fr(3641, 20))]
print("A-Example 2:", F_poly(ex2)[0].str(22))
ex3 = [(Fr(-1), Fr(0)), (Fr(-2, 9), Fr(0)), (Fr(0), Fr(700, 3)), (Fr(0), Fr(3700, 3)), (Fr(-1), Fr(550, 3))]
print("A-Example 3:", F_poly(ex3)[0].str(22))

# their J(s,t,0) vs my F(k,tau)
s, t = sp.symbols('s t')
J_A = s*(1-t)*(4*(1+t+t**2) - s*(1-t)*(3+2*t+t**2)) / (12*(1+s*t)*(2-s*(1-t)**2))
F_me = s*(1-t)*(s*(t**3+t**2+t-3) + 4*(t**2+t+1)) / (12*(1+s*t)*(2-s*(1-t)**2))
print("J_A(s,t,0) == F_me(k,tau):", sp.simplify(J_A - F_me) == 0)
p6 = sp.Poly(t**6 + 2*t**5 + 8*t**4 + 6*t**3 + 7*t**2 + 16*t - 4, t)
roots = [r for r in p6.real_roots() if 0 < r < 1]
print("p6 roots in (0,1):", [sp.N(r, 30) for r in roots], " my tau* = 0.2228210516304186383938151785709557758452")
sig = (t**5 - 3*t**4 + 5*t**3 - 19*t**2 + 48*t + 28) / 36
print("sigma(t*) =", sp.N(sig.subs(t, roots[0]), 30), "  my k* = 1.050015107362527279784604056518918105319")

# A's full formula (4.1) vs my tall functional of the body with u' = -h, v' = -(w+h),
# where w = c + s*1_(-1,-t), h = s*1_(-t,0) (normalised ell(0) = 1).  Lemma A: alpha = -h,
# beta = w + h >= 0, so e = 2h and the tall density is ell' + e = w + 2h.
c, x = sp.symbols('c x')
l_m1 = 1 - c - s*(1 - t)
ell_left = l_m1 + (c + s)*(x + 1)
ell_right = 1 + c*x
Aell = sp.integrate(ell_left, (x, -1, -t)) + sp.integrate(ell_right, (x, -t, 0))
Mell = sp.integrate(x*ell_left, (x, -1, -t)) + sp.integrate(x*ell_right, (x, -t, 0))
mass = l_m1 + 1 + sp.integrate(c + s, (x, -1, -t)) + sp.integrate(c + 2*s, (x, -t, 0))
mom = -l_m1 + sp.integrate(x*(c + s), (x, -1, -t)) + sp.integrate(x*(c + 2*s), (x, -t, 0))
F_tall_me = mom/mass - Mell/Aell
J41 = -(3*c**2 - 4*c*s*t + 6*c*s - 4*c + s**2*t**4 - 4*s**2*t + 3*s**2 + 4*s*t**3 - 4*s) \
    / (12*(1 + s*t)*(2 - c - s*(1 - t)**2))
print("A's (4.1) == my tall functional of the (w,h) body:", sp.simplify(F_tall_me - J41) == 0)

# A's optimizer data from my extremal profile ell0 = c0*1 + h_{s0}
import mpmath as mp
mp.mp.dps = 45
S = lambda k: 360*k**6 + 1992*k**5 + 3876*k**4 - 1890*k**3 + 129*k**2 + 34*k - 3
kap = mp.findroot(S, mp.mpf('0.0903'))
P = lambda z: (z**2 - 2*kap*z - 2*kap)**3 + 3*z**4 - (2 + 6*kap)*z**3 + 6*kap*z**2
z0 = mp.findroot(lambda z: mp.diff(P, z), mp.mpf('0.4043'))
s0 = z0 - 2*kap - 2*kap/z0
p0 = z0 - 1
c0 = -(p0 + mp.mpf(1)/2 + s0**2/2)/z0
l0 = c0 + 1 + s0
A0 = c0 + (1 - s0**2)/2
M0 = -c0/2 - (1 + s0**3)/6
ca0 = M0/A0
cp0 = (-c0 - (1 + s0**2)/2)/(2*c0 + 2)
print("P(z0) =", mp.nstr(P(z0), 5), " s0 =", mp.nstr(s0, 30))
print("c_a* =", mp.nstr(ca0, 30), " (A: -0.38811668860369448604227886957)")
print("c_p* =", mp.nstr(cp0, 30), " (A: -0.29783010564562420515326477852);  p0/2 =", mp.nstr(p0/2, 30))
print("c_p*-c_a*-kappa =", mp.nstr(cp0 - ca0 - kap, 5))
print("A*/l =", mp.nstr(A0/l0, 30), " (A: 0.68289170068360583706636929437)")
print("P*/l =", mp.nstr((2*c0 + 2)/l0, 30), " (A: 2.46793094090069052154839327292)")
ks, as_ = 1/l0, c0/l0
print("a* =", mp.nstr(as_, 30), " (A: 0.18395036308781798098959257994)")
print("A's minpoly of s* at my k*:", mp.nstr(6*ks**6 - 10*ks**5 - 36*ks**4 + 136*ks**3 - 103*ks**2 + 12*ks - 8, 5))
print("A's minpoly of a* at my a*:", mp.nstr(as_**6 - 6*as_**5 - 19*as_**4 - 34*as_**3 + 27*as_**2 - 20*as_ + 3, 5))
