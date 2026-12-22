"""Curated by Paata Ivanisvili
Lemma 3(b): the integral of p_s V_3^(-(d-s)) over pairs (y,z), modulo dilations, is zero for every s > 1.
On the cylinder (P = e^t, Q = e^-t, R = 2cosh t - 2cos(phi)) the integral is, up to a positive constant that depends on d,
  I(s) = int_R int_0^pi p_s(t,phi) sin(phi)^(s-2) dphi dt        (the dimension d drops out).
Printed: I(s) divided by the integral of the absolute value. Control: a wrong power of sin(phi) does not give zero.
Composite Gauss-Legendre rule on a grid that is graded towards t = 0 and phi = 0, pi.
"""
import numpy as np
xg, wg = np.polynomial.legendre.leggauss(16)
def rule(br):
    a, b = np.array(br[:-1]), np.array(br[1:]); return ((a+b)[:, None]/2+(b-a)[:, None]/2*xg).ravel(), ((b-a)[:, None]/2*wg).ravel()
def grid(top, far): return [0.]+list(np.exp(np.linspace(-20, np.log(top), 50)))+far
t, wt = rule(grid(.5, list(np.linspace(.5, 14, 28)[1:]))); a, wa = rule(grid(np.pi/2, []))
def I(s, pw):                                        # p_s = cos(phi) + R^(k+1) cosh(kt) + 2 sinh(t) sinh(kt) R^k, k = -(s+1)/2
    k = -(s+1)/2; T = t[:, None]; tot = 0.; ab = 0.
    for far in (False, True):                        # phi = a and phi = pi - a
        c = -np.cos(a) if far else np.cos(a); hs = np.cos(a/2)**2 if far else np.sin(a/2)**2
        R = 4*np.sinh(T/2)**2+4*hs[None, :]; p = c[None, :]+R**(k+1)*np.cosh(k*T)+2*np.sinh(T)*np.sinh(k*T)*R**k
        w = wt[:, None]*(wa*np.sin(a)**pw)[None, :]; tot += (w*p).sum(); ab += (w*abs(p)).sum()
    return tot/ab
for s in (1.5, 2, 2.5, 4, 7.3, 13): print("s=%4.1f: I / int|.| = %9.1e ; control, sin^(s-1): %7.3f" % (s, I(s, s-2), I(s, s-1)), flush=True)
