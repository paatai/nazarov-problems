# Curated by Paata Ivanisvili
"""The two inequalities for ALL convex bodies in the proof of Lemma 7 of constructor_A4.md, on random origin-symmetric polytopes in R^3 (gradients explicit, many edges):
 (i)  1-e^-d <= <grad psi, grad phi> at every grid point (minimum of the difference);
 (ii) E[r|grad phi|^2] <= E[r<grad psi,grad phi>]+E[rd(n-1+n|grad phi|^2)], n = 3, r = rho^2 (from the distributional inequality with f = e^phi r d);
 (iii) the distributional inequality itself for other test functions f >= 0: (n-1)E[f e^-phi]-E<grad f, grad e^-phi> >= 0, f = e^{a psi+b phi} with random a, b (|a|,|b| <= 6).
usage: OPENBLAS_NUM_THREADS=1 python3 polytopes.py"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.spatial import ConvexHull
rng = np.random.default_rng(3); n = 3
u, uw = np.polynomial.legendre.leggauss(500); ph = (np.arange(1000)+.5)*2*np.pi/1000
W = np.stack([(np.sqrt(1-u**2)[:, None]*np.cos(ph)).ravel(), (np.sqrt(1-u**2)[:, None]*np.sin(ph)).ravel(), (u[:, None]*np.ones(1000)).ravel()], 1)
q = (uw[:, None]*np.ones(1000)).ravel()/2000
res = []
for trial in range(24):
    m = int(rng.integers(4, 30)); V = rng.standard_normal((m, 3)); V /= np.linalg.norm(V, axis=1)[:, None]**(trial % 2)
    V = V*np.array([1, 1, [1, .3, 3.][trial % 3]]); V = np.vstack([V, -V]); H = ConvexHull(V)
    Y = np.unique(np.round(-H.equations[:, :3]/H.equations[:, 3:], 12), axis=0)     # vertices of the polar body
    S = W@Y.T; i = S.argmax(1); g = S[np.arange(len(W)), i]; Gg = Y[i]-g[:, None]*W
    T = W@V.T; j = T.argmax(1); h = T[np.arange(len(W)), j]; Gh = V[j]-h[:, None]*W
    phi, psi = -np.log(g), np.log(h); dphi, dpsi = -Gg/g[:, None], Gh/h[:, None]; d = psi-phi; r = np.exp(2*phi)
    in1 = (dphi*dpsi).sum(1); n1 = (dphi**2).sum(1); m1 = (in1-(1-np.exp(-d))).min()
    L, R = (q*r*n1).sum(), (q*r*in1).sum()+(q*r*d*(n-1+n*n1)).sum()
    worst = 9e9
    for _ in range(40):
        a, b = rng.uniform(-6, 6, 2); f = np.exp(a*(psi-psi.mean())+b*(phi-phi.mean()))
        x = (n-1)*(q*f*g).sum(); y = (q*f*(-g)*(a*in1+b*n1)).sum(); worst = min(worst, (x-y)/(x+abs(y)))
    res.append((m1, L/R, worst))
r = np.array(res); print("24 polytopes: (i) min = %.1e;  (ii) max left/right = %.4f;  (iii) min relative difference = %.2e (must be >= 0 up to the quadrature error)" % (r[:, 0].min(), r[:, 1].max(), r[:, 2].min()))
