# Curated by Paata Ivanisvili
# checks for Theorem 8 (section 32): H(z) = E f [ (e^{-zN}A_+)^2 - (e^{-zN}A_-)^2 ], A_+- = f_+-^{(p-1)/2}
#  (i) |H(z)| <= ||f||_p^p for |arg z| <= pi/2 - arcsin(1/p);  (ii) H(s) >= E R^2 - 3 s <R,NR>, R = |f|^{p/2-1} f;  (iii) order of the zero in w = e^{-z} for f in T_d
import numpy as np, itertools
rng = np.random.default_rng(0)
def walsh(n):
    X = np.array(list(itertools.product((1, -1), repeat=n))); S = np.array(list(itertools.product((0, 1), repeat=n)))
    return np.array([[np.prod(x[s == 1]) for s in S] for x in X]).astype(float), S.sum(1)
m1 = -9; m2 = 9
for n in (2, 3, 4, 6):
    C, lev = walsh(n); k = 2**n
    for t in range(1500 if n < 6 else 300):
        p = rng.choice([2.1, 3., 4., 7., 20.]); f = rng.normal(size=k)*np.exp(rng.random()*2*rng.normal(size=k)); f /= np.mean(np.abs(f)**p)**(1/p)
        Ap = np.maximum(f, 0)**((p-1)/2); Am = np.maximum(-f, 0)**((p-1)/2); ap = C.T @ Ap/k; am = C.T @ Am/k; R = np.abs(f)**(p/2)*np.sign(f); r = C.T @ R/k; E = (lev*r**2).sum()
        def H(z): e = np.exp(-z*lev); return np.mean(f*((C @ (e*ap))**2-(C @ (e*am))**2))
        psi = np.pi/2-np.arcsin(1/p)
        for _ in range(6):
            z = 3*rng.random()**2*np.exp(1j*psi*rng.choice([-1, 1, rng.uniform(-1, 1)])); m1 = max(m1, abs(H(z))-1)
        for s in (.01, .1, .3, 1.): m2 = min(m2, H(s)-(1-3*s*E))
print('max(|H|-1) on the sector: %.2e (must be <= 0);  min(H(s)-(E R^2-3s<R,NR>)): %.2e (must be >= 0)' % (m1, m2))
n, d, p = 6, 3, 4.; C, lev = walsh(n); f = C[:, lev >= d] @ rng.normal(size=(lev >= d).sum()); Ap = np.maximum(f, 0)**1.5; Am = np.maximum(-f, 0)**1.5; ap = C.T @ Ap/64; am = C.T @ Am/64
co = np.zeros(2*n+1)
for a in range(n+1):
    for b in range(n+1): P = lambda v, l: C @ (v*(lev == l)); co[a+b] += np.mean(f*(P(ap, a)*P(ap, b)-P(am, a)*P(am, b)))
print('coefficients of w^0..w^%d for f in T_3, n = 6:' % (2*n), np.round(co, 6))
# order d/p: f = |S|^{2/p} sgn S, S = sum of m signs / sqrt(m): quotient -> 4(p-1)/p^2
from math import comb
for p in (4., 10., 40.):
    o = []
    for m in (51, 401):
        k = np.arange(m+1); W = np.array([comb(m, i) for i in k], float) if m < 60 else np.exp(np.array([np.sum(np.log(np.arange(1, m+1)))-np.sum(np.log(np.arange(1, i+1)))-np.sum(np.log(np.arange(1, m-i+1))) for i in k])-m*np.log(2)); W /= W.sum()
        S = (m-2*k)/np.sqrt(m); f = np.abs(S)**(2/p)*np.sign(S); Nf = np.zeros(m+1); Nf[:-1] += (m-k[:-1])*(f[:-1]-f[1:])/2; Nf[1:] += k[1:]*(f[1:]-f[:-1])/2; o.append((W @ (np.abs(f)**(p-2)*f*Nf))/(W @ np.abs(f)**p))
    print('p=%g: quotient for m=51, 401: %s, 4(p-1)/p^2 = %.4f' % (p, np.round(o, 4), 4*(p-1)/p**2))
