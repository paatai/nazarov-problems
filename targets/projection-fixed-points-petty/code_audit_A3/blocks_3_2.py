# Curated by Paata Ivanisvili
"""Hostile audit A3: L = (prism over a hexagon) + (polygon) in R^5; the first block has a segment summand, the second has none (Theorem C applies)."""
import numpy as np
from scipy.optimize import minimize
from exact_r4 import Sum, Pi, vol, polygon, prism, kappa
rng = np.random.default_rng(9)
for t in range(3):
    L = Sum([prism(3), polygon(3)]); P = Pi(L.A); P = P[np.abs(P).sum(1) > 1e-12]; c = vol(P)/vol(L.A); W = rng.normal(size=(2, 5)); W = np.vstack([W, np.r_[L.B[0][3], L.B[1][0]]])
    gd, g4 = L.G_def(W), L.G_lemma4(W, c); f = lambda w: L.G_lemma4([w], 1.)[0]/max(L.Phi(np.asarray(w)[None])[0], 1e-300)
    st = sorted([rng.normal(size=5)*np.exp(rng.normal(0, 1.5, 5)) for _ in range(40)]+[np.r_[x, y] for x in L.B[0] for y in L.B[1]], key=f)[:5]
    best = min(minimize(f, w, method='Nelder-Mead', options=dict(maxiter=1500, xatol=1e-7, fatol=1e-10)).fun for w in st)
    print('(1.2)/c-1 = %+.0e | G definition/Lemma 4 - 1: %s | kappa: prism %.4f, polygon %.4f | bound %.4f <= inf %.4f' % (L.c_formula()/c-1, ' '.join('%+.0e' % v for v in gd/g4-1), kappa(L.B[0]), kappa(L.B[1]), 1+kappa(L.B[1]), best))
