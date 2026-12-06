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
