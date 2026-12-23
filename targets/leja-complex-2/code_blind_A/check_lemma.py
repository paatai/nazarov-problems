# Curated by Paata Ivanisvili
"""Numerical sanity checks for section 4 of blind_reconstruction_A.md (not part of the proof).

(1) harmonic measure of (R/2, 4R) from P = c+id, |P| = R, |c| <= d, is >= 1/10.
(2) Lemma 4.3: for full Whitney nets (depth layers s = 2^-j with horizontal spacing s/2) in the
    non-switching region, the sum of F_{a,b}(P)^+ stays bounded as b/a varies.
    The sum over a layer is computed as an integral on a logarithmic grid.
(3) sign of F on the real non-switching set {x >= 0.9 b} u {x <= -0.9 a}.
"""
import numpy as np

phi = np.linspace(np.pi/4, 3*np.pi/4, 20001)
c, d = np.cos(phi), np.sin(phi)
om = (np.arctan((4-c)/d) - np.arctan((0.5-c)/d))/np.pi
print("min harmonic measure of (R/2,4R) for upper points: %.4f" % om.min(), flush=True)


def F(t, a, b):
    pL, pR = b/(a+b), a/(a+b)
    return pL*np.log(np.abs(1+a/t)) + pR*np.log(np.abs(1-b/t))


g = np.geomspace(1e-9, 1e9, 60001)
for b in [1.0, 2.0, 5.0, 20.0, 100.0, 1e3, 1e5]:
    a = 1.0
    x = np.concatenate([0.9*b*np.geomspace(1, 1e8, 40001), -0.9*a*np.geomspace(1, 1e8, 40001)])
    fmax = F(x + 0j, a, b).max()
    tot = 0.0
    for j in range(-40, 30):            # depth layers s = 2^-j
        s = 2.0**(-j)
        dd = 1.5*s
        for sign in (1.0, -1.0):
            cs = sign*g*max(s, 1.0)
            t = cs + 1j*dd
            R = np.abs(t)
            right = (cs >= 0.9*b) & (dd <= cs)
            left = (cs <= -0.9*a) & (dd <= -cs)
            up = (dd > np.abs(cs)) & (R >= min(a, b)/8)
            v = np.where(right | left | up, np.maximum(F(t, a, b), 0), 0)
            order = np.argsort(np.abs(cs))
            tot += np.trapezoid(v[order], np.abs(cs)[order])/(s/2)
    print("b/a = %8.0f:  max F on real non-switching set %.3e   sum of F^+ over net %.3f" % (b, fmax, tot), flush=True)
