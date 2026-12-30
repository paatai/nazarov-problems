# Curated by Paata Ivanisvili
# Numerical check of "An exact symmetrization formula for Riesz kernels" (auditor 1). Evidence only.
# The integral over the ideal triangle is split at the centre of symmetry into three congruent ends (order-three map gamma);
# each end is the part of {0<u<1, |w-1/2|>1/2} above the bisectors: |w|>1, |w-1|>1.
import numpy as np
from math import gamma, sqrt, log
rng = np.random.default_rng(3)
GX, GW = np.polynomial.legendre.leggauss(60)

def cs(s): return gamma((s+1)/2)**2/(2*gamma(s+1))
def K(z, s): return z*np.linalg.norm(z)**(-s-1)
def ps(x, y, s): return K(x, s) @ K(y, s)+K(x, s) @ K(x-y, s)+K(y, s) @ K(y-x, s)

def end(x, y, f, smin):
    # integral over 0<u<1, v>max(sqrt(1-u^2), sqrt(1-(1-u)^2)) of f(N) du dv/v^2; v = v0*exp(tau)
    X, XY, Y = x @ x, x @ y, y @ y
    tot = 0.
    T = 40/(1+smin)+max(0, .5*log((X+Y)/X))*2
    taus = np.linspace(0, T, 41)
    for a, b in ((0, .5), (.5, 1)):
        u = (a+b)/2+(b-a)/2*GX; wu = (b-a)/2*GW
        v0 = np.maximum(np.sqrt(1-u*u), np.sqrt(1-(1-u)**2))
        al = X*u*u-2*XY*u+Y
        for p, q in zip(taus[:-1], taus[1:]):
            t = (p+q)/2+(q-p)/2*GX; wt = (q-p)/2*GW
            v = v0[:, None]*np.exp(t[None, :])
            N = al[:, None]/v+X*v
            tot += np.sum(wu[:, None]*wt[None, :]*f(N)/v)      # du dv/v^2 = du dtau/v
    return tot

def D(x, y, f, smin): return end(x, y, f, smin)+end(y, y-x, f, smin)+end(x-y, x, f, smin)

err = 0.; e2 = 0.; lo = np.inf; hi = 0.; r1 = np.inf; r2 = 0.; cor = 0.
for k in range(240):
    s = [.15, .5, .9, 1., 1.3, 2., 2.7, 4.][k % 8]; d = 1+k % 4
    x, y = rng.normal(size=d), rng.normal(size=d)
    if k % 5 == 0: x = x*10**rng.uniform(-2, 0)          # one short side
    if k % 7 == 0: y = x*rng.uniform(1.2, 3)               # collinear
    A2 = max(0., (x @ x)*(y @ y)-(x @ y)**2)
    I = D(x, y, lambda N: N**-s, s)
    J = D(x, y, lambda N: A2*N**(-s-2), s)
    rhs = (4*(s+1)*J-(s-1)*I)/(2*cs(s)); p = ps(x, y, s)
    scale = max((4*(s+1)*J+abs(s-1)*I)/(2*cs(s)), abs(K(x, s) @ K(y, s)))   # both terms vanish for s=1 and collinear points
    err = max(err, abs(rhs-p)/scale)
    L = max(np.linalg.norm(x), np.linalg.norm(y), np.linalg.norm(x-y)); l = min(np.linalg.norm(x), np.linalg.norm(y), np.linalg.norm(x-y))
    if s < 1:
        r1 = min(r1, p/((1-s)/(2*cs(s))*I)); r2 = max(r2, p/(I/cs(s)))
        lo = min(lo, p*L**(2*s)); hi = max(hi, p*L**(2*s))
    if s == 1 and A2 > 1e-12:
        c = 2*sqrt(A2)/(np.linalg.norm(x)*np.linalg.norm(y)*np.linalg.norm(x-y))
        e2 = max(e2, abs(p-c*c/2)/(c*c/2), abs(J/A2*4*(np.linalg.norm(x)*np.linalg.norm(y)*np.linalg.norm(x-y))**2-1))
    if s > 1: cor = max(cor, I*L**(s+1)*l**(s-1))
print(f"Theorem 1.1, 240 triples, d=1..4, eight values of s: largest relative error {err:.2e}")
print(f"s=1: Melnikov and Corollary 1.2(a): largest relative error {e2:.2e}")
print(f"0<s<1: p_s/lower bound >= {r1:.4f}, p_s/upper bound <= {r2:.4f}; p_s L^(2s) between {lo:.3f} and {hi:.3f}")
print(f"s>1: I_s L^(s+1) l^(s-1) <= {cor:.3f}")
