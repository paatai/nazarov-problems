# Curated by Paata Ivanisvili
"""Check of the linearisation at the disc (section 8 of the report; evidence only).

(i) the multiplier 3/sin^2(a) [cos ka - cot a sin(ka)/k] of the cubed half-chord equals -(6/k) C^{(2)}_{k-2}(cos a);
(ii) it is > 1-k^2 for 0 < a < pi, k >= 3 (no resonance);
(iii) finite differences: perturbed discs h = 1 + eps cos(k phi), exact caps of fixed area, give the same multiplier.
"""
import numpy as np
from scipy.special import eval_gegenbauer
from scipy.optimize import brentq

a = np.linspace(0.02, np.pi-0.02, 2001)
gap = np.inf; err = 0
for k in range(2, 40):
    m = 3/np.sin(a)**2*(np.cos(k*a)-np.sin(k*a)/np.tan(a)/k)
    err = max(err, np.max(np.abs(m+6/k*eval_gegenbauer(k-2, 2, np.cos(a))))/k**2)
    if k >= 3:
        gap = min(gap, np.min(m-(1-k*k)))
print("identity error", err, " min over k>=3 of multiplier-(1-k^2) on [0.02,pi-0.02]:", gap)

def half_chord(k, eps, phi, area_cut):
    q = np.linspace(0, 2*np.pi, 200001)
    h = lambda p: 1+eps*np.cos(k*p); h1 = lambda p: -eps*k*np.sin(k*p); r = lambda p: 1+eps*(1-k*k)*np.cos(k*p)
    X = lambda p: (h(p)*np.cos(p)-h1(p)*np.sin(p), h(p)*np.sin(p)+h1(p)*np.cos(p))
    e = (np.cos(phi), np.sin(phi))
    w = lambda p, t: X(p)[0]*e[0]+X(p)[1]*e[1]-t
    def cap(t):
        lo = brentq(w, phi-np.pi, phi, args=(t,), xtol=1e-14); hi = brentq(w, phi, phi+np.pi, args=(t,), xtol=1e-14)
        x, wt = np.polynomial.legendre.leggauss(80)
        p = (hi+lo)/2+(hi-lo)/2*x
        # area of the sector = 1/2 int h r dp, minus the triangle with the chord
        P, Q = X(lo), X(hi)
        return (hi-lo)/4*np.sum(wt*h(p)*r(p))-0.5*(P[0]*Q[1]-P[1]*Q[0]), np.hypot(P[0]-Q[0], P[1]-Q[1])/2
    t = brentq(lambda t: cap(t)[0]-area_cut, -0.999, 0.999, xtol=1e-14)
    return cap(t)[1]

worst = 0
for k in (2, 3, 4, 5, 7):
    for al in (0.5, 1.1, 1.5707, 2.2, 2.8):
        area_cut = al-np.sin(al)*np.cos(al); eps = 1e-5
        d = (half_chord(k, eps, 0.0, area_cut)-half_chord(k, -eps, 0.0, area_cut))/(2*eps)
        num = 3*d/np.sin(al)
        ex = 3/np.sin(al)**2*(np.cos(k*al)-np.sin(k*al)/np.tan(al)/k)
        worst = max(worst, abs(num-ex))
print("finite-difference check of the multiplier, max error", worst)
