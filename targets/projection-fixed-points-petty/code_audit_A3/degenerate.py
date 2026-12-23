# Curated by Paata Ivanisvili
"""Hostile audit A3: how inf_w G(w)/(c_L Phi(w)) behaves when planar summands tend to parallelograms (third generator of length delta)."""
import numpy as np
from scipy.optimize import minimize
from exact_r4 import Sum, kappa
rng = np.random.default_rng(2)
def C(dl): return np.array([[1., 0], [0, 1], [.7*dl, .7*dl]])
H = C(1.)
def inf(L):
    f = lambda w: L.G_lemma4([w], 1.)[0]/max(L.Phi(np.asarray(w)[None])[0], 1e-300)
    st = sorted([rng.normal(size=4)*np.exp(rng.normal(0, 1.5, 4)) for _ in range(40)]+[np.r_[x, y] for x in L.B[0] for y in L.B[1]], key=f)[:5]
    return min(minimize(f, w, method='Nelder-Mead', options=dict(maxiter=1500, xatol=1e-7, fatol=1e-10)).fun for w in st)
for dl in (1., .3, .1, .03, .01): print('delta %.2f: kappa(C_delta) %.4f | inf for C_delta + hexagon %.4f | inf for C_delta + C_delta %.4f' % (dl, kappa(C(dl)), inf(Sum([C(dl), H])), inf(Sum([C(dl), C(dl)]))))
print('kappa(hexagon) %.4f' % kappa(H))
