"""Curated by Paata Ivanisvili
Monte Carlo test of the formulas (i) p = 1, (ii) p = 0 of Lemma 5 in the plane (n = 2),
for a disc and for a star body that is neither convex nor symmetric.  Evidence only."""
import numpy as np
rng = np.random.default_rng(7)
GAM = 0.5772156649015329
def rho_disc(t): return np.ones_like(t)
def rho_star(t): return 1.0 + 0.55*np.cos(3*t) + 0.25*np.sin(t)
def norm(rho):
    t = np.linspace(0, 2*np.pi, 20001)[:-1]
    a = 0.5*np.mean(rho(t)**2)*2*np.pi
    return lambda s: rho(s)*np.sqrt(np.pi/a)
def sample(rho, N):
    R = 1.02*rho(np.linspace(0, 2*np.pi, 5001)).max(); out = []; c = 0
    while c < N:
        x = rng.uniform(-R, R, (2*N, 2)); r = np.hypot(x[:,0], x[:,1]); t = np.arctan2(x[:,1], x[:,0])
        x = x[r <= rho(t)]; out.append(x); c += len(x)
    return np.concatenate(out)[:N]
def direct(rho, p, m=720, k=1500):
    # int_S N_p^{-n} d theta by quadrature in polar coordinates on K
    t = (np.arange(k)+0.5)*2*np.pi/k; th = (np.arange(m)+0.31)*2*np.pi/m
    r = rho(t); A = np.sum(r**2/2)*2*np.pi/k; tot = 0
    c = np.abs(np.cos(t[None,:]-th[:,None]))
    if p == 0: E = np.sum((r**2/2*(np.log(r)-0.5)+r**2/2*np.log(c)), axis=1)*2*np.pi/k/A; Nn = np.exp(-2*E)
    else: E = np.sum(r**(2+p)/(2+p)*c**p, axis=1)*2*np.pi/k/A; Nn = E**(-2/p)
    return np.mean(Nn)*2*np.pi
def poisson_det(rho, p, M, cut):
    # sum over points with weight > cut; the rest is replaced by its mean (cut small)
    X = sample(rho, 400000); C = X.T@X/len(X); vals = np.empty(M)
    if p == 0: lam = -np.log(cut); mean_small = cut
    else:
        # |s|^p = a int (1-e^{-w s^2}) w^{-1-p/2} dw,  a = (p/2)/Gamma(1-p/2)
        from math import gamma
        a = (p/2)/gamma(1-p/2); lam = a*cut**(-p/2)/(p/2); mean_small = a*cut**(1-p/2)/(1-p/2)
    for j in range(M):
        fac = 1.0
        if p == 0:
            # For n = 2 the largest weight W is uniform on (0,1).  det^{-1/2} is of the order W^{-1/2}, which has
            # infinite variance; so W is drawn with the density W^{-1/2}/2 and the value is multiplied by 2 W^{1/2}.
            W = rng.random()**2; fac = 2*np.sqrt(W)
            if W > cut:
                q = rng.poisson(np.log(W/cut)); w = np.append(cut*(W/cut)**rng.random(q), W); ms = mean_small
            else: w = np.array([W]); ms = W
        else:
            q = rng.poisson(lam); w = cut*rng.random(q)**(-2/p); ms = mean_small
        x = X[rng.integers(0, len(X), len(w))]
        S = (x*w[:,None]).T@x + ms*C
        if p == 0: z = X[rng.integers(0, len(X))]; S = S + np.outer(z, z)
        vals[j] = fac*np.linalg.det(S)**-0.5
    return vals.mean(), vals.std()/np.sqrt(M)
from math import gamma, pi, exp
for name, rho in (("disc", norm(rho_disc)), ("star", norm(rho_star))):
    L = exp(-GAM)*direct(rho, 0); v, e = poisson_det(rho, 0, 200000, 1e-5)
    print(f"{name}: p=0  left {L:.4f}   right {2*pi*v:.4f} +- {2*pi*e:.4f}")
    p = 1.0; L = gamma(2/p)/p*direct(rho, p); v, e = poisson_det(rho, p, 150000, 1e-3)
    print(f"{name}: p=1  left {L:.4f}   right {pi*v:.4f} +- {pi*e:.4f}")
print("ratio |Gamma_p K| / |Gamma_p B| for the star body (at most 1):")
s, d = norm(rho_star), norm(rho_disc)
for p in (-0.9, -0.5, -0.1, 0, 0.3, 1.0, 1.9): print(f"  p={p:5.2f}  {direct(s,p,360,40000)/direct(d,p,360,40000):.5f}")
