# Curated by Paata Ivanisvili
# Numerical sanity checks of statements in the introduction, Section 3 and Section 7 (evidence only).
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre, jv, gammaln
rng = np.random.default_rng(5)
# 1. Q_L = 4 pi L^2/(2n+1) for harmonics, 4 pi L^2/D_L for sums; gamma = 1 exactly for sums
x, w = leggauss(1200)
for n in (20, 80, 200):
    L2 = n*(n+1); q = 2*np.pi*L2*np.sum(w*eval_legendre(n, x)**2)
    print("harmonics n=%d: Q_L/(4 pi L^2/(2n+1)) = %.12f" % (n, q*(2*n+1)/(4*np.pi*L2)))
for L, a0 in ((60, 0.), (60, .5), (150, .5)):
    ms = np.arange(int(np.ceil(a0*L)), L+1); D = np.sum(2*ms+1)
    K = sum((2*m+1)*eval_legendre(m, x) for m in ms)/D
    th = np.arccos(x); sup = np.max(np.abs(K)*(1+L*th)); anti = abs(sum((2*m+1)*(-1.)**m for m in ms))/D
    print("sum of degrees %d..%d: Q_L D_L/(4 pi L^2) = %.12f, sup |K|(1+d) = %.3f, L|K(antipode)| = %.3f" % (ms[0], L, 2*np.pi*np.sum(w*K**2)*D/(4*np.pi), sup, L*anti))
# 2. the four claims (3.3) for the operator B on random and on clustered configurations
def check(J, U, dim, lam, scale):
    v = rng.normal(size=(J, dim)); c = rng.normal(size=dim)
    v = v+scale*c; v /= np.linalg.norm(v, axis=1)[:, None]
    u = rng.normal(size=(U, dim))+scale*c; u /= np.linalg.norm(u, axis=1)[:, None]
    psi = rng.exponential(size=U)*5/U
    C = v.T@v; A = (u.T*psi)@u; Dm = np.eye(dim)+C+lam*A; Di = np.linalg.inv(Dm); B = Di@C@Di
    ev = np.linalg.eigvalsh(B); om = ((v@v.T)**2).sum(1)-1+lam*((u@v.T)**2*psi[:, None]).sum(0)
    lb = np.sum((2+om)**-2.); g = np.einsum('ij,jk,ik->', v, B, v)
    return ev.min() > -1e-12 and ev.max() <= 1+1e-12 and np.sum(ev**2) <= J and np.sum(psi*np.sum((u@B)**2, 1)) <= J/lam+1e-12 and g >= lb-1e-12 and (om.sum() > J or g >= J/9)
ok = sum(check(int(rng.integers(1, 40)), int(rng.integers(1, 80)), int(rng.integers(2, 60)), float(np.exp(rng.uniform(0, 4))), float(rng.choice([0, .3, 1, 5]))) for _ in range(3000))
print("claims (3.3) and the bound of the sum by omega_p: %d of 3000 configurations" % ok)
# 3. chi^2 bound of Lemma 2.5: prod (1-s_i^2)^(-1/2) <= exp(5 sum b_i^2)
bad = 0
for _ in range(20000):
    b = rng.uniform(-.125, .125, size=int(rng.integers(1, 30))); s = 2*b+b*b
    bad += np.prod((1-s*s)**-.5) > np.exp(5*np.sum(b*b))
print("Lemma 2.5: violations", bad)
# 4. Lemma 7.5: |J_j(r)| <= (R/2)^j/j! <= (e/4)^j for j >= 2R, r <= R
bad = 0
for R in (1, 3, 10, 40, 100):
    for j in range(int(2*R), int(2*R)+80):
        t = j*np.log(R/2)-gammaln(j+1); r = np.linspace(0, R, 200)
        bad += (np.max(np.abs(jv(j, r))) > np.exp(t)*(1+1e-9)+1e-290) or (t > j*np.log(np.e/4)+1e-9)
print("Lemma 7.5: violations", bad)
print("J_0(3) = %.4f, phi(1/2)/144 = %.5f" % (jv(0, 3), np.exp(-.125)/np.sqrt(2*np.pi)/144))
