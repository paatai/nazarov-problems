"""Symbolic checks for the blind reconstruction (evidence only).

(1) For real u, a > 0 and f = a*u_z:  f_zbar = (1/4) div(a grad u) + (a_zbar f - a_z conj(f)) / (2a).
(2) Phi_n = zeta^n g_n(|zeta|^2), g_n(t) = sum_j n! (-lam t/4)^j / (j! (n+j)!), solves Delta Phi + lam Phi = 0
    (checked on the truncated series: residual is a pure high-order term).
Run: nice -n 10 python3 check_identities.py
"""
import sympy as sp

x, y, lam = sp.symbols('x y lam', real=True)
u = sp.Function('u')(x, y)
a = sp.Function('a')(x, y)

dz = lambda F: (sp.diff(F, x) - sp.I * sp.diff(F, y)) / 2
dzb = lambda F: (sp.diff(F, x) + sp.I * sp.diff(F, y)) / 2

f = a * dz(u)
fbar = a * dzb(u)  # conj(f) for real a, u
lhs = dzb(f)
div = sp.diff(a * sp.diff(u, x), x) + sp.diff(a * sp.diff(u, y), y)
rhs = div / 4 + (dzb(a) * f - dz(a) * fbar) / (2 * a)
print("(1) identity residual:", sp.simplify(sp.expand(lhs - rhs)))

z = x + sp.I * y
for n in range(0, 4):
    J = 6
    t = x**2 + y**2
    g = sum(sp.factorial(n) * (-lam * t / 4)**j / (sp.factorial(j) * sp.factorial(n + j)) for j in range(J + 1))
    Phi = sp.expand(z**n * g)
    res = sp.expand(sp.diff(Phi, x, 2) + sp.diff(Phi, y, 2) + lam * Phi)
    # the truncation leaves only the term lam * z^n * c_J t^J
    cJ = sp.factorial(n) * (-lam / 4)**J / (sp.factorial(J) * sp.factorial(n + J))
    leftover = sp.expand(res - lam * z**n * cJ * t**J)
    print(f"(2) n={n}: residual after removing truncation term:", sp.simplify(leftover))
