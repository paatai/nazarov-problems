# Curated by Paata Ivanisvili
"""Hostile audit A: (1) the parameters (C, sigma) converge to (0, sigma_0) as eps -> 0, with sigma_0 from F_1^0(0,sigma_0)=0 (Step 3);
(2) control: if (B) or (C) is violated, M_K is not constant on the range; (3) the section volume as a function of all translations:
A^(1/3) is concave and the maximum is the critical point of Lemma 2; (4) the second-order equation Var_t G(S t) = const/(1-S^2) for the
limit profile, computed from the definition of the second variation (Section 8)."""
import numpy as np
from scipy.optimize import brentq, fsolve
from scipy.integrate import quad
from body_r4 import Body, b0, step
lo, hi, cut = .75, 1.05, .2
eta = lambda p: np.exp(-.02 / ((p - hi) * (hi + .35 - p))) if hi < p < hi + .35 else 0.0
chi = lambda p: float(step(np.array((p - lo + cut) / cut)) * step(np.array((hi + cut - p) / cut)))
def F10(C, s):
    B = lambda t: (chi(t) * b0(t, C) + s / 3 * np.tan(t) * eta(t)) ** 2
    return (2 - B(hi)) / np.cos(hi) + 2 * sum(quad(lambda t: B(t) / np.sin(t), u, v, epsabs=1e-12, limit=200)[0] for u, v in ((hi, hi + cut), (hi + cut, hi + .35)))
s0 = brentq(lambda s: F10(0.0, s), 0, 50); print("(1) sigma_0 = %.6f, F_1^0(0,0) = %.4f < 0" % (s0, F10(0.0, 0.0)))
g = (0.0, s0)
for eps in (.01, .005, .0025, .00125):
    B = Body(eps, lo, hi, cut); v = fsolve(B.F, g, xtol=1e-10); print("    eps=%.5f  C=%+.5f  sigma=%.5f   C/eps=%.3f  (sigma-sigma_0)/eps=%.3f" % (eps, *v, v[0] / eps, (v[1] - s0) / eps))
eps = .005; B = Body(eps, lo, hi, cut); v = fsolve(B.F, g, xtol=1e-11); k3 = 4 * np.pi / 3
print("(2) control: (c_2-M_K)/(c_2-kappa_3 r^3) at five directions of the range")
for name, w in (("solution", v), ("sigma + 0.5", v + [0, .5]), ("C + 0.5", v + [.5, 0])):
    B.build(*w); print("    %-12s" % name, " ".join("%.5f" % ((k3 - B.M(np.arccos(c))[0]) / (k3 - k3 * B.r ** 3)) for c in (.705, .74, .78, .82, .855)))
B.build(*v); print("(3) all translations")
for c in (.72, .85, .3, .97):
    psi = np.arccos(c); m, h0 = B.M(psi); s = 1 / np.tan(psi); hs = []; H = np.linspace(-1, 1, 81) * .97 * np.sqrt(1 + s * s)
    A = np.array([B.section(psi, h) if abs(h) < .9 else np.nan for h in H]); ok = ~np.isnan(A); q = np.cbrt(A[ok]); print("    |<u,e>|=%.2f  max on the grid %.8f <= M_K %.8f: %s   second differences of A^(1/3) all negative: %s" % (c, np.nanmax(A), m, np.nanmax(A) <= m + 1e-12, (np.diff(q, 2) < 0).all()))
print("(4) limit profile b_0: (1-S^2) Var over t in [0,1] of G(S t), G = f'(phi)/sin(phi), cos phi = S t")
G = lambda t: np.sqrt(2) * (np.sqrt(1 + t * t) / (1 - t * t) + (-np.arctanh(1 / np.sqrt(1 + t * t)) + np.sqrt(2) * np.arctanh(t * np.sqrt(2) / np.sqrt(1 + t * t) if t * np.sqrt(2) / np.sqrt(1 + t * t) < 1 else 1 - 1e-16)))
# int sqrt(1+t^2)/(t(1-t^2)) dt = int [1/t + 2t/(1-t^2)]/sqrt(1+t^2) dt; antiderivative found numerically to avoid errors
def Gn(ts):
    F = [quad(lambda x: (np.sqrt(1 + x * x) / (x * (1 - x * x)) - 1 / x), 0, t, epsabs=1e-13)[0] + np.log(t) for t in ts]
    return np.sqrt(2) * (np.sqrt(1 + ts ** 2) / (1 - ts ** 2) + np.array(F))
X, W = np.polynomial.legendre.leggauss(120)
for S in (.2, .5, .8, .95):
    y = (X + 1) / 2; t = y ** 4; w = W / 2 * 4 * y ** 3; v_ = Gn(S * t); m = np.sum(w * v_); print("    S=%.2f  %.8f" % (S, (1 - S * S) * (np.sum(w * v_ ** 2) - m * m)))
