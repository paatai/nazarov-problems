# Curated by Paata Ivanisvili
# Own tests for the audit of Theorem E1: identities (1.1), (1.2), scaling of c(nu), the formula for Theta', and Lemma P with the worst function h.
import numpy as np
from scipy.special import gamma
from scipy.integrate import quad
rng = np.random.default_rng(1); d, s = 3, 1.4
Y = rng.normal(size=(40, d)); m = rng.random(40)
D = lambda r, x: r**(-s/2)*(m*np.exp(-((x-Y)**2).sum(1)/2/r)).sum()
def N(r, x): z = x-Y; return r**(-s/2)*np.einsum('i,ij,ik->jk', m*np.exp(-(z**2).sum(1)/2/r), z, z)/r
x = rng.normal(size=d); r = .7; h = 1e-4; I = np.eye(d)
H = np.array([[(D(r, x+h*I[i]+h*I[j])-D(r, x+h*I[i]-h*I[j])-D(r, x-h*I[i]+h*I[j])+D(r, x-h*I[i]-h*I[j]))/4/h/h for i in range(d)] for j in range(d)])
print('A_r = D_r I - N_r = -r D^2 D_r: error', abs(D(r, x)*I-N(r, x)+r*H).max(), '| (1.1): error', abs(np.trace(N(r, x))-s*D(r, x)-2*r*(D(r+h, x)-D(r-h, x))/2/h))
for a in (.3, 1.6):
    z = rng.normal(size=d); L = quad(lambda t: np.exp(-(s+a)/2*t)*np.exp(-(z @ z)/2*np.exp(-t)), -40, 60, limit=400)[0]; print(f'(1.2), a={a}: ratio', L/(2**((s+a)/2)*gamma((s+a)/2)*(z @ z)**(-(s+a)/2)))
# c(nu^l) = l^{a-1} c(nu) for R(phi) = 1/2 sum K_a(x-y)(phi(x)-phi(y))
a = 1.6; l = 1.7; phi = lambda X: np.exp(-(X**2).sum(-1))*(1+X[..., 0])
def Rf(P, w, f): z = P[:, None]-P[None]; q = (z**2).sum(-1)+np.eye(len(P)); return .5*np.einsum('ij,ijk->k', w[:, None]*w[None]*q**(-(s+a)/2)*(f(P)[:, None]-f(P)[None]), z)
print('scaling R_{nu^l}(phi) = l^{a-1-s} R_nu(phi(./l)): error', abs(Rf(Y/l, m*l**-s, phi)-l**(a-1-s)*Rf(Y, m, lambda X: phi(X/l))).max())
# Lemma P: finite measure mu, base point with probability mu: (S2) holds. mu = cascade in direction e with masses (p,1-p) at each level, ratio 1/2 (and 1/4); h = indicator of a negative mean
for p, ratio in ((.1, .5), (.02, .5), (.2, .25), (.02, .25)):
    n = 12; X = np.zeros(1); w = np.ones(1)
    for k in range(n): X = np.r_[X, X+(1-ratio)*ratio**k]; w = np.r_[w*(1-p), w*p]
    sg = np.log(1-p)/np.log(ratio); o = []; F = []
    for k in range(int(n*np.log(1/ratio)/np.log(2))-2):                 # r = 4^{-k}: from the largest scale down
        r = 4.0**-k; E = (X[:, None]-X[None])**2/r; F.append(r**(-sg/2)*((1-E)*np.exp(-E/2)) @ w)
    F = np.array(F); Lam = max(r_ for r_ in [ (4.0**-k)**(-sg/2)*(np.exp(-(X[:, None]-X[None])**2/2/4.0**-k) @ w).max() for k in range(len(F))])
    val = [(w*np.minimum(0, F[:K].mean(0))).sum() for K in range(1, len(F)+1)]; sc = [v/Lam*(K/(1+np.log(K)))**.5 for K, v in enumerate(val, 1)]
    print(f'Lemma P, masses ({p},{1-p}), ratio {ratio}, s={sg:.3f}: worst mean over K scales, K=1,2,4,8,..:', ' '.join(f'{val[K-1]:.4f}' for K in (1, 2, 4, 8, 16) if K <= len(val)), '| divided by Lambda((1+log K)/K)^(1/2):', ' '.join(f'{sc[K-1]:.4f}' for K in (1, 2, 4, 8, 16) if K <= len(val)))
