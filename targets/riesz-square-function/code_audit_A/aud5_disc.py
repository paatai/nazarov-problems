# Curated by Paata Ivanisvili
"""Hostile audit A, script 5: the spectral formula of Theorem 2' for a singular measure of codimension two.

nu' = H^2 on the annulus delta<|y|<1 of a 2-plane in R^4, s=2, x=0.
Direct value: Q = 2 int |y|^{-3} [U(y)-U(0)-y.grad U(y)] dy,  U = potential int |y-z|^{-1} dz of the annulus,
which is explicit (complete elliptic integrals):
   disc of radius a:  U = 4a E(rho/a) (rho<a),   U = 4 rho [E(a/rho)-(1-a^2/rho^2) K(a/rho)] (rho>a), modulus notation.
Spectral value: sum over even l of 2(l+1) int_R b_l(tau) 4 sin^2(tau L/2)/tau^2 dtau,  L=log(1/delta)
(2(l+1) = sum_m |int_{S^1} Y_lm|^2 for a 2-plane in R^4).
As delta->0 the value tends to a finite limit although nu' is not homogeneous at the two edges:
planes are in the null space of the form (b_l(0)=0 for even l).
"""
import numpy as np, mpmath as mp
from scipy.special import loggamma, gamma, ellipk, ellipe
from numpy.polynomial.legendre import leggauss
s = 2.; d = 4

def b(l, tau):
    i = 1j
    k = np.exp(loggamma((l+s+i*tau)/2)+loggamma((l-1-i*tau)/2)-loggamma((l+d-s-i*tau)/2)-loggamma((l+d+1+i*tau)/2))
    return np.pi**(d/2-1)*gamma((d+1-s)/2)/gamma((s-1)/2)*tau*np.imag(k)

def direct(dl):
    """(1-r d/dr)V / r^2 = -d/dr (V/r) with V=U-U(0), so Q = 4 pi [ V(dl)/dl - V(1) ] (exact)"""
    E = mp.ellipe(dl*dl); K = mp.ellipk(dl*dl); U0 = 2*mp.pi*(1-dl)
    return 4*mp.pi*((4*E-4*dl-U0)/dl-(4-4*E+4*(1-dl*dl)*K-U0))

def spectral(L, lmax):
    x, w = leggauss(16); tot = 0; vals = []
    for l in range(0, lmax+1, 2):
        T = 200.*(l+3); e = np.linspace(0, 1, 401)**3*T; t = (e[:-1, None]+(e[1:]-e[:-1])[:, None]*(x+1)/2); ww = (e[1:]-e[:-1])[:, None]/2*w
        f = 2*b(l, t)*4*np.sin(t*L/2)**2/t**2
        v = (ww*f).sum()
        # tail tau>T: b_l ~ B tau^{-3}, sin^2 -> 1/2
        B = b(l, np.array([T]))[0]*T**3
        v += 2*B*2/(4*T**4)
        vals.append(2*(l+1)*v)
    vals = np.array(vals); S = np.cumsum(vals); n = np.arange(0, lmax+1, 2)+1.0
    # terms ~ c n^{-2}...: Richardson on the partial sums
    k = len(S); c = vals[-1]*n[-1]**3
    return S[-1]+c/(4*(n[-1]+1)**2), vals

if __name__ == "__main__":
    mp.mp.dps = 20
    for dl in (0.5, 0.25, 0.125, 1/16., 1/256.):
        D = direct(mp.mpf(dl)); S, v = spectral(np.log(1/dl), 160)
        print("delta=%.5f  direct %.8f   spectral %.8f   rel.diff %.1e" % (dl, float(D), S, abs(float(D)-S)/S), flush=True)
    S, v = spectral(60.0, 160)
    print("limit delta->0: spectral (L=60) %.6f, exact 16 pi^2-32 pi = %.6f ; bounded, as Theorem 2' requires for a plane" % (S, 16*np.pi**2-32*np.pi))
