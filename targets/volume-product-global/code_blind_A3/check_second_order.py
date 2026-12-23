"""Curated by Paata Ivanisvili
Section 9 of the report: for log rho_K = eps*Y, Y zonal harmonic of degree k (q = 1), eps -> 0:
delta(K,M) = (n/2)(E_k-n+1)(1+kappa)^2 eps^2 <Y^2>,  D(M) = (n/2)(E_k-2n) kappa^2 eps^2 <Y^2>,  kappa = (n-1) mu_k,  E_k = k(k+n-2)."""
import numpy as np
from scipy.special import gegenbauer
from check_ratio import run
for n in (8, 12, 20):
    for k in (4, 6, 8):
        P = np.poly1d(gegenbauer(k, (n-2)/2).coeffs); P = P/P(1.0); dP = P.deriv(); x, w = np.polynomial.legendre.leggauss(400); th = (x+1)*np.pi/2; m = w*np.sin(th)**(n-2); m /= m.sum(); Y2 = m@P(np.cos(th))**2
        mu = np.prod([-(2*i-1)/(n+2*i-3) for i in range(1, k//2+1)]); kap = (n-1)*mu; E = k*(k+n-2); pd = n/2*(E-n+1)*(1+kap)**2*Y2; pD = n/2*(E-2*n)*kap**2*Y2; out = []
        for e in (2e-3, -2e-3):
            e2 = e*4/k; D, d, _ = run(n-1, 1, lambda t: e2*P(np.cos(t)), lambda t: -e2*np.sin(t)*dP(np.cos(t))); out += [d/(pd*e2**2), D/(pD*e2**2)]
        print(f"n={n:2d} k={k}: kappa={kap:+.4f}  delta/predicted = {out[0]:.4f}, {out[2]:.4f}   D(M)/predicted = {out[1]:.4f}, {out[3]:.4f}   (eps, -eps)", flush=True)
