# Curated by Paata Ivanisvili
"""Floating point sanity checks (not used in the proof) of the parts of Lemma 11 of constructor_A5.md that hold for all convex bodies, for bodies of revolution in R^3:
E[h s] = E rho^3; D' := Lap h + 2h - 2 s^(1/2) >= 0; (e): R^(-3/2) E d <= R G - E<grad d, grad h>; (a): Y <= W(|eta|+|d|)."""
import numpy as np
rng = np.random.default_rng(2)
N = 20001
b = np.linspace(0, np.pi, N)[1:-1]; w = np.sin(b); w = w/w.sum()
E = lambda f: (w*f).sum()
for trial in range(6):
    c = rng.standard_normal(3)*np.array([1, .4, .15])*rng.uniform(.002, .02)
    t = np.cos(b)
    from numpy.polynomial import legendre as L
    P = np.zeros(9); P[4], P[6], P[8] = c
    h = 1+L.legval(t, P); h1 = -np.sin(b)*L.legval(t, L.legder(P)); h2 = np.sin(b)**2*L.legval(t, L.legder(P, 2))-t*L.legval(t, L.legder(P))
    r1, r2 = h2+h, h1*np.cos(b)/np.sin(b)+h
    if min(r1.min(), r2.min()) <= 0: print("not convex"); continue
    s = r1*r2
    ang = b+np.arctan2(h1, h); R0 = np.hypot(h, h1)
    rho = np.interp(b, ang, R0)
    m = E(h); h, h1, s, rho, r1, r2 = h/m, h1/m, s/m**2, rho/m, r1/m, r2/m
    d = np.log(h/rho); d1 = np.gradient(d, b); eta = h-1
    R = rho.max()/rho.min(); G = E(h1**2)
    Y = np.sqrt(E(rho**4)/E(rho**2)**2-1)/2
    print("R=%.4f: E hs - E rho^3 = %.1e; min D' = %.1e; (e) %.3e <= %.3e; (a) %.3e <= %.3e; E d/G = %.3f" % (R, E(h*s)-E(rho**3), (r1+r2-2*np.sqrt(s)).min(), R**-1.5*E(d), R*G-E(d1*h1), Y, R**2*(np.sqrt(E(eta**2))+np.sqrt(E(d**2))), E(d)/G))
