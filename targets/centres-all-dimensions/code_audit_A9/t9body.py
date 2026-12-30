# Curated by Paata Ivanisvili
# A9, Theorem 9: end-to-end tests in floating point.  (1) bodies of revolution with a concave piecewise linear profile (o=0, R=1): maximise |b-o|/M for d=8 (and d=5) and
# compare with (d-2)/d; (2) Proposition 9.2 for contact sets in R^3 (n=7): M by quadrature on S^2; (3) random polytopes in R^3: Lemma 9.1.
import numpy as np
from math import pi, sqrt, gamma
from scipy.optimize import minimize
rng = np.random.default_rng(8)
gh, wh = np.polynomial.hermite_e.hermegauss(60)
def chi(n, k=60):          # quadrature for |G'| in R^n
    x, w = np.polynomial.legendre.leggauss(k); r = (x + 1)*(sqrt(n) + 7)/2; p = r**(n - 1)*np.exp(-r*r/2); w = w*p; return r, w/w.sum()
def ratio(z, r, d):        # profile: points (z_i, r_i), z increasing from -1.. ; body of revolution = hull; returns b, M  (o = 0 supposed)
    n = d - 1; Rg, Wg = chi(n); t = np.linspace(-7, 7, 561); ft = np.exp(-t*t/2); ft /= ft.sum(); h = (z[:, None, None]*t[None, :, None] + r[:, None, None]*Rg[None, None]).max(0); M = sqrt(pi/2)*(h*ft[:, None]*Wg).sum()
    x, w = np.polynomial.legendre.leggauss(12); x = (x + 1)/2; w = w/2; S = 0; B = 0
    for i in range(len(z) - 1): L = np.hypot(z[i + 1] - z[i], r[i + 1] - r[i]); q = r[i] + x*(r[i + 1] - r[i]); y = z[i] + x*(z[i + 1] - z[i]); S += L*(w*q**(n - 1)).sum(); B += L*(w*y*q**(n - 1)).sum()
    for i in (0, -1): S += r[i]**n/n; B += z[i]*r[i]**n/n
    return B/S, M
def body(p, r0, d):        # flat base of radius r0 with the rim on the unit sphere, apex e (contact points: rim and apex, or -e if r0=0); free radii in between, hull taken
    z0 = -sqrt(1 - r0*r0); K = len(p); z = z0 + (1 - z0)*np.arange(1, K + 1)/(K + 1); r = np.minimum(np.abs(p), np.sqrt(1 - z*z)); from scipy.spatial import ConvexHull
    P = np.vstack([np.c_[z, r], np.c_[z, -r], [[1, 0], [z0, r0], [z0, -r0]]]); V = P[ConvexHull(P).vertices]; V = V[V[:, 1] >= 0]; V = V[np.argsort(V[:, 0])]; return ratio(V[:, 0], V[:, 1], d)
for d in (4, 5, 8):
    for r0 in (.01, .03, .1, .3):
        K = 6; z = np.arange(1, K + 1)/(K + 1); best = 0; f = lambda p: -np.divide(*(lambda b, M: (abs(b), M))(*body(p, r0, d)))
        for fac in (1.02, 1.6, .5): r = minimize(f, r0*(1 - z)*fac + (.3*r0 if fac > 1.1 else 0), method='Nelder-Mead', options=dict(maxiter=500, xatol=1e-6, fatol=1e-9)); best = max(best, -r.fun)
        print('(1) d=%d, base radius %.2f: cone %.5f, best profile found %.5f; bound (d-2)/d = %.5f' % (d, r0, -f(0*z), best, (d - 2)/d), flush=True)
import importlib.util, sys
src = open('t92.py').read(); src = src[:src.index("rng = np.random")]; ns = {}; exec(compile(src, 'x', 'exec'), ns); lower = ns['lower']
gx, gw = np.polynomial.legendre.leggauss(80); Z = np.repeat(gx, 160); F = np.tile((np.arange(160) + .5)/160*2*pi, 80); U = np.c_[np.sqrt(1 - Z*Z)*np.cos(F), np.sqrt(1 - Z*Z)*np.sin(F), Z]; W = np.repeat(gw/2, 160)/160
from scipy.optimize import nnls
worst = 9; cnt = 0
while cnt < 1500:
    k = rng.integers(4, 8); P = rng.normal(size=(k, 3))*np.array([1, rng.choice([1, .3, .05]), rng.choice([1, .3])]); P /= np.linalg.norm(P, axis=1)[:, None]; lam, r = nnls(np.vstack([P.T, np.ones(k)]), np.array([0, 0, 0, 1.]))
    if r > 1e-9: continue
    i = lam > 1e-12; P, lam = P[i], lam[i]; v = rng.normal(size=3); v /= np.linalg.norm(v); tau = P @ v; t = -tau.min(); c = rng.uniform(max(.8, t), 1)
    if t < 1e-3 or t > c: continue
    cnt += 1; j = tau.argmin(); q = c*v - (P[j] + t*v)/7; th = lam @ tau**2; m = np.linalg.norm((lam*tau) @ (P - tau[:, None]*v)); M = 2*(W*np.maximum((U @ P.T).max(1), U @ q)).sum(); worst = min(worst, M - lower(c, t, th/t, m, 7))
print('(2) 1500 random contact sets in R^3, n=7: smallest M-bound = %.4f' % worst)
from scipy.spatial import ConvexHull
w1 = 9; cnt = 0
while cnt < 600:
    P = rng.normal(size=(5, 3))*np.array([1, rng.choice([1, .2]), rng.choice([1, .2])]); P /= np.linalg.norm(P, axis=1)[:, None]; lam, r = nnls(np.vstack([P.T, np.ones(5)]), np.array([0, 0, 0, 1.]))
    if r > 1e-9: continue
    X = rng.normal(size=(8, 3))*.4; X = np.vstack([P, X/np.maximum(1, np.linalg.norm(X, axis=1))[:, None]]); H = ConvexHull(X, qhull_options='QJ'); T = X[H.simplices]; nu = H.equations[:, :3]; hh = -H.equations[:, 3]; ar = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1)/2; ar /= ar.sum(); b = ar @ T.mean(1); mu = ar @ hh
    pb = P[lam > 1e-12][rng.integers((lam > 1e-12).sum())]; w1 = min(w1, 1 - mu**2 - (2/4)*(1 - b @ pb - mu) - b @ b); cnt += 1
print('(3) 600 random polytopes in R^3: smallest value of 1-mu^2-(2/(d+1))(1-b.p-mu)-|b|^2 = %.4f' % w1)
