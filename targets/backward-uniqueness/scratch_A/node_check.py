"""Sanity check (evidence only): one-sided derivatives of the profile P at the ends (cosine profile)."""
import sympy as sp
l, k, L = sp.symbols('ell k L', positive=True)
q = 1 - k
phi = sp.pi/4*(1 - sp.cos(sp.pi*l/L))
eta = sp.diff(phi, l)
sig = sp.sin(phi)*sp.cos(phi)
a = 1 - k*sp.sin(phi)**2
P = sp.Matrix([-sp.sin(phi)*(k*sig + eta)/a, sp.cos(phi)*(k*sig + q*eta)/a])
dP = P.diff(l)
etad = sp.diff(eta, l)
print("dP(L)  =", sp.simplify(dP.subs(l, L)).T, " claimed (-eta'(L)/q, 0) =", sp.simplify(sp.Matrix([-etad.subs(l, L)/q, 0])).T)
print("dP(0)  =", sp.simplify(dP.subs(l, 0)).T, " claimed (0, q eta'(0)) =", sp.simplify(sp.Matrix([0, q*etad.subs(l, 0)])).T)
