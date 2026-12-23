"""optional_Mn.diff for n = 3 (evidence only): first variation of the volume of M_3 against the volume formula (A.1) of Arman, Bondarenko, Prymak and Radchenko,
V = 4pi/3 - int(|grad h|^2/2-(h-1)^2) for width 2, by quadrature on the sphere; phi is odd, invariant under all permutations, <= 0 on the positive octant."""
import numpy as np
from math import pi, sqrt
nz, nf = 2400, 4800; z = (np.arange(nz)+.5)*2/nz-1; f = (np.arange(nf)+.5)*2*pi/nf; Z, F = np.meshgrid(z, f, indexing='ij'); R = np.sqrt(1-Z*Z); X, Y = R*np.cos(F), R*np.sin(F); w = 2/nz*2*pi/nf
def phi(X, Y, Z, e=.03):
    p = X*Y*Z; bump = lambda q, ok: np.where(ok & (q > e), np.exp(-.01/np.maximum(q-e, 1e-12)), 0); return bump(-p, (X < 0) & (Y < 0) & (Z < 0))-bump(p, (X > 0) & (Y > 0) & (Z > 0))
def h0(X, Y, Z):
    P = np.sqrt(sum(np.maximum(c, 0)**2 for c in (X, Y, Z))); M = np.sqrt(sum(np.maximum(-c, 0)**2 for c in (X, Y, Z))); return np.where(P >= M, sqrt(2)*P, 2-sqrt(2)*M)
def V(t):
    H = lambda a, b, c: h0(a, b, c)+t*phi(a, b, c); d = 1e-4; g = 0
    for e in ((-Y/R, X/R, 0*Z), (-Z*X/R, -Z*Y/R, R)):
        ev = lambda s: H(np.cos(s)*X+np.sin(s)*e[0], np.cos(s)*Y+np.sin(s)*e[1], np.cos(s)*Z+np.sin(s)*e[2]); g = g+((ev(d)-ev(-d))/(2*d))**2
    return 4*pi/3-np.sum(g/2-(H(X, Y, Z)-1)**2)*w
v0 = V(0); t = .01; I = np.sum(phi(X, Y, Z)[(X > 0) & (Y > 0) & (Z > 0)])*w
print('|M_3|/kappa_3 = %.5f (exact 0.879558)' % (v0/(4*pi/3)))
print('first variation: numerically %.5f, formula (2-(2-sqrt2)^2) int phi = %.5f' % ((V(t)-V(-t))/(2*t), (2-(2-sqrt(2))**2)*I)); print('|K_t|-|M_3| at t = 0.01: %.6f' % (V(t)-v0))
