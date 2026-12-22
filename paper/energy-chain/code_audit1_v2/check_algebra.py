# Curated by Paata Ivanisvili
"""Exact checks (computer algebra) of the identities in Sections 1, 2, 5, 6 of main_v2.tex.  Every line must print 0 or True."""
from sympy import symbols, Rational as R, expand, simplify, log, diff, factor, sqrt, S as One

a, b, c, lam, th, x, y, z, d, v, k, f, u0 = symbols('a b c lambda theta x y z delta v k f u0', real=True)
p = lambda name, e: print(f"{name}: {simplify(expand(e))}")

# (1.2)/(2.1) with a = u_{k-1}, b = u_k, c = u_{k+1}
p("entropy law", (a**2/2 + a*b) - (b**2/2 + b*c) + (a - b)**2/2 - (a**2 - b*c))
# (1.4)
p("quartic identity", (2*a**3 - 2)*(1 - a) + R(3, 2)*(a**2 - 1)**2 + (a - 1)**4/2)
# lambda > 1: v_j = lam^(j+2) a_j
j = symbols('j')
A, B_, C_ = symbols('A B C')
p("renormalization", lam**(j + 2)*(lam**j*A**2 - lam**(j + 1)*B_*C_) - ((lam**(j + 1)*A)**2 - lam**-2*(lam**(j + 2)*B_)*(lam**(j + 3)*C_)))
# (2.3): q_theta, and the boundary terms
q = c*(2*th - 1)*(x - y)**2 + c*(1 - th)*(y - c)**2 + 2*(1 - th)*y*(x - c)**2
p("q_theta", q - (2*(1 - th)*x**2*y - 2*c*x*y + c*(2*th - 1)*x**2 + c*th*y**2 + c**3*(1 - th)))
a0 = u0 - c
p("boundary terms of (2.3)", 2*a0*(f - c**2) - c*a0**2 + c*u0**2 - c**3 - (2*f*u0 - 2*c*f))
# Section 5
Th = a**2*b + lam**3/2 + R(3, 4)*lam*(a**2 + b**2) - 3*lam*a*b - lam**2*(a - b)/2
p("Theta decomposition", a**2*b - R(3, 2)*lam*b**2 + 3*lam*a**2 - 3*lam*a*b - (Th - lam**3/2 + lam**2*(a - b)/2 + R(9, 4)*lam*(a**2 - b**2)))
beta, gam = a**2 - 3*a + R(1, 2), R(1, 2) + R(3, 4)*a**2 - a/2
p("Theta quadratic in b", Th.subs(lam, 1) - (R(3, 4)*b**2 + beta*b + gam))
p("minimum in b", gam - beta**2/3 + (a - 1)**2*(a**2 - 4*a - R(5, 4))/3)
# Section 6
D = lambda Sa, Sb, qa, qb: Sa*a*b - Sb*a**2 + qa - qb
p("D, both <= 2", D(1, 1, a**2/2, b**2/2) + (a - b)**2/2)
p("D, both > 2", D(2/a, 2/b, 4*a - 6, 4*b - 6) + 2*(a - b)**2/b)
p("D, b <= 2 < a", D(2/a, 1, 4*a - 6, b**2/2) + (a - 2)**2 + (2 - b)**2/2)
Dm = D(1, 2/b, a**2/2, 4*b - 6).subs({a: 2 - x, b: 2 + z})
p("D, a <= 2 < b", Dm + 2*z**2/(z + 2) + x*z + x**2/2 - x*z*(x - 4)/(z + 2))
bb = a + d
P = (2*a**2*bb - 2)*(1 - a) + (bb**2 - 1)*(a*bb + a**2/2 - R(3, 2))
p("(6.8) expansion of P", P - (-(a - 1)**4/2 + 2*a*(a - 1)*(a + 2)*d + (7*a**2 - 3)*d**2/2 + a*d**3))
g = lambda t: R(2, 3)*t**3 - 3*t**2 + R(7, 3)
p("II in regime A", 2*a**2*bb - 2 - 3*(bb**2 - 1) + g(a) - g(bb) - ((a - 1)**2*(2*a + 1) - d**2*(R(4, 3)*a + R(2, 3)*bb)))
v = symbols('v', positive=True)
W = -(2*v**3 - 2)*(1 + 2*log(v/2)) + (v**2 - 1)*(6*v - R(15, 2))
U = 8 - 15/v - 6/v**2 + 4/v**3 - 12*log(v/2)
p("W'/v^2 = U", diff(W, v)/v**2 - U)
print("W(2), U(2):", W.subs(v, 2), U.subs(v, 2))
p("v^4 U'", v**4*diff(U, v) - (15*v**2 + 12*v - 12*v**3 - 12))
print("g(2), q(2), S(2) from the left and the right:", g(2) == R(-13, 3), 2 == 4*2 - 6)
# Lemma 2.2, k >= 3
k = symbols('k', positive=True)
cc = 1/sqrt(2)
rho = cc/k
p("W* = k^2/(2(k-1))", 1/(4*rho*(cc - rho)) - k**2/(2*(k - 1)))
print("sites with 1+1.2 sqrt(k+5) <= 100:", (R(99)*10/12)**2 - 5)
