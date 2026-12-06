"""Tall-limit functional of the pentagon family found by opt_polygon.py.

Normalization l(0)=1 (vertical unit), width 1.  Lower edge slope -k on [-1,0];
upper edge horizontal on [-1,-tau], slope -k on [-tau,0]; l(-1)=a=1-k(1-tau).
In the tall limit the boundary measure is |dU|+|dV| plus the vertical sides.
"""
import sympy as sp
from mpmath import mp, mpf, findroot

k, tau = sp.symbols('k tau', positive=True)
a = 1 - k * (1 - tau)
A = (1 - tau) * (a + 1) / 2 + tau
M = -(1 - tau) * (2 * a + 1 + tau * (a + 2)) / 6 - tau**2 / 2
cnu = (-A - k * tau**2) / (2 + 2 * k * tau)
F = sp.simplify(cnu - M / A)
print("F(k,tau) =", sp.factor(sp.together(F)))

# critical point
num = sp.numer(sp.together(F))
den = sp.denom(sp.together(F))
Fk = sp.numer(sp.together(sp.diff(F, k)))
Ft = sp.numer(sp.together(sp.diff(F, tau)))
mp.dps = 40
f = sp.lambdify((k, tau), F, 'mpmath')
fk = sp.lambdify((k, tau), sp.diff(F, k), 'mpmath')
ft = sp.lambdify((k, tau), sp.diff(F, tau), 'mpmath')
sol = findroot([fk, ft], (mpf('1.02'), mpf('0.2')))
ks, ts = sol
print("k* =", ks, " tau* =", ts, " a* =", 1 - ks * (1 - ts))
print("F* =", f(ks, ts))

# eliminate: value kappa satisfies polynomial; resultants
kap = sp.symbols('kappa')
G = sp.expand(num - kap * den)
R1 = sp.resultant(sp.expand(Fk), sp.expand(Ft), tau)
print("deg R1 in k:", sp.degree(R1, k))
