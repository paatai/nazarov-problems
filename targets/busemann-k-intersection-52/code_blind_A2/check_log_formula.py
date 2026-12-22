"""Curated by Paata Ivanisvili
Deterministic check (n = 2) of the identity behind Lemma 5(ii):
  e^{-gamma} int_S N_0^{-2} d theta = 2 int_{R^2} E[e^{-(X.y)^2}] Xi(y) dy,   Xi(y) = exp(-E l((X.y)^2)),
  l(z) = log z + gamma + E_1(z).   Quadrature with the exact distribution of X.theta on a grid.  Evidence only."""
import numpy as np
from scipy.special import exp1
GAM = np.euler_gamma
def ell(z): return np.where(z < 1e-8, z, np.log(np.maximum(z,1e-300)) + GAM + exp1(np.maximum(z,1e-300)))
def run(rho, name, K=1200, R=400, M=90):
    t = (np.arange(K)+0.5)*2*np.pi/K; x, wx = np.polynomial.legendre.leggauss(24); s = (x+1)/2; ws = wx/2
    r0 = rho(t); A = np.sum(r0**2)/2*2*np.pi/K; r0 = r0*np.sqrt(np.pi/A)
    rr = r0[:,None]*s[None,:]; W = (r0[:,None]**2*s[None,:]*ws[None,:]*2*np.pi/K)/np.pi      # law of X on K, |K| = pi
    lg = np.linspace(-9, 14, R); dl = lg[1]-lg[0]; L = Rg = 0.0
    for th in (np.arange(M)+0.37)*np.pi/M:                                                     # N_0 and Xi are even in y
        p = np.abs(rr*np.cos(t[:,None]-th)); E0 = np.sum(W*np.log(p)); L += np.exp(-2*E0)
        for u in lg:
            lam = np.exp(u); z = (lam*p)**2
            Rg += lam**2*np.exp(-np.sum(W*ell(z)))*np.sum(W*np.exp(-z))*dl
    f = 2*np.pi/M
    print(f"{name}: left {np.exp(-GAM)*L*f:.4f}   right {2*Rg*f:.4f}")
run(lambda t: np.ones_like(t), "disc")
run(lambda t: 1.0+0.55*np.cos(3*t)+0.25*np.sin(t), "star")
