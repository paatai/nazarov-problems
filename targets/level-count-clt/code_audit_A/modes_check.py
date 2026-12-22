# Curated by Paata Ivanisvili
"""Checks of the mode estimates (Sections 3 and 6 of constructor_A.md) by quadrature.
(1) operator norm of (J_{k-l}(D))_{|k|,|l|<=K} against K D^{-1/2};  (2) the error in (3.2);  (3) Lemma 3.1(e) for the unit vectors;
(4) Var int_{B_R}(|a_k|^2-|a_0|^2) = iint gamma_k(|x-y|), gamma_k = 3J_0^2+J_{2k}^2-4J_k^2, against (1+k^2) R^2 log R and against Var int(|a_k|^2-1) ~ R^3;
(5) the constants I(Omega) = (1/2pi) iint dx dy/|x-y|: unit disc 8/3; rectangles of area 1 with different side ratios (dependence on the shape)."""
import numpy as np
from scipy.special import jv
print('(1) sup over D of ||(J_{k-l}(D))|| sqrt(D)/K:', {K: round(float(max(np.linalg.norm(jv(np.subtract.outer(np.arange(-K, K+1), np.arange(-K, K+1)), D), 2)*np.sqrt(D)/K for D in np.geomspace(4*K*K, 400*K*K, 40))), 3) for K in (1, 3, 10, 30)})
w = 0
for m in range(0, 40):
    D = np.linspace(max(4*m*m, 1), 40*(m*m+1), 4000); w = max(w, np.max(np.abs(jv(m, D)**2-(1+(-1)**m*np.sin(2*D))/(np.pi*D))*D*D/(1+m*m)))
print('(2) sup |J_m(D)^2-(1+(-1)^m sin 2D)/(pi D)| D^2/(1+m^2) for D>=4m^2:', round(w, 3))
def integ(f, a, b, n): x, dx = np.linspace(a, b, n, retstep=True); y = f(x); return dx*(y.sum()-(y[0]+y[-1])/2)
print('(3) sup_A,m int_{|y|<A} J_m^2 / A:', round(max(integ(lambda r: jv(m, r)**2*2*np.pi*r, 0, A, int(40*A)+400)/A for A in (1, 3, 10, 30, 100) for m in range(0, 130, 3)), 3))
def lens(R, D): t = np.clip(D/(2*R), 0, 1); return 2*R*R*(np.arccos(t)-t*np.sqrt(1-t*t))
def V(R, f): return integ(lambda D: f(D)*lens(R, D)*2*np.pi*D, 0, 2*R, int(400*R)+1)
print('(4)  k:  Var int(|a_k|^2-|a_0|^2)/((1+k^2) R^2 log R)  at R = 25, 100, 400;   Var int(|a_k|^2-1)/R^3 at R = 400 (limit 32/3 for every k)')
for k in (1, 2, 3, 5, 8, 12):
    print('    ', k, [round(float(V(R, lambda D: 3*jv(0, D)**2+jv(2*k, D)**2-4*jv(k, D)**2)/((1+k*k)*R*R*np.log(R))), 4) for R in (25, 100, 400)], round(V(400, lambda D: jv(0, D)**2+jv(2*k, D)**2)/400**3, 3))
print('     k=0:', round(V(400, lambda D: 2*jv(0, D)**2)/400**3, 3))
print('(5) I(unit disc):', round(integ(lambda D: lens(1, D), 0, 2, 200001), 5), ' I(a x 1/a), a = 1, 2, 4:', end=' ')
from scipy.integrate import dblquad
for a in (1, 2, 4):
    b = 1/a; print(round(dblquad(lambda y, x: 4*(a-x)*(b-y)/np.hypot(x, y), 0, a, 0, b, epsabs=1e-8)[0]/(2*np.pi), 4), end=' ')
print()
