# Curated by Paata Ivanisvili
"""Hostile audit A: the growth step (7.1)-(7.2) of constructor_A.md on the model F = Re(exp(exp(R z)) - e), q = 0 (evidence only).

p = 0 is a zero; a_p = area{|z|<1/4, F>0}; E_p = log M(3/4)/M(1/8); I_p = log M(s_a)/M(s_b), s_a = sqrt2/64, s_b = 2^-11/sqrt2.
p' = the zero next to the maximum point y = 3/4 of |F| on |z| <= 3/4 (it lies within 8t = 2^-8 of y when R is large).
Expected: log2(1+E_p) - log2(1+I_p) grows linearly in 1/a_p, and log2(1+E_p) - log2(1+I_p') stays bounded.
"""
import numpy as np
from math import pi, sqrt, log2, e
from scipy.optimize import brentq

sa, sb = sqrt(2)/64, 2**-11/sqrt(2)
th = np.exp(2j*pi*np.arange(4000)/4000)


def F(z, R):
    w = np.exp(R*z)
    return np.exp(w.real)*np.cos(w.imag)-e


def lM(c, r, R):          # log of the maximum over the disc = maximum over the circle (F is harmonic)
    return np.log(np.max(np.abs(F(c+r*th, R))))


n = 1500
x = (np.arange(n)+.5)/n*.5-.25
X, Y = np.meshgrid(x, x)
Z = X+1j*Y
D = np.abs(Z) < .25
print("  R    a_p   1/a_p    E_p     I_p   log2(1+E)-log2(1+I)   |p'-y|/8t    I_p'   log2(1+E)-log2(1+I')")
for R in (1, 2, 3, 4, 5, 6, 7, 8):
    a = np.sum(F(Z, R)[D] > 0)*(.5/n)**2
    E = lM(0, .75, R)-lM(0, .125, R)
    I = lM(0, sa, R)-lM(0, sb, R)
    ys = np.linspace(0, pi/(2*R), 200001)
    v = F(.75+1j*ys, R)
    k = np.argmax(v < 0)
    y0 = brentq(lambda s: float(F(.75+1j*s, R)), ys[k-1], ys[k])
    p1 = .75+1j*y0
    I1 = lM(p1, sa, R)-lM(p1, sb, R)
    print(f"{R:3d} {a:7.4f} {1/a:6.2f} {E:8.2f} {I:6.2f} {log2(1+E)-log2(1+I):12.2f} {y0*2**8:18.2f} {I1:11.2f} {log2(1+E)-log2(1+I1):14.2f}")
