"""Symbolic check of the Kac-Rice constants used in constructor_A2.md, Section 4.

X = 2*E2 - E0 with E0, E2 i.i.d. Exp(1).  Saddle density = E[X_+]/pi, maxima density = E[X_-]/pi.
Also checks the real Jacobian of F(z) = f'(z) - conj(z) f(z) at 0 against det Hess U(0).
"""
import sympy as sp

a, b = sp.symbols('a b', positive=True)
dens = sp.exp(-a - b)
Xp = sp.integrate(sp.integrate((2*a - b)*dens, (b, 0, 2*a)), (a, 0, sp.oo))
Xm = sp.integrate(sp.integrate((b - 2*a)*dens, (a, 0, b/2)), (b, 0, sp.oo))
print("E[X_+] =", sp.simplify(Xp), "  E[X_-] =", sp.simplify(Xm), "  E[X] =", sp.simplify(Xp - Xm))

# Real Jacobian of F at 0: F = A z + B conj(z) + const with A = sqrt2 xi2, B = -xi0.
x, y = sp.symbols('x y', real=True)
A1, A2, B1, B2 = sp.symbols('A1 A2 B1 B2', real=True)
A = A1 + sp.I*A2
B = B1 + sp.I*B2
z = x + sp.I*y
F = sp.expand(A*z + B*sp.conjugate(z))
J = sp.Matrix([[sp.diff(sp.re(F), x), sp.diff(sp.re(F), y)],
               [sp.diff(sp.im(F), x), sp.diff(sp.im(F), y)]])
print("det DF - (|A|^2-|B|^2) =", sp.simplify(J.det() - (A1**2 + A2**2 - B1**2 - B2**2)))
