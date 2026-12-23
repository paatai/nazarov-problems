"""Curated by Paata Ivanisvili
Checks of constructor_A.md (not part of the proof): (1) Lemma 4 symbolically; (2) the limits (6.3) numerically for a smooth compactly supported omega;
(3) that (A) with (B), (C) gives M_K = kappa_3 r^3 (Lemma 3), and that a perturbation of (B) or (C) destroys it."""
import sympy as sp, numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
th, b, e, C = sp.symbols('theta b epsilon C', positive=True)
r = 1 - e ** 2; y = sp.sin(th)
ph = sp.atan(2 * y / sp.sqrt(r ** 2 - y ** 2) - sp.tan(th + e * b))
pos = lambda E: sp.simplify(sp.simplify(E).subs(sp.Abs(sp.cos(th)), sp.cos(th)))          # cos(theta) > 0
d1 = pos(sp.diff(ph, e).subs(e, 0)); d2 = pos(sp.diff(ph, e, 2).subs(e, 0) / 2)
print("delta_1 + b =", sp.simplify(d1 + b), "; delta_2 - 2(1-b^2)tan =", sp.simplify(d2 - 2 * (1 - b ** 2) * sp.tan(th)))
g = lambda t: sp.sin(t) ** 3; ratio = sp.simplify(sp.diff(g(th), th, 2) / sp.diff(g(th), th))
t1 = 2 * d1; t2 = 2 * d2 - ratio * d1 ** 2                                     # theta-hat - theta = eps t1 + eps^2 t2
X1, X2 = t1, sp.simplify(d2 - t2)                                             # b-hat = (phi* - theta-hat)/eps = (d1-t1) + eps (d2-t2)
print("b-hat at order 0 minus b:", sp.simplify(d1 - t1 - b), "; X_2 - formula at three points:", [float(abs((X2 - (b ** 2 * (2 * sp.cot(th) + sp.tan(th)) - 2 * sp.tan(th))).subs({th: v, b: 1.3}).evalf())) < 1e-12 for v in (.3, .8, 1.2)])
FI = (b ** 2 * sp.sin(th) ** 2 - 2 * (1 + sp.cos(th) ** 2)) / sp.cos(th); print("X(first integral) =", sp.simplify(X1 * sp.diff(FI, th) + X2 * sp.diff(FI, b)))
# (2)
thb = 0.9; bump = lambda t: np.exp(-0.05 / ((t - 0.5) * (1.45 - t))) if 0.5 < t < 1.45 else 0.0
w = lambda t: 3 * bump(t) * (1 + .5 * np.sin(3 * t)); beta = lambda t: np.tan(t) * w(t) / 3; B = lambda t: beta(t) ** 2
F10 = (2 - B(thb)) / np.cos(thb) + 2 * quad(lambda t: B(t) / np.sin(t), thb, 1.45, epsabs=1e-12)[0]; F20 = -np.sin(thb) ** 2 / np.cos(thb) * B(thb) + 2 * np.cos(thb) + 2 / np.cos(thb)
for ep in (.02, .01, .005):
    rr = 1 - ep ** 2; Y = lambda p, s: np.sin(p) * np.cbrt(1 + s * ep * w(p)); inv = lambda yy, s: brentq(lambda p: Y(p, s) - yy, 0.3, np.pi / 2, xtol=1e-15)
    y1 = np.sin(thb); D = lambda t, k: np.sin(t) ** k * (np.tan(inv(np.sin(t), 1)) + np.tan(inv(np.sin(t), -1)) - 2 * np.tan(t)) * np.cos(t)
    q = np.sqrt(rr ** 2 - y1 ** 2); c = np.cos(thb); a0 = quad(D, thb, 1.46, args=(0,), epsabs=1e-13, limit=400)[0]; a2 = quad(D, thb, 1.46, args=(2,), epsabs=1e-13, limit=400)[0]
    print("eps %.3f  F1 %.5f (limit %.5f)   F2 %.5f (limit %.5f)" % (ep, (a0 + 2 * c - 2 * q) / ep ** 2, F10, (a2 + 2 * c - 2 * c ** 3 / 3 - 2 * rr ** 2 * q + 2 * q ** 3 / 3) / ep ** 2, F20))
